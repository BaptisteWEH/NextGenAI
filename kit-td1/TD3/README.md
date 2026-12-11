# TD 3 - Cost and choice of a configuration

**Class:** DIA 3 · **Sub-group:** DIA3-3 · **Session:** 11 December 2026

Session of 11 December 2026. The files that the assignment places in `td3/` are in this folder,
`kit-td1/TD3/`, next to `TD1/` and `TD2/`. No model is called: everything is computed from the stored traces of
TD 1, our TD 2 vote and routing rule, and the data of the day.

## Contributions

| Pair | Members | Step | Where |
|---|---|---|---|
| A | Edgar Merceron, Sacha Sommier | Step 1: calls, tokens, coverage and the two cost columns | [Pair_A/](Pair_A/) |
| B | Baptiste Wehry, Timothée Barselo | Step 2: outcomes and decision, the three slides · Step 5: the modified case | [Pair B/](Pair%20B/), [modified-case.md](modified-case.md) |
| C | Leo Garcia (Inès), Maxence Milleker, Nils Demougeot | Step 3: tipping point, uncertainty, limits · Step 6: figures and evidence | [Pair C/](Pair%20C/) |
| all | Step 4: cross-reviews | each pair recomputed one line of another pair | [Pair_A/review-B.md](Pair_A/review-B.md), [Pair_A/review-C.md](Pair_A/review-C.md), [Pair B/review-C.md](Pair%20B/review-C.md), [Pair C/review-C.md](Pair%20C/review-C.md) |

## Where each deliverable of the assignment is

The assignment names its files at the root of `td3/`; this repository keeps them in three pair folders. The
table below is the mapping, so that any file named by the assignment is reached in one step.

| The assignment asks for | In this repository |
|---|---|
| `td3/README.md` | this file, with the command that rebuilds the table and one call computed by hand |
| the configuration table and the file that computes it (step 1) | [Pair_A/configuration-table.csv](Pair_A/configuration-table.csv), [Pair_A/build_configuration_table.py](Pair_A/build_configuration_table.py), [Pair_A/call-costs.csv](Pair_A/call-costs.csv) (one line per call), [Pair_A/configurations.json](Pair_A/configurations.json) (panels, thresholds, input files: nothing is hard-coded in the script) |
| `td3/decision.md` (step 2) | [Pair B/decision.md](Pair%20B/decision.md) |
| the three slides (step 2) | [slides-td3.md](slides-td3.md) (their text), [slides-td3.pptx](slides-td3.pptx) (English deck), [slides-td3-fr.pptx](slides-td3-fr.pptx) (French deck) |
| `td3/analysis.md` (step 3) | [Pair C/analysis.md](Pair%20C/analysis.md), computed by [Pair C/pair_c_analysis.py](Pair%20C/pair_c_analysis.py) into [Pair C/pair-c-results.csv](Pair%20C/pair-c-results.csv), one identifier per figure |
| `td3/review-A.md`, `td3/review-B.md`, `td3/review-C.md` (step 4) | [Pair_A/review-B.md](Pair_A/review-B.md) (A reviews B), [Pair_A/review-C.md](Pair_A/review-C.md) (A reviews C), [Pair B/review-C.md](Pair%20B/review-C.md) (B reviews C), [Pair C/review-C.md](Pair%20C/review-C.md) (C reviews A). Each review names the commit it examined, so a figure quoted there is the figure of that commit |
| `td3/modified-case.md`, its new table and the file that computes it (step 5) | [modified-case.md](modified-case.md), [modified-case-table.csv](modified-case-table.csv), [Pair B/modified_case_decision.py](Pair%20B/modified_case_decision.py) |
| `td3/slide3-sources.md` (step 6) | [Pair C/slide3-sources.md](Pair%20C/slide3-sources.md) |
| the session report | [reports/td3.md](../../reports/td3.md) |
| the data of the day, as received | [day-prices.csv](day-prices.csv), [traces-day-model.csv](traces-day-model.csv), [traces-day-model.jsonl](traces-day-model.jsonl), [modified-case-en.md](modified-case-en.md) |

## Commands

From the root of the repository, standard library only, no network, no key:

```bash
# step 1: the table of the day, at the prices of 2026-12-02
python kit-td1/TD3/Pair_A/build_configuration_table.py

# step 5: the table of the modified case, with openai/gpt-oss-120b withdrawn (the first table is kept)
python kit-td1/TD3/Pair_A/build_configuration_table.py --withdrawn openai/gpt-oss-120b \
    --out kit-td1/TD3/modified-case-table.csv
python "kit-td1/TD3/Pair B/modified_case_decision.py"

# step 3: the tipping point, the uncertainty and the limits
python "kit-td1/TD3/Pair C/pair_c_analysis.py"

# step 4: the cross-review of Pair C's tipping point
python "kit-td1/TD3/Pair B/review_b_tipping_point.py"
```

