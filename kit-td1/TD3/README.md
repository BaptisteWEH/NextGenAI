# TD 3 - Cost and choice of a configuration

**Class:** DIA 3 · **Sub-group:** DIA3-3 · **Session:** 11 December 2026

Session of 11 December 2026. The files that the assignment places in `td3/` are in this folder,
`kit-td1/TD3/`, next to `TD1/` and `TD2/`. No model is called: everything is computed from the stored traces of
TD 1, our TD 2 vote and routing rule, and the data of the day.

## Contributions

| Pair | Members | Step | Files |
|---|---|---|---|
| A | Edgar Merceron, Sacha Sommier | Step 1: calls, tokens, coverage and cost of each configuration | [Pair_A/](Pair_A/) |
| B | Baptiste Wehry, Timothée Barselo | Step 2: outcomes of each configuration, decision for the use case, three slides | `decision.md`, slides |
| C | Leo Garcia (Inès), Maxence Milleker, Nils Demougeot | Step 3: tipping point, uncertainty and limits | `analysis.md` |

## Rebuild the table

From the root of the repository (Python standard library and `requests`, no network, no key):

```bash
python kit-td1/TD3/Pair_A/build_configuration_table.py
```

It rewrites `Pair_A/configuration-table.csv` and `Pair_A/call-costs.csv` and prints the summary below.

## Files

The data of the day stay here because the three pairs use them. The work of Pair A is in [Pair_A/](Pair_A/).

| File | Content |
|---|---|
| [day-prices.csv](day-prices.csv), [traces-day-model.csv](traces-day-model.csv), [traces-day-model.jsonl](traces-day-model.jsonl), [modified-case-en.md](modified-case-en.md) | Data of the day, as received |
| [configurations.json](Pair_A/configurations.json) | Configurations compared: panel, threshold, input files. Nothing is hard-coded in the script |
| [build_configuration_table.py](Pair_A/build_configuration_table.py) | Computes the table. It imports `vote_k_sur_n` and the TD 2 routing rule, it does not copy them |
| [configuration-table.csv](Pair_A/configuration-table.csv) | **The configuration table** (step 1) |
| [call-costs.csv](Pair_A/call-costs.csv) | One line per call: tokens, dated price, cost. It links a total to its trace lines |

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
