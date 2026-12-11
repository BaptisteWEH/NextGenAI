# TD 3 - Step 6: source of each figure of slide 3 (Pair C)

Slide 3 ([slides-td3.pptx](../slides-td3.pptx), slide 3) shows the recommended configuration, its tipping
point and the uncertainty of the decision. Each figure has one line below, with
its value, its evidence and its inputs. Paths start at the root of the repository. A trace is named by its
`cell_id` (provider:model:question) in `kit-td1/TD1/traces-td1.csv`, because one SQL query can span several
physical lines in that file.

**Commands, from the repository root:**

```bash
python kit-td1/TD3/Pair_A/build_configuration_table.py   # Pair A: configuration-table.csv and call-costs.csv
python "kit-td1/TD3/Pair C/pair_c_analysis.py"           # Pair C: pair-c-results.csv (every figure below)
```

**Dated prices** (`kit-td1/TD3/day-prices.csv`, Groq Developer, 2026-12-02, source
https://console.groq.com/docs/models): line 2 gpt-oss-120b (0.33 / 0.71 USD per million tokens in/out),
line 3 gpt-oss-20b (0.17 / 0.36), line 4 qwen3.8-27b (0.80 / 4.00).

## Business costs and outcomes

| Figure | Value, unit | Evidence | Inputs |
|---|---|---|---|
| Cost of a wrong figure shown to a customer | 154 per error | `kit-td1/TD3/Pair B/decision.md`, line 14 | Built in lines 29 to 37: 1 hour at 12.51 (line 23, minimum wage) + 2 average orders of 71.19 (line 22, `kit-td1/data/boutique.sqlite`) = 154.89, rounded to 154. Assumption, not a measured cost |
| Cost of a question with no answer | 2.10 per question | `kit-td1/TD3/Pair B/decision.md`, line 15 | Built in lines 25 to 28: 10 / 60 x 12.51 = 2.09, rounded to 2.10. Assumption, not a measured cost |
| Configuration 2 (gpt-oss-120b alone): right / wrong / no answer | 19 / 1 / 0 of 20 | `kit-td1/TD3/Pair_A/configuration-table.csv`, line 3, columns `correct`, `incorrect`, `abstentions` | The wrong one is C11: cell `groq:openai/gpt-oss-120b:C11` returns 768850, the reference is 446690 (`kit-td1/TD1/reference-td1.csv`, line 12) |
| Configuration 8 (2-of-3 quorum 120b + 20b + qwen): right / wrong / no answer | 19 / 0 / 1 of 20 | `kit-td1/TD3/Pair_A/configuration-table.csv`, line 9, same columns | The no answer is C11: cells `groq:openai/gpt-oss-120b:C11` (768850), `groq:openai/gpt-oss-20b:C11` (322160), `groq:qwen/qwen3.8-27b:C11` (446690). No value gets 2 votes, so the vote abstains |

## Tipping point

| Figure | Value, unit | Evidence | Inputs |
|---|---|---|---|
| Calls per question, configuration 2 | 0.000398516 USD per question (0.000399 on the slide) | `kit-td1/TD3/Pair C/pair-c-results.csv`, line 2 (T1), read from `kit-td1/TD3/Pair_A/configuration-table.csv`, line 3 | 20 calls of `kit-td1/TD3/Pair_A/call-costs.csv`, lines 2 to 21 (cells `groq:openai/gpt-oss-120b:C01` to `:C20`), sum 0.007970320 USD / 20; price: `day-prices.csv` line 2 |
| Calls per question, configuration 8 (back to the tokens) | 0.001558459 USD per question (0.001558 on the slide) | `kit-td1/TD3/Pair C/pair-c-results.csv`, line 3 (T2), read from `kit-td1/TD3/Pair_A/configuration-table.csv`, line 9; recomputed from the raw traces in line 17 (R1) | Trace lines whose tokens are added, in `kit-td1/TD1/traces-td1.csv`: cells `groq:openai/gpt-oss-120b:C01` to `:C20` (20 calls, 12814 tokens in, 5270 out), `groq:openai/gpt-oss-20b:C01` to `:C20` (20 calls, 12814 in, 5528 out), `groq:qwen/qwen3.8-27b:C01` to `:C20` (18 answered calls, 11348 in, 2488 out). Total 36976 in, 13286 out (`configuration-table.csv`, line 9). Cost per call: `kit-td1/TD3/Pair_A/call-costs.csv`, lines 2 to 21, 22 to 42 and 63 to 86, sum 0.031169180 USD / 20. The 7 refused calls cost 0, their HTTP 429 is the proof: `call-costs.csv` lines 40 (20b, C19), 78 and 79 (qwen, C16), 81 (C18), 83 (C19), 85 and 86 (C20). Dated prices: `kit-td1/TD3/day-prices.csv` lines 2, 3, 4 |
| Real spend per question, configurations 2 and 8 | 0 per question | `kit-td1/TD3/Pair_A/configuration-table.csv`, lines 3 and 9, column `actual_spend_usd_ex_tax` | Groq Free plan recorded on 2026-10-21: `kit-td1/TD1/five-model-summary-en.csv`, lines 2, 3 and 5, column `access_used`. Kept apart, never added to the API equivalent |
| Total per question at 154 per error, configuration 2 | 7.700399 per question (7.7004 on the slide) | `kit-td1/TD3/Pair C/pair-c-results.csv`, line 4 (T3) | 0.000398516 + 1/20 x 154 + 0/20 x 2.10 |
| Total per question at 154 per error, configuration 8 | 0.106558 per question (0.1066 on the slide) | `kit-td1/TD3/Pair C/pair-c-results.csv`, line 5 (T4) | 0.001558459 + 0/20 x 154 + 1/20 x 2.10 |
| **Tipping point** (cost of one error where 2 and 8 cost the same) | **2.12 per error** | `kit-td1/TD3/Pair C/pair-c-results.csv`, line 6 (T5); equation in `kit-td1/TD3/Pair C/analysis.md`, section 1 | 0.000398516 + E/20 = 0.001558459 + 1/20 x 2.10, E = 2.1232. The use case is 154 / 2.12 = 73 times the tipping point |
| Decomposition of the tipping point | 2.10 + 0.02 per error | `kit-td1/TD3/Pair C/pair-c-results.csv`, line 18 (T7) | 1 no answer x 2.10 + 20 x (0.001558459 - 0.000398516) = 2.1000 + 0.0232 |
| Tipping point if the quorum's calls cost 10 times more | 2.40 per error | `kit-td1/TD3/Pair C/pair-c-results.csv`, line 7 (T6) | same equation, 10 x 0.001558459 |

## Uncertainty

| Figure | Value, unit | Evidence | Inputs |
|---|---|---|---|
| **95 % interval, wrong answers of configuration 8** | **0.0 % to 16.1 %** (0 of 20) | `kit-td1/TD3/Pair C/pair-c-results.csv`, line 8 (U1) | Wilson, n = 20, z = 1.96, upper bound 0.16113; 0 wrong from `configuration-table.csv`, line 9 |
| 95 % interval, wrong answers of configuration 2 | 0.9 % to 23.6 % (1 of 20) | `kit-td1/TD3/Pair C/pair-c-results.csv`, line 9 (U2) | Wilson, n = 20, z = 1.96, upper bound 0.23614; 1 wrong from `configuration-table.csv`, line 3 |
| **Cost of errors of configuration 8 at its upper bound** | **24.81 per question** | `kit-td1/TD3/Pair C/pair-c-results.csv`, line 11 (U4) | 0.16113 x 154 |
| Total of configuration 8 at its upper bound | 24.92 per question | `kit-td1/TD3/Pair C/pair-c-results.csv`, line 12 (U5) | 0.001558459 + 0.16113 x 154 + 1/20 x 2.10 |
| Total of configuration 2 at its upper bound | 36.37 per question | `kit-td1/TD3/Pair C/pair-c-results.csv`, line 13 (U6) | 0.000398516 + 0.23614 x 154 |
| Error rate above which configuration 8 costs more than configuration 2 as observed | 4.93 % | `kit-td1/TD3/Pair C/pair-c-results.csv`, line 15 (U8) | (7.700399 - 0.001558459 - 1/20 x 2.10) / 154 |
| Questions with 0 wrong needed to bring the upper bound below 4.93 % | 75 questions | `kit-td1/TD3/Pair C/pair-c-results.csv`, line 16 (U9) | smallest n with 1.96² / (n + 1.96²) < 0.0493 |

## Check and limit shown on the slide

| Figure | Value, unit | Evidence | Inputs |
|---|---|---|---|
| A quorum can agree on a wrong value | 3-of-5 quorum accepts 0 on C02, the reference is 590320 euro cents | `kit-td1/TD2/vote-comparison-td2.csv`, line 3 (C02) | cells `groq:openai/gpt-oss-20b:C02`, `openrouter:cohere/north-mini-code:free:C02`, `openrouter:dots-studio/dots-3-note-preview:free:C02`; reference `kit-td1/TD1/reference-td1.csv`, C02 |
| Price of the check "no row kept gives no answer" | 3 no answers instead of 1 for configuration 8 | `kit-td1/TD3/Pair C/pair-c-results.csv`, lines 20 (T9) and 21 (T10) | C06 and C14 have the right answer 0 (`kit-td1/TD1/reference-td1.csv`); total 0.316558 per question, tipping point 6.32 if only the quorum has the check |

## Check of three links before the commit

Done by a member of the sub-group who did not write this file: three links opened, the value checked.
The three links were followed by Pair B during its cross-review
([review-C.md of Pair B](../Pair%20B/review-C.md), section "Recomputed items"). They were checked twice: once
when the business costs were 200 and 2, and again after the costs moved to 154 and 2.10, because the tipping
point depends on them. The C11 cells and the HTTP 429 lines do not depend on the costs; the tipping point
does, and it is 2.1232 at the costs of the day.

| Link checked | Same value? | Checked by |
|---|---|---|
| `kit-td1/TD3/Pair C/pair-c-results.csv`, line 6 (T5): the tipping point | yes: 2.0232 at the costs 200 and 2, then **2.1232** at the costs 154 and 2.10 | Baptiste Wehry, Timothée Barselo (Pair B), 2026-12-11 (both checks) |
| Cells `groq:openai/gpt-oss-120b:C11` (768850), `groq:openai/gpt-oss-20b:C11` (322160), `groq:qwen/qwen3.8-27b:C11` (446690): no value with two votes, reference 446690 | yes | Baptiste Wehry, Timothée Barselo (Pair B), 2026-12-11 |
| `kit-td1/TD3/Pair_A/call-costs.csv`, lines 40, 78, 79, 81, 83, 85, 86: the seven HTTP 429 of the panel | yes | Baptiste Wehry, Timothée Barselo (Pair B), 2026-12-11 |
