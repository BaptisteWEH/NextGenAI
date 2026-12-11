# TD 3 - Quantifying and deciding

> Final. Pack 2026-12-11-students-8. Set your machine up with [Before TD 1](../before-td1-en.html).

**Module: Trustworthy generative AI. Session 3 (Friday 11/12/2026), 13:30 to 18:00.**

You have traces on five models, a vote that abstains without a majority, a wrong
consensus that you explained and a routing rule. This session puts a cost on
each configuration and chooses the one that a named use case justifies, figure
by figure from the traces. No new batch of network calls is needed.

At 13:30 you receive the **data of the day**: new dated prices for two paid
routes, and the traces of one more model on the twenty questions. Your
configuration table is computed on these data. A table prepared before the
session, with the prices of 05/10/2026, is wrong.

At the same time you receive the **modified case of the day**: one fact of the
situation changes. You build your table and your decision again with this fact,
and you explain the difference.

## What changes in this session

TD 3 is marked out of 20, in points, on your repository, after the session. A
hand-in that is complete and exact gives at most 10 points. The other 10 points
are won by the modified case of the day, by the link between each figure and its
evidence, and by the analysis.

| Your repository shows | Mark |
|---|---:|
| C1 only: an exact configuration table on the data of the day, a decision that follows from your figures, three slides and a complete repository | 10 |
| C1 and C2: in addition, the modified case of the day is treated (new table, new decision, difference explained), and each figure of your third slide is linked to its trace line or to its calculation | 16 |
| C1, C2 and C3: in addition, a tipping point is computed, the uncertainty of your twenty questions is quantified and the limits are written | 20 |

Each element is marked with all its points, half of them, or zero, on the
evidence that is in the repository. The full scale is in the section "How TD 3
is marked".

AI assistance is allowed for code and for text. A figure with no trace line and
no calculation in the repository does not count. An inaccurate statement sets
the element that it concerns to zero.

Two assessments take place during the session:

- **The oral, between 15:30 and 17:15.** Each sub-group spends five to seven
  minutes at the table of the instructor of its class. It covers the three lectures and the three lab sessions. Every member answers. The
  sub-group receives the assessment A, B or C, and this assessment acts on the
  TD 3 mark: A, the mark is unchanged; B, 3 points are removed; C, the mark is
  capped at 9 out of 20. See the section "The oral".
- **The final quiz, 17:30 to 18:00.** Fifty questions in thirty minutes, on the
  three lectures and the three lab sessions. It replaces the quiz of TD 3. See
  the section "The final quiz".

## What you can do by the end of the session

- Compute the API-equivalent cost of a call and of a configuration from the
  tokens of your traces and a dated price, and keep the real spend in a separate
  column.
- Build a configuration table on new data in less than two hours: calls, tokens,
  coverage, two cost columns, right answers, wrong answers, questions with no
  answer.
- Choose the configuration of a named use case from the cost of an error, the
  cost of an abstention and the frequencies read in your table.
- Build the table and the decision again when one fact changes, and say what
  changes.
- Compute the tipping point of a decision, give the 95 % interval of a frequency
  measured on twenty questions, and write the limits of your work.

## Material

- Your outputs of TD 1 and TD 2, in your repository: `traces-td1.csv`,
  `reference-td1.csv`, your `vote_k_sur_n`, the table of the twenty decisions of
  the vote, your routing rule.
- The data of the day, online at 13:30: `day-prices.csv` (the dated prices of
  the paid routes, two of them updated) and `traces-day-model.csv` with its
  `.jsonl` copy (twenty trace lines of one more model, in the format of your
  trace table).
- The modified case of the day, online at 13:30 with the data of the day:
  `modified-case-en.md`.
- The kit: [methode-cout-en](methode-cout-en.html) (the method; its prices of 05/10/2026 are
  replaced by the prices of the day) and [portefeuille-modeles-en](portefeuille-modeles-en.html).
- Lecture 3 (`cm3-en.html`): slides 23 to 25 for the two cost columns, one call
  and the coverage; slides 28 and 29 for the configuration table; slides 30 to 32
  for the total cost per question; slides 33 to 35 for the tipping point and the
  uncertainty.
