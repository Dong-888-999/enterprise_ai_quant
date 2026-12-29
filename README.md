# Evaluating AI in finance

**When does a signal justify a decision?** This portfolio examines two separate questions. Does text explain variation in Chinese equity returns beyond market factors? How much analyst time would a credit review tool need to save to cover its cost?

[One-page overview](reports/project_one_pager.md) · [Equity benchmarks](reports/factor_comparison.md) · [Investment memo](AI_Product_Investment_Memo.md) · [Review requirements](reports/prd_feature_spec.md)

## Equity evidence

Three Chinese equities (300274, 300750 and 601012) contribute 46 months each from January 2023 through October 2026. Both benchmarks use monthly simple CNY stock returns less Chinese RF. US FF3 is a cross-market comparison.

| Question | Result | Interpretation |
|---|---|---|
| Which benchmark fits these 138 stock-months better? | CH-3 R² 0.2950, US FF3 R² 0.0688 | The same outcome and rows are held fixed. These are in-sample fits. |
| Do announcement labels add information? | On 137 rows, CH-3 R² 0.3030. Adding assistant labels increases R² by 0.0031 and the small dictionary by 0.0010. | Small changes, sensitive to trimming. Only three ticker clusters. |
| Do the original news scores improve the benchmark? | Zero overlapping months | The 16 scored stock-days fall in November and December 2026. The historical models end in October. |

![Incremental fit and sensitivity to trimming](figures/delta_r2.png)

The [supplementary study](reports/disclosure_design.md) uses one issuer announcement title per available stock-month. It cannot establish that DeepSeek outperforms a dictionary. See the [robustness checks](reports/robustness.md), [local rank analysis](reports/alpha_local_replication.md) and [platform record](reports/platform_record.md). The platform submission and local proxy are distinct exercises.

## Credit operations

A proposed shadow test compares ordinary and assisted review on closed cases. At 10,000 applications, CNY 120 per hour and 60% usable time, a two-minute saving covers CNY 24,000 of illustrative costs. At 40% reuse, three minutes are needed. Management must also check missed escalations. The simulator values capacity. It does not establish cash savings or authorize lending decisions.

[Funding brief](reports/executive_summary.md) · [Risk register](reports/risk_register.md) · [Build or buy](reports/build_vs_buy.md)

## Run the public demo

From the repository root, use a compatible Python environment (for example Python 3.11).

```bash
python -m pip install -r requirements.txt
python scripts/check_pilot.py
python -m streamlit run app/streamlit_app.py
```

The dashboard uses the included charts and editable assumptions. The checker reproduces the scenario math independently. No API key is required.

## Research reproduction

The public snapshot contains code, summary outputs and frozen disclosure labels. Raw market inputs, original news, credentials and private platform evidence are excluded. Full historical re-estimation requires local inputs. See [input requirements](reports/reproduction.md). Results are exploratory and specific to these three issuers.
