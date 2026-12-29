"""Pooled OLS with ticker-clustered errors, paired samples and rank checks."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm

root=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser()
p.add_argument("--china",action="store_true")
a=p.parse_args()
tag="ch3" if a.china else "ff3"
suffix="_ch3" if a.china else ""
d=pd.read_csv(root/"data/processed"/("panel_dataset_"+tag+".csv"),dtype={"ticker":str})
if set(d.factor_set)!={tag} or d.duplicated(["ticker","date"]).any():
    raise ValueError("Check panel keys and specification")
dest=root/"reports"
dest.mkdir(exist_ok=True)
factors=["MKT","SMB","VMG" if a.china else "HML"]
scores=["sentiment_llm","sentiment_jieba"]
history=d.replace([np.inf,-np.inf],np.nan).dropna(subset=factors+["excess_return","ticker","date"])
common=history.dropna(subset=scores).copy()
rows=[]
def estimate(model,sample,cols,baseline=None,y="excess_return"):
    n=len(sample)
    g=sample.ticker.nunique()
    months=sample.date.nunique()
    meta=dict(model=model,n=n,months=months,clusters=g)
    X=sm.add_constant(sample[cols].astype(float),has_constant="add")
    if n<=X.shape[1] or g<2 or np.linalg.matrix_rank(X.values)<X.shape[1] or sample[y].nunique()<2:
        reason="No joint coverage" if not n else "Insufficient variation, rank, clusters or degrees of freedom"
        rows.append(dict(**meta,status=reason,term="NA",coef=None,cluster_se=None,p_value=None,r2=None,delta_r2=None))
        return None
    fit=sm.OLS(sample[y],X).fit(cov_type="cluster",cov_kwds={"groups":sample.ticker.to_numpy()},use_t=True)
    for term in X:
        rows.append(dict(**meta,status="Estimated",term=term,coef=fit.params[term],cluster_se=fit.bse[term],
            p_value=fit.pvalues[term],r2=fit.rsquared,delta_r2=fit.rsquared-baseline if baseline is not None else None))
    return fit.rsquared

estimate("M1_history",history,factors)
estimate("M1_simple",history,factors,y="simple_excess")
base=estimate("M1_common",common,factors)
for key,score in zip(["M2","M3"],scores):
    estimate(key,common,factors+[score],base)
v=common.dropna(subset=["market_vol"]).copy()
v["high_vol"]=(v.market_vol>v.drop_duplicates("date").market_vol.median()).astype(float)
v["llm_x_high"]=v.sentiment_llm*v.high_vol
estimate("Interaction",v,factors+[scores[0],"high_vol","llm_x_high"])
df=pd.DataFrame(rows)
df.to_csv(dest/("regression_results"+suffix+".csv"),index=False)
def fmt(x):
    return "NA" if pd.isna(x) else (f"{x:.6f}" if isinstance(x,float) else str(x))
market="Chinese CH-3 with VMG" if a.china else "US FF3 on Chinese stocks, exploratory cross-market specification"
lines=["# Monthly regression estimates","",market,"",
    "M1_history uses all matched stock months. M1_simple uses simple stock returns as a unit check. Other models use log returns minus simple RF, an approximation. Only M1_common is the reference for M2 and M3. The interaction splits monthly index volatility above its sample median. Scores are contemporaneous event-day means. No predictive interpretation.","",
    "Ticker-clustered t tests have very few independent clusters. Treat p-values as descriptive. Shared monthly shocks are not handled by ticker clustering. No causal or trading-performance claim.","",
    "| Model | Status | Term | Coefficient | Cluster SE | p-value | R2 | Delta R2 | N | Months | Clusters |",
    "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
for item in rows:
    lines.append("| "+" | ".join(fmt(item[k]) for k in "model status term coef cluster_se p_value r2 delta_r2 n months clusters".split())+" |")
(dest/("regression_table"+suffix+".md")).write_text("\n".join(lines)+"\n",encoding="utf-8")
print(df[["model","n","months","clusters","r2","status"]].drop_duplicates().to_string(index=False))
