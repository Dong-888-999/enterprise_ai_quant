# Local alpha mapping and rank correlations

The platform record confirms one submitted candidate, A04. Its expression and complete settings are unavailable here. This independent reversal proxy illustrates the rank comparison method. It does not reproduce A04 positions or platform performance.

**Question.** Do favorable text scores tend to coincide with lower returns? A positive coefficient means higher text scores accompany a larger reversal proxy. A negative coefficient means higher scores accompany stronger returns.

| Sample | Score | Pairs | Spearman rho | Nominal p |
|---|---|---:|---:|---:|
| Disclosure month | annotation | 134 | -0.1061 | 0.2224 |
| Disclosure month | dictionary | 134 | -0.0451 | 0.6047 |
| News event day | llm_score | 16 | 0.2486 | 0.3532 |
| News event day | dict_score | 16 | 0.1024 | 0.7060 |

Original news sample covers 8 dates from 2026-11-02 through 2026-12-04. The proxy is minus the recorded same-day Return. The article may follow the price move.

The historical proxy is minus the previous calendar month's log return for the same stock. January 2023 lacks a preceding panel month. The disclosure labels and miniature dictionary are separate from the original DeepSeek and Jieba news scores. Frequencies and timing differ. Never concatenate the two samples.

Spearman correlations pool stock observations and assign average ranks to ties. The nominal two-sided p-values assume independent pairs. Repeated issuers, common dates, ties and small samples undermine inference. This measures association only. No subsequent return, trading profit or causal effect is estimated.
