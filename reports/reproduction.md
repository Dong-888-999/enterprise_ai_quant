# Reproducing the research

The public demo runs without private inputs. For a full local rebuild, provide the following files from authorized sources.

| Relative path | Contents |
|---|---|
| data/raw/cn_daily_20221228_20261031.csv | Daily date, ticker, close, adj_close and volume for 300274, 300750, 601012 and index 000001 |
| data/raw/CH3_factors_daily_202610.xlsx and data/raw/CH3_factors_monthly_202610.xlsx | Original Chinese factor workbooks matching prepare_ch3.py |
| data/processed/ff3_monthly.csv | Monthly Kenneth French US factors as decimal date, MKT, SMB, HML and RF columns |
| ../fintech_empirical/data/processed/panel_dataset_base.csv | Private stock-day panel with Date and Stock_ID |
| ../fintech_empirical/data/processed/panel_dataset_scored.csv | Matching Date and Stock_ID with Return, llm_score and dict_score |

Use the frozen US monthly input before running the workflow. The fallback downloader belongs to the private workspace. For the US source see the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html). For the disclosure selection rules see [design](disclosure_design.md).

```bash
bash run_all.sh
python scripts/alpha_local_replication.py --require-news
python scripts/check_pilot.py
```

The rank script reads the scored event file directly. The same-day comparison avoids filling earlier months with later information. The previous-month proxy uses only the historical panel and frozen disclosure labels. Both are diagnostic. The original monthly sentiment coefficients remain unavailable.
