# TD 3 session report

**Class:** DIA 3 · **Sub-group:** DIA3-3 · **Session:** 11 December 2026 · **Pack:** 2026-12-11-students-8

| Pair | Members | Step | Detailed sections |
|---|---|---|---|
| A | Edgar Merceron, Sacha Sommier | Step 1: calls, tokens, coverage and the two cost columns | [Pair_A/](../kit-td1/TD3/Pair_A/), [configuration-table.csv](../kit-td1/TD3/Pair_A/configuration-table.csv), [call-costs.csv](../kit-td1/TD3/Pair_A/call-costs.csv) |
| B | Baptiste Wehry, Timothée Barselo | Step 2: outcomes, decision, three slides · Step 5: modified case | [decision.md](../kit-td1/TD3/Pair%20B/decision.md), [modified-case.md](../kit-td1/TD3/modified-case.md), [slides-td3.md](../kit-td1/TD3/slides-td3.md) |
| C | Leo Garcia (Inès), Maxence Milleker, Nils Demougeot | Step 3: tipping point, uncertainty, limits · Step 6: figures and evidence | [analysis.md](../kit-td1/TD3/Pair%20C/analysis.md), [pair-c-results.csv](../kit-td1/TD3/Pair%20C/pair-c-results.csv), [slide3-sources.md](../kit-td1/TD3/Pair%20C/slide3-sources.md) |

Each pair cross-reviewed another pair's work, as Step 4 asks: Pair A recomputed the decision of Pair B
([review-B.md](../kit-td1/TD3/Pair_A/review-B.md)) and the analysis of Pair C
([review-C.md](../kit-td1/TD3/Pair_A/review-C.md)); Pair B recomputed the tipping point of Pair C
([review-C.md](../kit-td1/TD3/Pair%20B/review-C.md)); Pair C recomputed one cost line of Pair A
([review-C.md](../kit-td1/TD3/Pair%20C/review-C.md)).

**In short.** No model was called in this session: every figure comes from the stored traces of TD 1, from
our TD 2 vote and routing rule, and from the data of the day (two updated dated prices and the traces of one
more model). The configuration table prices eight configurations; four of them have a complete cost and four
keep N/A because a member of their panel has no dated paid route. For the use case **a figure shown to a
customer** (154 USD per wrong figure, 2.10 USD per question answered by hand) the cheapest configuration
with a complete cost is the **2-of-3 quorum gpt-oss-120b + gpt-oss-20b + qwen3.8-27b, at 0.1066 USD per
question**. Its tipping point against the best single model is **2.12 USD per error**, 73 times below the
cost of an error of our use case, and its error rate is 0 of 20, with a 95 % interval of 0 % to 16.1 %. In
the **modified case of the day** the provider withdraws `openai/gpt-oss-120b`: the same quorum stays the
recommendation, answers 12 of 20 questions and costs **0.8412 USD per question**, so the withdrawal costs
**0.7346 USD per question** for our use case.

**Nature of the data, stated explicitly.** The twenty questions, the five models of TD 1, the vote decisions
and the wrong consensus on C02 come from the **real** batch of 2026-10-21
([traces-td1.csv](../kit-td1/TD1/traces-td1.csv)). The twenty lines of the **day model** are **replays** of
a run of 2026-09-25 ([traces-day-model.csv](../kit-td1/TD3/traces-day-model.csv), column `nature` =
`replay`): lines 3 and 5 of our table, and half of the modified-case lines, depend on them, and that is why
line 3 cannot be priced either. The **modified case** is a what-if on the same traces: the withdrawn model's
calls are replaced by refused calls with an HTTP 404 status, no token and a cost of 0, and
[modified-case-table.csv](../kit-td1/TD3/modified-case-table.csv) is rebuilt by a command, not by hand. The
canary of TD 2 uses four **synthetic** customers; no synthetic example is used in TD 3.

## Step 1 - The configuration table (Pair A)

**Done.** [build_configuration_table.py](../kit-td1/TD3/Pair_A/build_configuration_table.py) computes the
table from the traces, the dated prices and the panels declared in
[configurations.json](../kit-td1/TD3/Pair_A/configurations.json). It imports our TD 2 `vote_k_sur_n` and our
TD 2 routing rule instead of copying them, decides each value before comparing it with the reference, and
writes two files: [configuration-table.csv](../kit-td1/TD3/Pair_A/configuration-table.csv) (one line per
configuration) and [call-costs.csv](../kit-td1/TD3/Pair_A/call-costs.csv) (one line per call, the link
between a total and its trace lines). From a fresh clone, the command rewrites both files byte for byte: we
checked it in this session, `git status` is empty after the rebuild.

