# TD 3 - Step 5: the modified case of the day (Pair B)

**The fact.** This morning the provider withdrew `openai/gpt-oss-120b`
([modified-case-en.md](modified-case-en.md), lines 9 to 15). Every call to this model is refused before any
answer: HTTP 404, no value, no token counter, no other route serves this exact model, and the prices of the
day do not change. We did not replace that model in TD 1, so the withdrawn model is the one of line 2 of our
table.

No model was called for this step. We started again from the same traces, the use case and the two business
costs of our decision are unchanged (**154 USD** per wrong figure shown to a customer, **2.10 USD** per
question answered by hand, [Pair B/decision.md](Pair%20B/decision.md), lines 14 and 15), and every figure
below is read in the new table.

```bash
# the new table, from the root of the repository: the first table is not touched
python kit-td1/TD3/Pair_A/build_configuration_table.py --withdrawn openai/gpt-oss-120b \
    --out kit-td1/TD3/modified-case-table.csv

# the new decision, read in that table
python "kit-td1/TD3/Pair B/modified_case_decision.py"
```

`--withdrawn` requires `--out` (`build_configuration_table.py`, `main`), so the command cannot overwrite
[Pair_A/configuration-table.csv](Pair_A/configuration-table.csv) nor
[Pair_A/call-costs.csv](Pair_A/call-costs.csv): the table of the commit of 15:30 stays as it is. We checked
it: both files are byte-identical after the command.

## 1. The new table

[modified-case-table.csv](modified-case-table.csv), same columns as the first table, eight lines. The
assignment says "the six lines of your table": ours had eight at 15:30 (lines 7 and 8 were already there),
so we recomputed the eight.

| # | Configuration | k | Attempts (refused) | Answered | Costed / answered | Calls per question (USD) | Right / wrong / no answer |
|---|---|---|---:|---:|---|---:|---|
| 1 | gpt-oss-20b alone | – | 21 (1) | 20 | 20/20 | 0.000208423 | 18 / 2 / 0 |
| 2 | **gpt-oss-120b alone, withdrawn** | – | 20 (**20**) | 0 | 0/0 | **0.000000000** | **0 / 0 / 20** |
| 3 | day model alone (replay) | – | 20 (0) | 20 | 0/20 | N/A | 18 / 2 / 0 |
| 4 | TD 2 quorum, 120B + north-mini-code + qwen | 2 of 3 | 64 (26) | 38 | 18/38 | N/A | 10 / 0 / 10 |
| 5 | quorum of the day, 120B + 20B + day model | 2 of 3 | 61 (21) | 40 | 20/40 | N/A | 16 / 0 / 4 |
| 6 | TD 2 routing rule, first route | – | 21 (1) | 20 | 20/20 | 0.000358421 | 20 / 0 / 0 |
| 7 | optional 3-of-5 quorum, five TD 1 models | 3 of 5 | 105 (27) | 78 | 38/78 | N/A | 13 / 1 / 6 |
| 8 | fully priced quorum, 120B + 20B + qwen | 2 of 3 | 65 (27) | 38 | 38/38 | 0.001159943 | 12 / 0 / 8 |

**Readings that a reader must not miss.**

- **Line 2 is a measurement, not a missing price.** The twenty calls are refused (HTTP 404 is the proof),
  they have no token and they cost 0, hence a total of `0.000000000` USD and a coverage of `0/0`: no call
  was answered, so there is nothing to cost. Its 20 questions with no answer are what costs, in the
  decision below. Its twenty `access_failures` are in `attempts` (20) and out of `known_usage_attempts` (0).
- **The quorums keep their panel and their threshold** (n = 3, k = 2 for lines 4, 5 and 8; n = 5, k = 3 for
  line 7). The withdrawn member stays in n and does not vote: on line 8, a value is returned only when
  gpt-oss-20b **and** qwen give the same value, which is why the questions with no answer go from 1 to 8.
- **The refusals are in `attempts` and in `access_failures`, never in `known_usage_attempts`**: line 8, 65 =
  38 answered + 27 refused (20 for the withdrawn model, 1 HTTP 429 of gpt-oss-20b on C19, 6 of qwen).
- **The lines with no dated price keep N/A, their coverage and their known subtotal**: line 4, 18/38,
  0.019030400 USD; line 5, 20/40, 0.004168460 USD; line 7, 38/78, 0.023198860 USD. A subtotal is not the
  cost of the configuration.
