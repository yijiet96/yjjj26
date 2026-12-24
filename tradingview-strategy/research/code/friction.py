"""Median ATR(14) as % of price by timeframe, most recent data available for each market."""
import sys, warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
from lib import *
out={}
def atrp(o,h,l,c): b=dict(o=o,h=h,l=l,c=c); return float(np.nanmedian(atr(b)[20:]/c[20:])*100)
for s in ('BTCUSDT','ETHUSDT'):
    d=load5m(s); d=d[d.t>=int(pd.Timestamp('2025-12-01',tz='UTC').timestamp())]
    for T in (5,15,60,240,1440): b=resample(d,T); out[(s+' 2025-12..2026-11',T)]=atrp(b['o'],b['h'],b['l'],b['c'])
    print(s,'last close',d.close.iloc[-1],'from',d.ts.iloc[0],'to',d.ts.iloc[-1])
def bars(x,key):
    g=x.groupby(key,sort=True).agg(o=('open','first'),h=('high','max'),l=('low','min'),c=('close','last')); return [g[k].to_numpy(float) for k in 'ohlc']
n=pd.read_parquet(f'{BASE}/pq/NQ_1m.parquet'); n=n[n.ts>='2024-07-25']; t=n.ts.astype('datetime64[ms, UTC]').astype('int64')//60000
et=n.ts.dt.tz_convert('America/New_York')
for T in (5,15,60,240): out[('NQ 24h 2024-07..2025-07',T)]=atrp(*bars(n,t//T))
rth=n[(et.dt.hour*60+et.dt.minute>=570)&(et.dt.hour<16)]; tr=t[rth.index]
for T in (5,15,60): out[('NQ day session only',T)]=atrp(*bars(rth,tr//T))
out[('NQ 24h 2024-07..2025-07',1440)]=atrp(*bars(n,(et+pd.Timedelta(hours=6)).dt.date))
x=pd.read_parquet(f'{BASE}/pq/TX_ticks_1m.parquet'); x=x[(x.c=='TX')]; 
# front contract: most traded expiry that calendar day
x['day']=(x.m-pd.Timedelta(hours=6)).dt.date; v=x.groupby(['day','exp']).volume.sum().reset_index().sort_values('volume').groupby('day').tail(1).set_index('day').exp; x=x[x.exp==x.day.map(v)]
m=x.m.astype('datetime64[ms]').astype('int64')//60000; mod=x.m.dt.hour*60+x.m.dt.minute; print('TX ticks',x.m.min(),x.m.max(),'days',x.day.nunique(),'last',x.close.iloc[-1])
for T in (5,15,60,240): out[('TX day+night 2026-11-11..12-23',T)]=atrp(*bars(x,m//T))
dd=x[(mod>=525)&(mod<=825)]; 
for T in (5,15,60): out[('TX day session only',T)]=atrp(*bars(dd,m[dd.index]//T))
q=pd.read_parquet(f'{BASE}/pq/TX_cont.parquet').tail(260); hh=np.fmax(q.h,q.nh); ll=np.fmin(q.l,q.nl); oo=q.no.fillna(q.o); out[('TX day+night 2026-11-11..12-23',1440)]=atrp(oo.to_numpy(),hh.to_numpy(),ll.to_numpy(),q.c.to_numpy())
T=pd.Series(out).unstack(); print(T.round(3).to_string())
# mean day-session range and 1-tick context for TX
r=dd.groupby(dd.m.dt.date).agg(h=('high','max'),l=('low','min')); print('TX day-session range median pts',(r.h-r.l).median())
