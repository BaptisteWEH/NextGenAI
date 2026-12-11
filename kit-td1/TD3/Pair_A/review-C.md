# TD 3 - Review of Pair C's work by Pair A

**Reviewers:** Sacha Sommier, Edgar Merceron (Pair A)
**Reviewed work (Pair C):** [analysis.md](../Pair%20C/analysis.md), [pair_c_analysis.py](../Pair%20C/pair_c_analysis.py),
[pair-c-results.csv](../Pair%20C/pair-c-results.csv), [slide3-sources.md](../Pair%20C/slide3-sources.md),
[review-C.md](../Pair%20C/review-C.md), and slide 3 of [slides-td3.md](../slides-td3.md), commit `2f7cfa5`
(11 December 2026)

> **Figures at the costs of that commit.** This review recomputes the analysis with the business costs of
> `2f7cfa5`: **200 USD** per wrong figure and **2 USD** per question answered by hand, so the tipping point it
> checks is **2.0232 USD** per error. Pair C then re-ran its analysis at **154 and 2.10 USD** (commit
> `f5cc200`), which gives **2.1232 USD** per error; the method, the intervals and the findings of this review
> are unchanged by that change, and Pair C applied them.

## What we recomputed

**The script runs from a fresh state.** `python "kit-td1/TD3/Pair C/pair_c_analysis.py"`, from the
repository root, standard library only, rewrites `pair-c-results.csv` with the same content (Git only shows
the line endings, LF instead of CRLF).

**Every figure, with a second script that does not use `pair_c_analysis.py`.** We wrote our own Wilson
interval, tipping point and break-even rate, and our own sum of the raw traces
(`kit-td1/TD1/traces-td1.csv` x `kit-td1/TD3/day-prices.csv`):

| Id | Figure | Recomputed | Pair C | Result |
|---|---|---:|---:|---|
| T3 | total per question, configuration 2 | 10.000398516 | 10.000399 | same |
| T4 | total per question, configuration 8 | 0.101558459 | 0.101558 | same |
| T5 | tipping point, 20 x (0.001558459 + 0.10 - 0.000398516) | 2.0232 USD/error | 2.0232 | same |
| T6 | tipping point, quorum calls x 10 | 2.3037 USD/error | 2.3037 | same |
| U1 | Wilson 95 %, 0 of 20 | 0.0 % to 16.11 % | 0.0 % to 16.1 % | same |
| U2, U3 | Wilson 95 %, 1 of 20 | 0.89 % to 23.61 % | 0.9 % to 23.6 % | same |
| U4 | 0.1611 x 200 | 32.23 | 32.23 | same |
| U5 | configuration 8 at its upper bound | 32.33 | 32.33 | same |
| U6 | configuration 2 at its upper bound | 47.23 | 47.23 | same |
| U7 | configuration 8, errors and no answers at their upper bounds | 32.70 | 32.70 | same |
| U8 | (10.000399 - 0.001558459 - 0.10) / 200 | 4.95 % | 4.95 % | same |
| U9 | smallest n with 1.96² / (n + 1.96²) < 0.0495 | 74 (rule 3/n: 61) | 74 (61) | same |
| R1 | configuration 8 from the raw traces | 65 attempts, 7 refused, 0.031169180 USD | same | same |

R1 per model: gpt-oss-120b 0.00797032, gpt-oss-20b 0.00416846, qwen3.8-27b 0.0190304 USD, the same as
the three sums of Pair C's [review-C.md](../Pair%20C/review-C.md).

**The evidence links of [slide3-sources.md](../Pair%20C/slide3-sources.md).** We opened every line number
it cites: `day-prices.csv` lines 2 to 4, `call-costs.csv` lines 2-21, 22-42, 63-86 and the seven HTTP 429
lines (40, 78, 79, 81, 83, 85, 86), `configuration-table.csv` lines 3 and 9, `vote-comparison-td2.csv`
lines 3 (C02) and 12 (C11), `five-model-summary-en.csv` lines 2, 3 and 5, `decision.md` lines 14 and 15.
Each one shows the value written.

## What we found

**The figures are right, the method is applied, and every figure of slide 3 has its source.** The
comparison at the upper bounds reads both configurations the same way, and the 74-question figure says
clearly that twenty questions do not prove the decision. Four points to correct or complete:

1. **The check on the value 0 is not the same in the analysis and on the slide, and neither catches C02.**
   - [analysis.md](../Pair%20C/analysis.md), section 2: "a revenue of 0 refused when the period has
     orders", taken from Pair B. C02 has no period, and this rule can refuse a correct 0 (see finding 1 of
     our [review of Pair B](review-B.md)).
   - [slides-td3.md](../slides-td3.md), slide 3: "a value of 0 is refused if the selected customers have
     orders". On C02 the three wrong queries select **no customer** ([TD 2 report](../../../reports/td2.md),
     step 2): the selected set has no orders, so this rule **accepts**
     the wrong 0.

   Suggested fix: use the same rule in the three files, the one of our review of Pair B. A query whose
   filters keep no row gives an abstention, never the value 0.
2. **Limit 5 uses an example that does not show correlated errors.** On C11 the two OpenAI models are both
   wrong, but with two different values (768850 and 322160,
   [vote-comparison-td2.csv](../../TD2/vote-comparison-td2.csv), line 12), so they do not outvote the
   right answer together. The risk of correlated errors is real, but C11 does not show it. Write it as a
   risk, or cite C02 in 3-of-5, where gpt-oss-20b agrees with two other models on the wrong 0. Also add
   that our TD 2 rule refuses two models of the same maker in a quorum
   ([routing-rule-td2.md](../../TD2/routing-rule-td2.md), line 70), as we asked Pair B.
3. **The cost of the deterministic check is not counted.** Totals T4, U5 and U7 of configuration 8 count
   the quorum calls and the abstentions, not the extra query of the check. Add it as a limit, or count it.
   With our rule of finding 1, configuration 8 has 3 abstentions instead of 1 (C06 and C14 have 0 as their
   right answer), so T4 becomes 0.001558 + 3/20 x 2 = 0.3016 USD per question, and the tipping point
   becomes 20 x (0.001558459 + 0.30 - 0.000398516) = 6.02 USD per error. The recommendation does not
   change (200 USD per error).
4. **The table "Check of three links" of [slide3-sources.md](../Pair%20C/slide3-sources.md) was empty.** It
   must be filled by a member who did not write the file. We filled it (see below).

Still open from Pair C's own review: [kit-td1/TD3/README.md](../README.md), lines 14 and 15, names
`decision.md` and `analysis.md` without their folders `Pair B/` and `Pair C/`.

## What was fixed

- Finding 4: fixed by Sacha Sommier, three links checked and written in the table of
  [slide3-sources.md](../Pair%20C/slide3-sources.md).
- Findings 1, 2 and 3: sent to Pair C (finding 1 also to Pair B). To complete with the commit that answers
  each point.