- **Real spend stays 0 in its own column**, from the Groq Free plan recorded on 2026-10-21 and the native
  cost 0 of OpenRouter; it is never added to the API equivalent.
- Line 3 and the day model of line 5 are replayed lines of 2026-09-25, not a consumption of the day.

## 2. The new decision

The use case does not change: **a figure shown to a customer**. A wrong figure costs **154 USD** (complaint
handling, one commercial gesture, one lost order), a question answered by hand costs **2.10 USD** (10 minutes
at the minimum wage). Total cost per question of a configuration, formula of Lecture 3:

```
total = calls per question + (wrong / 20) x 154 + (no answer / 20) x 2.10
```

| # | Configuration | Calls | Errors part | Hand answers part | **Total per question (USD)** |
|---|---|---:|---:|---:|---:|
| 1 | gpt-oss-20b alone | 0.000208 | 2/20 x 154 = 15.40 | 0 | **15.4002** |
| 2 | gpt-oss-120b alone, withdrawn | 0.000000 | 0 | 20/20 x 2.10 = 2.10 | **2.1000** |
| 3 | day model alone | N/A | 2/20 x 154 = 15.40 | 0 | **N/A** (at least 15.40) |
| 4 | TD 2 quorum | N/A | 0 | 10/20 x 2.10 = 1.05 | **N/A** (at least 1.05) |
| 5 | quorum of the day | N/A | 0 | 4/20 x 2.10 = 0.42 | **N/A** (at least 0.42) |
| 6 | TD 2 routing rule, first route | 0.000358 | 0 | 0 | 0.0004, **incomplete** |
| 7 | 3-of-5 quorum | N/A | 1/20 x 154 = 7.70 | 6/20 x 2.10 = 0.63 | **N/A** (at least 8.33) |
| 8 | fully priced quorum, 2 of 3 | 0.001160 | 0 | 8/20 x 2.10 = 0.84 | **0.8412** |

**We recommend configuration 8 again**: 2-of-3 quorum of gpt-oss-120b, gpt-oss-20b and qwen3.8-27b, at
**0.8412 USD per question**, the lowest of the lines that have a complete cost.

- **Its check.** A figure is shown to the customer only if at least 2 of the 3 models return the same value.
  Today the withdrawn member never returns a value, so in practice gpt-oss-20b and qwen must agree. When the
  vote abstains (8 of 20 here: C02, C10, C11, C15, C16, C17, C19, C20) **no figure is shown**: a person
  answers by hand, at 2.10 USD, and the customer gets a correct answer, later. There is no fallback model,
  so a fallback cannot show a wrong figure.
- **Its second check, deterministic** (from the wrong consensus of C02): count the rows kept by the
  filters of each query; **a query that keeps no row gives no answer, never the value 0**. It refuses a
  correct 0 too (C06, C14), and those questions go to a person.
- **Why not the others.** Line 1 (15.40) and line 2 (2.10) have no check, and line 2 has no answer at all
  today. Lines 3, 4, 5 and 7 have no complete cost: the model that has no dated price makes the total N/A,
  and an N/A total is never compared as if it were a number, even when its known part is small (line 5, at
  least 0.42). Line 6 is the cheapest figure of the table, but it is not a real total: it counts the first
  route only, and our own TD 2 rule requires a quorum or a reference check for a customer figure, whose
  calls are not counted; its 20 of 20 is also optimistic, since the rule was built on these same twenty
  questions.
- **Twenty questions, one run each.** These frequencies are an observation of this batch, not an error rate.

## 3. The difference explained

