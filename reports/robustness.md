# Disclosure titles and monthly returns

Supplementary study only. The original news regressions remain unidentified. The dependent variable is simple CNY stock return less Chinese RF. CH-3 controls enter every pooled model.

| Sample | Signal | N | Coefficient | Cluster SE | p-value | R-squared | Change vs same-sample baseline |
|---|---|---:|---:|---:|---:|---:|---:|
| full | base | 137 | — | — | — | 0.303007 | — |
| full | annotation | 137 | 0.01116 | 0.01172 | 0.44152 | 0.306095 | 0.003088 |
| full | dictionary | 137 | 0.00577 | 0.01020 | 0.62876 | 0.304043 | 0.001036 |
| trim | base | 133 | — | — | — | 0.336794 | — |
| trim | annotation | 133 | 0.02572 | 0.01199 | 0.16521 | 0.360126 | 0.023332 |
| trim | dictionary | 133 | 0.01555 | 0.00529 | 0.09885 | 0.347580 | 0.010786 |

Trimming removes observations outside the pooled first and 99th percentiles of monthly log returns (-0.26475, 0.32181). This removes 4 rows. Baselines are refit after trimming. Three ticker clusters make p-values exploratory. Common monthly shocks and issuer composition may confound estimates.

## Monthly cross-sectional slopes

Each eligible month fits a constant and one title score across three firms. Common factors have no cross-sectional variation. Months with fewer than three firms or constant scores are excluded. One residual degree of freedom per regression makes this a descriptive Fama-MacBeth exercise. No significance claim is made.

- annotation: 36 of 46 months, unweighted mean slope 0.018093.
- dictionary: 37 of 46 months, unweighted mean slope 0.002365.

## Volatility interaction

High volatility means monthly standard deviation of daily SSE Composite log returns above the 46-month median (0.008029). The title slope is -0.009798 below or at the cutoff and 0.043754 above it. The estimated difference is 0.053552 (exploratory p = 0.4670). The cutoff uses the full sample. This is a contemporaneous comparison, with no prediction claim.
