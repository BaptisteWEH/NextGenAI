# TD 3 - Cross-review by Pair B: the tipping point of Pair C

**Reviewers:** Baptiste Wehry, Timothée Barselo (Pair B).
**Reviewed:** [analysis.md](../Pair%20C/analysis.md), sections 1 and 2 (Pair C, Step 3), and its
[pair-c-results.csv](../Pair%20C/pair-c-results.csv).
**Item recomputed:** the tipping point (section 1) and the figures of the uncertainty that the decision is
read against (section 2).

The tipping point is the number that makes our own recommendation change, so we recomputed it before the
three slides were fixed. **This review was run twice.** The first run (commit `fa0ca5d`) used the business
costs of the first version of our decision, 200 USD per error and 2 USD per abstention. Our decision then
took its costs from facts of the shop and of the labour market (commit `761eed1`): **154 USD per error,
2.10 USD per abstention**. Every figure below is the second run, at these costs, against Pair C's update
(commit `f5cc200`). The first run is kept in the history of this file.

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
by our own vote, the decomposition of the tipping point, and the Wilson intervals. It also names every
figure where we differ from Pair C.

## Recomputed items

| Item | Pair B, from the traces | Pair C (`f5cc200`) | Same? |
|---|---:|---:|---|
| Calls per question, configuration 2 (20 calls, 0 refused) | 0.000398516 USD | 0.000398516 USD (T1) | yes |
| Calls per question, configuration 8 (65 attempts, 7 refused, 58 answered) | 0.001558459 USD | 0.001558459 USD (T2) | yes |
| Right / wrong / no answer, configuration 2, by our own vote | 19 / 1 / 0 (C11 wrong) | 19 / 1 / 0 | yes |
| Right / wrong / no answer, configuration 8, 2 of 3, by our own vote | 19 / 0 / 1 (C11 abstains) | 19 / 0 / 1 | yes |
| Total per question at 154 USD, configuration 2 | 7.700399 USD | 7.700399 USD (T3) | yes |
| Total per question at 154 USD, configuration 8 | 0.106558 USD | 0.106558 USD (T4) | yes |
| **Tipping point on the cost of one error** | **2.123198860 USD** | **2.1232 USD** (T5) | yes |
| Decomposition of the tipping point | 2.1000 (no answer) + 0.0232 (calls) | 2.1000 + 0.0232 (T7) | yes |
| Tipping point with the calls of configuration 8 ten times dearer | 2.4037 USD | 2.4037 USD (T6) | yes |
| Tipping point between configuration 1 (gpt-oss-20b alone) and 8 | 1.0635 USD | 1.0635 USD (T8) | yes |
| Wilson 95 %, 0 of 20 | 0.0 % to 16.113 % (unrounded 0.16113) | 0.0 % to 16.1 % (U1) | yes |
| Wilson 95 %, 1 of 20 | 0.9 % to 23.6 % (0.23614) | 0.9 % to 23.6 % (U2, U3) | yes |
| Configuration 8 at its upper bound | 24.92 USD (errors 24.81) | 24.92 / 24.81 USD (U5, U4) | yes |
| Configuration 2 at its upper bound | 36.37 USD | 36.37 USD (U6) | yes |
| Configuration 8 at both upper bounds | 25.31 USD | 25.31 USD (U7) | yes |
| Error rate above which configuration 8 costs more than configuration 2 as observed | 4.9311 % | 4.93 % (U8) | yes |
| Questions with 0 wrong needed to bring the upper bound below that rate | 75 (3/n gives 61) | 75 (U9) | yes |

The equation, as we solve it, with the costs of our decision:

```
configuration 2 :  0.000398516 + 1/20 x E + 0/20 x 2.10
configuration 8 :  0.001558459 + 0/20 x E + 1/20 x 2.10 = 0.106558459

E* = 20 x (0.106558459 - 0.000398516) = 2.123198860 USD per error
```

**Which configuration on each side.** Below 2.1232 USD per error, configuration 2 costs less
(0.000399 against 0.106558 USD per question at E = 0). Above it, configuration 8 costs less. Our use case
is at 154 USD per error, about 73 times the tipping point, so on the side of the quorum: at 154 USD,
7.7004 USD per question for configuration 2 and 0.1066 USD for configuration 8.