| # | What changes | Why |
|---|---|---|
| 1 | **nothing**: 21 attempts (1 refused), 20/20, 0.000208423 USD per question, 18 / 2 / 0 | it never calls the withdrawn model |
| 2 | 19 / 1 / 0 becomes **0 / 0 / 20**; refusals 0 → **20**; answered 20 → 0; coverage 20/20 → **0/0**; calls 0.000398516 → **0.000000000** | the model alone cannot answer anything: the twenty calls are refused, no token, cost 0 |
| 3 | **nothing**: 20 attempts, 0/20, N/A, 18 / 2 / 0 | replay of the day model, it never calls the withdrawn model |
| 4 | 15 / 0 / 5 → **10 / 0 / 10**; refusals 6 → 26; coverage 38/58 → **18/38**; known subtotal 0.027000720 → **0.019030400** | k = 2 with one silent member: north-mini-code and qwen must agree, and they agree on fewer questions |
| 5 | 19 / 0 / 1 → **16 / 0 / 4**; refusals 1 → 21; coverage 40/60 → **20/40**; known subtotal 0.012138780 → **0.004168460** | the day model and gpt-oss-20b must now agree; five questions lose their answer |
| 6 | **nothing**: 21 attempts (1 refused), same tokens, 0.000358421 USD per question, 20 / 0 / 0 | our rule sends these twenty questions to gpt-oss-20b and qwen only (panel of line 6), so no call to the withdrawn model and no next model to add. If it had been withdrawn on a question, the rule would have counted the refused call plus the call to the next route |
| 7 | 15 / 1 / 4 → **13 / 1 / 6**; refusals 7 → 27; coverage 58/98 → **38/78**; known subtotal 0.031169180 → **0.023198860** | k = 3 among the four remaining members: two more questions lose their answer, and the wrong consensus on C02 stays (three members still agree on 0) |
| 8 | 19 / 0 / 1 → **12 / 0 / 8**; refusals 7 → 27; coverage 58/58 → **38/38**; calls per question 0.001558459 → **0.001159943** (the withdrawn calls cost nothing); total 0.1066 → **0.8412** USD per question | 20B and qwen must agree for an answer: seven more questions are left to a person, and each of them costs 2.10 USD |

**Does the recommendation change?** No. Line 8 is still the cheapest configuration with a complete cost
(0.8412 USD per question), before line 2 (2.10) and line 1 (15.40); the order of the priced lines does not
change, and lines 3, 4, 5 and 7 remain N/A. What changes is the margin: line 8 was 72 times cheaper than the
best priced single model, it is now 2.5 times cheaper, and it answers 12 of 20 questions instead of 19.

**What the modified fact costs per question for our use case:**

```
new total, configuration 8 :  0.001159943 + 0 + 8/20 x 2.10 = 0.841160 USD per question
first total, configuration 8:  0.001558459 + 0 + 1/20 x 2.10 = 0.106558 USD per question
withdrawal                  :  0.841160 - 0.106558     = 0.734601 USD per question
```

So the withdrawal costs **0.7346 USD per question**, 7.9 times the first cost of the configuration: the
provider takes a model away, the calls of the quorum get cheaper, and the hand answers become the whole
cost. Extrapolated to a day of questions this is the number the business would pay; we do not project it
over a year, as our decision says.

**One consequence for the analysis.** Between lines 2 and 8 the cost of an error no longer moves anything:
both are wrong on **none** of the twenty questions, so their totals differ only by the calls and the hand
answers, and line 8 is cheaper at any cost of an error. The number that moves the decision becomes the cost
of a question with no answer: with `A` the cost of one hand answer,

```
line 2: 0.000000 + 20/20 x A          = A
line 8: 0.001159943 + 8/20 x A
equal when 0.6 x A = 0.001159943, that is A = 0.0019 USD per hand answer
```

so line 8 stays cheaper than the withdrawn model alone for any hand answer dearer than two thousandths of a
dollar — 1,100 times below the 2.10 USD we use. The tipping point of the first table
([analysis.md](Pair%20C/analysis.md), section 1, on the cost of an error) is therefore not the one of this
table: the moving number is now the cost of an abstention, and its tipping value is 0.0019 USD.

## Check before the commit

- [x] On each line of the new table, right + wrong + no answer = 20, and the cost per question is divided by
      20 (four priced lines checked, `0.004168460 / 20 = 0.000208423` and so on).
- [x] The refused calls are in `attempts` and in `access_failures`, and not in `known_usage_attempts`.
- [x] A line with a model that has no dated price keeps N/A, its coverage and its known subtotal.
- [x] The use case keeps a quorum and a deterministic check; the next model of the routing rule is not used
      to show a figure.
- [x] Each figure of the new decision is read in the new table, and
      `python "kit-td1/TD3/Pair B/modified_case_decision.py"` prints it.
- [x] The outcomes of lines 2, 4, 5, 7 and 8 were recomputed a second time, by our own vote on the traces
      with the withdrawn member silent: same right / wrong / no answer, same failing questions.
