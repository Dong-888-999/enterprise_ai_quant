# Monthly regression estimates

US FF3 on Chinese stocks, exploratory cross-market specification

M1_history uses all matched stock months. M1_simple uses simple stock returns as a unit check. Other models use log returns minus simple RF, an approximation. Only M1_common is the reference for M2 and M3. The interaction splits monthly index volatility above its sample median. Scores are contemporaneous event-day means. No predictive interpretation.

Ticker-clustered t tests have very few independent clusters. Treat p-values as descriptive. Shared monthly shocks are not handled by ticker clustering. No causal or trading-performance claim.

| Model | Status | Term | Coefficient | Cluster SE | p-value | R2 | Delta R2 | N | Months | Clusters |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| M1_history | Estimated | const | -0.019469 | 0.006231 | 0.088984 | 0.075411 | NA | 138 | 46 | 3 |
| M1_history | Estimated | MKT | 0.642374 | 0.317081 | 0.180024 | 0.075411 | NA | 138 | 46 | 3 |
| M1_history | Estimated | SMB | 0.573587 | 0.258273 | 0.156500 | 0.075411 | NA | 138 | 46 | 3 |
| M1_history | Estimated | HML | 0.169436 | 0.142580 | 0.356677 | 0.075411 | NA | 138 | 46 | 3 |
| M1_simple | Estimated | const | -0.012068 | 0.006489 | 0.204006 | 0.068841 | NA | 138 | 46 | 3 |
| M1_simple | Estimated | MKT | 0.663188 | 0.337914 | 0.188691 | 0.068841 | NA | 138 | 46 | 3 |
| M1_simple | Estimated | SMB | 0.548715 | 0.256828 | 0.166130 | 0.068841 | NA | 138 | 46 | 3 |
| M1_simple | Estimated | HML | 0.153046 | 0.115933 | 0.317629 | 0.068841 | NA | 138 | 46 | 3 |
| M1_common | No joint coverage | NA | NA | NA | NA | NA | NA | 0 | 0 | 0 |
| M2 | No joint coverage | NA | NA | NA | NA | NA | NA | 0 | 0 | 0 |
| M3 | No joint coverage | NA | NA | NA | NA | NA | NA | 0 | 0 | 0 |
| Interaction | No joint coverage | NA | NA | NA | NA | NA | NA | 0 | 0 | 0 |
