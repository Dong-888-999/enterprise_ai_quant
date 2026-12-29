"""Recompute the separate disclosure study from frozen, title-only labels."""
from pathlib import Path
import pandas as pd
import numpy as np
import statsmodels.api as sm

R=Path(__file__).resolve().parents[1]
out=R/'reports'
read=lambda p:pd.read_csv(p,dtype={'ticker':str})
x=read(R/'data/processed/panel_dataset_ch3.csv')
x['month']=x.date.str[:7]
scores=read(out/'disclosure_scores.csv')
d=x.merge(scores,on=['ticker','month'],validate='one_to_one')
if len(d)!=137 or d[['annotation','dictionary','simple_excess']].isna().any().any():
    raise ValueError("Expected the complete 137-row disclosure sample")
v=x.drop_duplicates('month').market_vol.median()
d['high']=(d.market_vol>v).astype(int)
d['interaction']=d.high*d.annotation
fac=['MKT','SMB','VMG']
rows=[]
def fit(sample,name,extra,reference=None):
    X=sm.add_constant(sample[fac+extra],has_constant='add')
    if np.linalg.matrix_rank(X)<X.shape[1]:
        raise ValueError(name+' is rank deficient')
    f=sm.OLS(sample.simple_excess,X).fit(cov_type='cluster',cov_kwds={'groups':sample.ticker.to_numpy()},use_t=True)
    for term in X:
        rows.append([name,len(X),term,f.params[term],f.bse[term],f.pvalues[term],f.rsquared,f.rsquared-reference if reference is not None else None])
    return f
lo,hi=d.log_return.quantile([.01,.99])
trim=d[d.log_return.between(lo,hi)]
for sample,prefix in [(d,'full'),(trim,'trim')]:
    ref=fit(sample,prefix+'_base',[]).rsquared
    for col in ['annotation','dictionary']:
        fit(sample,prefix+'_'+col,[col],ref)
f=fit(d,'regime',['annotation','high','interaction'])
res=pd.DataFrame(rows,columns=['model','n','term','coef','cluster_se','p_value','r2','delta_r2'])
res.to_csv(out/'disclosure_models.csv',index=False)
slopes=[]
for month,g in d.groupby('month'):
    for col in ['annotation','dictionary']:
        if len(g)==3 and g[col].nunique()>1:
            slope=sm.OLS(g.simple_excess,sm.add_constant(g[[col]])).fit().params[col]
            slopes.append([month,col,slope])
fm=pd.DataFrame(slopes,columns=['month','signal','slope'])
fm.to_csv(out/'monthly_slopes.csv',index=False)
def result(model,term):
    return res[(res.model==model)&(res.term==term)].iloc[0]
lines=['# Disclosure titles and monthly returns','','Supplementary study only. The original news regressions remain unidentified. The dependent variable is simple CNY stock return less Chinese RF. CH-3 controls enter every pooled model.','','| Sample | Signal | N | Coefficient | Cluster SE | p-value | R-squared | Change vs same-sample baseline |','|---|---|---:|---:|---:|---:|---:|---:|']
for key in ['full','trim']:
    for col in ['base','annotation','dictionary']:
        row=result(key+'_'+col,'const' if col=='base' else col)
        values='— | — | —' if col=='base' else f'{row.coef:.5f} | {row.cluster_se:.5f} | {row.p_value:.5f}'
        delta='—' if col=='base' else f'{row.delta_r2:.6f}'
        lines.append(f'| {key} | {col} | {row.n} | {values} | {row.r2:.6f} | {delta} |')
lines+=['',f'Trimming removes observations outside the pooled first and 99th percentiles of monthly log returns ({lo:.5f}, {hi:.5f}). This removes {len(d)-len(trim)} rows. Baselines are refit after trimming. Three ticker clusters make p-values exploratory. Common monthly shocks and issuer composition may confound estimates.','','## Monthly cross-sectional slopes','', 'Each eligible month fits a constant and one title score across three firms. Common factors have no cross-sectional variation. Months with fewer than three firms or constant scores are excluded. One residual degree of freedom per regression makes this a descriptive Fama-MacBeth exercise. No significance claim is made.','']
for col,g in fm.groupby('signal'):
    lines.append(f'- {col}: {len(g)} of 46 months, unweighted mean slope {g.slope.mean():.6f}.')
lines+=['','## Volatility interaction','',f'High volatility means monthly standard deviation of daily SSE Composite log returns above the 46-month median ({v:.6f}). The title slope is {f.params.annotation:.6f} below or at the cutoff and {f.params.annotation+f.params.interaction:.6f} above it. The estimated difference is {f.params.interaction:.6f} (exploratory p = {f.pvalues.interaction:.4f}). The cutoff uses the full sample. This is a contemporaneous comparison, with no prediction claim.']
(out/'robustness.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('\n'.join(lines))
