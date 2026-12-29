from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as dates
import pandas as pd
import numpy as np
import statsmodels.api as sm

R=Path(__file__).resolve().parents[1]
dest=R/'figures'
dest.mkdir(exist_ok=True)
navy,teal,orange='#153451','#00867D','#CC602F'
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#ADBCC8','text.color':navy,'axes.labelcolor':navy,'xtick.color':navy,'ytick.color':navy})
def plot(title,sub):
    fig,ax=plt.subplots(figsize=(9,5.1))
    fig.subplots_adjust(top=.77,bottom=.2,left=.12,right=.94)
    fig.text(.055,.90,title,fontsize=17,weight='bold')
    fig.text(.055,.83,sub,fontsize=10)
    ax.grid(axis='y',color='#DEE6EC',lw=.7)
    ax.set_axisbelow(True)
    ax.axhline(0,color='#92A4B1',lw=1)
    return ax
def save(file,foot):
    plt.gcf().text(.055,.045,foot,fontsize=9,color='#526C81')
    plt.savefig(dest/(file+'.png'),dpi=180)
    plt.close()
def panel(tag):
    return pd.read_csv(R/'data/processed'/('panel_dataset_'+tag+'.csv'),parse_dates=['date'])
c=panel('ch3').drop_duplicates('date').sort_values('date')
ax=plot('China factor returns over 46 months','CH-3  /  Cumulative sum of monthly returns, percentage points')
for col,color in zip(['MKT','SMB','VMG'],[navy,teal,orange]):
    ax.plot(c.date,c[col].cumsum()*100,label=col,color=color,lw=2)
ax.xaxis.set_major_locator(dates.MonthLocator(bymonth=[1,7]))
ax.xaxis.set_major_formatter(dates.DateFormatter('%b %y'))
ax.legend(frameon=False,ncol=3,fontsize=9)
save('cumulative_factors','Source: monthly CH-3 workbook. Additive factor returns do not represent compounded wealth.')
ax=plot('US value-factor exposure by stock','Separate monthly regressions  /  US FF3 regressors, CNY simple returns less Chinese RF')
slopes=[]
for ticker,g in panel('ff3').groupby('ticker'):
    y=np.expm1(g.log_return)-g.date.map(c.set_index('date').RF)
    slopes.append((str(ticker),sm.OLS(y,sm.add_constant(g[['MKT','SMB','HML']])).fit().params.HML))
def bars(ax,labels,values):
    obj=ax.bar(labels,values,width=.52,color=[teal if v>0 else orange for v in values])
    ax.bar_label(obj,fmt='%.3f',padding=4)
    ax.margins(y=.24)
bars(ax,*zip(*slopes))
save('hml_exposure','January 2023 to October 2026. HML is a US factor. China CH-3 uses VMG.')
r=pd.read_csv(R/'reports/disclosure_models.csv')
def get(m,t,k='coef'):
    return r.loc[(r.model==m)&(r.term==t),k].iloc[0]
ax=plot('Added fit changes after tail trimming','Disclosure titles only  /  Change in R-squared, percentage points')
for i,(s,label,color) in enumerate([('annotation','Assistant labels',navy),('dictionary','Jieba lexicon',teal)]):
    vals=[get(key+'_'+s,s,'delta_r2')*100 for key in ['full','trim']]
    bars1=ax.bar(np.arange(2)+(i-.5)*.32,vals,width=.31,label=label,color=color)
    ax.bar_label(bars1,fmt='%.3f',padding=4)
ax.set_xticks([0,1],['All 137 stock-months','133 after trimming'])
ax.margins(y=.23)
ax.legend(frameon=False,loc='upper left')
save('delta_r2','Each sample uses its own CH-3 baseline. No original news scores enter these estimates.')
ax=plot('Title-score slopes by market volatility','Disclosure study  /  Monthly excess return in percentage points per score unit')
b=get('regime','annotation')
bars(ax,['At or below median','Above median'],[100*b,100*(b+get('regime','interaction'))])
save('volatility_regime_coef','SSE Composite daily volatility, split at the sample median. Descriptive estimates with three ticker clusters.')
print('Four figures written.')
