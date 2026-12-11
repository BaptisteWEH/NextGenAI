# TD 3 - Step 3: tipping point, uncertainty and limits (Pair C)

Every figure below is computed by one script, from the repository root (standard library only, no network):

```bash
python "kit-td1/TD3/Pair C/pair_c_analysis.py"
```

It reads the two business costs in Pair B's [decision.md](../Pair%20B/decision.md) (lines 14 and 15), the
outcomes and call costs in Pair A's [configuration-table.csv](../Pair_A/configuration-table.csv) (prices of
[day-prices.csv](../day-prices.csv), dated 2026-12-02), and writes [pair-c-results.csv](pair-c-results.csv),
one line per figure. The identifiers in brackets, such as [T5], are the `id` of that file. The source of
each figure of slide 3 is in [slide3-sources.md](slide3-sources.md). No model was called.

**Use case and business costs (Pair B, [decision.md](../Pair%20B/decision.md), lines 14 and 15, built in
lines 16 to 43):** a figure shown to a customer. A wrong figure costs **154** (1 hour of handling at the
minimum wage, a commercial gesture and a lost sale, both one average order of the shop). A question with no
answer costs **2.10** (10 minutes of an employee). These are assumptions built from the shop's data, not
measured costs. Pair B does not convert euros into dollars (see limit 7). Every rate is divided by the 20
questions asked.

## 1. Tipping point

**The two configurations.** They are the two candidates of Pair B's decision, and both are fully priced
(coverage 20/20 and 58/58), so the equation only uses known figures:

| Configuration | Right / wrong / no answer | Calls per question (USD) | Line of the table |
|---|---|---:|---|
| 2. gpt-oss-120b alone | 19 / 1 / 0 | 0.000398516 [T1] | [configuration-table.csv](../Pair_A/configuration-table.csv), line 3 |
| 8. 2-of-3 quorum gpt-oss-120b + gpt-oss-20b + qwen3.8-27b | 19 / 0 / 1 | 0.001558459 [T2] | [configuration-table.csv](../Pair_A/configuration-table.csv), line 9 |

Configuration 2 is the best single model, so it is the alternative we keep. Configuration 1 (gpt-oss-20b
alone) is also fully priced, but it is wrong twice (C02, C11). Against configuration 8 it tips at
**1.06 per error** [T8], even lower, so it does not change the decision. Lines 3, 4, 5 and 7 have a call
cost N/A (a model with no dated price), and line 6 counts its first route only.

**The moving number** is E, the cost of one wrong figure. The two configurations do not make the same
number of wrong answers (1 and 0), so E can change the decision. The cost of no answer stays at 2.10.

**The equation.** Total per question = calls + (wrong / 20) x E + (no answer / 20) x 2.10:

```
configuration 2:  0.000398516 + 1/20 x E
configuration 8:  0.001558459 + 0/20 x E + 1/20 x 2.10  =  0.106558459

0.000398516 + E/20 = 0.106558459
E = 20 x (0.106558459 - 0.000398516) = 2.12 per error              [T5]
```

**Reading.**
- **Below 2.12 per error**, configuration 2 (gpt-oss-120b alone) has the lower total.
- **Above 2.12 per error**, configuration 8 (the quorum) has the lower total.
- **Our use case is at 154 per error**, about 73 times the tipping point, so on the quorum side. At 154:
  7.7004 per question for configuration 2 [T3], 0.1066 for configuration 8 [T4].

**What the tipping point measures.** It splits into 2.10 for the one question the quorum leaves unanswered
and 0.0232 for the difference of call costs [T7]. The quorum trades one wrong figure for one answer written
by hand, so it pays off as soon as an error costs more than a manual answer. The call prices hardly matter:
if the quorum's calls cost 10 times more, the tipping point only moves to 2.40 [T6]. Each extra question
left unanswered would add 2.10.

## 2. Uncertainty

**The frequency the decision rests on** is the share of wrong answers of the recommended configuration 8:
**0 of 20**. With the Wilson interval (n = 20, z = 1.96), its 95 % interval is **0.0 % to 16.1 %** [U1]
(upper bound 0.16113). Seeing 0 wrong answers in 20 questions does not show that the true rate is 0. It
could be as high as 16.1 %.

For comparison, configuration 2 (1 of 20 wrong) has an interval of **0.9 % to 23.6 %** [U2]. The no answers
of configuration 8 (1 of 20) have the same interval [U3].

**The decision re-read at the upper bound.** If configuration 8 were wrong on 16.1 % of questions, its errors
would cost 0.16113 x 154 = **24.81 per question** [U4]. Its total would be **24.92 per question** [U5], or
25.31 if its no answers were also at their upper bound [U7].