The first command rewrites `Pair_A/configuration-table.csv` and `Pair_A/call-costs.csv` byte for byte; the
second writes the new table and leaves them untouched. Both were run from a fresh clone, with an empty
`git status` afterwards.

## Result

API-equivalent cost in USD excluding tax, at the prices of `day-prices.csv` (dated 2026-12-02).

| Configuration | Right / wrong / no answer | Attempts (refused) | Coverage | API equivalent per question | Known subtotal | Real spend |
|---|---|---|---|---:|---:|---:|
| 1. gpt-oss-20b alone | 18 / 2 / 0 | 21 (1) | 20/20 | 0.000208 | | 0 |
| 2. gpt-oss-120b alone | 19 / 1 / 0 | 20 (0) | 20/20 | 0.000399 | | 0 |
| 3. day model alone (ling-3.0-flash-sante) | 18 / 2 / 0 | 20 (0) | 0/20 | N/A | N/A | 0 |
| 4. TD 2 quorum, 2 of 3 (gpt-oss-120b + north-mini-code + qwen3.8-27b) | 15 / 0 / 5 | 64 (6) | 38/58 | N/A | 0.027001 | 0 |
| 5. quorum of the day, 2 of 3 (gpt-oss-120b + gpt-oss-20b + ling-3.0-flash-sante) | 19 / 0 / 1 | 61 (1) | 40/60 | N/A | 0.012139 | 0 |
| 6. TD 2 routing rule, first route | 20 / 0 / 0 | 21 (1) | 20/20 | 0.000358 | | 0 |
| 7. optional quorum, 3 of 5 (gpt-oss-120b + gpt-oss-20b + north-mini-code + qwen3.8-27b + dots-3-note) | 15 / 1 / 4 | 105 (7) | 58/98 | N/A | 0.031169 | 0 |
| 8. optional fully priced quorum, 2 of 3 (gpt-oss-120b + gpt-oss-20b + qwen3.8-27b) | 19 / 0 / 1 | 65 (7) | 58/58 | 0.001558 | | 0 |

The known subtotal covers the twenty questions together, for the calls that have a price. It is not
the cost of the configuration.

Lines 1, 2, 4, 6, 7 and 8 are real calls of TD 1. Line 3 is a replay, and line 5 mixes both.

## One call computed by hand

Question C02, `openai/gpt-oss-120b`, attempt 1, cell `groq:openai/gpt-oss-120b:C02` of
[traces-td1.csv](../TD1/traces-td1.csv): 632 input tokens and 534 output tokens. The 439
reasoning tokens are already inside the 534. Groq Developer prices dated 2026-12-02: 0.33 USD per
million input tokens and 0.71 USD per million output tokens.

```
(632 x 0.33 + 534 x 0.71) / 1,000,000 = (208.56 + 379.14) / 1,000,000 = 0.0005877 USD
```

## How each column is computed

- **Attempts.** Every call of every member, retries included. Refused + answered = attempts.
- **Refused call.** An HTTP 429 has no token and costs 0. Its HTTP status is the proof.
- **Coverage.** Calls with a dated price for the exact same model, over the calls that returned an
  answer. One call with no price makes the total N/A, never 0. `north-mini-code`, `dots-3-note` and
  the day model have no paid route.
- **Cost per question.** The total divided by the twenty questions asked, not by the answers returned.
- **Real spend.** A separate column, never added to the API equivalent. It is 0 because OpenRouter
  returned a native cost of 0, and the Groq Free plan is recorded on 2026-10-21 in
  [five-model-summary-en.csv](../TD1/five-model-summary-en.csv), column `access_used`.
- **Outcomes.** The last attempt gives the value. The value is decided first, by the model or by the
  vote, and compared with the reference afterwards. A member with no value stays in n and does not vote.
- **`elapsed_seconds`.** Sum of the latencies, as if the calls ran one after the other, without the pauses.

## Limits of this table

- Line 6 counts the first route only. For a customer or a payout, our rule also requires a quorum or a
  reference check: these calls are not in its cost. Its 20 of 20 is optimistic, because the rule was
  built on these same twenty questions.
- The two updated prices do not change the rule: gpt-oss-20b is still the cheapest of the three priced
  models on both tokens, then gpt-oss-120b, then qwen.
- The panels of lines 5 and 8 contain two models of the same maker, which our own TD 2 rule refuses.
  Panel 8 was also chosen after seeing the results.
- Twenty questions, one run each: these are observations of this batch, not error rates.