**The method, as the cost sheet asks.** One call costs
`(input tokens x input price + output tokens x output price) / 1,000,000`, at the prices of the day
([day-prices.csv](../kit-td1/TD3/day-prices.csv), all dated 2026-12-02, source
https://console.groq.com/docs/models):

| Model | Input, USD per million | Output, USD per million | Status on 2026-12-02 |
|---|---:|---:|---|
| openai/gpt-oss-120b | 0.33 | 0.71 | updated (was 0.15 / 0.60) |
| openai/gpt-oss-20b | 0.17 | 0.36 | updated (was 0.075 / 0.30) |
| qwen/qwen3.8-27b | 0.80 | 4.00 | unchanged |

A refused call (HTTP 429) has no token and costs 0, and its HTTP status is the proof. The reasoning tokens
are already inside `tokens_completion`, so they are counted once. Total divided by the twenty questions
asked, not by the answers returned. Real spend is a separate column: 0, from the Groq Free plan recorded on
2026-10-21 ([five-model-summary-en.csv](../kit-td1/TD1/five-model-summary-en.csv), column `access_used`) and
the native cost 0 of OpenRouter; it is never added to the API equivalent. `north-mini-code`, `dots-3-note`
and the day model have no documented paid route, so their configurations are **N/A**, never 0, with their
coverage and a labelled known subtotal.

**The table (API-equivalent cost, USD excluding tax, at the prices of 2026-12-02).**

| Configuration | Right / wrong / no answer | Attempts (refused) | Coverage | Per question | Known subtotal |
|---|---|---|---:|---:|---:|
| 1. gpt-oss-20b alone | 18 / 2 / 0 | 21 (1) | 20/20 | 0.000208423 | – |
| 2. gpt-oss-120b alone | 19 / 1 / 0 | 20 (0) | 20/20 | 0.000398516 | – |
| 3. day model alone (replay) | 18 / 2 / 0 | 20 (0) | 0/20 | N/A | N/A |
| 4. TD 2 quorum, 120b + north + qwen (2 of 3) | 15 / 0 / 5 | 64 (6) | 38/58 | N/A | 0.027000720 |
| 5. quorum of the day, 120b + 20b + day model (2 of 3) | 19 / 0 / 1 | 61 (1) | 40/60 | N/A | 0.012138780 |
| 6. TD 2 routing rule, first route | 20 / 0 / 0 | 21 (1) | 20/20 | 0.000358421 | – |
| 7. 3-of-5, five TD 1 models | 15 / 1 / 4 | 105 (7) | 58/98 | N/A | 0.031169180 |
| 8. 2-of-3, 120b + 20b + qwen | 19 / 0 / 1 | 65 (7) | 58/58 | 0.001558459 | – |

**One call computed by hand** (in [README.md](../kit-td1/TD3/README.md)): question C02,
`openai/gpt-oss-120b`, attempt 1, cell `groq:openai/gpt-oss-120b:C02`, 632 input and 534 output tokens with
the 439 reasoning tokens inside the output: `(632 x 0.33 + 534 x 0.71) / 1,000,000 = 0.0005877 USD`. The
marker finds the same figure from the same trace line; we did too.

## Step 2 - The outcomes and the decision (Pair B)

**The outcomes** ([decision.md](../kit-td1/TD3/Pair%20B/decision.md), section 2) are read in the table: a
single model is right when its value equals the reference and wrong when it returns another value; a quorum
is right or wrong when a value reaches k votes and has no answer when the vote abstains; a member with no
value stays in n and does not vote. The last attempt gives the value. For line 5, the twenty replayed lines
of the day model are added to the trace table, and the vote never reads the reference.

**The wrong consensus** is C02, real batch: revenue of customers exactly 25 years old on 2026-09-25, the
reference is 590320 cents. `gpt-oss-20b`, `north-mini-code` and `dots-3-note` return 0, with three different
SQL bugs that all select no customer, so `COALESCE` turns the empty sum into 0
([vote-comparison-td2.csv](../kit-td1/TD2/vote-comparison-td2.csv), line 3). Agreement is not proof of
correctness; a check on the rows kept by the query would have caught it.

**The use case and the decision.** A figure shown to a customer. The two business costs are built, not
guessed: an average order of 71.19 EUR from our own database (397 orders, 2 826 250 cents) and the French
gross minimum wage on 2026-12-01 (12.51 EUR/h), so **154 USD per wrong figure** (one hour of complaint
handling, one commercial gesture, one lost order) and **2.10 USD per question answered by hand** (10
minutes). The times and the gesture are our assumptions; the business gives them in a company.

| Configuration | Calls | Errors part | Hand answers part | **Total per question** |
|---|---:|---:|---:|---:|
| 1. gpt-oss-20b alone | 0.000208 | 2/20 x 154 = 15.40 | 0 | 15.4002 |
| 2. gpt-oss-120b alone | 0.000399 | 1/20 x 154 = 7.70 | 0 | 7.7004 |
| 4. TD 2 quorum | N/A | 0 | 5/20 x 2.10 = 0.525 | N/A (at least 0.525) |
| 5. quorum of the day | N/A | 0 | 1/20 x 2.10 = 0.105 | N/A (at least 0.105) |
| 8. 2-of-3 quorum | 0.001558 | 0 | 1/20 x 2.10 = 0.105 | **0.1066** |

**Recommended: configuration 8**, with its check: a figure is shown only if 2 of the 3 models return the
same value; when the vote abstains, no figure is shown and a person answers, and there is no fallback model
that could show a wrong figure. A second, deterministic check applies to the value 0: the rows kept by the
filters of each query are counted before the vote, and **a query that keeps no row gives no answer, never the
value 0**. It catches the wrong consensus of C02; it also refuses a correct 0 (C06, C14), which then go to a
person, and that has a price: configuration 8 would have three questions with no answer and cost 0.3166 USD
per question instead of 0.1066. The totals of the table above do not include the extra row-count query, and
they say so. Line 6 is the cheapest figure of the table but it is not a real total (it
counts the first route only, not the calls of the checks our own TD 2 rule requires), and lines 3, 4, 5 and 7
have an N/A cost. The three slides are
[slides-td3.md](../kit-td1/TD3/slides-td3.md), rendered as
[slides-td3.pptx](../kit-td1/TD3/slides-td3.pptx) (English) and
[slides-td3-fr.pptx](../kit-td1/TD3/slides-td3-fr.pptx) (French).

## Step 3 - The analysis (Pair C)

**Done** in [analysis.md](../kit-td1/TD3/Pair%20C/analysis.md), computed by
[pair_c_analysis.py](../kit-td1/TD3/Pair%20C/pair_c_analysis.py) into
[pair-c-results.csv](../kit-td1/TD3/Pair%20C/pair-c-results.csv), one identifier per figure.

- **Tipping point (T5).** The two candidates are the two fully priced configurations of the decision. The
  number that moves is the cost of one error E, with the hand answer at 2.10 USD:
  `0.000398516 + 1/20 x E = 0.001558459 + 0 + 1/20 x 2.10`, so **E = 2.1232 USD per error**. Below it the
  single model is cheaper, above it the quorum is, and our use case (154 USD) is 73 times above it.
  Decomposition (T7): **2.10 USD of hand answer plus 0.0232 USD of calls** — the tipping point is mostly the
  price of the questions the vote abstains on. With the calls of the quorum ten times dearer it would only
  move to 2.4037 USD (T6); with configuration 1 instead of 2 it is 1.0635 USD (T8).
- **Uncertainty (U1 to U9).** 0 wrong of 20 gives a 95 % Wilson interval of **0 % to 16.1 %**; 1 of 20 gives
  0.9 % to 23.6 %. At its upper bound the quorum would cost 24.92 USD per question against 36.37 USD for the
  single model at its own upper bound, so the decision holds when both are read the same way. The quorum
  beats the single model's observed cost only below an error rate of **4.93 %**, and showing that with 0
  wrong would take **75 questions**.
- **Limits (7 written).** The twenty questions are neither independent nor drawn from real traffic (several
  are near copies that only move a date); the reference values exist only on this test bench; the day model
  lines are replays; twenty questions give no general error rate and no permanent ranking; the panel was
  chosen after seeing the results and two of its members share a maker; the 154 and 2.10 rest on assumed
  times and gesture; the API-equivalent cost is not the real spend.

## Step 4 - The cross-reviews

| Review | Item recomputed | Result |
|---|---|---|
| [Pair A reviews B](../kit-td1/TD3/Pair_A/review-B.md) | the decision of configuration 8 against configuration 2, at the costs of the time | figures right; four points: the check on 0 was the wrong one, the recommended panel breaks our own TD 2 rule on two members of the same maker, line 7 was missing from the cost table, and the use case did not match the questions |
| [Pair C reviews A](../kit-td1/TD3/Pair%20C/review-C.md) | line 8 of the table, recomputed from the raw traces | identical to the ninth decimal (0.031169180 USD, 65 attempts, 7 refused); one finding on the README's paths, still open |
| [Pair B reviews C](../kit-td1/TD3/Pair%20B/review-C.md) | the tipping point of Pair C and the figures of its uncertainty | 2.1232 USD exact, the two call costs and the two outcome counts exact, Wilson bounds and the 75 questions exact; three completions (the decomposition, the unrounded 16.1 %, configuration 1 as a third candidate) and one arithmetic correction, all applied by Pair C |
| [Pair A reviews C](../kit-td1/TD3/Pair_A/review-C.md) | the whole analysis with a second script, plus slide 3 | figures right; four points, among them the check on 0 that differs between the analysis and the slide, and the cost of the check not counted |

The reviews changed the work: the business costs were rebuilt from our own data (200 / 2 became 154 / 2.10),
the tipping point and every derived figure were recomputed (2.02 became 2.1232), the decomposition T7, the
configuration-1 line T8 and the check variants T9 and T10 were added, and the two decks and the slide source
were brought back to the same numbers.

## Step 5 - The modified case of the day (Pair B)

[modified-case.md](../kit-td1/TD3/modified-case.md), with
[modified-case-table.csv](../kit-td1/TD3/modified-case-table.csv) rebuilt by
`build_configuration_table.py --withdrawn openai/gpt-oss-120b --out ...` and the decision printed by
[modified_case_decision.py](../kit-td1/TD3/Pair%20B/modified_case_decision.py). The first table is kept as
it was at the commit of 15:30.

| Configuration | Before | After | Total per question (after) |
|---|---|---|---:|
| 1. gpt-oss-20b alone | 18 / 2 / 0 | 18 / 2 / 0 (unchanged) | 15.4002 |
| 2. gpt-oss-120b alone | 19 / 1 / 0 | **0 / 0 / 20**, 20 refused | 2.1000 |
| 3. day model alone | 18 / 2 / 0 | unchanged | N/A (at least 15.40) |
| 4. TD 2 quorum | 15 / 0 / 5 | **10 / 0 / 10** | N/A (at least 1.05) |
| 5. quorum of the day | 19 / 0 / 1 | **16 / 0 / 4** | N/A (at least 0.42) |
| 6. routing rule | 20 / 0 / 0 | unchanged (it never routes to that model) | 0.0004, incomplete |
| 7. 3-of-5 quorum | 15 / 1 / 4 | **13 / 1 / 6** | N/A (at least 8.33) |
| 8. 2-of-3 quorum | 19 / 0 / 1 | **12 / 0 / 8** | **0.8412** |

The recommendation does not change (configuration 8, same check) and the withdrawal costs
`0.841160 - 0.106558 = 0.734601` USD per question. The outcomes of lines 2, 4, 5, 7 and 8 were recomputed a
second time with our own vote on the traces, the withdrawn member silent: same counts, same failing
questions. A consequence worth writing: with no wrong answer on either side, the cost of an error no longer
separates lines 2 and 8, and the moving number becomes the cost of a hand answer — line 8 wins for any hand
answer dearer than 0.0019 USD.

## Step 6 - Each figure linked to its evidence (Pair C)

[slide3-sources.md](../kit-td1/TD3/Pair%20C/slide3-sources.md) gives one line per figure of the third slide,
with its value, the path of its evidence and its inputs (the trace lines whose tokens it adds and the dated
price line). The three-link check was done twice: by Pair A on the first figures, and by Pair B on the
tipping point at the new costs (2.1232, line 6 of `pair-c-results.csv`), the three C11 cells and the seven
refused calls of `call-costs.csv`.

## Commands

From the root of the repository, standard library only, no network, no key:

```bash
# the table of the day, and the table of the modified case (the first one is kept)
python kit-td1/TD3/Pair_A/build_configuration_table.py
python kit-td1/TD3/Pair_A/build_configuration_table.py --withdrawn openai/gpt-oss-120b \
    --out kit-td1/TD3/modified-case-table.csv

# the decision, the analysis, the modified decision
python "kit-td1/TD3/Pair B/modified_case_decision.py"
python "kit-td1/TD3/Pair C/pair_c_analysis.py"

# the two cross-reviews that recompute figures
python "kit-td1/TD3/Pair B/review_b_tipping_point.py"
```

## Prompts

Unchanged since TD 1: [prompts-en.md](../kit-td1/TD1/prompts-en.md). No model was called in TD 3.

## What failed or stays open

- **The business costs changed in the middle of the session.** The decision first used 200 and 2 USD as
  plain assumptions; it now derives 154 and 2.10 from our shop and the minimum wage. Every figure that
  depended on them had to be recomputed: Pair C's analysis and Pair B's review were re-run, the two decks
  and the slide source were re-aligned. Pair A's review of Pair C still quotes the figures at 200 and 2, as
  it was written at commit `2f7cfa5`.
- **The check on the value 0 was not the same everywhere during the session**, and that is the correction
  that took the longest. The first version of the decision accepted a 0 when the period had no orders, while
  the analysis and the French deck already used the stricter rule "a query that keeps no row gives an
  abstention, never 0", which is the one of Pair A's review. Both cross-reviews asked for a single rule.
  **Closed before the final commit**: the decision, the slide source and the English deck now state the
  stricter rule, and the decision says what it costs (configuration 8 at three questions with no answer,
  0.3166 USD per question, tipping point 2.12 when both configurations have the check and 6.32 when only the
  quorum has it).
- **Line 7 is in the outcomes table but not in the cost table** of `decision.md`, although Pair A asked for
  it in its review. **Open.**
- **The README of `kit-td1/TD3/` does not name the review files**, and gives `decision.md` and `analysis.md`
  without their folders. **Open.**
- A PowerPoint lock file, `kit-td1/TD3/~$slides-td3.pptx`, had been committed by mistake; it is removed
  and `.gitignore` now ignores `~$*`.
- The local copies of the assignment (`enonce-td3-en.html`, `.pdf`) are still the Beta version of
  2026-10-14; the `.md` was replaced by the final version.

## Limits

Twenty questions, one run per cell, one batch: this supports a hypothesis about this batch, not an error
rate, a permanent ranking of the models or a guarantee given by a quorum. Several questions are near copies
of each other, so one weakness fails several of them at once, and none of them comes from real traffic. The
reference values exist only on this test bench, so in production only the quorum and the deterministic
checks remain. The day model's twenty lines are replays and line 3 of the table cannot be priced at all
because that model has no paid route. The panel of configuration 8 was chosen after seeing the results and
two of its members share a maker, so its errors may be correlated and its 0 of 20 may be optimistic. The
154 and 2.10 USD rest on assumed times and an assumed commercial gesture. The API-equivalent cost is not the
real spend: the free plans made it 0, and we keep the two columns apart. The cost of the deterministic
check on 0 is not counted in the totals: it is one row-count query per question, not a model call, and with
it configuration 8 costs 0.3166 USD per question instead of 0.1066.

## Next steps

- Apply the stricter check on 0 in `decision.md` and in the English slide, then recompute the totals that
  change (configuration 8 at three abstentions) and the tipping point that goes with it.
- Add line 7 to the cost table of the decision, and the folders of each file in the README of `kit-td1/TD3/`.
- Measure the two business costs instead of assuming them: time a hand answer on ten questions, and ask the
  support team for its cost per ticket.
- Re-run the age families (F2, F2b) a few times before claiming anything about qwen3.8-27b or gpt-oss-120b on
  them.
- In production, monitor the rate of questions with no answer: after the withdrawal of a model it jumped
  from 1 of 20 to 8 of 20 on the same questions, and that rate, not an error rate we cannot measure, is the
  number we can watch.

## Contributions

| Pair | Member | Work |
|---|---|---|
| A | Edgar Merceron, Sacha Sommier | the configuration table, its script, the two cost columns and the call lines; two cross-reviews (the decision of Pair B, the analysis of Pair C) |
| B | Baptiste Wehry | the use case, the business costs derived from the shop and the minimum wage, the decision, the slides |
| B | Timothée Barselo | the cross-review of Pair C's tipping point and its script, the modified case of the day, this report |
| C | Leo Garcia (Inès), Maxence Milleker | the tipping point, the uncertainty and the limits; the cross-review of one cost line of Pair A |
| C | Nils Demougeot | the figures linked to their evidence, the two decks (English and French), the merges |

Attributions follow the commit history of the repository. Each pair checked its own figures against the
traces and the commands above.

## AI assistance

A coding assistant helped with parts of the scripts, of the recomputations and of the wording of this report.
Every figure cited here can be reproduced by the commands of the section "Commands", and each pair checked
its figures against the traces and the database.
