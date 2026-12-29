# What can disclosure titles tell us?

## Scope and provenance

This is a supplementary issuer-disclosure experiment. The original 16 LLM and dictionary observations belong to November and December 2026. Neither the original DeepSeek news coefficient nor the original dictionary coefficient can be estimated on the January 2023 to October 2026 factor window. No scores were carried backward.

The Eastmoney announcement listing endpoint (https://np-anotice-stock.eastmoney.com/api/security/ann) returned 2,254 unique issuer and announcement ID pairs for the three tickers. For each ticker and calendar month, sort by notice date then ascending article ID and select the first available title. This produced 137 observations across 46 months. The public score sheet contains identifiers, links, dates and title hashes. No announcement body or raw headline text is distributed. The optional audit script requests the listings again. A revised archive may yield different results.

## Labels and reproducibility

The assistant assigned each selected title a single interpretive label without consulting the underlying announcement body. Positive (+1) covers ordinary buybacks, dividend distributions and pledge releases. Negative (-1) covers new pledges, pledge extensions, supplementary pledges and guarantees treated as risk exposures. Mixed pledge actions, routine administration, ambiguous announcements and restricted-share cancellations are neutral (0). These are subjective event-direction labels produced in one reading of the titles. They are not independent blinded ground truth, calibrated probabilities or calls to the original DeepSeek pipeline. Freeze labels for reproducibility. Reannotate independently before interpreting differences as evidence of method superiority.

A separate miniature dictionary uses Jieba 0.42.1 without HMM. The positive tokens correspond to buyback, dividend and incentive. The negative tokens correspond to pledge, guarantee and put-back. The script forces the six tokens into the tokenizer and clips the summed count to [-1, 1]. It differs from the original dictionary. A release of a pledge illustrates why token counts may miss context.

## Interpretation

Monthly returns overlap the notice month. Announcement timing, recurring buyback filings, issuer composition and one-title sampling can drive the association. The index volatility split uses the complete sample. There is no future-return test. Both label series are dominated by recurring event types. The larger change in fit after tail trimming makes the result sensitive to sample choice. No causal, trading or method-superiority claim is warranted.

## Reproduction

Run bash run_all.sh from the existing private project after installing requirements.txt. Reproduction of these regressions uses the archived scores. The independent source audit is optional. Keep original news data, platform screenshots and credentials outside version control. To extend the original news study, obtain a permitted same-period archive of dated financial articles with verified sources and stock mappings, apply the original scoring protocol and compare both methods on the same dates. Do not splice these disclosure scores into that archive.
