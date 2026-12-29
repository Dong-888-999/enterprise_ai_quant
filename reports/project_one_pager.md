# Evaluating AI in finance
### Equity signals and credit review economics

**Decision question** · How much evidence should a team require before investing in an AI feature?

## Test the signal

I compared Chinese CH-3 and US FF3 factors on the same 138 stock-months across three Chinese equities. Holding the outcome fixed, CH-3 explained 29.50% of sample variation versus 6.88% for the US benchmark. The choice of benchmark materially changed the starting point.

The original 16 news observations fell outside the factor window. I kept that limitation visible and evaluated a separate set of 137 issuer announcement titles. Adding assistant-generated directional labels increased R² by 0.31 percentage points. A small Jieba dictionary added 0.10 points. Removing tail observations changed both estimates substantially. Three stock clusters limit inference.

One WorldQuant BRAIN submission provided a separate exercise in signal testing. A modified decay setting reduced annual turnover in every displayed year but failed a platform check.

## Test the business case

I designed a four-week shadow pilot for a credit review prototype. At 10,000 applications, the modeled cost is CNY 24,000. The break-even time rises from two to three minutes per case when reusable capacity falls from 60% to 40%.

**Recommendation** · Confirm staffing before funding a test. Require time savings above break-even and limit any increase in missed mandatory escalations to 0.5 percentage points, with no critical miss. No production rollout or realized savings are claimed.

[Methods](disclosure_design.md) · [Results](robustness.md) · [Investment memo](../AI_Product_Investment_Memo.md) · [Dashboard code](../app/streamlit_app.py)
