"""Build complete stock months and audit the overlap with event-day scores."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd

root = Path(__file__).resolve().parents[1]
raw, out = root / "data/raw", root / "data/processed"
src = root.parent / "fintech_empirical/data/processed"
p = argparse.ArgumentParser()
p.add_argument("--scored", type=Path, default=src/"panel_dataset_scored.csv")
p.add_argument("--base", type=Path, default=src/"panel_dataset_base.csv")
p.add_argument("--jieba", help="Verified dictionary score column")
p.add_argument("--history-only", action="store_true")
p.add_argument("--china", action="store_true", help="Use normalized Chinese CH-3 input")
a = p.parse_args()
out.mkdir(parents=True,exist_ok=True)
name = "ch3" if a.china else "ff3"
value = "VMG" if a.china else "HML"
def load(path):
    return pd.read_csv(path,dtype={"ticker":"string","Stock_ID":"string"})
d = load(raw/"cn_daily_20221228_20261031.csv")
d.date = pd.to_datetime(d.date)
d = d.sort_values(["ticker","date"])
if d.duplicated(["date","ticker"]).any() or not np.isfinite(d.adj_close).all() or (d.adj_close<=0).any():
    raise ValueError("Invalid daily keys or prices")
wide = d.pivot(index="date",columns="ticker",values="adj_close")
if wide.isna().any().any() or set(wide.columns)!={"300274","300750","601012","000001"}:
    raise ValueError("Incomplete shared trading calendar")
r = np.log(wide).diff().iloc[1:]
m = r.groupby(r.index.to_period("M")).sum().loc["2023-01":"2026-10"]
if len(m)!=46:
    raise ValueError("Incomplete snapshot")
market = m.pop("000001")
panel = m.reset_index().melt(id_vars="date",var_name="ticker",value_name="log_return")
panel["Market_Return"] = panel.date.map(market)
panel["market_vol"] = panel.date.map(r["000001"].groupby(r.index.to_period("M")).std())
panel.date = panel.date.dt.to_timestamp("M")
f = load(raw/"ch3_monthly.csv" if a.china else out/"ff3_monthly.csv")
f = f.rename(columns={"RF_MONTHLY":"RF"})[["date","MKT","SMB",value,"RF"]]
f.date = pd.to_datetime(f.date).dt.to_period("M").dt.to_timestamp("M")
if f.date.duplicated().any() or not np.isfinite(f.iloc[:,1:]).all().all() or (f.RF.abs()>=0.1).any():
    raise ValueError("Check dates, missing values and decimal factor units")
panel = panel.merge(f,on="date",how="left",validate="many_to_one")
panel["excess_return"] = panel.log_return-panel.RF
panel["simple_excess"] = np.expm1(panel.log_return)-panel.RF
panel["factor_set"] = name
def events(path):
    x=load(path).rename(columns={"Stock_ID":"ticker","Date":"date"})
    x["ticker"]=x.ticker.str.strip().str.zfill(6)
    x.date=pd.to_datetime(x.date,errors="raise").dt.normalize()
    if x[["ticker","date"]].isna().any().any() or x.duplicated(["ticker","date"]).any():
        raise ValueError("Missing or duplicate ticker-date keys in " + str(path))
    return x
if not a.history_only:
    b,s = events(a.base),events(a.scored)
    print("Scored columns:",s.columns.tolist())
    llm=next((c for c in ("sentiment_llm","llm_score") if c in s),None)
    j=a.jieba or next((c for c in ("sentiment_jieba","jieba_score","jieba_sentiment") if c in s),None)
    if not llm or (a.jieba and j not in s) or llm==j:
        raise ValueError("Check LLM and Jieba columns")
    keys=["ticker","date"]
    scores=s[keys].copy()
    scores["sentiment_llm"]=pd.to_numeric(s[llm],errors="raise")
    scores["sentiment_jieba"]=pd.to_numeric(s[j],errors="raise") if j else np.nan
    if j is None:
        print("REVIEW: Identify the dictionary field and rerun with --jieba COLUMN")
    z=b[keys].merge(scores,on=keys,how="outer",indicator=True,validate="one_to_one")
    print("Base and scored key matches:", z._merge.value_counts().to_dict())
    z=z[z._merge=="both"].copy()
    z.date=z.date.dt.to_period("M").dt.to_timestamp("M")
    z=z.groupby(keys,as_index=False).agg(sentiment_llm=("sentiment_llm","mean"),
        sentiment_jieba=("sentiment_jieba","mean"),event_days=("date","size"))
    z["in_history"]=z.date.isin(panel.date)
    z["in_factors"]=z.date.isin(f.date)
    z.to_csv(out/("event_months_"+name+".csv"),index=False)
    print("Event stock-months:",len(z),"Matched to factors:",int(z.in_factors.sum()))
    panel=panel.merge(z.drop(columns=["in_history","in_factors"]),on=keys,how="left",validate="one_to_one")
else:
    panel["sentiment_llm"]=np.nan
    panel["sentiment_jieba"]=np.nan
panel.to_csv(out/("panel_dataset_"+name+".csv"),index=False)
print("Stock-months:",len(panel),"Factor matches:",int(panel.MKT.notna().sum()),"Distinct months:",panel.date.nunique())