The three links of the third slide that we followed (Step 6 asks a member of another pair to check three):
line 6 of `pair-c-results.csv` gives **2.1232** (T5) — the value Pair C asked us to check again at the new
costs, and it is right; the cells `groq:openai/gpt-oss-120b:C11` (768850),
`groq:openai/gpt-oss-20b:C11` (322160) and `groq:qwen/qwen3.8-27b:C11` (446690) do leave no value with two
votes, against the reference 446690 (`kit-td1/TD1/reference-td1.csv`, C11); the seven refused calls of
`kit-td1/TD3/Pair_A/call-costs.csv` (lines 40, 78, 79, 81, 83, 85, 86) are the HTTP 429 of the panel. Each
of the three leads to the value written.

## What we found

**The figures are right, and the reading on each side of the tipping point is right.** Three completions
and one arithmetic correction, all wordings, none of them changes the recommendation.

1. **The tipping point is carried by the abstention, and the analysis did not say so.** Decomposed on the
   figures of the table, the 2.1232 USD is 2.1000 USD of the one question the quorum leaves unanswered
   (1/20 x 2.10 USD) and 0.0232 USD of the difference of the call costs. In other words
   `E* = 0.0232 + 2.10 x (no answers of 8 minus no answers of 2)`: 0.02 USD with the same number of no
   answers, 4.22 USD with two more, 6.32 USD with three more. The analysis showed that the call prices
   hardly matter (T6) but not the reverse, which is the useful one: the tipping point measures the price of
   the questions the vote abstains on. **Applied by Pair C**: T7, and T9 / T10 for the check below.
2. **The arithmetic written for the upper bound did not give the figure written.** The first version wrote
   "0.161 x 200 = 32.23 USD", and the inputs of `slide3-sources.md` were "0.1611 x 200": with the rounded
   bound, 0.161 x 200 = 32.20 USD, not 32.23. The figure comes from the **unrounded** bound, 0.161130.
   **Applied by Pair C**: the inputs now carry `0.16113`, and the totals at the upper bound are 24.81,
   24.92 and 25.31 USD at 154 USD per error, which we recompute exactly.
3. **Configuration 1 was excluded without being named.** Line 1 (gpt-oss-20b alone) is fully priced too
   (coverage 20/20, 0.000208423 USD per question), so it is a valid third candidate: against
   configuration 8 it tips at **1.0635 USD per error**. At 154 USD per error it costs 15.40 USD per
   question against 0.11 USD for configuration 8, so the recommendation does not change; the sentence must
   say why line 1 is not the alternative kept: it is wrong on C02 and on C11, and our decision compares the
   quorum with the best single model of the family. **Applied by Pair C**: T8.
4. **The fill-in table of the three links is still marked as open.** The block "Check of three links
   before the commit" of [slide3-sources.md](../Pair%20C/slide3-sources.md) now carries the three rows,
   with the T5 row annotated "to check again at 2.1232" at our name. We have checked it (above): the value
   is 2.1232, so the row can be marked as checked.

## What was fixed

- Findings 1, 2 and 3 are applied by Pair C in `analysis.md`, `pair-c-results.csv` and
  `slide3-sources.md` (commit `f5cc200`): T7, T8, T9, T10 and the unrounded 0.16113 in the inputs. We
  recomputed each of them and they are exact at 154 USD / 2.10 USD.
- Finding 4: the three links were checked by Pair B (above); marking the rows of `slide3-sources.md` is
  left to Pair C, status: **open**.
- On our side, this file and `review_b_tipping_point.py` were **re-run at the costs of the current
  decision** (154 USD / 2.10 USD): the first run used 200 and 2, which is the version kept in the history
  of the file. Our recomputation of the tipping point with the check of Pair A on the value 0 still holds:
  if the check turns C06 and C14 into abstentions in both configurations, the gap of no answers stays at
  one of twenty and the tipping point stays at **2.1232 USD per error**; on configuration 8 alone the gap
  becomes three of twenty and the tipping point moves to 6.3232 USD (Pair C, T10).

The decision of Pair B (configuration 8, 154 USD per error, 2.10 USD per abstention) is unchanged by this
review, and its figures are the ones that Pair A recomputed in
[review-B.md](../Pair_A/review-B.md).
