# TD 3 - Step 3: tipping point, uncertainty and limits (Pair C)

Every figure below is computed by one script, from the repository root (standard library only, no network):

```bash
python "kit-td1/TD3/Pair C/pair_c_analysis.py"
```

It reads Pair A's [configuration-table.csv](../Pair_A/configuration-table.csv) (prices of
[day-prices.csv](../day-prices.csv), dated 2026-12-02) and writes [pair-c-results.csv](pair-c-results.csv),
one line per figure. The identifiers in brackets, such as [T5], are the `id` of that file. The source of
each figure is in [slide3-sources.md](slide3-sources.md). No model was called.

**Use case and business costs (Pair B, [decision.md](../Pair%20B/decision.md), lines 14 and 15):** a figure
shown to a customer. A wrong figure costs **200 USD**, a question with no answer (handled by hand) costs
**2 USD**. Both are assumptions, not measured costs. Every rate is divided by the 20 questions asked.

## 1. Tipping point

**The two configurations.** They are the two candidates of Pair B's decision, and both are fully priced
(coverage 20/20 and 58/58), so the equation only uses known figures:

| Configuration | Right / wrong / no answer | Calls per question (USD) | Line of the table |
|---|---|---:|---|
| 2. gpt-oss-120b alone | 19 / 1 / 0 | 0.000398516 [T1] | [configuration-table.csv](../Pair_A/configuration-table.csv), line 3 |
| 8. 2-of-3 quorum gpt-oss-120b + gpt-oss-20b + qwen3.8-27b | 19 / 0 / 1 | 0.001558459 [T2] | [configuration-table.csv](../Pair_A/configuration-table.csv), line 9 |

The other configurations cannot be used here: lines 3, 4, 5 and 7 have a call cost N/A (a model with no
dated price), and line 6 counts the first route only.

**The moving number** is E, the cost of one wrong figure. The two configurations do not make the same
number of wrong answers (1 and 0), so E can change the decision. The cost of no answer stays at 2 USD.

**The equation.** Total per question = calls + (wrong / 20) x E + (no answer / 20) x 2:

```
configuration 2:  0.000398516 + 1/20 x E
configuration 8:  0.001558459 + 0/20 x E + 1/20 x 2  =  0.101558459

0.000398516 + E/20 = 0.101558459
E = 20 x (0.101558459 - 0.000398516) = 2.02 USD per error            [T5]
```

**Reading.** Configuration 8 costs 0.10 USD more per question: 0.00116 USD of calls and 0.10 USD of the
question it leaves unanswered. In exchange, it avoids 1 wrong figure in 20.
- **Below 2.02 USD per error**, configuration 2 (gpt-oss-120b alone) has the lower total.
- **Above 2.02 USD per error**, configuration 8 (the quorum) has the lower total.
- **Our use case is at 200 USD per error**, about 100 times the tipping point, so on the quorum side. At
  200 USD: 10.0004 USD per question for configuration 2 [T3], 0.1016 USD for configuration 8 [T4].

The call prices hardly matter. If the quorum's calls were 10 times more expensive, the tipping point would
only move from 2.02 to 2.30 USD [T6].

## 2. Uncertainty

**The frequency the decision rests on** is the share of wrong answers of the recommended configuration 8:
**0 of 20**. With the Wilson interval (n = 20, z = 1.96), its 95 % interval is **0.0 % to 16.1 %** [U1].
Seeing 0 wrong answers in 20 questions does not show that the true rate is 0. It could be as high as 16.1 %.

For comparison, configuration 2 (1 of 20 wrong) has an interval of **0.9 % to 23.6 %** [U2]. The no answers
of configuration 8 (1 of 20) have the same interval, 0.9 % to 23.6 % [U3].

**The decision re-read at the upper bound.** If configuration 8 were wrong on 16.1 % of questions, its errors
would cost 0.161 x 200 = **32.23 USD per question** [U4]. Its total would be **32.33 USD per question** [U5],
or 32.70 USD if its no answers were also at their upper bound [U7].

| Both configurations read the same way | Configuration 2 | Configuration 8 | Cheaper |
|---|---:|---:|---|
| As observed on the 20 questions | 10.00 | 0.10 | 8 |
| Each at the upper bound of its error rate | 47.23 [U6] | 32.33 [U5] | 8 |

**Does the recommendation hold?** **Yes**, as long as both configurations are read the same way. Whether we use
the observed figures or the pessimistic bounds, the quorum costs less. **But the 20 questions do not prove it
on their own.** The two intervals overlap (0 % to 16.1 % and 0.9 % to 23.6 %). If configuration 8 is at its
upper bound and configuration 2 is as good as observed, configuration 2 is cheaper (32.33 against 10.00 USD).
Configuration 8 stays cheaper than configuration 2's observed cost only if its true error rate is below
**4.95 %** [U8]. With 0 wrong answers, its upper bound falls below 4.95 % only after **74 questions** [U9]
(the quick rule 3/n gives 61). Twenty questions are far too few.

The recommendation therefore rests on three things: the assumed cost of an error, which is 100 times the
tipping point; the observation of this batch; and the checks that go with the quorum (no figure shown when
the vote abstains, a revenue of 0 refused when the period has orders). It does not rest on a measured error
rate.

## 3. Limits

1. **The questions are not independent and do not come from real traffic.** The 20 questions were written
   for the test bench and fall into five families (period, age on a date, age at the order, product list,
   combinations). Several are near copies of each other (C02, C08, C09 and C11 only move the reference date),
   so one weakness fails several questions at once. They are not a sample of what customers ask.
2. **The reference values exist only on this test bench.** Right and wrong are known here because we wrote
   and checked one SQL query per question ([reference-td1.csv](../../TD1/reference-td1.csv)). In production
   there is no reference: the quorum and the deterministic checks are the only control.
3. **The day model lines are replays.** The 20 lines of [traces-day-model.csv](../traces-day-model.csv)
   (`nature` = `replay`) come from a run of 2026-09-25, not from calls of the day. Lines 3 and 5 of the table
   depend on them.
4. **Twenty questions give no general error rate, no permanent ranking and no error bound for the quorum.**
   0 of 20 can still mean up to 16.1 % (section 2). Each cell was run once, with these model versions and
   these prompts. Agreement does not prove a value right: on C02, the 3-of-5 quorum accepted the wrong value 0
   ([vote-comparison-td2.csv](../../TD2/vote-comparison-td2.csv), line 3).
5. **The panel of configuration 8 was chosen after seeing the results, and two of its members come from the
   same maker (OpenAI).** Its 0 of 20 may be optimistic, and its errors may be correlated: on C11, the two
   OpenAI models are both wrong ([vote-comparison-td2.csv](../../TD2/vote-comparison-td2.csv), line 12).
6. **The 200 USD and 2 USD are assumptions.** The tipping point (2.02 USD) shows that the decision only changes
   if an error costs less than about 2 USD, which is unlikely for a figure shown to a customer.
7. **API-equivalent cost is not real spend.** Prices are those of 2026-12-02 for the paid Groq route. The real
   spend was 0 (free plans), and it is kept in a separate column.
