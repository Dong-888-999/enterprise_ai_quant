"""Hold the outcome and stock-month keys fixed across non-nested models."""
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm
root = Path(__file__).resolve().parents[1]
def load(tag):
    return pd.read_csv(root/"data/processed"/f"panel_dataset_{tag}.csv",dtype={"ticker":str}).set_index(["date","ticker"]).sort_index()
cn,us=load("ch3"),load("ff3")
if not cn.index.equals(us.index) or not cn.index.is_unique or not np.allclose(cn.log_return,us.log_return):
    raise ValueError("Expected identical stock-months and raw returns")
y=cn.simple_excess
lines=["# Factor benchmarks for three Chinese equities","",
       "January 2023 to October 2026. Both pooled OLS fits use the same 138 stock-months and the same dependent variable, simple CNY stock return less Chinese monthly RF. Only the regressors change. US factors are cross-market proxies.","",
       "| Regressors | N | R-squared |","|---|---:|---:|"]
for frame,v in [(cn,"VMG"),(us,"HML")]:
    result=sm.OLS(y,sm.add_constant(frame[["MKT","SMB",v]])).fit()
    lines.append(f"| {frame.factor_set.iloc[0].upper()} (MKT, SMB, {v}) | {len(y)} | {result.rsquared:.6f} |")
lines.extend(["","The models are non-nested. Fit differences do not measure the value of sentiment. The separate historical tables use each source's own RF. The monthly CH-3 workbook supplies the factors directly. Daily data are retained separately. Only three ticker clusters are available. Conventional p-values are exploratory. No out-of-sample or causal conclusion follows from these fits.","","The event sample begins after the historical period ends. Missing score estimates remain unavailable."])
text="\n".join(lines)+"\n"
(root/"reports/factor_comparison.md").write_text(text,encoding="utf-8")
print(text)
