# TD 3 - Cross-review C: Pair C recomputes one cost line of Pair A

**Reviewers:** Pair C (Leo Garcia (Inès), Maxence Milleker, Nils Demougeot).
**Reviewed:** Pair A (Edgar Merceron, Sacha Sommier), Step 1.
**Line recomputed:** configuration 8, the 2-of-3 quorum gpt-oss-120b + gpt-oss-20b + qwen3.8-27b,
`kit-td1/TD3/Pair_A/configuration-table.csv`, line 9. It is the configuration Pair B recommends, so an
error on it would change the decision.

## How we recomputed it

We did not reuse Pair A's script or Pair A's `call-costs.csv`. We started again from the raw traces
(`kit-td1/TD1/traces-td1.csv`) and the prices of the day (`kit-td1/TD3/day-prices.csv`, lines 2, 3 and 4,
dated 2026-12-02). The recomputation is in `pair_c_analysis.py`, function `recompute_from_traces`. From the
repository root:

```bash
python "kit-td1/TD3/Pair C/pair_c_analysis.py"
```

Its result is line 17 (R1) of [pair-c-results.csv](pair-c-results.csv).

Rules applied, as in the cost method:
- one call = (input tokens x input price + output tokens x output price) / 1,000,000;
- a refused call (HTTP 429) has no token and costs 0, and its HTTP status is the proof;
- `tokens_completion` already contains the reasoning tokens, so they are counted once;
- the total is divided by the 20 questions asked, not by the answers returned.

One call checked by hand, cell `groq:qwen/qwen3.8-27b:C01` (630 tokens in, 95 out, 0.80 / 4.00 USD per
million):

```
(630 x 0.80 + 95 x 4.00) / 1,000,000 = (504 + 380) / 1,000,000 = 0.000884 USD
```

Pair A's `call-costs.csv`, line 63, gives 0.000884000. They agree.

## Recomputed items

| Item | Pair C (from the raw traces) | Pair A (line 9) | Same? |
|---|---:|---:|---|
| Attempts | 65 | 65 | yes |
| Refused calls (HTTP 429, cost 0) | 7 | 7 | yes |
| Calls with a price / calls with tokens (coverage) | 58 / 58 | 58/58 | yes |
| gpt-oss-120b, 20 calls | 0.007970320 USD | (sum of `call-costs.csv`, lines 2 to 21) 0.007970320 | yes |
| gpt-oss-20b, 20 calls + 1 refused | 0.004168460 USD | (lines 22 to 42) 0.004168460 | yes |
| qwen3.8-27b, 18 calls + 6 refused | 0.019030400 USD | (lines 63 to 86) 0.019030400 | yes |
| API-equivalent total | 0.031169180 USD | 0.031169180 | yes |
| Per question (/ 20) | 0.001558459 USD | 0.001558459 | yes |
| Real spend | 0, kept apart | 0, column `actual_spend_usd_ex_tax` | yes |

## Findings

1. **Line 9 is correct.** Every recomputed figure equals Pair A's, to the ninth decimal.
2. Pair A applies the method: refused calls at 0 with their HTTP status, N/A (never 0) for models with no
   dated price, real spend in a separate column, division by 20.
3. **The table can be rebuilt.** `python kit-td1/TD3/Pair_A/build_configuration_table.py` rewrites the same
   two files. The only difference Git shows is the line endings (LF instead of CRLF), not the content.
4. **Outside line 9, in the shared `kit-td1/TD3/README.md`:** the "Files" column of the contributions table
   names `decision.md` and `analysis.md` as if they were in `kit-td1/TD3/`, but they are in
   `kit-td1/TD3/Pair B/` and `kit-td1/TD3/Pair C/`.

## Fixes

- Findings 1 to 3: nothing to fix.
- Finding 4: sent to the sub-group, so that the README links to `Pair B/decision.md` and
  `Pair C/analysis.md`. Pair C did not edit the README. Status: **open**.
