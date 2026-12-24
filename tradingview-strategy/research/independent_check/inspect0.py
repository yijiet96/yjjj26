import pandas as pd, json, numpy as np
S='/tmp/claude-0/s/888549861290/scratchpad/data/'
d=pd.read_parquet(S+'pq/NQ_1m.parquet')
print(d.shape); print(d.dtypes); print(d.head(3)); print(d.tail(3))
print('dups',d.ts.duplicated().sum() if 'ts' in d else d.index.duplicated().sum())
q=json.load(open(S+'us_recent/QQQ_daily.json'))
print(q.keys() if isinstance(q,dict) else type(q))
x=q['data']
print(type(x), (list(x.keys())[:5] if isinstance(x,dict) else x[:2]))
if isinstance(x,dict):
    k=list(x.keys())[0]; print(k, str(x[k])[:300])
else:
    print(len(x), x[-2:])
print({k:(str(v)[:200]) for k,v in q.items() if k!='data'})
h=json.load(open(S+'us_recent/h.json'))
print(h.keys() if isinstance(h,dict) else (type(h),len(h)))
print(str(h)[:1500])
t=pd.read_parquet(S+'pq/TX_daily_all.parquet')
print(t.shape); print(t.dtypes); print(t.head(5).to_string()); print(t.tail(5).to_string())
