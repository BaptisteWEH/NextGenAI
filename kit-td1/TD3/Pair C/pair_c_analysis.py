#!/usr/bin/env python3
"""TD 3, step 3 (Pair C): tipping point, uncertainty, and the cross-review of one Pair A cost line.

From the root of the repository (Python standard library only, no network, no key):

    python "kit-td1/TD3/Pair C/pair_c_analysis.py"

Inputs, read and never edited:
  - kit-td1/TD3/Pair B/decision.md  cost of an error and of an abstention (lines 14 and 15, Pair B)
  - kit-td1/TD3/Pair_A/configuration-table.csv  outcomes and API-equivalent cost of each configuration (Pair A)
  - kit-td1/TD1/traces-td1.csv, kit-td1/TD3/day-prices.csv  raw tokens and dated prices, for the review
  - kit-td1/TD1/reference-td1.csv  questions whose right answer is 0, for the check on the value 0
Output:
  - kit-td1/TD3/Pair C/pair-c-results.csv  one line per figure, cited by analysis.md and slide3-sources.md
"""
import csv
import math
import re
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DECISION = "kit-td1/TD3/Pair B/decision.md"
TABLE = "kit-td1/TD3/Pair_A/configuration-table.csv"
TRACES = "kit-td1/TD1/traces-td1.csv"
PRICES = "kit-td1/TD3/day-prices.csv"
REFERENCE = "kit-td1/TD1/reference-td1.csv"
OUT = Path(__file__).resolve().parent / "pair-c-results.csv"
Z = 1.96                         # 95 % confidence

ALONE_20B = "1."                 # gpt-oss-20b alone
SINGLE = "2."                    # gpt-oss-120b alone, the best single model
QUORUM = "8."                    # 2-of-3 quorum gpt-oss-120b + gpt-oss-20b + qwen3.8-27b (Pair B's recommendation)
REVIEWED = QUORUM                # cost line of Pair A recomputed from the raw traces (cross-review C)


def read_csv(path):
    with (ROOT / path).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def business_costs():
    """Cost of an error and of an abstention, as Pair B writes them in its cost table."""
    lines = (ROOT / DECISION).read_text(encoding="utf-8").splitlines()

    def cost(prefix):
        hits = [(i, l) for i, l in enumerate(lines, start=1) if l.startswith(prefix)]
        if len(hits) != 1:
            raise SystemExit(f"{DECISION}: expected one line starting with {prefix!r}, found {len(hits)}")
        number = re.search(r"\*\*([\d.]+) USD\*\*", hits[0][1])
        if not number:
            raise SystemExit(f"{DECISION}, line {hits[0][0]}: no '**<amount> USD**' found")
        return Decimal(number.group(1)), hits[0][0]

    return cost("| Wrong answer"), cost("| No answer")


def configuration(rows, prefix):
    row = next(r for r in rows if r["configuration"].startswith(prefix + " "))
    n = int(row["questions_submitted"])
    counts = {k: int(row[k]) for k in ("correct", "incorrect", "abstentions")}
    assert sum(counts.values()) == n, f"{row['configuration']}: right + wrong + no answer != {n}"
    if row["api_equivalent_per_question_usd_ex_tax"] == "N/A":
        raise SystemExit(f"{row['configuration']}: call cost N/A, a tipping point cannot be computed")
    return {"name": row["configuration"], "n": n, **counts,
            "calls": Decimal(row["api_equivalent_per_question_usd_ex_tax"]), "row": row}


def wilson(x, n, z=Z):
    p = x / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return max(0.0, centre - half), min(1.0, centre + half)


def recompute_from_traces(panel):
    """Cross-review: API-equivalent cost of a panel, from raw tokens x dated prices."""
    prices = {r["model_id"]: r for r in read_csv(PRICES)}
    attempts = refused = 0
    cost = Decimal(0)
    for r in read_csv(TRACES):
        if r["model_requested"] not in panel:
            continue
        attempts += 1
        if r["http_status"] != "200":
            refused += 1                     # refused before any answer: 0, the HTTP status is the proof
            continue
        p = prices[r["model_requested"]]
        cost += (int(r["tokens_prompt"]) * Decimal(p["input_usd_per_million"])
                 + int(r["tokens_completion"]) * Decimal(p["output_usd_per_million"])) / Decimal(1_000_000)
    return attempts, refused, cost


