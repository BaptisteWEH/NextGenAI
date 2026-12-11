#!/usr/bin/env python3
"""TD 3, step 4 (cross-review B): recompute the tipping point of Pair C.

From the root of the repository (Python standard library only, no network, no key):

    python "kit-td1/TD3/Pair B/review_b_tipping_point.py"

Inputs, read and never edited:
  - kit-td1/TD1/traces-td1.csv      raw tokens of every call of TD 1
  - kit-td1/TD3/day-prices.csv      dated prices of the paid routes (2026-12-02)
  - kit-td1/TD3/Pair_A/configuration-table.csv   outcomes (right / wrong / no answer)

Pair C's script and Pair C's pair-c-results.csv are not imported and not read: every
figure below is recomputed here from the traces and the dated prices, then compared
with kit-td1/TD3/Pair C/analysis.md and pair-c-results.csv (values copied by hand
into EXPECTED, so that a change in Pair C's file cannot silently move our control).
"""
import csv
import math
from decimal import Decimal
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TRACES = "kit-td1/TD1/traces-td1.csv"
PRICES = "kit-td1/TD3/day-prices.csv"
TABLE = "kit-td1/TD3/Pair_A/configuration-table.csv"

SINGLE = "2."   # gpt-oss-120b alone
QUORUM = "8."   # 2-of-3 quorum gpt-oss-120b + gpt-oss-20b + qwen3.8-27b
CHEAPEST = "1."  # gpt-oss-20b alone: also fully priced, checked as a third candidate

ERROR_COST = Decimal(154)        # USD per wrong figure (Pair B, decision.md, 761eed1)
ABSTENTION_COST = Decimal("2.10")  # USD per question answered by hand (Pair B, decision.md)
QUESTIONS = 20
Z = 1.96

# What Pair C's file says, typed here by hand (analysis.md and pair-c-results.csv).
EXPECTED = {
    "calls_2": Decimal("0.000398516"),
    "calls_8": Decimal("0.001558459"),
    "tipping": Decimal("2.1232"),
    "tipping_x10": Decimal("2.4037"),
    "wilson_0_of_20_hi": Decimal("0.1611"),
    "wilson_1_of_20_lo": Decimal("0.0088"),
    "wilson_1_of_20_hi": Decimal("0.2361"),
    "u4": Decimal("24.81"), "u5": Decimal("24.92"), "u6": Decimal("36.37"), "u7": Decimal("25.31"),
    "breakeven_rate": Decimal("0.0493"),
    "questions_needed": 75,
}


def read_csv(path):
    with (ROOT / path).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def row_of(rows, prefix):
    return next(r for r in rows if r["configuration"].startswith(prefix + " "))


def calls_from_traces(panel):
    """API-equivalent cost of every call of a panel, from the raw tokens and the dated prices."""
    prices = {r["model_id"]: r for r in read_csv(PRICES)}
    cost, answered, refused, attempts = Decimal(0), 0, 0, 0
    for r in read_csv(TRACES):
        if r["model_requested"] not in panel:
            continue
        attempts += 1
        if r["http_status"] != "200":
            refused += 1                      # HTTP 429 before any answer: no token, cost 0
            continue
        if int(r["tokens_reasoning"] or 0) > int(r["tokens_completion"] or 0):
            raise SystemExit(f"{r['cell_id']}: reasoning tokens above completion tokens")
        p = prices[r["model_requested"]]
        if p["input_usd_per_million"] == "N/A":
            raise SystemExit(f"{r['model_requested']}: no dated price, the cost of the call is N/A")
        cost += (int(r["tokens_prompt"]) * Decimal(p["input_usd_per_million"])
                 + int(r["tokens_completion"]) * Decimal(p["output_usd_per_million"])) / Decimal(1_000_000)
        answered += 1
    return cost, attempts, refused, answered


def wilson(x, n, z=Z):
    p = x / n
    denominator = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denominator
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denominator
    return max(0.0, centre - half), min(1.0, centre + half)


def total(calls, wrong, no_answer, error_cost=ERROR_COST):
    error_cost = Fraction(error_cost)
    return (calls + Fraction(wrong, QUESTIONS) * error_cost
            + Fraction(no_answer, QUESTIONS) * Fraction(ABSTENTION_COST))


