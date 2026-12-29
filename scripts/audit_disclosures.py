"""Optional online audit of the title sample and the small Jieba comparator."""
import hashlib
import json
import urllib.request
from pathlib import Path
import pandas as pd
import jieba

root=Path(__file__).resolve().parents[1]
frozen=pd.read_csv(root/'reports/disclosure_scores.csv',dtype={'ticker':str})
lex=dict(zip(['\u56de\u8d2d','\u5206\u7ea2','\u6fc0\u52b1','\u8d28\u62bc','\u62c5\u4fdd','\u56de\u552e'],[1,1,1,-1,-1,-1]))
for w in lex:
    jieba.add_word(w,100000)
rows=[]
for s in frozen.ticker.unique():
    for i in range(1,101):
        url=f'https://np-anotice-stock.eastmoney.com/api/security/ann?sr=-1&page_size=100&page_index={i}&ann_type=A&stock_list={s}&begin_time=2023-01-01&end_time=2026-10-31'
        with urllib.request.urlopen(url,timeout=40) as response:
            data=json.load(response)['data']
        for a in data['list']:
            if any(c['stock_code']==s for c in a['codes']):
                rows.append((s,a['notice_date'][:10],a['art_code'],a['title']))
        if i*100>=data['total_hits']:
            break
x=pd.DataFrame(rows,columns=['ticker','notice','id','title']).drop_duplicates(['ticker','id']).sort_values(['ticker','notice','id'])
print('Unique issuer records:',len(x))
x=x.assign(month=x.notice.str[:7]).drop_duplicates(['ticker','month']).copy()
x['sha256']=x.title.map(lambda t:hashlib.sha256(t.encode()).hexdigest())
x['dictionary']=[max(-1,min(1,sum(lex.get(t,0) for t in jieba.cut(s,HMM=False)))) for s in x.title]
keys=['ticker','month','notice','id','sha256','dictionary']
if not x[keys].reset_index(drop=True).equals(frozen[keys]):
    raise SystemExit('Source or dictionary output changed. Original scores preserved.')
print('All selected IDs, dates, title hashes and dictionary scores match.')
