# TD 3 - Review of Pair B's work by Pair A

**Reviewers:** Edgar Merceron, Sacha Sommier (Pair A)
**Reviewed work (Pair B):** [decision.md](../Pair%20B/decision.md), commit `b145a87` (11 December 2026)

> **Figures at the costs of that commit.** This review recomputes the decision with the business costs of
> `b145a87`: **200 USD** per wrong figure shown to a customer and **2 USD** per question answered by hand. The
> decision later built those costs from our own shop and the French minimum wage (commit `761eed1`): **154**
> and **2.10 USD**. The totals recomputed below are therefore the totals of `b145a87`, and the findings of
> this review do not depend on the level of the two costs: they concern the check on 0, the panel and the
> table, not the price of an error. At 154 and 2.10 the recommended quorum costs 0.1066 USD per question
> instead of 0.1016.

## What we recomputed

**The decision: configuration 8 against configuration 2, for a figure shown to a customer** (200 USD per
wrong answer, 2 USD per abstention). Inputs read in [configuration-table.csv](configuration-table.csv).

```
2. gpt-oss-120b alone:  0.000398516 + 1/20 x 200 + 0/20 x 2 = 10.000398516 USD per question
8. 120B + 20B + qwen:   0.001558459 + 0/20 x 200 + 1/20 x 2 =  0.101558459 USD per question
```

We also recomputed the other lines:

| Line | Errors part | Abstentions part | Total, recomputed | Pair B | Result |
|---|---:|---:|---:|---:|---|
| 1. gpt-oss-20b alone | 20.00 | 0 | 20.000208 | 20.0002 | same |
| 2. gpt-oss-120b alone | 10.00 | 0 | 10.000399 | 10.0004 | same |
| 3. day model alone | 20.00 | 0 | N/A, at least 20.00 | N/A, at least 20.00 | same |
| 4. TD 2 quorum | 0 | 0.50 | N/A, at least 0.50 | N/A, at least 0.50 | same |
| 5. quorum of the day | 0 | 0.10 | N/A, at least 0.10 | N/A, at least 0.10 | same |
| 6. routing rule, first route | 0 | 0 | 0.000358, checks not counted | 0.0004, incomplete | same |
| 7. 3-of-5 quorum | 10.00 | 0.40 | N/A, at least 10.40 | not in the cost table | finding 3 |
| 8. 120B + 20B + qwen | 0 | 0.10 | 0.101558 | 0.1016 | same |

The outcomes of lines 1 to 6 and 8, and the questions that fail, were recounted from the two trace
files with a second script that does not use `build_configuration_table.py`: same results.

## What we found

**The figures are right, and the recommendation follows from them.** Four points to correct or complete:

1. **The check on the value 0 is not the right one (section 4, and "Wrong consensus" in section 2).** The
   rule "0 is accepted only if the period contains no orders" has two problems:
   - C02, the case it is meant to catch, has no period: the question asks for "all their orders".
   - It can refuse a correct 0. From 2026-01-06 to 2026-01-15 (excluded), the shop has 6 order lines but
     none for product d, so the revenue of product d is really 0.

   Suggested rule: count the rows kept by the filters of each query before the vote. A query that keeps
   no row gives an abstention, never the value 0 (Lecture 3). The price is an abstention on the questions
   whose right answer is 0, here C06 and C14: 3 abstentions instead of 1 for line 8, so
   0.001558 + 3/20 x 2 = 0.301558 USD per question. The recommendation does not change.
   In both cases the check only sees zeros. It does not see a shared wrong value such as 119410 on C10.
2. **The recommended panel breaks our own TD 2 rule.**
   [routing-rule-td2.md](../../TD2/routing-rule-td2.md), section 4, refuses two models of the same maker
   in a quorum, and panel 8 has two OpenAI models. Section 5 of the decision says that their errors may
   be linked, but not that our policy forbids it. Write the exception and its reason: it is the only
   quorum of the table with a complete cost.
3. **Line 7 is in the outcomes but not in the cost table.** Add it: N/A, at least 10.40 USD per question.
   It shows that a larger quorum can cost more than 120B alone.
4. **The use case does not match the questions.** The example is the amount of one customer's orders. The
   twenty questions measure the revenue of the shop by period, product and age. Add this to section 5, or
   choose an example closer to the questions.

The three slides were not in the repository at this commit, so we did not review them.

## What was fixed

Nothing yet: the four points are sent to Pair B. To complete with the commit that answers each point.
