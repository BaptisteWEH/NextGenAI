# TD 3 - Cross-review by Pair B: the tipping point of Pair C

**Reviewers:** Baptiste Wehry, Timothée Barselo (Pair B).
**Reviewed:** [analysis.md](../Pair%20C/analysis.md), sections 1 and 2 (Pair C, Step 3), and its
[pair-c-results.csv](../Pair%20C/pair-c-results.csv), at commit `fa0ca5d` (11 December 2026).
**Item recomputed:** the tipping point (section 1) and the figures of the uncertainty that the decision is
read against (section 2).

The tipping point is the number that makes our own recommendation change, so we recomputed it before the
three slides were fixed.

## How we recomputed it

We did not import Pair C's `pair_c_analysis.py`, and we did not read `pair-c-results.csv` inside the
script: Pair C's values are typed by hand in `EXPECTED` inside our script, so that a change of their file
cannot move our control without showing up. We started again from the raw traces
(`kit-td1/TD1/traces-td1.csv`) and the prices of the day (`kit-td1/TD3/day-prices.csv`, dated 2026-12-02),
with exact fractions and no floating point in the equation. From the root of the repository:

```bash
python "kit-td1/TD3/Pair B/review_b_tipping_point.py"
```

Our script prints, in this order: the two call costs recomputed call by call, the equation solved for E,
the total per question on each side of the tipping point, a control of the right / wrong / no answer counts
by our own vote, the decomposition of the tipping point, and the Wilson intervals. It also fails loudly
(`SystemExit`) when a figure differs from Pair C's.

## Recomputed items

| Item | Pair B, from the traces | Pair C | Same? |
|---|---:|---:|---|
| Calls per question, configuration 2 (20 calls, 0 refused) | 0.000398516 USD | 0.000398516 USD (T1) | yes |
| Calls per question, configuration 8 (65 attempts, 7 refused, 58 answered) | 0.001558459 USD | 0.001558459 USD (T2) | yes |
| Right / wrong / no answer, configuration 2, by our own vote | 19 / 1 / 0 (C11 wrong) | 19 / 1 / 0 | yes |
| Right / wrong / no answer, configuration 8, 2 of 3, by our own vote | 19 / 0 / 1 (C11 abstains) | 19 / 0 / 1 | yes |
| Total per question at 200 USD, configuration 2 | 10.000399 USD | 10.000399 USD (T3) | yes |
| Total per question at 200 USD, configuration 8 | 0.101558 USD | 0.101558 USD (T4) | yes |
| **Tipping point on the cost of one error** | **2.023198860 USD** | **2.0232 USD** (T5) | yes |
| Tipping point with the calls of configuration 8 ten times dearer | 2.3037 USD | 2.3037 USD (T6) | yes |
| Wilson 95 %, 0 of 20 | 0.0 % to 16.113 % | 0.0 % to 16.1 % (U1) | yes |
| Wilson 95 %, 1 of 20 | 0.9 % to 23.6 % | 0.9 % to 23.6 % (U2, U3) | yes |
| Configuration 8 at its upper bound | 32.33 USD | 32.33 USD (U5) | yes |
| Configuration 2 at its upper bound | 47.23 USD | 47.23 USD (U6) | yes |
| Configuration 8 at both upper bounds | 32.70 USD | 32.70 USD (U7) | yes |
| Error rate above which configuration 8 costs more than configuration 2 as observed | 4.9494 % | 4.95 % (U8) | yes |
| Questions with 0 wrong needed to bring the upper bound below that rate | 74 (3/n gives 61) | 74 (U9) | yes |

The equation, as we solve it:

```
configuration 2 :  0.000398516 + 1/20 x E + 0/20 x 2
configuration 8 :  0.001558459 + 0/20 x E + 1/20 x 2 = 0.101558459

E* = 20 x (0.101558459 - 0.000398516) = 2.023198860 USD per error
```

**Which configuration on each side.** Below 2.0232 USD per error, configuration 2 costs less
(0.000399 against 0.101558 USD per question at E = 0). Above it, configuration 8 costs less. Our use case
is at 200 USD per error, about 99 times the tipping point, so on the side of the quorum: at 200 USD,
10.0004 USD per question for configuration 2 and 0.1016 USD for configuration 8.

