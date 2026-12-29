"""Rebuild the frozen price input from Yahoo Finance chart responses."""
import json
import sys
import urllib.request
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw"
SYMBOLS = ["300274.SZ", "300750.SZ", "601012.SS", "000001.SS"]
target = RAW / "cn_daily_20221228_20261031.csv"
if target.exists() and "--refresh" not in sys.argv:
    print("Using the included snapshot:", target)
    sys.exit()
rows = []
for symbol in SYMBOLS:
    url = "https://query1.finance.yahoo.com/v8/finance/chart/" + symbol + "?range=5y&interval=1d"
    if "--cache" in sys.argv:
        raw = (RAW / symbol).read_bytes()
    else:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"}), timeout=25) as response:
            raw = response.read()
    item = json.loads(raw)["chart"]["result"][0]
    if item["meta"]["symbol"] != symbol or item["meta"]["currency"] != "CNY":
        raise ValueError(symbol)
    idx = item["indicators"]
    frame = pd.DataFrame(dict(date=pd.to_datetime(item["timestamp"], unit="s", utc=True).tz_convert("Asia/Shanghai").strftime("%Y-%m-%d"),
        ticker=symbol[:6], close=idx["quote"][0]["close"], adj_close=idx["adjclose"][0]["adjclose"], volume=idx["quote"][0]["volume"]))
    frame = frame[frame.date.between("2022-12-28", "2026-10-31")]
    if frame.date.duplicated().any() or frame.shape[0] < 900 or frame.adj_close.isna().any():
        raise ValueError("Check coverage: " + symbol)
    rows.append(frame)
RAW.mkdir(parents=True, exist_ok=True)
pd.concat(rows).to_csv(target, index=False)
print(target)
