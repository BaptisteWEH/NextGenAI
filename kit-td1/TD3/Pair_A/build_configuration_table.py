#!/usr/bin/env python3
"""TD 3, step 1 (Pair A): the configuration table, from stored traces. No network, no key.

From the root of the repository:

    python kit-td1/TD3/Pair_A/build_configuration_table.py

The files, the panels and the thresholds are read from kit-td1/TD3/Pair_A/configurations.json, the prices from
kit-td1/TD3/day-prices.csv. The vote is our TD 2 vote_k_sur_n and the routing is our TD 2 choose():
both are imported, not copied. Every value is decided before it is compared with the reference.

`--withdrawn MODEL` replays the table as if a provider refused every call to MODEL (HTTP 404).
"""
import argparse
import csv
import importlib.util
import json
import sys
from decimal import Decimal
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[3]      # root of the repository
MILLION = Decimal(1_000_000)
COLUMNS = [
    "configuration", "panel", "threshold", "case_ids", "nature", "questions_submitted", "correct",
    "incorrect", "abstentions", "access_failures", "attempts", "known_usage_attempts", "costed_attempts",
    "coverage", "input_tokens", "output_tokens", "elapsed_seconds", "actual_spend_usd_ex_tax",
    "actual_spend_evidence", "api_equivalent_usd_ex_tax", "known_subtotal_usd_ex_tax",
    "api_equivalent_per_question_usd_ex_tax", "price_date", "price_source", "trace_file", "limitations"]
CALL_COLUMNS = ["trace_file", "case_id", "model_id", "attempt", "nature", "http_status", "input_tokens",
                "output_tokens", "input_usd_per_million", "output_usd_per_million", "price_date",
                "api_equivalent_usd_ex_tax"]


def read_csv(path):
    with (ROOT / path).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def usd(amount):
    return "N/A" if amount is None else f"{amount:.9f}"


def load_prices(path):
    """Price lines by model. A model with no documented price keeps None, never 0."""
    prices = {}
    for row in read_csv(path):
        known = row["input_usd_per_million"] != "N/A" and row["output_usd_per_million"] != "N/A"
        prices[row["model_id"]] = {
            "input": Decimal(row["input_usd_per_million"]) if known else None,
            "output": Decimal(row["output_usd_per_million"]) if known else None,
            "date": row["price_date"], "source": row["price_source"]}
    return prices


def load_calls(paths, prices):
    """One record per trace line, grouped by (model, question), in the order of the attempts."""
    calls = {}
    for path in paths:
        for row in read_csv(path):
            price = prices[row["model_requested"]]
            refused = row["http_status"] != "200"
            usage = row["tokens_prompt"] != "" and row["tokens_completion"] != ""
            if refused and not row["http_status"]:
                raise ValueError(f"no HTTP status, the cost is unknown: {row['cell_id']}")
            if not refused and not usage:
                raise ValueError(f"answer without token counters: {row['cell_id']}")
            tokens_in, tokens_out = (int(row["tokens_prompt"]), int(row["tokens_completion"])) if usage else (0, 0)
            if refused:
                cost = Decimal(0)           # refused before any answer: the HTTP status is the proof
            elif price["input"] is None:
                cost = None                 # no dated price for this exact model: N/A
            else:
                # tokens_completion already contains the reasoning tokens: counted once
                cost = (tokens_in * price["input"] + tokens_out * price["output"]) / MILLION
            ran = not refused and row["verdict"] not in {"not_executed", "sql_invalid"} and row["value"] != ""
            calls.setdefault((row["model_requested"], row["case_id"]), []).append({
                "model": row["model_requested"], "provider": row["provider"], "case": row["case_id"],
                "attempt": int(row["attempts"]), "nature": row["nature"], "status": row["http_status"],
                "refused": refused, "in": tokens_in, "out": tokens_out, "cost": cost,
                "native": row["cost_native"], "ms": Decimal(row["latency_ms"] or 0),
                "value": int(row["value"]) if ran else None, "file": path})
    for group in calls.values():
        group.sort(key=lambda call: call["attempt"])
    return calls