def tipping(calls_a, wrong_a, no_a, calls_b, wrong_b, no_b):
    """Cost of one error E for which the two configurations cost the same per question.

    calls_a + wrong_a/20 x E + no_a/20 x 2 = calls_b + wrong_b/20 x E + no_b/20 x 2
    solved for E, with exact fractions, then rounded to 9 decimals.
    """
    if wrong_a == wrong_b:
        raise SystemExit("same number of wrong answers: E cannot move the decision")
    delta_calls = Fraction(calls_b) - Fraction(calls_a)
    delta_no_answer = Fraction(no_b - no_a, QUESTIONS) * Fraction(ABSTENTION_COST)
    return (delta_calls + delta_no_answer) / Fraction(wrong_a - wrong_b, QUESTIONS)


def outcomes_of_vote(panel, k):
    """Right / wrong / no answer of a k-of-n quorum, read in the traces: last answered attempt per model."""
    values = {}
    for r in read_csv(TRACES):
        if r["model_requested"] not in panel or r["http_status"] != "200":
            continue
        if r["value"] in ("", None):
            continue
        values.setdefault(r["case_id"], {})[r["model_requested"]] = (r["value"], r["reference"])
    right = wrong = 0
    no_answer = []
    for case, per_model in sorted(values.items()):
        votes = {}
        for value, _ in per_model.values():
            votes[value] = votes.get(value, 0) + 1
        accepted = [v for v, c in votes.items() if c >= k]
        if not accepted:
            no_answer.append(case)
            continue
        value = accepted[0]
        reference = next(iter(per_model.values()))[1]
        if value == reference:
            right += 1
        else:
            wrong += 1
    # a question where no model answered at all is a question with no answer too
    for case in {r["case_id"] for r in read_csv(TRACES)} - set(values):
        no_answer.append(case)
    return right, wrong, sorted(no_answer)


