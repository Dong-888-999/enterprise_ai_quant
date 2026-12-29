"""Normalize the two supplied CH-3 workbooks and validate the research windows."""
from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
raw = ROOT / "data/raw"
output = ROOT / "data/processed"
output.mkdir(exist_ok=True, parents=True)

def read_source(freq, date_col, rate_col, count):
    path = raw / f"CH3_factors_{freq}_202610.xlsx"
    df = pd.read_excel(path, engine="openpyxl").rename(
        columns={date_col:"date", rate_col:"RF", "mktrf":"MKT"})
    df = df[["date", "MKT", "SMB", "VMG", "RF"]].copy()
    df.date = pd.to_datetime(df.date.astype(str), format="%Y%m%d")
    if len(df)!=count or df.date.duplicated().any() or not df.date.is_monotonic_increasing:
        raise ValueError(f"Unexpected {freq} dates or vintage")
    if not np.isfinite(df.iloc[:,1:].to_numpy(dtype=float)).all() or df.RF.abs().max()>=0.01:
        raise ValueError("Check factor units and missing values")
    print(freq, len(df), df.date.min().date(), df.date.max().date())
    return df

m = read_source("monthly","mnthdt","rf_mon",322)
d = read_source("daily","date","rf_dly",6499)
expected = pd.period_range("2000-01","2026-10",freq="M")
if not m.date.dt.is_month_end.all() or not pd.PeriodIndex(m.date,freq="M").equals(expected):
    raise ValueError("Incomplete month-end dates")
prices = pd.read_csv(raw/"cn_daily_20221228_20261031.csv", parse_dates=["date"])
days = pd.DatetimeIndex(prices.date.unique()).sort_values()
if not days.equals(pd.DatetimeIndex(d.loc[d.date.between(days.min(),days.max()),"date"])):
    raise ValueError("Calendar mismatch")
print("Common daily dates:",len(days))
m.to_csv(raw/"ch3_monthly.csv", index=False)
d.to_csv(output/"ch3_daily.csv", index=False)
