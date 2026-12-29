"""Compare a transparent reversal proxy with two distinct text samples."""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"
parser = argparse.ArgumentParser()
parser.add_argument("--scored", type=Path, default=ROOT.parent / "fintech_empirical/data/processed/panel_dataset_scored.csv")
parser.add_argument("--require-news", action="store_true")
args = parser.parse_args()
rows = []

def summarize(source, data, score):
    z = data[["proxy", score]].dropna()
    if len(z) < 3 or z.nunique().min() < 2:
        raise ValueError("Insufficient variation in " + score)
    rho, p = spearmanr(z.proxy, z[score])
    rows.append(f"| {source} | {score} | {len(z)} | {rho:.4f} | {p:.4f} |")

panel = pd.read_csv(ROOT / "data/processed/panel_dataset_ch3.csv", dtype={"ticker": str})
panel["month"] = pd.to_datetime(panel.date).dt.to_period("M")
if panel.duplicated(["ticker", "month"]).any():
    raise ValueError("Duplicate stock-month")
panel["proxy"] = -panel.log_return
panel["month"] = panel.month + 1
scores = pd.read_csv(REPORTS / "disclosure_scores.csv", dtype={"ticker": str})
scores["month"] = pd.PeriodIndex(scores.month, freq="M")
history = scores.merge(panel[["ticker","month","proxy"]], validate="one_to_one")
for col in ["annotation", "dictionary"]:
    summarize("Disclosure month", history, col)

note = "Original stock-day file unavailable in this run. News correlations are pending."
if args.scored.is_file():
    news = pd.read_csv(args.scored, dtype={"Stock_ID": str},
                       usecols=["Stock_ID","Date","Return","llm_score","dict_score"])
    news["Date"] = pd.to_datetime(news.Date).dt.normalize()
    if news.duplicated(["Stock_ID","Date"]).any() or news.isna().any().any():
        raise ValueError("Check duplicate keys or missing observations")
    if set(news.Stock_ID) != {"300274","300750","601012"}:
        raise ValueError("Check stock universe")
    for col in ["Return","llm_score","dict_score"]:
        news[col] = pd.to_numeric(news[col], errors="raise")
        if not np.isfinite(news[col]).all():
            raise ValueError("Nonfinite measurement in " + col)
    news["proxy"] = -news.Return
    for col in ["llm_score","dict_score"]:
        summarize("News event day", news, col)
    note = (f"Original news sample covers {news.Date.nunique()} dates from "
            f"{news.Date.min():%Y-%m-%d} through {news.Date.max():%Y-%m-%d}. "
            "The proxy is minus the recorded same-day Return. The article may follow the price move.")
elif args.require_news:
    raise FileNotFoundError(args.scored)

report = """# Local alpha mapping and rank correlations

The platform record confirms one submitted candidate, A04. Its expression and complete settings are unavailable here. This independent reversal proxy illustrates the rank comparison method. It does not reproduce A04 positions or platform performance.

**Question.** Do favorable text scores tend to coincide with lower returns? A positive coefficient means higher text scores accompany a larger reversal proxy. A negative coefficient means higher scores accompany stronger returns.

| Sample | Score | Pairs | Spearman rho | Nominal p |
|---|---|---:|---:|---:|
""" + "\n".join(rows) + "\n\n" + note + """

The historical proxy is minus the previous calendar month's log return for the same stock. January 2023 lacks a preceding panel month. The disclosure labels and miniature dictionary are separate from the original DeepSeek and Jieba news scores. Frequencies and timing differ. Never concatenate the two samples.

Spearman correlations pool stock observations and assign average ranks to ties. The nominal two-sided p-values assume independent pairs. Repeated issuers, common dates, ties and small samples undermine inference. This measures association only. No subsequent return, trading profit or causal effect is estimated.
"""
print(report)
(REPORTS / "alpha_local_replication.md").write_text(report, encoding="utf-8")
