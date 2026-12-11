# TD 3 - Step 2: outcomes and decision (Pair B)

All figures come from [configuration-table.csv](../Pair_A/configuration-table.csv) (Pair A, Step 1), rebuilt with
`python kit-td1/TD3/Pair_A/build_configuration_table.py` from the repository root. Prices are those of
[day-prices.csv](../day-prices.csv), dated 2026-12-02. No model was called for this step.

## 1. Use case

**A figure shown to a customer.** Example: an online shop shows a customer the amount of their orders
over a period, computed by a model that writes the SQL query.

| Event | Cost | Where it comes from |
|---|---:|---|
| Wrong answer (a wrong figure reaches the customer) | **200 USD** | Assumption, same order of magnitude as the example of Lecture 3, slide 33: complaint handling, correction, loss of trust. In a company, the business (customer service, finance) gives this figure. |
| No answer (abstention: a person answers by hand, later) | **2 USD** | Assumption, Lecture 3, slide 33: a few minutes of an employee's time. In a company, it comes from the support team's cost per ticket. |

## 2. Outcomes per configuration (out of 20 questions)

Read from [configuration-table.csv](../Pair_A/configuration-table.csv), columns `correct`, `incorrect`,
`abstentions`. Single model: right if the value equals the reference. Quorum: `vote_k_sur_n` on the
panel; right or wrong when a value reaches k votes, no answer when the vote abstains. A member with no
value stays in n and does not vote. For line 5, the twenty day-model lines of
[traces-day-model.csv](../traces-day-model.csv) are added to the trace table.

| Configuration | Right | Wrong | No answer | Which questions fail |
|---|---|---|---|---|
| 1. gpt-oss-20b alone | 18 of 20 | 2 of 20 | 0 of 20 | C02 wrong, C11 wrong |
| 2. gpt-oss-120b alone | 19 of 20 | 1 of 20 | 0 of 20 | C11 wrong |
| 3. day model alone (ling-3.0-flash-sante, replay) | 18 of 20 | 2 of 20 | 0 of 20 | C18 wrong, C19 wrong |
| 4. TD 2 quorum, 2 of 3 (120B, north-mini-code, qwen) | 15 of 20 | 0 of 20 | 5 of 20 | C10, C11, C15, C17, C19 no answer |
| 5. quorum of the day, 2 of 3 (120B, 20B, day model) | 19 of 20 | 0 of 20 | 1 of 20 | C11 no answer |
| 6. TD 2 routing rule (first route only) | 20 of 20 | 0 of 20 | 0 of 20 | none |
| 7. 3 of 5, five TD 1 models (optional) | 15 of 20 | 1 of 20 | 4 of 20 | C02 wrong, C10, C11, C15, C19 no answer |
| 8. 2 of 3: 120B, 20B, qwen (optional) | 19 of 20 | 0 of 20 | 1 of 20 | C11 no answer |

**Wrong consensus.** On C02, the 3-of-5 quorum (line 7) accepts the value 0: north-mini-code, gpt-oss-20b
and dots-3-note agree on 0 while the reference is 590320
([vote-comparison-td2.csv](../../TD2/vote-comparison-td2.csv), line 3). Agreement is not proof of
correctness. A deterministic check would have caught it: a revenue of 0 over a period that has orders
is impossible (check that the period contains orders before accepting 0).

## 3. Total cost per question

Formula (Lecture 3, slides 30 to 32):

```
total = cost of calls per question + (wrong / 20) x 200 + (no answer / 20) x 2
```

| Configuration | Calls per question (USD) | Errors part | Abstentions part | **Total per question (USD)** |
|---|---:|---:|---:|---:|
| 1. gpt-oss-20b alone | 0.000208 | 2/20 x 200 = 20.00 | 0 | **20.0002** |
| 2. gpt-oss-120b alone | 0.000399 | 1/20 x 200 = 10.00 | 0 | **10.0004** |
| 3. day model alone | N/A | 2/20 x 200 = 20.00 | 0 | **N/A** (at least 20.00) |
| 4. TD 2 quorum | N/A | 0 | 5/20 x 2 = 0.50 | **N/A** (at least 0.50) |
| 5. quorum of the day | N/A | 0 | 1/20 x 2 = 0.10 | **N/A** (at least 0.10) |
| 6. TD 2 routing rule, first route | 0.000358 | 0 | 0 | 0.0004, **incomplete** (see below) |
| 8. 2 of 3: 120B, 20B, qwen | 0.001558 | 0 | 1/20 x 2 = 0.10 | **0.1016** |

N/A: no dated paid price exists for north-mini-code or for the day model, so the call cost is not
known. It is N/A, not 0.

Example for line 8: `0.001558459 + 0 x 200 / 20 + 1 x 2 / 20 = 0.101558 USD per question`.

The call cost is less than 0.002 USD per question everywhere it is known. The difference between the
configurations comes almost entirely from the cost of errors.

## 4. Recommendation

**Configuration 8: 2-of-3 quorum of gpt-oss-120b, gpt-oss-20b and qwen3.8-27b.**

- **Its check:** a value is shown to the customer only if at least 2 of the 3 models return it. When the
  vote abstains (1 of 20 here, C11), **no figure is shown**: the question goes to a person, who answers by
  hand (cost 2 USD). There is no fallback model, so a fallback cannot show a wrong figure.
- **Additional deterministic check** (from the wrong consensus of C02): a value of 0 is accepted only if
  the period contains no orders.

**Why not the others:**

- **Lines 1, 2, 3 (single model):** no check, and they are wrong 1 or 2 times of 20. Each error costs
  200 USD, so 10 to 20 USD per question, about 100 to 200 times more than line 8. A single model
  without a check is acceptable only for low stakes and with 20 of 20 right, which is not the case.
- **Line 6 (routing rule):** its total of 0.0004 USD is the lowest, but it is not a real total. It counts
  the first route only. For a customer figure, our own TD 2 rule requires a quorum or a reference
  check, and those calls are not counted. Its 20 of 20 is optimistic: the rule was built on these same
  twenty questions. We cannot compare it fairly.
- **Line 5 (quorum of the day):** same outcomes as line 8 (0 wrong, 1 no answer), but its call cost is
  N/A because the day model has no paid price. We cannot prove what it costs.
- **Line 4 (TD 2 quorum):** 0 wrong, but 5 no answers of 20 (0.50 USD per question), and call cost N/A.

**Tipping point, for information (Pair C computes it in `analysis.md`):** between line 2 (120B alone)
and line 8, the totals are equal when `0.000399 + E/20 = 0.001558 + 0.10`, so **E = 2.02 USD per error**.
Below 2.02 USD per error, the single model is cheaper. Our use case (200 USD) is far above it, so the
quorum.

## 5. What this decision does not cover

- Twenty questions, one run each: "0 of 20 wrong" is an observation, not a guaranteed error rate. The
  95 % interval of 0 of 20 goes up to 16.1 % (Pair C re-reads the decision at this upper bound).
- The 200 USD and 2 USD are our assumptions, not figures given by a business.
- Panel 8 was chosen after seeing the results, and two of its models come from the same maker (OpenAI),
  so their errors may be linked.
- The day model lines are replayed (run of 2026-09-25), not calls of the day.
- The reference values exist only on this test bench. In production, no reference exists.
