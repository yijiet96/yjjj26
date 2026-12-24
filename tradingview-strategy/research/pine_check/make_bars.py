"""30-minute bars for the Pine check. NQ: all hours, labels = bar open (UTC ms). TX: all sessions built from the 30 days of official ticks."""
import pandas as pd,sys,json
R='/tmp/claude-0/s/888549861290/scratchpad'
def out(d,f): d.to_json(f,orient='records'); print(f,len(d),pd.to_datetime(d.openTime.iloc[[0,-1]],unit='ms').tolist())
def res(x,rule,off='0min'):
    a=x.resample(rule,origin='epoch',offset=off).agg(open=('open','first'),high=('high','max'),low=('low','min'),close=('close','last'),volume=('volume','sum')).dropna(subset=['open']); a['openTime']=a.index.as_unit('ms').astype('int64'); return a.reset_index(drop=True)
d=pd.read_parquet(f'{R}/data/pq/NQ_1m.parquet'); print(d.columns.tolist()); d.index=pd.to_datetime(d.ts,utc=True).dt.tz_localize(None); d=d.drop(columns=['ts']).sort_index(); d=d[~d.index.duplicated()]
for a,z,n in (('2019-10-01','2022-01-01','nq_a'),('2023-01-01','2025-07-26','nq_b')): out(res(d[a:z],'30min'),f'{R}/pinework/{n}.json')
out(res(d['2025-01-01':'2025-07-26'],'5min'),f'{R}/pinework/nq_5m.json')
t=pd.read_parquet(f'{R}/data/pq/TX_ticks_1m.parquet'); print(t.columns.tolist(),t.index.names); print(t.head(3).to_string()); print(t.tail(2).to_string())