The three links of the third slide that we followed (Step 6 asks a member of another pair to check three):
line 6 of `pair-c-results.csv` gives 2.0232 (T5); the cells `groq:openai/gpt-oss-120b:C11` (768850),
`groq:openai/gpt-oss-20b:C11` (322160) and `groq:qwen/qwen3.8-27b:C11` (446690) do leave no value with two
votes, against the reference 446690 (`kit-td1/TD1/reference-td1.csv`, C11); the seven refused calls of
`kit-td1/TD3/Pair_A/call-costs.csv` (lines 40, 78, 79, 81, 83, 85, 86) are the HTTP 429 of the panel. Each of the three
leads to the value written.

## What we found

**The figures are right, and the reading on each side of the tipping point is right.** Four points to
correct or complete.

1. **The tipping point is carried by the abstention, and the analysis does not say so.** Decomposed on the
   figures of the table, the 2.0232 USD is 2.0000 USD of the one question the quorum leaves unanswered
   (1/20 x 2 USD) and 0.0232 USD of the difference of the call costs. In other words
   `E* = 0.0232 + 2 x (no answers of 8 minus no answers of 2)`: 0.02 USD with the same number of no answers,
   4.02 USD with two more, 6.02 USD with three more. Section 1 shows that the call prices hardly matter
   (T6, 2.30 USD) but not the reverse, which is the useful one: the tipping point measures the price of the
   questions the vote abstains on. Add one sentence and this line to section 1.

2. **The arithmetic written for the upper bound does not give the figure written.** Section 2 says "its
   errors would cost 0.161 x 200 = 32.23 USD per question", and [slide3-sources.md](../Pair%20C/slide3-sources.md)
   writes the inputs as "0.1611 x 200". With the rounded bound, 0.161 x 200 = 32.20 USD and the total is
   32.30 USD, not 32.33 USD; with 0.1611, 32.22 USD. The figures 32.23 and 32.33 are the right ones, but
   they come from the **unrounded** bound, 0.161130 (Wilson, 0 of 20). A marker who redoes the written
   calculation finds 32.20. Write `0.16113 x 200 = 32.23` in the inputs, and keep "16.1 %" in the prose.

3. **Line 1 is excluded without being named.** Section 1 says that the other configurations cannot be used
   because lines 3, 4, 5 and 7 have a call cost N/A and line 6 counts its first route only. Line 1
   (gpt-oss-20b alone) is fully priced too (coverage 20/20, 0.000208423 USD per question), and it is a valid
   third candidate: against configuration 8 it tips at
   `0.000208423 + 2/20 x E = 0.001558459 + 1/20 x 2`, that is **1.0135 USD per error**. At 200 USD per error
   it costs 20.00 USD per question against 0.10 USD for configuration 8, so the recommendation does not
   change. But the sentence should say why line 1 is not the alternative kept: it is wrong on C02 and on
   C11, and our decision compares the quorum with the best single model of the family.

4. **The fill-in table of the three links is still empty.** The block "Check of three links before the
   commit" of [slide3-sources.md](../Pair%20C/slide3-sources.md) has three empty rows. A member of Pair B
   followed three of them (above); the rows should carry our name and the date, otherwise the marker reads
   the check as not done.

## What was fixed

- Findings 1 to 3: nothing to fix in the figures; they are wordings and one missing sentence of
  `analysis.md` and of `slide3-sources.md`. Pair B does not edit Pair C's files. Sent to Pair C, status:
  **open**, to be applied by Pair C before the commit of 15:30.
- Finding 4: the three links were checked by Pair B (see above); filling the three rows of
  `slide3-sources.md` is left to Pair C, status: **open**.
- On our side, nothing changed: the decision of Pair B (configuration 8, 200 USD per error, 2 USD per
  abstention) is unchanged by this review, and its figures are the ones that Pair A recomputed in
  [review-B.md](../Pair_A/review-B.md).

If Pair A's suggested check on the value 0 is adopted (a query that keeps no row abstains, so C06 and C14
join C11), the gap of no answers between the two configurations stays at one of twenty: configuration 2
would have 2 no answers and configuration 8 would have 3, and the tipping point stays at
**2.0232 USD per error**. The recommendation is unchanged on both counts.