| Both configurations read the same way | Configuration 2 | Configuration 8 | Cheaper |
|---|---:|---:|---|
| As observed on the 20 questions | 7.70 [T3] | 0.11 [T4] | 8 |
| Each at the upper bound of its error rate | 36.37 [U6] | 24.92 [U5] | 8 |

**Does the recommendation hold?** **Yes**, as long as both configurations are read the same way. Whether we use
the observed figures or the pessimistic bounds, the quorum costs less. **But the 20 questions do not prove it
on their own.** The two intervals overlap (0 % to 16.1 % and 0.9 % to 23.6 %). If configuration 8 is at its
upper bound and configuration 2 is as good as observed, configuration 2 is cheaper (24.92 against 7.70).
Configuration 8 stays cheaper than configuration 2's observed cost only if its true error rate is below
**4.93 %** [U8]. With 0 wrong answers, its upper bound falls below 4.93 % only after **75 questions** [U9]
(the quick rule 3/n gives 61). Twenty questions are far too few.

The recommendation therefore rests on three things: the cost of an error, 73 times the tipping point; the
observation of this batch; and the checks that go with the quorum. It does not rest on a measured error
rate.

**The check on the value 0.** A query whose filters keep no row gives no answer, never the value 0. This
catches the wrong consensus of C02: the three wrong queries select no customer, and `COALESCE` turns the
empty sum into 0 ([vote-comparison-td2.csv](../../TD2/vote-comparison-td2.csv), line 3). It has a price:
C06 and C14, whose right answer is 0 ([reference-td1.csv](../../TD1/reference-td1.csv)), also become no
answers. Configuration 8 then has 3 no answers and costs **0.3166 per question** [T9]. If only the quorum
has this check, the tipping point becomes **6.32 per error** [T10]. If both configurations have it, the gap
stays one no answer and the tipping point stays 2.12. Either way, 154 is far above, so the recommendation is
unchanged. This check only sees zeros: it does not catch a shared wrong value such as 119410 on C10.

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
   same maker (OpenAI).** Its 0 of 20 may be optimistic. Our own TD 2 rule refuses two models of the same
   maker in a quorum ([routing-rule-td2.md](../../TD2/routing-rule-td2.md), line 70): panel 8 is an
   exception, kept because it is the only quorum of the table with a complete cost. The risk of correlated
   errors is real: on C02, gpt-oss-20b agrees with two other models on the wrong 0 (3 of 5). Two models of
   the same maker could do the same inside a 2-of-3 panel.
6. **The cost of the checks is not counted.** The totals of configuration 8 count the quorum calls and the
   no answers, not the extra query of the deterministic check. Its price in no answers is given in section 2
   [T9, T10].
7. **The business costs are assumptions, and they mix two currencies.** The 154 and 2.10 rest on assumed
   times (1 hour, 10 minutes) and an assumed gesture, computed in euros from the shop's data, while call
   prices are in dollars. Pair B does not convert. Calls cost less than 0.002 per question, so the exchange
   rate cannot change the decision, and the tipping point (2.12) shows that the decision only changes if an
   error costs less than a manual answer.
8. **API-equivalent cost is not real spend.** Prices are those of 2026-12-02 for the paid Groq route. The
   real spend was 0 (free plans), and it is kept in a separate column.

## 4. Changes after the cross-reviews

Pair B recomputed our tipping point ([review-C.md of Pair B](../Pair%20B/review-C.md)) and Pair A reviewed
all our work ([review-C.md of Pair A](../Pair_A/review-C.md)). Both found the figures right. Then Pair B
changed its business costs from 200 and 2 to 154 and 2.10. Every figure above uses the new costs, and the
script now reads them from `decision.md` instead of copying them.

| Finding | What we changed |
|---|---|
| Pair B, 1: the tipping point is carried by the no answer | Section 1, "What the tipping point measures", and [T7] |
| Pair B, 2: 0.161 x 200 does not give the written figure | The calculations use the unrounded bound 0.16113 (section 2, [U4] to [U7]) |
| Pair B, 3: configuration 1 is excluded without being named | Section 1 names it, with its tipping point [T8] |
| Pair B, 4 and Pair A, 4: the table of three links is empty | Filled in [slide3-sources.md](slide3-sources.md) with the three links Pair B checked |
| Pair A, 1: the check on 0 differs between files and does not catch C02 | One rule everywhere, "no row kept gives no answer", with its price (section 2, [T9], [T10]) |
| Pair A, 2: C11 does not show correlated errors | Limit 5 rewritten as a risk, with C02 and our TD 2 rule |
| Pair A, 3: the cost of the check is not counted | Limit 6, and its price in no answers [T9] |