- The Assessment page of the course site, for the marking scale.

The four files of the day are at this address from 13:30:
[https://storage.googleapis.com/docs.g.quanticfactory.io/ESILV/next-generation-ai/latest/students/td3-day/index.html](https://storage.googleapis.com/docs.g.quanticfactory.io/ESILV/next-generation-ai/latest/students/td3-day/index.html).

## Schedule

| Time | What happens | Output |
|---|---|---|
| 13:30 to 13:45 | The data of the day and the modified case of the day are online. Roles of the three pairs | files of the day copied into `td3/`, pairs A, B and C |
| 13:45 to 14:45 | **Steps 1, 2 and 3 in parallel**: pair A the costs, pair B the outcomes and the decision, pair C the analysis | first version of the table, of the decision and of the analysis |
| 14:45 to 15:15 | Assembly, three slides, **cross-review between pairs**, fixes | review files, corrected table |
| 15:15 to 15:30 | Break. The commit of your work is pushed at 15:30 at the latest | commit hash |
| 15:30 to 16:30 | **Step 5**: the modified case of the day | `td3/modified-case.md` and its table |
| 16:30 to 17:15 | **Step 6**: each figure of the third slide linked to its evidence; check of the repository from a fresh clone | `td3/slide3-sources.md` |
| Between 15:30 and 17:15, once per sub-group | **The oral**: five to seven minutes at the table of the instructor of your class; every member answers | assessment A, B or C |
| 17:15 to 17:30 | Last commit of the session, pushed before 17:30. Phones go into the bags, and the bags are put aside | commit hash |
| 17:30 to 18:00 | **Final quiz**, individual, on Moodle, in the room: fifty questions on the three sessions | quiz mark |

Your repository is marked after the deadline, at the commit that you record in
Moodle by 23:59 Paris time on Sunday 13/12/2026. You start the session report
`reports/td3.md` during the session and you finish it before this deadline. The
oral then acts on the mark of the repository.

## Working as an autonomous team

1. **Three pairs in parallel (13:45 to 14:45)**. The sub-group splits into three
   pairs, or into groups of three beyond six members. Each pair owns one step:
   - **Pair A (Step 1)**: the calls, the tokens, the coverage and the two cost
     columns of each configuration, at the prices of the day.
   - **Pair B (Step 2)**: the right answers, the wrong answers and the questions
     with no answer of each configuration, with the day model added to your
     trace table; then the decision for the named use case.
   - **Pair C (Step 3)**: the tipping point, the uncertainty and the limits. Pair
     C writes its formulas first, then puts in the figures of pairs A and B.
2. **Cross-review (14:45 to 15:15)**. Pair A recomputes one decision of pair B,
   pair B recomputes the tipping point of pair C, pair C recomputes one cost
   line of pair A. Each review leaves a file in the repository: who reviewed,
   what was recomputed, what was found, what was fixed. Push one commit before
   the review and one after it, as in TD 2.
3. **After the break (15:30 to 17:15)**. Pair A builds the table again in the
   modified case of the day. Pair B makes the decision again and explains the
   difference. Pair C links each figure of the third slide to its trace line or
   to its calculation. The sub-group then checks the repository from a fresh
   clone. When the instructor calls your sub-group for the oral, all the members
   go to the instructor's table; the work starts again after the oral.
4. **The end of the session (17:15 to 17:30)**. The sub-group pushes the last
   commit of the session before 17:30, with `reports/td3.md` as it is at that
   moment. You finish the report after the session, before the deadline of
   Sunday.
5. **Before calling an instructor**. Instructors do not debug code line by line
   and do not validate an answer in advance. Call an instructor for a blocker of
   infrastructure, after your sub-group has checked the method in
   [methode-cout-en](methode-cout-en.html), the slide of Lecture 3 and the result on a second
   member's machine. Between 15:30 and 17:15, the instructor holds the orals,
   one sub-group at a time: ask your question between two orals.

## Step 1 - The configuration table on the data of the day (pair A)

A configuration is one way to answer the twenty questions: one model alone, a
quorum of several models, or your routing rule. The table has one line per
configuration.

**The lines.** At least these six configurations:

| Line | Configuration |
|---|---|
| 1 | `openai/gpt-oss-20b` alone |
| 2 | `openai/gpt-oss-120b` alone |
| 3 | the day model alone |
| 4 | the 2-of-3 quorum of TD 2: `openai/gpt-oss-120b`, `cohere/north-mini-code:free`, `qwen/qwen3.8-27b` |
| 5 | the 2-of-3 quorum of the day: `openai/gpt-oss-120b`, `openai/gpt-oss-20b`, the day model |
| 6 | your routing rule of TD 2 |

If your sub-group replaced a model in TD 1, use your replacement and write it
under the table. You can add the 3-of-5 quorum of your five models.

**The columns.** Start from the template `configuration-comparison-en.csv` of
the course site. For each configuration:

| Column | What you write |
|---|---|
| `configuration`, `panel`, `threshold` | the name, the models called, k of n for a quorum |
| `nature` | `real` for your lines, `replay` for the lines of the day model, `real + replay` when a configuration mixes them |
| `attempts` | every call: each retry, each member of a quorum, the model your rule calls on each question |
| `access_failures` | the calls refused before any answer (HTTP 429, 401, 404, network error): they have no token counter |
| `known_usage_attempts` | the calls that returned an answer, with their token counters |
| `costed_attempts` | among them, the calls that you can cost: a paid route of the exact same model has a dated price |
| `input_tokens`, `output_tokens` | the sums over the calls that returned an answer |
| `api_equivalent_usd_ex_tax` | the total, or N/A when one call cannot be costed |
| `known_subtotal_usd_ex_tax` | when the total is N/A: the sum of the calls that you can cost |
| `api_equivalent_per_question_usd_ex_tax` | the total divided by the twenty questions asked, or N/A |
| `actual_spend_usd_ex_tax`, `actual_spend_evidence` | the real spend and its proof |
| `correct`, `incorrect`, `abstentions` | right answers, wrong answers, questions with no answer: their sum is 20 |
| `price_date`, `price_source` | the date and the source of each price used |
| `trace_file`, `limitations` | the trace files read, and what the line does not cover |

**The rules of the computation** (Lecture 3, slides 23 to 29):

- One call: `(input tokens x input price + output tokens x output price) / 1,000,000`,
  prices in USD per million tokens. Count the output tokens once: on the Groq
  routes of the kit, the reasoning tokens are already inside `tokens_completion`.
- A call that received an answer is paid, even when the answer is wrong or
  cannot be executed.
- A call refused before any answer stays counted in `attempts` and costs 0. Its
  HTTP status is the proof. A network error with no status and no token counter
  has a cost of N/A.
- N/A means "not available": a price or a token counter is missing. Never write
  0 in its place: zero is a measurement. Do not borrow the price of a model with
  a similar name.
- Coverage is `costed_attempts` over `known_usage_attempts`. Write it on every
  line. A known subtotal is not the cost of the configuration and is not
  projected over a year.
- Real spend is a separate column. Use the native cost when the provider gives
  it (`cost_native`). When the field is empty, write 0 only with the proof of the
  free plan used, its source and its date. Otherwise write N/A. The two cost
  columns are never added.
- A replay line keeps the counters of the run that produced it. It is not a
  consumption of the day.
- Divide by the questions asked, twenty, not by the answers returned.

Compute one call by hand on one line of your traces, at the prices of the day,
and write this calculation in `td3/README.md`: the question, the model, the
input and output tokens, the two prices, the result. The marker does this
calculation again from the trace line.

**Deliverable of the step**: the configuration table, the price lines with their
date and source, and the file that computes the table.

## Step 2 - The outcomes and the decision (pair B)

**The outcomes.** For one model alone: a right answer is a value equal to your
reference, a wrong answer is another value, and a question has no answer when
the model returned no value. For a quorum: run your `vote_k_sur_n` on the panel;
the question is right or wrong when a value reaches k votes, and it has no
answer when the vote abstains. The member with no value stays in n and does not
vote. For line 5, add the twenty lines of the day model to your trace table: the
vote does not read the reference.

**The decision.** Name one use case for the assistant: internal dashboard,
figure shown to the customer, amount paid to a partner, or another case that you
write down. Then:

1. Write what an error costs in this use case, and what an abstention costs: a
   person answers by hand, or the answer comes late. In a company, the business
   gives these two costs. Write where yours come from.
2. Compute the total cost per question of at least three configurations:

   ```
   total cost per question = cost of the calls per question
                           + (wrong answers / 20) x cost of an error
                           + (questions with no answer / 20) x cost of an abstention
   ```

   For a configuration whose cost of calls is N/A, write the part of the errors
   and of the abstentions, and say that the total is N/A.
3. Recommend one configuration and name its check. A figure shown to a customer
   or an amount paid needs a quorum or a deterministic check, for the fallback
   model too. One model with no check is acceptable only for a low-stakes use
   and when this model is right on the twenty questions of the family in your
   traces.
4. Write each frequency as "x of 20". It is an observation of this batch of
   twenty questions.

**The three slides.**

1. **The models compared**: the models x questions table of TD 1 with the day
   model added, the cause of the failures, the dated price of each paid route.
2. **The quorum and the wrong consensus**: the decisions of the vote with and
   without the day model, the abstentions, the case where the consensus was
   wrong and what would have detected it.
3. **The recommended configuration** for the named use case: the cost of an
   error, the configuration and its check, the cost per question in two columns,
   the tipping point, the interval, what your work does not cover.

**Deliverable of the step**: `td3/decision.md` and the three slides.

## Step 3 - The analysis (pair C)

### The tipping point

The tipping point is the value of one number for which two configurations have
the same total cost per question. On one side you choose the first
configuration, on the other side the second. The number that moves can be the
cost of an error, the frequency of wrong answers, or the price of the calls. The
other numbers stay fixed.

Method: write that the two total costs are equal, then solve for the number that
moves.

**Example of an expected answer**, with the figures of Lecture 3, slide 33 (the
640 questions of the cohort, prices of 05/10/2026):

> Configurations: A is `openai/gpt-oss-120b` alone, B is the 2-of-3 quorum of
> `gpt-oss-120b`, `gpt-oss-20b` and `qwen3.8-27b`. The number that moves is the
> cost of an error, E. An abstention costs 2 USD.
>
> Per question, B costs 0.001395 - 0.000245 = 0.00115 USD more in calls. B
> avoids 13 wrong answers out of 640. B adds 15 questions with no answer out of
> 640.
>
> Equal total costs: 13 / 640 x E = 0.00115 + 15 / 640 x 2, so E = 2.36 USD.
>
> Under 2.36 USD per error, one model alone is cheaper. Above, the quorum is
> cheaper. Our use case is a figure shown to the customer, at 200 USD per error:
> it is far above the tipping point, so we recommend the quorum.

Your tipping point uses your own table: twenty questions, prices of the day.
When your two configurations have the same number of wrong answers, the cost of
an error cannot change the decision: choose another number that moves, and say
why.

### The uncertainty

A frequency measured on twenty questions is not the true rate. Give the 95 %
interval of the frequency that your decision uses:

| Wrong answers out of 20 | Observed rate | 95 % interval |
|---:|---:|---|
| 0 | 0 % | 0 % to 16.1 % |
| 1 | 5 % | 0.9 % to 23.6 % |
| 2 | 10 % | 2.8 % to 30.1 % |
| 3 | 15 % | 5.2 % to 36.0 % |

For another count, compute the Wilson interval, with p the observed rate, n = 20
and z = 1.96:

```
centre     = (p + z*z / (2*n)) / (1 + z*z / n)
half-width = z * sqrt(p*(1-p)/n + z*z / (4*n*n)) / (1 + z*z / n)
interval   = centre - half-width  to  centre + half-width
```

Quick rule for zero wrong answers out of n questions: the true rate can reach
about 3 / n.

Then read your decision again at the upper bound of the interval: compute the
cost of the errors per question with this rate, and say if your recommendation
holds.

### The limits

Write what your work does not cover. At least: the twenty questions are not
independent and are not drawn from real traffic; the reference values exist only
on this test bench; the lines of the day model are replayed; twenty questions
give no general error rate, no permanent ranking of the models and no error
bound guaranteed by a quorum.

**Deliverable of the step**: `td3/analysis.md`, and its figures on the third
slide.

## Step 4 - The cross-review and the commit of 15:30

**What `td3/` holds at 15:30**:

| File | Content |
|---|---|
| `td3/README.md` | where each file is, the command that rebuilds the table from the root of the repository, and the calculation of one call done by hand |
| `td3/day-prices.csv`, `td3/traces-day-model.csv` | the data of the day, as received |
| the configuration table and the file that computes it | Step 1 |
| `td3/decision.md` | Step 2 |
| `td3/analysis.md` | Step 3 |
| the three slides | Step 2 |
| `td3/review-A.md`, `td3/review-B.md`, `td3/review-C.md` | the cross-review of each pair's work |

If your repository has another layout, its [README](README.html) says where each of these
files is.

Push this commit before you start the modified case of the day: it keeps your
first table and your first decision. Steps 5 and 6 are added in later commits.

**Check before the commit.** These points caused most of the corrections of
TD 2:

- [ ] Each review file names the reviewers, what they recomputed, what they
      found and what was fixed. A checklist with no finding is not a review.
- [ ] The command of `td3/README.md` rebuilds the table from a fresh clone, from
      the root of the repository, with the exact file names.
- [ ] Each price has its date and its source. The two updated prices are the
      prices of the day.
- [ ] On each line of the table, right + wrong + no answer = 20, and the cost per
      question is divided by 20.
- [ ] Each conclusion is limited to this batch of twenty questions.
- [ ] A use case with a customer or a payment has a quorum or a deterministic
      check, for the fallback model too.
- [ ] The routing rule of line 6 is the rule of your repository: the written
      rule and the code give the same model on each question.
- [ ] An abstention is not a detected error, and the threshold k is not the
      number of votes obtained: your sentences keep them apart.

## Step 5 - The modified case of the day

The modified case of the day is online at 13:30 with the data of the day, in
`modified-case-en.md`: one fact of the situation changes. The fact is the same
for all the sub-groups; each sub-group treats it on its own table. No network
call is needed: you start again from your traces.

Write `td3/modified-case.md`, in three parts:

1. **The new table.** Recompute the six lines of your table with the modified
   fact, in a second file, with the same columns. Keep your first table as it is
   at the commit of 15:30.
2. **The new decision.** Keep your use case, your cost of an error and your cost
   of an abstention. Compute the total cost per question of at least three
   configurations of the new table, recommend one configuration and name its
   check.
3. **The difference explained.** For each line of the table: what changes, or
   why it does not change. Then: does your recommendation change, and how much
   does the modified fact cost per question for your use case?

**Deliverable of the step**: `td3/modified-case.md`, the new table and the file
that computes it.

## Step 6 - Each figure linked to its evidence

Write `td3/slide3-sources.md`: one line per figure of your third slide.

| Column | What you write |
|---|---|
| the figure | its name on the slide, its value, its unit |
| its evidence | for a figure read in a trace: the trace file, the question and the model; for a computed figure: the file of the calculation and the command that prints it, from the root of the repository |
| its inputs | for a cost: the trace lines whose tokens it adds, and the price line with its date |

A link is a file path of the repository, with the line number or the question
identifier when the file is long. Before the commit, a member of another pair
follows three links and checks that the value shown is found.

**Deliverable of the step**: `td3/slide3-sources.md`.

## The oral, between 15:30 and 17:15

Between 15:30 and 17:15, each sub-group goes once to the table of the
instructor of its class, when the instructor calls it, for five to seven
minutes. It is an assessed discussion, in English, on the three lectures and the
three lab sessions: Lecture 1 and TD 1, Lecture 2 and TD 2, Lecture 3 and TD 3.

- **Every member answers.** The instructor gives each question to one member;
  the sub-group completes the answer afterwards. A member who has not answered
  yet is asked directly.
- **Four subjects**: the purpose of the project; the results that you actually
  observed; who did what, and what was checked; how you monitor the system in
  production, where no reference value exists for a new question.
- **What you bring**: your results table, your traces and your repository,
  open, as they are at that moment. The discussion uses your work of TD 1,
  TD 2 and TD 3.
- **How you answer**: in your own words, with no AI assistant and no messaging
  during the discussion. AI assistance stays allowed for the project itself.

The sub-group receives one collective assessment, A, B or C. The instructor
writes down the observations that support it.

| Assessment | What the instructor observed | Effect on the TD 3 mark |
|---|---|---|
| **A** | The sub-group explains the purpose of the project, finds its results and their evidence, describes contributions that were checked and proposes a concrete control in production. The members who are asked directly share this understanding | The mark is unchanged |
| **B** | The purpose and the main results are understood. The evidence or the control in production is partial, and a follow-up question leads to a coherent reasoning | 3 points are removed |
| **C** | After targeted questions and follow-up questions, the sub-group does not explain the purpose of the project or its results, and does not describe checks that it did | The mark is capped at 9 out of 20 |

The TD 3 mark is the mark of your repository, with the scale of the next
section. The assessment of the oral then acts on this mark. A student who is
absent from the oral falls under the absence rule of the session.

## How TD 3 is marked

TD 3 is marked after the session, on your repository, at the commit recorded in
Moodle at the deadline. Three rules hold for every element:

- The evidence is in the repository, at this commit: a file, a trace line, a
  result or a calculation that the marker opens with the path that you give.
- A statement with no link to a trace, a result or a file of the repository is
  not evidence.
- An inaccurate statement sets the element that it concerns to zero.

**C1, the base: 10 points**

| Element | The marker checks in the repository | All the points | Half | Zero |
|---|---|---|---|---|
| **C1.1** The configuration table is exact on the data of the day (4 points) | (a) the line of the day model alone is exact: its twenty trace lines are the same for all the sub-groups; (b) the two updated prices are in the table with their date and source, and the calculation of one call written in `td3/README.md` is found again from the tokens of the trace line that it cites; (c) six configurations at least, each with its calls, its coverage or N/A, two cost columns, a sum of 20 and a cost per question divided by 20 | 4: the three checks pass | 2: two checks pass | 0: fewer |
| **C1.2** The decision follows from the cost of an error and from its frequency, figure by figure (3 points) | (a) the use case is named, the cost of an error and the cost of an abstention are written with their origin; (b) the total cost per question is computed for three configurations at least, with frequencies written "x of 20" and read in the table; (c) the recommended configuration is the one that your figures designate, or the difference is argued with a figure, and its check is named | 3: the three checks pass | 1.5: two checks pass | 0: fewer |
| **C1.3** Three slides and a complete repository (3 points) | (a) the three slides have their content; (b) `td3/` holds the files of Step 4, `reports/td3.md` is present, and the command of the README of `td3/` rebuilds the table from a fresh clone; (c) one review file per pair, with reviewers, recomputed items, findings and fixes, and one commit before and one after the review | 3: the three checks pass | 1.5: two checks pass | 0: fewer |

**C2, the case of the day and the link between figures and evidence: 6 points**

| Element | The marker checks in the repository | All the points | Half | Zero |
|---|---|---|---|---|
| **C2.1** The modified case of the day is treated (3 points) | (a) the new table: the six lines are recomputed with the modified fact, and they are exact on your traces; (b) the new decision: the total cost per question of three configurations at least of the new table, the recommended configuration and its check; (c) the difference explained: each line that changes and each line that does not change, with its reason, and what the modified fact costs per question for your use case | 3: the three checks pass | 1.5: two checks pass | 0: fewer |
| **C2.2** Each figure of the third slide is linked to its trace line or to its calculation (3 points) | (a) `td3/slide3-sources.md` has one line per figure of the slide, with its value and the path of its evidence; (b) the marker follows three of these paths: each one leads to the value shown; (c) one cost of the slide goes back to the tokens: its line cites the trace lines and the dated price line that produce it | 3: the three checks pass | 1.5: two checks pass | 0: fewer |

**C3, the analysis: 4 points**

| Element | The marker checks in the repository | All the points | Half | Zero |
|---|---|---|---|---|
| **C3.1** A tipping point, computed (2 points) | (a) the two configurations and the number that moves are named, and the equation uses figures of your table; (b) the value is right; (c) one sentence says which configuration applies on each side, and where your use case stands | 2: the three checks pass | 1: two checks pass | 0: fewer |
| **C3.2** The uncertainty quantified, the limits written (2 points) | (a) the 95 % interval of the frequency that your decision uses is given and right; (b) the decision is read again at the upper bound, with a figure; (c) three limits at least are written, among them the questions that are neither independent nor drawn from real traffic, and the reference values that exist only on this test bench | 2: the three checks pass | 1: two checks pass | 0: fewer |

**Sub-group mark for TD 3, out of 20** = C1 + C2 + C3, less the deductions
below.

**Conditions.** Three conditions give no point. An established breach removes
points:

| Established breach | Deduction |
|---|---:|
| An active secret is in the repository or in its history: API key, token or password | 2 points |
| The repository does not open without signing in at the deadline | 1 point |
| The prompts changed and are not kept as you used them | 0.5 point |

**The effect of the oral.** The assessment of the oral acts on the mark of the
repository: A, the mark is unchanged; B, 3 points are removed; C, the mark is
capped at 9 out of 20.

**The final mark of the module.** The three TDs are marked out of 20, each one
on its repository. Final mark out of 20 = 0.7 x mean of the three TD marks +
0.3 x mean of the three quizzes. The three quizzes are the quiz of TD 1, the
quiz of TD 2 and the final quiz of this session.

## The final quiz, 17:30 to 18:00

Individual, on Moodle, in the room, 30 minutes. It is the final quiz of the
module: it covers the three lectures and the three lab sessions, and it replaces
the quiz of TD 3. Fifty questions are picked at random for each student from a
bank of one hundred and fifty: sixteen on session 1, seventeen on session 2 and
seventeen on session 3; twenty on the lectures and thirty on the lab sessions.

- The navigation is sequential: one question per page, with no return to a
  previous question.
- A question with four options has one correct answer. A question with five
  options has several correct answers: each wrong choice removes points.
- The quiz is marked out of 20. It is the third quiz of the final mark.
- Before the quiz opens, phones are switched off and go into the bags, and the
  bags are put aside.
- Answer alone, with no message and no AI tool.

## Hand-in and session report

Push the last commit of the session before 17:30. After the session, finish
`reports/td3.md` in your sub-group's public Git
repository, shared from TD 1 to TD 3. Describe the work attempted and completed,
successes and failures with links to the results and traces, observed causes and
hypotheses, limitations, each member's contribution (pairs A, B, C) and next
steps. Identify replayed or synthetic examples explicitly.

Commit the report with the code, the prompts and the evidence. Update your entry
in the same Moodle hand-in area with the full repository URL, the full hash of
the commit that you hand in and a link to the report at that commit. Retain
earlier TD entries and reports. Check that the repository opens without signing
in. Hand in by 23:59 Paris time on Sunday 13/12/2026: the commit recorded in
Moodle at this deadline is the version that is marked.

## What is valued

- **A table that follows the data**: new prices and one more model are in the
  table less than two hours after you receive them.
- **Two cost columns that do not mix**: real spend and API equivalent, each with
  its proof; N/A and coverage where a price is missing.
- **A decision derived from the cost of an error**, not from the most powerful
  model available.
- **A decision made again when one fact changes**: the new table, the new
  decision, the difference explained.
- **Figures linked to their evidence**: each figure of the decision leads to a
  trace line or to a calculation of the repository.
- **An analysis that says what the figures do not prove**: a tipping point, an
  interval, written limits.
- **A sub-group in which every member explains the work**: the purpose of the
  project, the results observed, the checks done and the control in production.