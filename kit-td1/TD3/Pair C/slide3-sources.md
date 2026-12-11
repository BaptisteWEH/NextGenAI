# TD 3 — Pair C: evidence for slide 3

This file maps the figures that belong to Pair C's analysis to the supplied evidence. Paths below are repository-relative; line numbers refer to the source files in the TD 3 repository. For generated values, the calculation is reproduced in `analysis.md` and by the formulas shown there.

| Figure on slide 3 | Value and unit | Evidence / inputs |
|---|---:|---|
| Cost of a wrong customer-facing figure | 200 USD/error | `td3/decision.md`, section 1 (Pair B assumption; order of magnitude from Lecture 3, slide 33). Not a measured business cost. |
| Cost of an abstention | 2 USD/abstention | `td3/decision.md`, section 1 (Pair B assumption). |
| Configuration 2 outcomes | 19 correct, 1 wrong, 0 abstentions / 20 | `td3/decision.md`, section 2, configuration 2; recomputed outcome table in `configuration-table.csv`, row `2. gpt-oss-120b alone`. |
| Configuration 8 outcomes | 19 correct, 0 wrong, 1 abstention / 20 | `td3/decision.md`, section 2, configuration 8; recomputed outcome table in `configuration-table.csv`, row `8. optional fully priced quorum...`. |
| Configuration 2 API-equivalent call cost | $0.000398516 USD/question | `call-costs.csv`: all rows with `model_id=openai/gpt-oss-120b`; sum `api_equivalent_usd_ex_tax` ($0.007970320 USD) divided by 20 questions. Dated price: 2026-12-02, as recorded in `call-costs.csv` and `configuration-table.csv`. |
| Configuration 8 API-equivalent call cost | $0.001558459 USD/question | `call-costs.csv`: rows for `openai/gpt-oss-120b`, `openai/gpt-oss-20b`, and `qwen/qwen3.8-27b`; sum of `api_equivalent_usd_ex_tax` ($0.031169180 USD) divided by 20. Dated prices: 2026-12-02. |
| Configuration 2 observed total | $10.000399 USD/question | Calculation: $0.000398516 + (1/20 × 200), using the cost and outcomes above. |
| Configuration 8 observed total | 0.101558 USD/question | Calculation: $0.001558459 + (0/20 × 200) + (1/20 × 2). |
| Tipping point | $2.023 USD/error | Calculation in `analysis.md`, section 1: solve `$0.000398516 + E/20 = $0.001558459 + 0.10`. |
| Recommended configuration error frequency | 0 of 20 = 0% observed | `td3/decision.md`, section 2, configuration 8; Pair B's `correct/incorrect/abstentions` table in `configuration-table.csv`. |
| Wilson 95% interval, 0 wrong of 20 | 0.0%–16.1% | Calculation in `analysis.md`, section 2, Wilson formula with n=20, z=1.96. |
| Single-model comparison error frequency | 1 of 20 = 5% observed | `td3/decision.md`, section 2, configuration 2. |
| Wilson 95% interval, 1 wrong of 20 | 0.9%–23.6% | Calculation in `analysis.md`, section 2, Wilson formula with n=20, z=1.96. |
| Upper-bound error-cost contribution for configuration 8 | 32.226 USD/question | Calculation: Wilson upper bound (16.1%) × 200 USD/error. |
| Upper-bound total for configuration 8 | $32.328 USD/question | Calculation: $0.001558459 call cost + 0.10 USD observed abstention cost + $32.226 upper-bound error cost. |
| Wrong 3-of-5 consensus example | C02: accepted 0; reference 590320 euro cents | `vote-comparison-td2.csv` / supplied `vote-comparison-td2(1).csv`, row C02; `routing-rule-td2.md`, section 3, F2 explanation. |
| Correlated-vote limitation | Two configuration-8 models are from OpenAI | `configurations.json`, configuration 8 limitations; `decision.md`, section 5. |

## Reproduction

From the repository root, recompute the numeric Pair C values using the formulas in `analysis.md` and the following source files:
- `td3/call-costs.csv`
- `td3/configuration-table.csv`
- `td3/decision.md`

The call-cost formula is `(input_tokens × input_price + output_tokens × output_price) / 1,000,000`, using the dated input/output prices on each row of `call-costs.csv`. Configuration call cost per question is the sum of the included call costs divided by 20, not by the number of successful answers.

The Wilson calculation uses n=20 and z=1.96. The tipping-point equation and upper-bound cost are printed explicitly in `analysis.md`.
