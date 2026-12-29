# Monthly regression estimates

Chinese CH-3 with VMG

M1_history uses all matched stock months. M1_simple uses simple stock returns as a unit check. Other models use log returns minus simple RF, an approximation. Only M1_common is the reference for M2 and M3. The interaction splits monthly index volatility above its sample median. Scores are contemporaneous event-day means. No predictive interpretation.

Ticker-clustered t tests have very few independent clusters. Treat p-values as descriptive. Shared monthly shocks are not handled by ticker clustering. No causal or trading-performance claim.

| Model | Status | Term | Coefficient | Cluster SE | p-value | R2 | Delta R2 | N | Months | Clusters |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| M1_history | Estimated | const | -0.017154 | 0.010544 | 0.245301 | 0.300014 | NA | 138 | 46 | 3 |
| M1_history | Estimated | MKT | 1.407401 | 0.103856 | 0.005401 | 0.300014 | NA | 138 | 46 | 3 |
| M1_history | Estimated | SMB | -0.080419 | 0.450396 | 0.874739 | 0.300014 | NA | 138 | 46 | 3 |
| M1_history | Estimated | VMG | 0.211189 | 0.225397 | 0.447686 | 0.300014 | NA | 138 | 46 | 3 |
| M1_simple | Estimated | const | -0.010196 | 0.011494 | 0.468616 | 0.295020 | NA | 138 | 46 | 3 |
| M1_simple | Estimated | MKT | 1.490914 | 0.124794 | 0.006933 | 0.295020 | NA | 138 | 46 | 3 |
| M1_simple | Estimated | SMB | -0.088844 | 0.440482 | 0.858807 | 0.295020 | NA | 138 | 46 | 3 |
| M1_simple | Estimated | VMG | 0.273702 | 0.200286 | 0.305114 | 0.295020 | NA | 138 | 46 | 3 |
| M1_common | No joint coverage | NA | NA | NA | NA | NA | NA | 0 | 0 | 0 |
| M2 | No joint coverage | NA | NA | NA | NA | NA | NA | 0 | 0 | 0 |
| M3 | No joint coverage | NA | NA | NA | NA | NA | NA | 0 | 0 | 0 |
| Interaction | No joint coverage | NA | NA | NA | NA | NA | NA | 0 | 0 | 0 |
