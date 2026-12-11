# TD 3 — Cross-review C (Pair C)

## Reviewer and scope
Reviewer: Pair C (name to be completed by the team).
Reviewed item: Pair A's API-equivalent call-cost calculation for configuration 8, the fully priced 2-of-3 quorum.

## Recalculation
Configuration 8 contains calls from:
- `openai/gpt-oss-120b`: total API-equivalent cost $0.007970320 USD.
- `openai/gpt-oss-20b`: total API-equivalent cost $0.004168460 USD.
- `qwen/qwen3.8-27b`: total API-equivalent cost $0.019030400 USD.

Sum of the three model totals:
\[
0.007970320+0.004168460+0.019030400
=0.031169180\text{ USD}
\]

Divide by the twenty questions submitted:
\[
0.031169180/20=0.001558459\text{ USD/question}
\]

## Finding
The result agrees with Pair A's `configuration-table.csv` value of **0.001558 USD/question** after rounding to six decimal places.

## Limitation noted
This is an API-equivalent cost at dated paid-route prices, not actual spend. The trace table records free-tier actual spend separately. It also includes all recorded attempts/retries for these model IDs; it is not simply three nominal calls per question.

## Fixes
No numerical correction required at the precision shown in the configuration table. The exact recomputation above is retained for audit. Reviewer name and the final repository-relative paths should be completed before commit.