def main():
    table = read_csv(TABLE)
    a, b, c = row_of(table, SINGLE), row_of(table, QUORUM), row_of(table, CHEAPEST)
    findings = []

    # ---- 1. The two call costs, recomputed from the raw traces ------------------
    for row, name in ((a, "configuration 2"), (b, "configuration 8")):
        panel = row["panel"].split(" + ")
        cost, attempts, refused, answered = calls_from_traces(panel)
        per_question = cost / QUESTIONS
        print(f"{name}: {panel}")
        print(f"  recomputed from traces : {sum(1 for _ in panel)} models, "
              f"{attempts} attempts, {refused} refused, {answered} answered, "
              f"total {cost:.9f} USD, per question {per_question:.9f} USD")
        print(f"  Pair A's table         : {row['attempts']} attempts, "
              f"{row['access_failures']} refused, total {row['api_equivalent_usd_ex_tax']} USD, "
              f"per question {row['api_equivalent_per_question_usd_ex_tax']} USD")
        if f"{per_question:.9f}" != row["api_equivalent_per_question_usd_ex_tax"]:
            findings.append(f"{name}: our call cost per question differs from Pair A")
        if str(attempts) != row["attempts"] or str(refused) != row["access_failures"]:
            findings.append(f"{name}: attempts or refused calls differ from Pair A")
        print()

    calls_a = Fraction(Decimal(a["api_equivalent_per_question_usd_ex_tax"]))
    calls_b = Fraction(Decimal(b["api_equivalent_per_question_usd_ex_tax"]))
    wrong_a, no_a = int(a["incorrect"]), int(a["abstentions"])
    wrong_b, no_b = int(b["incorrect"]), int(b["abstentions"])
    for row in (a, b):
        if int(row["correct"]) + int(row["incorrect"]) + int(row["abstentions"]) != QUESTIONS:
            findings.append(f"{row['configuration']}: right + wrong + no answer != 20")

    # ---- 2. The tipping point ---------------------------------------------------
    e_star = tipping(calls_a, wrong_a, no_a, calls_b, wrong_b, no_b)
    print(f"Tipping point, moving number = cost of one error E, abstention at {ABSTENTION_COST} USD")
    print(f"  configuration 2 : {calls_a.numerator / calls_a.denominator:.9f} + {wrong_a}/20 x E "
          f"+ {no_a}/20 x {ABSTENTION_COST}")
    print(f"  configuration 8 : {calls_b.numerator / calls_b.denominator:.9f} + {wrong_b}/20 x E "
          f"+ {no_b}/20 x {ABSTENTION_COST}")
    print(f"  E* = ({calls_b.numerator}/{calls_b.denominator} - {calls_a.numerator}/{calls_a.denominator}"
          f" + {no_b - no_a}/20 x {ABSTENTION_COST}) / ({wrong_a - wrong_b}/20) = "
          f"{float(e_star):.9f} USD per error")
    print(f"  Pair C gives {EXPECTED['tipping']} USD per error")
    if f"{float(e_star):.4f}" != f"{EXPECTED['tipping']:.4f}":
        findings.append("tipping point: our value differs from Pair C's")
    print()

    for label, e in ((f"below the tipping point, E = 0 USD", Decimal(0)),
                     (f"at the tipping point, E = {e_star:.4f} USD", e_star),
                     (f"our use case, E = {ERROR_COST} USD", ERROR_COST)):
        ta = total(calls_a, wrong_a, no_a, e)
        tb = total(calls_b, wrong_b, no_b, e)
        cheaper = "configuration 2" if ta < tb else ("configuration 8" if tb < ta else "neither")
        print(f"  {label:<38} 2: {float(ta):>10.6f}  8: {float(tb):>10.6f}  cheaper: {cheaper}")
    print()

    e_star_x10 = tipping(calls_a, wrong_a, no_a, calls_b * 10, wrong_b, no_b)
    print(f"  tipping point with the calls of configuration 8 ten times dearer: "
          f"{float(e_star_x10):.4f} USD per error (Pair C: {EXPECTED['tipping_x10']})")
    if f"{float(e_star_x10):.4f}" != f"{EXPECTED['tipping_x10']:.4f}":
        findings.append("tipping point with 10x calls: our value differs from Pair C's")
    print()

    # A third fully priced configuration, absent from Pair C's choice of pair
    calls_c = Fraction(Decimal(c["api_equivalent_per_question_usd_ex_tax"]))
    e_star_c = tipping(calls_c, int(c["incorrect"]), int(c["abstentions"]), calls_b, wrong_b, no_b)
    print(f"  control, not in Pair C's section 1: configuration 1 (gpt-oss-20b alone) against 8")
    print(f"    {float(calls_c):.9f} + {c['incorrect']}/20 x E = {float(calls_b):.9f} + "
          f"{b['abstentions']}/20 x {ABSTENTION_COST}  ->  E* = {float(e_star_c):.4f} USD per error")
    if f"{float(e_star_c):.4f}" != "1.0635":
        findings.append("configuration 1 against 8: our value differs from Pair C's T8 (1.0635)")
    print(f"    at {ERROR_COST} USD per error: 1 -> "
          f"{float(total(calls_c, int(c['incorrect']), int(c['abstentions']))):.4f}, "
          f"8 -> {float(total(calls_b, wrong_b, no_b)):.4f} USD per question")
    print()

    # ---- 3. Control of the counts the equation uses -----------------------------
    print("Control of right / wrong / no answer, from the traces only")
    for row, panel, k, name in (
            (a, [a["panel"]], 1, "configuration 2 (single model)"),
            (b, b["panel"].split(" + "), int(b["threshold"].split(" of ")[0]), "configuration 8 (2 of 3)")):
        right, wrong, no_answer = outcomes_of_vote(panel, k)
        print(f"  {name:<38} traces: {right} / {wrong} / {len(no_answer)}  "
              f"({', '.join(no_answer) or 'none'})   table: {row['correct']} / {row['incorrect']} / "
              f"{row['abstentions']}")
        if (str(right), str(wrong), str(len(no_answer))) != (
                row["correct"], row["incorrect"], row["abstentions"]):
            findings.append(f"{name}: outcomes from the traces differ from the table")
    print()

    # ---- 4. Where the tipping point comes from ---------------------------------
    delta_calls = calls_b - calls_a
    print("Decomposition of the tipping point")
    print(f"  difference of call costs        : {float(delta_calls):.9f} USD per question -> "
          f"{float(delta_calls * QUESTIONS):.4f} USD of the tipping point")
    abst_gap = Fraction(no_b - no_a, QUESTIONS) * Fraction(ABSTENTION_COST)
    print(f"  difference of no answers ({no_b - no_a} of 20 x {ABSTENTION_COST} USD): "
          f"{float(abst_gap):.9f} USD per question -> {float(abst_gap * QUESTIONS):.4f} USD")
    print(f"  E* = {float(delta_calls * QUESTIONS):.4f} + {ABSTENTION_COST} x "
          f"(no answers of 8 - no answers of 2):")
    for gap in (0, 1, 2, 3, 4):
        print(f"    gap of {gap} of 20: E* = "
              f"{float(e_star + Fraction(ABSTENTION_COST) * (gap - (no_b - no_a))):.4f} USD per error")
    after_fix_a, after_fix_b = 2, 3     # Pair A's review: C06 and C14 also abstain
    e_star_after = tipping(calls_a, wrong_a, after_fix_a, calls_b, wrong_b, after_fix_b)
    print(f"  with Pair A's suggested zero check (2 no answers for 2, 3 for 8): "
          f"E* = {float(e_star_after):.4f} USD per error")
    print()

    # ---- 5. The uncertainty of the frequency the decision uses ------------------
    lo_b, hi_b = wilson(wrong_b, QUESTIONS)
    lo_a, hi_a = wilson(wrong_a, QUESTIONS)
    lo_ab, hi_ab = wilson(no_b, QUESTIONS)
    print("Wilson interval, 95 %, n = 20")
    print(f"  0 of 20 : {lo_b:.1%} to {hi_b:.1%} (upper bound {hi_b:.6f})")
    print(f"  1 of 20 : {lo_a:.1%} to {hi_a:.1%} (bounds {lo_a:.6f}, {hi_a:.6f})")
    if abs(hi_b - float(EXPECTED["wilson_0_of_20_hi"])) > 0.00005:
        findings.append("Wilson upper bound of 0 of 20: our value differs from Pair C's")
    if abs(hi_a - float(EXPECTED["wilson_1_of_20_hi"])) > 0.00005:
        findings.append("Wilson upper bound of 1 of 20: our value differs from Pair C's")
    print()

    hi_total = (calls_b + Fraction(Decimal(str(hi_b))) * Fraction(ERROR_COST)
                + Fraction(no_b, QUESTIONS) * Fraction(ABSTENTION_COST))
    hi_a_total = calls_a + Fraction(Decimal(str(hi_a))) * Fraction(ERROR_COST)
    both = (calls_b + Fraction(Decimal(str(hi_b))) * Fraction(ERROR_COST)
            + Fraction(Decimal(str(hi_ab))) * Fraction(ABSTENTION_COST))
    print(f"  configuration 8 at its upper bound: errors {float(Fraction(Decimal(str(hi_b))) * Fraction(ERROR_COST)):.2f}, "
          f"total {float(hi_total):.2f} USD per question")
    rounded = Fraction(Decimal("0.161"))        # what the rounded 16.1 % would give, for comparison
    rounded_total = float(rounded * Fraction(ERROR_COST)
                          + Fraction(no_b, QUESTIONS) * Fraction(ABSTENTION_COST) + calls_b)
    print(f"    with the rounded 16.1 %: errors {float(rounded * Fraction(ERROR_COST)):.2f}, "
          f"total {rounded_total:.2f} USD per question")
    print(f"    at both upper bounds (errors and no answers): {float(both):.2f} USD per question")
    print(f"  configuration 2 at its upper bound: {float(hi_a_total):.2f} USD per question")
    for label, mine in (("u4", Fraction(Decimal(str(hi_b))) * Fraction(ERROR_COST)), ("u5", hi_total),
                        ("u6", hi_a_total), ("u7", both)):
        if f"{float(mine):.2f}" != f"{EXPECTED[label]:.2f}":
            findings.append(f"{label.upper()}: our value is {float(mine):.2f}, Pair C writes {EXPECTED[label]}")
    print()

    observed_a = total(calls_a, wrong_a, no_a)
    breakeven = ((observed_a - calls_b - Fraction(no_b, QUESTIONS) * Fraction(ABSTENTION_COST))
                 / Fraction(ERROR_COST))
    print(f"  error rate of configuration 8 above which it costs more than configuration 2 as observed: "
          f"{float(breakeven):.4%} (Pair C: {float(EXPECTED['breakeven_rate']):.2%})")
    needed = math.ceil(Z * Z / float(breakeven) - Z * Z)
    print(f"  questions with 0 wrong needed before the Wilson upper bound falls below it: {needed} "
          f"(Pair C: {EXPECTED['questions_needed']}), quick rule 3/n: {math.ceil(3 / float(breakeven))}")
    if needed != EXPECTED["questions_needed"]:
        findings.append("number of questions needed: our value differs from Pair C's")

    print()
    print("Findings of the recomputation:", "none on the values" if not findings else "")
    for f in findings:
        print("  -", f)


if __name__ == "__main__":
    main()
