# TD 3 — Step 3: Analysis (Pair C)

## Scope and inputs

This analysis uses the Pair A configuration table and call-cost data, the Pair B decision, the TD 1 reference/traces, and the Pair C TD 2 routing rule supplied with this submission. No new model calls were made.

**Use case retained from Pair B:** a figure shown to a customer (an online shop displays the amount of a customer's orders over a period).

**Business-cost assumptions retained from Pair B:**
- Wrong figure delivered to a customer: **200 USD** per error. This is an assumption based on the order of magnitude in Lecture 3, slide 33; it is not a measured company cost.
- Abstention: **2 USD** per question, representing a person answering by hand later. This is also an assumption, not a measured company cost.

The calculation uses the twenty questions as the denominator, as required by the TD instructions.

## 1. Tipping point

We compare the two fully priced configurations that Pair B's decision uses:

- **Configuration 2:** `gpt-oss-120b` alone — 19 correct, 1 wrong, 0 abstentions out of 20.
- **Configuration 8:** 2-of-3 quorum of `gpt-oss-120b`, `gpt-oss-20b` and `qwen3.8-27b` — 19 correct, 0 wrong, 1 abstention out of 20.

Let **E** be the cost of one wrong customer-facing figure, in USD. The abstention cost remains 2 USD.

The API-equivalent call costs per question, computed from the dated call-cost rows, are:
- Configuration 2: **$0.000398516 USD/question**.
- Configuration 8: **$0.001558459 USD/question**.

The total costs per question are therefore:

\[
C_2 = 0.000398516 + \frac{1}{20}E
\]

\[
C_8 = 0.001558459 + \frac{0}{20}E + \frac{1}{20}\times 2
     = 0.001558459 + 0.10
\]

At the tipping point, the two totals are equal:

\[
0.000398516 + \frac{E}{20}
= 0.001558459 + 0.10
\]

\[
E = 20\times(0.001558459+0.10-0.000398516)
  = \boxed{2.023\text{ USD per error}}
\]

**Decision:** below approximately **$2.02 per error**, configuration 2 (`gpt-oss-120b` alone) has the lower observed total cost. Above that value, configuration 8 has the lower observed total cost. Pair B's customer-facing use case assumes **200 USD per error**, far above the tipping point; on the observed batch, configuration 8 is therefore the cost-based choice.

At E = 200 USD:
- Configuration 2: $10.000399 USD/question.
- Configuration 8: $0.101558 USD/question.

The call-cost difference is tiny compared with the assumed cost of a wrong customer-facing figure. The decision is driven by the observed difference of **1 wrong answer avoided out of 20**, at the cost of **1 abstention out of 20**.

## 2. Uncertainty of the observed error frequency

The recommended configuration (8) made **0 wrong decisions out of 20**. Its observed error frequency is 0%, but this is not evidence that its true error rate is zero.

Using the Wilson score interval with 95% confidence, n = 20 and z = 1.96:

\[
p=0/20=0\%
\]

The 95% Wilson interval is **0.0% to 16.1%** (approximately 0% to 16.1%). This is the interval for the error frequency of the recommended configuration on the population represented by the sampling assumptions; it is not a guarantee about future production traffic.

For comparison, configuration 2 made **1 wrong decision out of 20** (5%). Its 95% Wilson interval is **0.9% to 23.6%** (approximately 0.9% to 23.6%).

### Re-reading the decision at the upper bound

For configuration 8, replacing its observed 0% error frequency with the upper Wilson bound gives an estimated error-cost contribution of:

\[
16.1\%\times 200
= 32.226\text{ USD/question}
\]

Adding its call cost and its observed abstention cost:

\[
C_8^{upper} = 0.001558459 + 0.10 + 32.226
              = \boxed{32.328\text{ USD/question}}
\]

This is higher than configuration 2's **observed-batch** total of $10.000 USD/question. Therefore, **the recommendation is not robust if we compare the recommended quorum's conservative upper error bound with the single model's observed error frequency**.

There is an important qualification: configuration 2 is uncertain too. Its own upper Wilson bound is 23.6%; applying that bound gives an error-cost contribution of $47.227 USD/question and a total of **$47.228 USD/question**. If both configurations are compared at their respective upper bounds, configuration 8 remains cheaper. The intervals overlap, however, and this small experiment does not establish a statistically decisive difference between the configurations.

A useful threshold check is that configuration 8 remains cheaper than configuration 2's observed total only while its true error frequency is below approximately **4.95%**. The quorum's Wilson upper bound (16.1%) is above this break-even frequency. This is why the observed recommendation should be treated as a decision under assumptions, not as a guarantee.

## 3. Limits of the analysis

1. **Small sample.** There are only twenty questions, with one run per cell in the original TD 1 batch. Zero observed errors does not imply a zero true error rate; the Wilson upper bound is about 16.1%.
2. **Questions are not independent or representative of real traffic.** The twenty questions are a designed test set, grouped into a small number of query families. They are not a random sample of customer requests.
3. **No permanent model ranking.** Results describe this batch, these prompts, these model versions/providers and these execution conditions. They do not establish that one model is generally better.
4. **No guaranteed quorum error bound.** Agreement is not proof of correctness. The TD 2 comparison already contains a wrong 3-of-5 consensus on C02: the quorum accepts 0 although the reference is 590320 euro cents. A larger quorum did not make that answer true.
5. **Correlated errors.** Configuration 8 includes two models from the same maker (OpenAI). Their errors may be correlated, so the votes are not necessarily independent.
6. **Selection after observing results.** Configuration 8 is an optional panel selected after seeing the results. Its observed performance may be optimistic because it was not fixed independently before the test.
7. **Replay data.** The day-model traces are replayed from 2026-09-25, not fresh calls made during the day of this TD. Any configuration using that model is not a fully contemporaneous comparison.
8. **Reference values are laboratory-only.** The reference CSV provides exact values for this test bench. In production, the system does not have a known reference answer for each new customer request.
9. **Costs are assumptions and API-equivalent estimates.** The 200 USD error cost and 2 USD abstention cost are assumptions supplied by Pair B, not measured business costs. API-equivalent prices use dated paid-route prices; they are not the same as actual spend on free tiers.
10. **Incomplete cost coverage for some configurations.** Some configurations contain models without a dated paid price. Their total API-equivalent cost is N/A, not zero, so they cannot be compared as if their calls were free.
11. **Routing-rule optimism.** The TD 2 routing rule was developed on the same twenty questions and its first-route-only cost omits the quorum/reference checks required for customer-facing delivery. Its 20/20 observed correctness is therefore not a fair, complete cost comparison.
12. **Production controls remain necessary.** A customer-facing value should be released only after the specified quorum and deterministic checks. Abstentions must remain abstentions; a fallback must not silently turn an unresolved vote into an unchecked customer answer.

## Conclusion

On the observed twenty-question batch and Pair B's stated cost assumptions, configuration 8 (2-of-3: `gpt-oss-120b`, `gpt-oss-20b`, `qwen3.8-27b`) is preferable for a customer-facing figure: it has 0 wrong answers and 1 abstention, compared with 1 wrong answer and no abstentions for `gpt-oss-120b` alone. Its tipping point is approximately **$2.02 per error**, well below the assumed 200 USD.

The uncertainty analysis limits the strength of this conclusion. The recommended quorum's 95% Wilson interval reaches 16.1%, and its upper-bound cost is not lower than the single model's observed-batch cost. The recommendation is consequently justified by the observed batch and the stated high cost of customer-facing errors, but it is not a statistical guarantee. In production, retain the quorum, deterministic checks, abstention path, logging and human review.
