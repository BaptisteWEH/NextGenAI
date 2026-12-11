#!/usr/bin/env python3
"""TD 3, step 5 (Pair B): the decision of the modified case of the day, read in its own table.

From the root of the repository (Python standard library only, no network, no key):

    python "kit-td1/TD3/Pair B/modified_case_decision.py"

Inputs, read and never edited:
  - kit-td1/TD3/modified-case-table.csv    the new table, rebuilt with
    python kit-td1/TD3/Pair_A/build_configuration_table.py --withdrawn openai/gpt-oss-120b \
        --out kit-td1/TD3/modified-case-table.csv
  - kit-td1/TD3/Pair_A/configuration-table.csv   the first table, only to price the withdrawal

The business costs are those of our decision (kit-td1/TD3/Pair B/decision.md, lines 14 and 15):
154 USD for a wrong figure shown to a customer, 2.10 USD for a question answered by hand.
Formula of Lecture 3, slides 30 to 32:

    total per question = calls per question + (wrong / 20) x 154 + (no answer / 20) x 2.10

A configuration whose call cost is N/A keeps N/A: its errors and abstentions part is printed, and the
total is written "N/A (at least ...)", never a number.
"""
import csv
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
NEW_TABLE = "kit-td1/TD3/modified-case-table.csv"
FIRST_TABLE = "kit-td1/TD3/Pair_A/configuration-table.csv"
QUESTIONS = 20
ERROR_COST = Decimal(154)
ABSTENTION_COST = Decimal("2.10")
RECOMMENDED = "8."      # the configuration we recommend, first table and new table
CARRIED = "2."          # the single model of line 2, the one the provider withdrew


def read_csv(path):
    with (ROOT / path).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def parts(row):
    """(calls per question or None, errors part, abstentions part, total or None) of one line."""
    calls = None if row["api_equivalent_per_question_usd_ex_tax"] == "N/A" \
        else Decimal(row["api_equivalent_per_question_usd_ex_tax"])
    errors = Decimal(row["incorrect"]) / QUESTIONS * ERROR_COST
    abstentions = Decimal(row["abstentions"]) / QUESTIONS * ABSTENTION_COST
    total = None if calls is None else calls + errors + abstentions
    return calls, errors, abstentions, total


def main():
    new, first = read_csv(NEW_TABLE), read_csv(FIRST_TABLE)
    print(f"Table read: {NEW_TABLE} ({len(new)} lines, 20 questions each)")
    print(f"Costs: {ERROR_COST} USD per wrong figure, {ABSTENTION_COST} USD per question answered by hand\n")
    print(f"{'line':<4}{'calls/q':>13}{'errors/q':>10}{'hand/q':>9}{'TOTAL/q (USD)':>24}   wrong / no answer")
    for row in new:
        calls, errors, abstentions, total = parts(row)
        calls_txt = "N/A" if calls is None else f"{calls:.6f}"
        total_txt = f"N/A (at least {errors + abstentions:.4f})" if total is None else f"{total:.6f}"
        note = ""
        if "First route only" in row["limitations"]:
            note = "   incomplete: the calls of its checks are not counted"
        print(f"{row['configuration'][:3]:<4}{calls_txt:>13}{errors:>10.4f}{abstentions:>9.4f}"
              f"{total_txt:>24}   {row['incorrect']} / {row['abstentions']}{note}")

    old_row = next(r for r in first if r["configuration"].startswith(RECOMMENDED + " "))
    new_row = next(r for r in new if r["configuration"].startswith(RECOMMENDED + " "))
    carried_row = next(r for r in new if r["configuration"].startswith(CARRIED + " "))
    _, _, _, old_total = parts(old_row)
    calls_new, errors_new, abstentions_new, new_total = parts(new_row)
    _, carried_errors, carried_abstentions, carried_total = parts(carried_row)

    print(f"\nRecommended configuration, line {RECOMMENDED[:-1]}: {new_row['configuration']}")
    print(f"  new total per question : {calls_new:.9f} + {errors_new:.4f} + {abstentions_new:.4f} "
          f"= {new_total:.6f} USD")
    print(f"  first total per question: {old_total:.6f} USD ({old_row['api_equivalent_per_question_usd_ex_tax']}"
          f" + {Decimal(old_row['abstentions'])}/20 x {ABSTENTION_COST})")
    print(f"  the withdrawal costs    : {new_total - old_total:.6f} USD per question")
    print(f"\nThe withdrawn model alone, line {CARRIED[:-1]}: {carried_row['correct']} right, "
          f"{carried_row['incorrect']} wrong, {carried_row['abstentions']} questions with no answer")
    print(f"  calls per question 0.000000000 (20 refused calls, HTTP 404, no token) -> total "
          f"{carried_total:.6f} USD per question, all of it hand answers")
    print(f"  it was {next(r for r in first if r['configuration'].startswith(CARRIED + ' '))['api_equivalent_per_question_usd_ex_tax']}"
          f" USD of calls and 1 wrong answer of 20 before the withdrawal")

    cheapest = sorted(((parts(r)[3], r["configuration"]) for r in new if parts(r)[3] is not None))
    print("\nPriced lines, cheapest first:")
    for total, name in cheapest:
        print(f"  {total:>12.6f} USD per question  {name}")


if __name__ == "__main__":
    main()