def withdraw(calls, model):
    """Each question sent to the withdrawn model becomes one refused call, with no token and no value."""
    if not any(key[0] == model for key in calls):
        raise ValueError(f"unknown model: {model}")
    for key, group in calls.items():
        if key[0] == model:
            calls[key] = [{**group[0], "attempt": 1, "status": "404", "refused": True, "in": 0, "out": 0,
                           "cost": Decimal(0), "ms": Decimal(0), "value": None}]


def routed_models(case, config, routing, withdrawn):
    """Models called by our TD 2 rule on one question: the first route, then the next one if it is withdrawn."""
    family = next(name for name, info in routing.FAMILIES.items() if case in info["cases"].split())
    resources, models = [dict(r) for r in routing.RESOURCES if r["id"] in config["routing_models"]], []
    while True:
        decision = routing.choose({**config["routing_request"], "family": family}, resources)
        if decision["action"] != "run":
            return models                   # nothing left: deferral or abstention, no answer today
        model = config["routing_models"][decision["resource"]]
        models.append(model)
        if model != withdrawn:
            return models
        next(r for r in resources if r["id"] == decision["resource"])["available"] = False


def evaluate(spec, cases, calls, references, prices, config, vote, routing, withdrawn):
    used, outcomes, detail = [], {"correct": 0, "incorrect": 0, "abstentions": 0}, []
    for case in cases:
        models = routed_models(case, config, routing, withdrawn) if spec["type"] == "routing" else spec["panel"]
        groups = [calls[model, case] for model in models]
        used += [call for group in groups for call in group]
        last = [group[-1] for group in groups]
        if spec["type"] == "quorum":
            proposals = [SimpleNamespace(provider=c["provider"], model_requested=c["model"], value=c["value"],
                                         verdict="error" if c["value"] is None else "executed") for c in last]
            value = vote(None, proposals, spec["k"])["value"]
        else:
            value = last[-1]["value"] if last else None
        # The value is fixed above, without the reference. The comparison comes now.
        outcome = "abstentions" if value is None else "correct" if value == references[case] else "incorrect"
        outcomes[outcome] += 1
        if outcome != "correct":
            detail.append(f"{case} {'no answer' if outcome == 'abstentions' else 'wrong'}")
    answered = [c for c in used if not c["refused"]]
    costed = [c for c in answered if c["cost"] is not None]
    subtotal = sum((c["cost"] for c in costed), Decimal(0))
    complete = len(costed) == len(answered)
    models = list(dict.fromkeys(c["model"] for c in used))
    missing = [m for m in models if prices[m]["input"] is None]
    natures = {c["nature"] for c in used}
    providers = list(dict.fromkeys(c["provider"] for c in used))
    native = sum((Decimal(c["native"]) for c in answered if c["native"]), Decimal(0))
    spend_known = all(c["native"] != "" or c["provider"] in config["free_plan_evidence"] for c in answered)
    notes = [spec["limitations"]]
    if missing:
        notes.append(f"No dated price for {', '.join(missing)}: total N/A, the subtotal is not the cost of the configuration.")
    if withdrawn and withdrawn in models:
        notes.append(f"{withdrawn} withdrawn: every call refused (HTTP 404).")
    if detail:
        notes.append(f"Not correct: {', '.join(detail)}.")
    n = len(cases)
    assert sum(outcomes.values()) == n
    assert len(used) == len(answered) + sum(c["refused"] for c in used)
    return {
        "configuration": spec["name"], "panel": " + ".join(models),
        "threshold": f"{spec['k']} of {len(spec['panel'])}" if spec["type"] == "quorum" else "none",
        "case_ids": f"{cases[0]}-{cases[-1]}", "nature": " + ".join(sorted(natures)), "questions_submitted": n,
        **outcomes, "access_failures": sum(c["refused"] for c in used), "attempts": len(used),
        "known_usage_attempts": len(answered), "costed_attempts": len(costed),
        "coverage": f"{len(costed)}/{len(answered)}",
        "input_tokens": sum(c["in"] for c in answered), "output_tokens": sum(c["out"] for c in answered),
        "elapsed_seconds": f"{sum(c['ms'] for c in used) / 1000:.1f}",
        "actual_spend_usd_ex_tax": f"{native.normalize():f}" if spend_known else "N/A",
        "actual_spend_evidence": "; ".join(config["free_plan_evidence"][p] for p in providers),
        "api_equivalent_usd_ex_tax": usd(subtotal if complete else None),
        "known_subtotal_usd_ex_tax": "" if complete else usd(subtotal if costed else None),
        "api_equivalent_per_question_usd_ex_tax": usd(subtotal / n if complete else None),
        "price_date": "; ".join(f"{m}: {prices[m]['date']}" for m in models if m not in missing) or "N/A",
        "price_source": "; ".join(dict.fromkeys(prices[m]["source"] for m in models if m not in missing)) or "N/A",
        "trace_file": "; ".join(dict.fromkeys(c["file"] for c in used)), "limitations": " ".join(notes)}


