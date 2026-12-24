"""NQ / ES minute bars: check timezone, session shape, roll jumps, and cross-check against each other."""
import sys, os, glob
import pandas as pd, numpy as np
BASE=sys.argv[1]
d=pd.concat([pd.read_parquet(f) for f in sorted(glob.glob(os.path.join(BASE,'hf_nq','*.parquet')))],ignore_index=True)
d['ts']=pd.to_datetime(d.timestamp).dt.tz_localize('UTC'); dup=int(d.ts.duplicated().sum())
d=d.drop_duplicates('ts').sort_values('ts').reset_index(drop=True)
print('NQ rows',len(d),'dup',dup,d.ts.iloc[0],d.ts.iloc[-1])
et=d.ts.dt.tz_convert('America/New_York')
# time-of-day volume profile in ET should spike at 09:30 all year round if the stamps are true UTC
for m in (1,7):
    s=d[et.dt.month==m]; e=et[et.dt.month==m]
    p=s.groupby(e.dt.hour*60+e.dt.minute).volume.mean().sort_values(ascending=False).head(4)
    print('month',m,'top minutes ET',[(f"{int(k)//60:02d}:{int(k)%60:02d}",int(v)) for k,v in p.items()])
bad=((d.high<d[['open','close']].max(axis=1))|(d.low>d[['open','close']].min(axis=1))).sum(); print('bad OHLC',int(bad))
r=np.log(d.close).diff().abs(); big=d[r>0.02]; print('1m jumps >2%:',len(big)); print(big[['ts','close']].tail(12).to_string())
print('yearly rows', d.groupby(d.ts.dt.year).size().to_dict())
d[['ts','open','high','low','close','volume']].to_parquet(os.path.join(BASE,'pq','NQ_1m.parquet'))
e=pd.read_parquet(os.path.join(BASE,'hf_es','es_continuous_1m.parquet')).reset_index()
e=e.rename(columns={'datetime':'ts'}); print('ES rows',len(e),e.ts.iloc[0],e.ts.iloc[-1],'contracts',e.instrument_id.nunique())
ro=e[e.instrument_id!=e.instrument_id.shift()]; print(ro[['ts','instrument_id','open','close']].head(20).to_string())
e.to_parquet(os.path.join(BASE,'pq','ES_1m.parquet'))
m=d.merge(e[['ts','close']],on='ts',suffixes=('_nq','_es')); m=m[m.ts.dt.minute%30==0]
rr=np.log(m[['close_nq','close_es']]).diff().dropna(); print('NQ/ES 30m return corr',rr.corr().iloc[0,1])
