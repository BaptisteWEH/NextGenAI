# TD 3 - Step 2: outcomes and decision (Pair B)

All figures come from [configuration-table.csv](../Pair_A/configuration-table.csv) (Pair A, Step 1), rebuilt with
`python kit-td1/TD3/Pair_A/build_configuration_table.py` from the repository root. Prices are those of
[day-prices.csv](../day-prices.csv), dated 2026-12-02. No model was called for this step.

## 1. Use case

**A figure shown to a customer.** Example: an online shop shows a customer the amount of their orders
over a period, computed by a model that writes the SQL query.

| Event | Cost | Where it comes from |
|---|---:|---|
| Wrong answer (a wrong figure reaches the customer) | **154 USD** | Complaint handling + commercial gesture + lost order (calculation below) |
| No answer (abstention: a person answers by hand, later) | **2.10 USD** | 10 minutes of an employee (calculation below) |

**Where these costs come from.** In a company, the business (customer service, finance) gives them. Here we
build them from facts of our shop and of the labour market; the times and the gesture are our assumptions.

| Input | Value | Source |
|---|---:|---|
| Average order amount | 71.19 EUR | `kit-td1/data/boutique.sqlite`: 397 orders, 2,826,250 cents in total (`SELECT AVG(o.quantity_product * p.price) FROM orders o JOIN product p USING(product_id)`) |
| Hourly cost of an employee | 12.51 EUR/h | French gross minimum wage (SMIC) on 2026-12-01, [service-public.gouv.fr](https://entreprendre.service-public.gouv.fr/actualites/A19175). A lower bound: the real employer cost is higher. |

- **Abstention: 2.10.** An employee answers by hand: open the database, write one SQL query on
  `orders` and `product`, read the result, send it. The questions are simple (one sum over a period), so
  we take **10 minutes**: `10 / 60 x 12.51 = 2.09`, rounded to **2.10**. The customer gets a correct
  answer, only later, so there is no other cost.
- **Error: 154.** A wrong figure reaches the customer, who notices it and complains:
  - **complaint handling, 1 hour (12.51):** read the complaint, find the right figure, check it, answer
    the customer. It takes longer than an abstention because the error must first be found;
  - **commercial gesture, one average order (71.19):** the usual way for a shop to apologise is a refund
    or a voucher; we take the amount of one average order of our shop;
  - **lost sale, one average order (71.19):** a customer who saw a wrong figure trusts the shop less; we
    count one order not placed. This is low: a customer places 7.94 orders on average from January to
    September 2026 (same database), so losing the customer would cost far more.
  - Total `12.51 + 71.19 + 71.19 = 154.89`, rounded to **154**.
- **Why these values are prudent.** The minimum wage is the lowest possible hourly cost, and we count
  only one lost order. The real cost of an error is probably higher, which would favour the quorum even
  more. The decision does not depend on the exact values: it stays the same as long as an error costs
  more than 2.12 (tipping point, section 4).
- Shop amounts are in euros and call prices in dollars. We do not convert: calls cost less than
  0.002 per question, so the exchange rate cannot change the decision.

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
correctness. A deterministic check would have caught it: the three queries keep no customer, so the sum
they add is empty and `COALESCE` writes 0. Count the rows kept by the filters of the query, and give no
answer when it keeps none: a 0 is then never shown without a row behind it (section 4).

## 3. Total cost per question

Formula (Lecture 3, slides 30 to 32):

```
total = cost of calls per question + (wrong / 20) x 154 + (no answer / 20) x 2.10
```

| Configuration | Calls per question (USD) | Errors part | Abstentions part | **Total per question (USD)** |
|---|---:|---:|---:|---:|
| 1. gpt-oss-20b alone | 0.000208 | 2/20 x 154 = 15.40 | 0 | **15.4002** |
| 2. gpt-oss-120b alone | 0.000399 | 1/20 x 154 = 7.70 | 0 | **7.7004** |
| 3. day model alone | N/A | 2/20 x 154 = 15.40 | 0 | **N/A** (at least 15.40) |
| 4. TD 2 quorum | N/A | 0 | 5/20 x 2.10 = 0.525 | **N/A** (at least 0.525) |
| 5. quorum of the day | N/A | 0 | 1/20 x 2.10 = 0.105 | **N/A** (at least 0.105) |
| 6. TD 2 routing rule, first route | 0.000358 | 0 | 0 | 0.0004, **incomplete** (see below) |
| 7. 3 of 5: the five TD 1 models | N/A | 1/20 x 154 = 7.70 | 4/20 x 2.10 = 0.42 | **N/A** (at least 8.12) |
| 8. 2 of 3: 120B, 20B, qwen | 0.001558 | 0 | 1/20 x 2.10 = 0.105 | **0.1066** |

N/A: no dated paid price exists for north-mini-code or for the day model, so the call cost is not
known. It is N/A, not 0.

The totals count the calls and the abstentions of the vote. They do **not** include the extra query of the
deterministic check on 0 of section 4: with that check, C06 and C14 become questions with no answer as well,
configuration 8 has three of them and costs `0.001558459 + 3/20 x 2.10 = 0.316558` USD per question
([T9](../Pair%20C/pair-c-results.csv)), the tipping point of section 4 stays at 2.12 when both
configurations have the check, and the recommendation does not change.

Example for line 8: `0.001558459 + 0 x 154 / 20 + 1 x 2.10 / 20 = 0.106558 USD per question`.

The call cost is less than 0.002 USD per question everywhere it is known. The difference between the
configurations comes almost entirely from the cost of errors.

## 4. Recommendation

**We recommend configuration 8: the 2-of-3 quorum of gpt-oss-120b, gpt-oss-20b and qwen3.8-27b.** It has
the lowest total cost per question of the configurations whose cost is complete (0.1066 USD), and it carries
the two checks below, which a figure shown to a customer requires.

- **Its check:** a value is shown to the customer only if at least 2 of the 3 models return it. When the
  vote abstains (1 of 20 here, C11), **no figure is shown**: the question goes to a person, who answers by
  hand (cost 2.10 USD). There is no fallback model, so a fallback cannot show a wrong figure.
- **Additional deterministic check on the value 0** (from the wrong consensus of C02): count the rows kept
  by the filters of each query before the vote. **A query that keeps no row gives no answer, never the value
  0.** It catches C02, where the three wrong queries select no customer and `COALESCE` turns the empty sum
  into 0; it also refuses a correct 0, C06 and C14, whose right answer is 0 with no row behind it, and those
  questions go to a person. Its price is [T9] of [Pair C/analysis.md](../Pair%20C/analysis.md), section 2:
  configuration 8 then has three questions with no answer and costs 0.3166 USD per question. It is the same
  rule in the analysis and on the three slides.

**Why not the others:**

- **Lines 1, 2, 3 (single model):** no check, and they are wrong 1 or 2 times of 20. Each error costs
  154 USD, so 7.70 to 15.40 USD per question, about 72 to 144 times more than line 8. A single model
  without a check is acceptable only for low stakes and with 20 of 20 right, which is not the case.
- **Line 6 (routing rule):** its total of 0.0004 USD is the lowest, but it is not a real total. It counts
  the first route only. For a customer figure, our own TD 2 rule requires a quorum or a reference
  check, and those calls are not counted. Its 20 of 20 is optimistic: the rule was built on these same
  twenty questions. We cannot compare it fairly.
- **Line 5 (quorum of the day):** same outcomes as line 8 (0 wrong, 1 no answer), but its call cost is
  N/A because the day model has no paid price. We cannot prove what it costs.
- **Line 4 (TD 2 quorum):** 0 wrong, but 5 no answers of 20 (0.525 USD per question), and call cost N/A.
- **Line 7 (3 of 5):** 1 wrong and 4 no answers, at least 8.12 USD per question, and its call cost is N/A
  because north-mini-code and dots-3-note have no dated price. A larger quorum is not cheaper here.

**Tipping point, for information (Pair C computes it in `analysis.md`):** between line 2 (120B alone)
and line 8, the totals are equal when `0.000399 + E/20 = 0.001558 + 0.105`, so **E = 2.12 USD per error**.
Below 2.12 USD per error, the single model is cheaper. Our use case (154 USD) is far above it, so the
quorum.

## 5. What this decision does not cover

- Twenty questions, one run each: "0 of 20 wrong" is an observation, not a guaranteed error rate. The
  95 % interval of 0 of 20 goes up to 16.1 % (Pair C re-reads the decision at this upper bound).
- The 154 and 2.10 rest on assumed times (1 hour, 10 minutes) and an assumed gesture, not on figures given
  by a business. The minimum wage underestimates the real employer cost.
- Panel 8 was chosen after seeing the results, and two of its models come from the same maker (OpenAI),
  so their errors may be linked.
- The day model lines are replayed (run of 2026-09-25), not calls of the day.
- The reference values exist only on this test bench. In production, no reference exists.
- The cost of the deterministic check is not counted in the totals: it is one row-count query per question,
  not a model call. With it, configuration 8 costs 0.3166 USD per question instead of 0.1066.