def main():
    (error_cost, error_line), (abst_cost, abst_line) = business_costs()
    E, A = error_cost, abst_cost

    def total(c, error_rate=None, abstention_rate=None, abstentions=None):
        """Total cost per question (Lecture 3, slides 30 to 32)."""
        e = Decimal(c["incorrect"]) / c["n"] if error_rate is None else Decimal(str(error_rate))
        k = c["abstentions"] if abstentions is None else abstentions
        a = Decimal(k) / c["n"] if abstention_rate is None else Decimal(str(abstention_rate))
        return c["calls"] + e * E + a * A

    def tipping(a, b, abst_a=None, abst_b=None):
        """Cost of one error for which a and b have the same total per question."""
        if a["incorrect"] == b["incorrect"]:
            raise SystemExit("same number of wrong answers: the cost of an error cannot change the decision")
        n = a["n"]
        abst_a = a["abstentions"] if abst_a is None else abst_a
        abst_b = b["abstentions"] if abst_b is None else abst_b
        return ((b["calls"] - a["calls"]) + Decimal(abst_b - abst_a) / n * A) / (Decimal(a["incorrect"] - b["incorrect"]) / n)

    rows = read_csv(TABLE)
    one, a, b = configuration(rows, ALONE_20B), configuration(rows, SINGLE), configuration(rows, QUORUM)
    n = a["n"]
    results = []

    def out(key, figure, value, unit, calculation):
        results.append({"id": key, "figure": figure, "value": value, "unit": unit, "calculation": calculation})

    costs = f"error {E} ({DECISION} line {error_line}), no answer {A} (line {abst_line})"

    # 1. Tipping point, moving number = cost of one error
    e_star = tipping(a, b)
    out("T1", "call cost per question, " + a["name"], f"{a['calls']:.9f}", "USD/question", f"{TABLE} line 3")
    out("T2", "call cost per question, " + b["name"], f"{b['calls']:.9f}", "USD/question", f"{TABLE} line 9")
    out("T3", f"total per question at {E} per error, " + a["name"], f"{total(a):.6f}", "USD/question",
        f"{a['calls']:.9f} + {a['incorrect']}/{n} x {E} + {a['abstentions']}/{n} x {A}; {costs}")
    out("T4", f"total per question at {E} per error, " + b["name"], f"{total(b):.6f}", "USD/question",
        f"{b['calls']:.9f} + {b['incorrect']}/{n} x {E} + {b['abstentions']}/{n} x {A}; {costs}")
    out("T5", "tipping point: cost of one error where configurations 2 and 8 cost the same", f"{e_star:.4f}",
        "USD/error", f"{a['calls']:.9f} + {a['incorrect']}/{n} x E = {b['calls']:.9f} + {b['incorrect']}/{n} x E"
        f" + {b['abstentions']}/{n} x {A}")
    out("T6", "tipping point if the calls of configuration 8 cost 10 times more",
        f"{tipping(a, {**b, 'calls': b['calls'] * 10}):.4f}", "USD/error",
        "same equation with 10 x the call cost of configuration 8")

    # 2. Uncertainty of the decision's frequency (wrong answers of the recommended quorum)
    lo_b, hi_b = wilson(b["incorrect"], n)
    lo_a, hi_a = wilson(a["incorrect"], n)
    lo_ab, hi_ab = wilson(b["abstentions"], n)
    out("U1", f"95 % Wilson interval, wrong answers of configuration 8 ({b['incorrect']} of {n})",
        f"{lo_b:.1%} to {hi_b:.1%}", "share of questions", f"Wilson, n={n}, z={Z}; upper bound {hi_b:.5f}")
    out("U2", f"95 % Wilson interval, wrong answers of configuration 2 ({a['incorrect']} of {n})",
        f"{lo_a:.1%} to {hi_a:.1%}", "share of questions", f"Wilson, n={n}, z={Z}; upper bound {hi_a:.5f}")
    out("U3", f"95 % Wilson interval, no answers of configuration 8 ({b['abstentions']} of {n})",
        f"{lo_ab:.1%} to {hi_ab:.1%}", "share of questions", f"Wilson, n={n}, z={Z}; upper bound {hi_ab:.5f}")
    out("U4", "cost of errors per question, configuration 8 at its upper bound",
        f"{Decimal(str(hi_b)) * E:.2f}", "USD/question", f"{hi_b:.5f} x {E}")
    out("U5", "total per question, configuration 8 at its upper bound", f"{total(b, error_rate=hi_b):.2f}",
        "USD/question", f"{b['calls']:.9f} + {hi_b:.5f} x {E} + {b['abstentions']}/{n} x {A}")
    out("U6", "total per question, configuration 2 at its upper bound", f"{total(a, error_rate=hi_a):.2f}",
        "USD/question", f"{a['calls']:.9f} + {hi_a:.5f} x {E} + {a['abstentions']}/{n} x {A}")
    out("U7", "total per question, configuration 8 at both upper bounds (errors and no answers)",
        f"{total(b, error_rate=hi_b, abstention_rate=hi_ab):.2f}", "USD/question",
        f"{b['calls']:.9f} + {hi_b:.5f} x {E} + {hi_ab:.5f} x {A}")
    breakeven = (total(a) - b["calls"] - Decimal(b["abstentions"]) / n * A) / E
    out("U8", "error rate of configuration 8 above which it costs more than configuration 2 as observed",
        f"{breakeven:.2%}", "share of questions",
        f"({total(a):.6f} - {b['calls']:.9f} - {b['abstentions']}/{n} x {A}) / {E}")
    z2 = Z * Z
    needed = math.ceil(z2 / float(breakeven) - z2)          # Wilson upper bound of 0 of n = z2 / (n + z2)
    out("U9", "questions with 0 wrong needed before the upper bound falls below that rate", str(needed),
        "questions", f"smallest n with z^2 / (n + z^2) < {breakeven:.4f}; quick rule 3/n gives "
        f"{math.ceil(3 / float(breakeven))}")

    # 3. Cross-review C: one Pair A cost line recomputed from the raw traces
    row = configuration(rows, REVIEWED)["row"]
    attempts, refused, cost = recompute_from_traces(row["panel"].split(" + "))
    match = (attempts == int(row["attempts"]) and refused == int(row["access_failures"])
             and f"{cost:.9f}" == row["api_equivalent_usd_ex_tax"])
    out("R1", "review C: configuration 8 recomputed from traces-td1.csv x day-prices.csv",
        f"{cost:.9f} ({cost / n:.9f} per question), {attempts} attempts, {refused} refused",
        "USD", f"Pair A: {row['api_equivalent_usd_ex_tax']}, {row['attempts']} attempts, "
        f"{row['access_failures']} refused -> {'same' if match else 'DIFFERENT'}")

    # 4. Added after the cross-reviews of Pairs A and B
    calls_part = (b["calls"] - a["calls"]) * n / (a["incorrect"] - b["incorrect"])
    abst_part = e_star - calls_part
    out("T7", "decomposition of the tipping point: no answers part + calls part",
        f"{abst_part:.4f} + {calls_part:.4f}", "USD/error",
        f"({b['abstentions']} - {a['abstentions']}) no answer x {A} + 20 x ({b['calls']:.9f} - {a['calls']:.9f})")
    out("T8", "tipping point between configuration 1 (gpt-oss-20b alone) and configuration 8",
        f"{tipping(one, b):.4f}", "USD/error",
        f"{one['calls']:.9f} + {one['incorrect']}/{n} x E = {b['calls']:.9f} + {b['incorrect']}/{n} x E"
        f" + {b['abstentions']}/{n} x {A}")
    zeros = sorted(r["case_id"] for r in read_csv(REFERENCE) if int(r["revenue_cents"]) == 0)
    k8 = b["abstentions"] + len(zeros)                      # the right 0 of C06 and C14 become no answers
    out("T9", f"total per question, configuration 8 with the check 'no row kept -> no answer' "
        f"({k8} no answers: C11, {', '.join(zeros)})", f"{total(b, abstentions=k8):.6f}", "USD/question",
        f"{b['calls']:.9f} + {b['incorrect']}/{n} x {E} + {k8}/{n} x {A}; right answer 0 in {REFERENCE}")
    out("T10", "tipping point with that check on configuration 8 only", f"{tipping(a, b, abst_b=k8):.4f}",
        "USD/error", f"{a['calls']:.9f} + {a['incorrect']}/{n} x E = {b['calls']:.9f} + {k8}/{n} x {A}; "
        f"with the check on both configurations the gap of no answers stays {b['abstentions'] - a['abstentions']}"
        f" and the tipping point stays {e_star:.4f}")

    with OUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["id", "figure", "value", "unit", "calculation"],
                                lineterminator="\n")
        writer.writeheader()
        writer.writerows(results)

    print(f"costs read in {DECISION}: error {E} (line {error_line}), no answer {A} (line {abst_line})\n")
    for r in results:
        print(f"{r['id']:4} {r['value']:>45} {r['unit']:<19} {r['figure']}")
    print(f"\nWritten: {OUT.relative_to(ROOT)}")
    if not match:
        raise SystemExit("review C: the recomputed cost differs from Pair A's table")


if __name__ == "__main__":
    main()