def write_csv(path, columns, rows):
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def call_lines(calls, prices):
    for group in calls.values():
        for c in group:
            price = prices[c["model"]]
            yield {"trace_file": c["file"], "case_id": c["case"], "model_id": c["model"], "attempt": c["attempt"],
                   "nature": c["nature"], "http_status": c["status"],
                   "input_tokens": "" if c["refused"] else c["in"], "output_tokens": "" if c["refused"] else c["out"],
                   "input_usd_per_million": "N/A" if price["input"] is None else price["input"],
                   "output_usd_per_million": "N/A" if price["output"] is None else price["output"],
                   "price_date": price["date"], "api_equivalent_usd_ex_tax": usd(c["cost"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--config", type=Path, default=ROOT / "kit-td1/TD3/Pair_A/configurations.json")
    parser.add_argument("--withdrawn", help="model whose calls are all refused (modified case of the day)")
    parser.add_argument("--out", type=Path, help="table to write (default: kit-td1/TD3/Pair_A/configuration-table.csv)")
    args = parser.parse_args()
    if args.withdrawn and not args.out:
        parser.error("--withdrawn needs --out, so that the first table is kept")

    config = json.loads(args.config.read_text(encoding="utf-8"))
    prices = load_prices(config["price_file"])
    calls = load_calls(config["trace_files"], prices)
    references = {r["case_id"]: int(r["revenue_cents"]) for r in read_csv(config["reference_file"])}
    if not args.withdrawn:
        write_csv(ROOT / "kit-td1/TD3/Pair_A/call-costs.csv", CALL_COLUMNS, call_lines(calls, prices))
    else:
        withdraw(calls, args.withdrawn)
    vote = load_module("kit_skeleton", config["vote_code"]).Orchestrateur.vote_k_sur_n
    routing = load_module("td2_routing", config["routing_code"])
    table = [evaluate(spec, sorted(references), calls, references, prices, config, vote, routing, args.withdrawn)
             for spec in config["configurations"]]
    out = args.out or ROOT / "kit-td1/TD3/Pair_A/configuration-table.csv"
    write_csv(out, COLUMNS, table)

    width = max(len(row["configuration"]) for row in table) + 1
    print(f"{'configuration':{width}}{'right/wrong/none':>17}{'attempts':>9}{'refused':>8}{'coverage':>9}"
          f"{'API-eq./question':>18}{'known subtotal':>16}{'real spend':>11}")
    for row in table:
        print(f"{row['configuration']:{width}}{row['correct']:>9}/{row['incorrect']}/{row['abstentions']:<5}"
              f"{row['attempts']:>9}{row['access_failures']:>8}{row['coverage']:>9}"
              f"{row['api_equivalent_per_question_usd_ex_tax']:>18}{row['known_subtotal_usd_ex_tax'] or '-':>16}"
              f"{row['actual_spend_usd_ex_tax']:>11}")
    print(f"\nWritten: {out}")


if __name__ == "__main__":
    main()
