---
marp: true
size: 16:9
paginate: true
style: |
  section { font-size: 19px; padding: 36px 48px; }
  h1 { font-size: 30px; margin-bottom: 8px; }
  table { font-size: 15px; }
  p.src, .src { font-size: 13px; color: #555; }
---

# 1. The models compared

TD 1 batch (5 models, real calls of 2026-10-21) **+ the day model** (`ling-3.0-flash-sante`, replayed lines of 2026-09-25).
Last attempt per cell. ✓ right · ✗ wrong value · inv = invalid SQL · 429 = access refused (not evaluated).

| Model | C02 | C08 | C09 | C10 | C11 | C15 | C16 | C17 | C18 | C19 | C20 | Right |
|---|---|---|---|---|---|---|---|---|---|---|---|---:|
| gpt-oss-120b | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 19/20 |
| gpt-oss-20b | ✗ | ✓ | ✓ | ✓ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 18/20 |
| north-mini-code | ✗ | ✗ | inv | inv | ✗ | ✗ | ✓ | ✗ | ✓ | ✗ | ✓ | 12/20 |
| qwen3.8-27b | ✓ | ✓ | ✓ | ✗ | ✓ | ✗ | 429 | ✗ | ✓ | ✗ | 429 | 14/20 |
| dots-3-note | ✗ | ✓ | ✗ | ✗ | inv | ✗ | ✓ | ✓ | ✓ | inv | ✓ | 14/20 |
| **day model** (replay) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ | ✓ | 18/20 |

The other 9 questions (C01, C03–C07, C12–C14: period and product lists) are right for all six models.

**Cause of the failures (read in the SQL of the traces).** Every wrong value is on an **age** question.
- Age window wrong, for example: no lower bound (north C08, C15; 120b C11), year difference without the birthday correction (qwen C10, C17; dots C10, C15), or **only the exact birthday** (day model C18: orders placed on the birthday only; C19: customers born on 2001-09-25 only, so 0).
- Empty selection or NULL date, turned into 0 by `COALESCE` (20b, north and dots on C02; north C11, C19; qwen C15; dots C09).
- Invalid SQL (north C09, C10; dots C11, C19). The 429 are Groq Free limits (output tokens per minute), not errors.

**Dated price of each paid route** (Groq Developer, 2026-12-02, console.groq.com/docs/models), USD per million tokens in / out: **gpt-oss-120b 0.33 / 0.71** · **gpt-oss-20b 0.17 / 0.36** · **qwen3.8-27b 0.80 / 4.00**. north-mini-code, dots-3-note and the day model: **no paid route** for the exact model, so cost N/A (never 0).

<p class="src">Sources: kit-td1/TD1/traces-td1.csv, kit-td1/TD3/traces-day-model.csv, kit-td1/TD1/reference-td1.csv, kit-td1/TD1/model-question-pivot-td1.csv, reports/td1.md (causes), kit-td1/TD3/day-prices.csv lines 2–7.</p>

---

# 2. The quorum and the wrong consensus

Vote `vote_k_sur_n` (TD 2), last attempt per model. A member with no value stays in n and does not vote.

| Panel (k of n) | Day model? | Right | Wrong | No answer (abstentions) |
|---|---|---:|---:|---|
| TD 2 quorum: 120b + north-mini-code + qwen (2 of 3) | without | 15 | 0 | 5: C10, C11, C15, C17, C19 |
| **Quorum of the day: 120b + 20b + day model (2 of 3)** | **with** | **19** | **0** | 1: C11 |
| Same panel, qwen instead of the day model (2 of 3) | without | 19 | 0 | 1: C11 |
| 5 TD 1 models (3 of 5) | without | 15 | **1: C02** | 4: C10, C11, C15, C19 |

**What the day model changes.** With it, the vote decides C10, C15, C17 and C19 right, where the TD 2 quorum abstained. Its own two errors (C18, C19) are outvoted by the two gpt-oss. C11 still abstains: three different values (768850, 322160, 446690); the day model holds the right one, alone.
But the two gpt-oss come from the same maker, and the day lines are replays.

**The wrong consensus: C02, 3 of 5.** gpt-oss-20b, north-mini-code and dots-3-note all return **0**; the reference is **590320** cents. Three different SQL faults (customers aged 0, inverted birthday bounds, NULL date), each selecting no customer. The 2-of-3 panels are right on C02.
**What would have detected it:**
- the TD 2 canary: the model's SQL run on 4 synthetic customers around the reference date; only the exact age window returns 300 cents. It rejects the three C02 queries;
- a deterministic check on the value 0: count the rows kept by the query — no row kept, no answer, never 0;
- for a customer figure, the validated reference query of the family.

**Agreement is not proof of correctness.** Abstention is not a detected error: it only says "no figure".

<p class="src">Sources: kit-td1/TD3/Pair_A/configuration-table.csv lines 5, 6, 8, 9 · kit-td1/TD2/vote-comparison-td2.csv lines 3 (C02), 12 (C11) · reports/td2.md, step 2 · kit-td1/TD2/pair_b_wrong_consensus.py (canary).</p>

---

# 3. The recommended configuration: a figure shown to a customer

**Cost of an error: 154 USD** per wrong figure shown to a customer · **cost of no answer: 2.10 USD** (a person answers by hand). Built from our shop and the French minimum wage ([decision.md](Pair%20B/decision.md), lines 14 and 15): the times and the gesture are assumptions, the two unit costs are not.

**Configuration 8: 2-of-3 quorum gpt-oss-120b + gpt-oss-20b + qwen3.8-27b.** **Its check:** a figure is shown only if 2 of the 3 models return the same value. If the vote abstains, no figure is shown and a person answers, with no fallback model. A value of 0 is shown only if the filters of the query keep rows: no row kept, no answer, never 0 (it refuses a correct 0, C06 and C14, and those questions go to a person; the price is in the analysis, T9).

| Configuration (20 questions) | API-equivalent calls, USD/question | Real spend, USD/question | Wrong / no answer | **Total at 154 USD/error** |
|---|---:|---:|---|---:|
| 2. gpt-oss-120b alone | 0.000399 | 0 | 1 / 0 | 7.7004 |
| **8. quorum 120b + 20b + qwen** | **0.001558** | **0** | **0 / 1** | **0.1066** |

**Tipping point: 2.12 USD per error.** `0.000399 + E/20 = 0.001558 + 1/20 × 2.10`. It is 2.10 USD (one hand answer) plus 0.02 USD (the calls). Below 2.12 USD, the single model is cheaper. Above, the quorum is cheaper. Our use case (154 USD) is ~73 times above: **quorum**.

**Interval:** 0 wrong of 20 ⇒ 95 % Wilson interval **0 % to 16.1 %**. At 16.1 %, the quorum's errors would cost **24.81 USD/question**. That is still less than the single model at its own upper bound (23.6 % ⇒ 36.37 USD), so the decision holds when both are read the same way. But 20 questions do not prove it. The quorum beats the single model's observed 7.7004 only below **4.93 %** of errors, and showing that would take **75 questions with 0 wrong**.

**What this work does not cover:**
- 20 questions written for a test bench: not independent, not real traffic;
- reference values exist only on this bench, so in production only the quorum and the checks remain;
- the day model lines are replays;
- the panel was chosen after seeing the results, and two of its members come from the same maker;
- the 154 and 2.10 rest on assumed times (1 hour for a complaint, 10 minutes to answer by hand) and on an assumed commercial gesture; the business gives them in a company.

<p class="src">Every figure of this slide → its evidence: kit-td1/TD3/Pair C/slide3-sources.md · computed by <code>python "kit-td1/TD3/Pair C/pair_c_analysis.py"</code> · decision: kit-td1/TD3/Pair B/decision.md · analysis: kit-td1/TD3/Pair C/analysis.md</p>
