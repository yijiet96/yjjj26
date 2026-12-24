# own code: turn NQ 1-minute bars into (day x minute) matrices of the 09:30-16:00 New York session
import pandas as pd, numpy as np
S='/tmp/claude-0/s/888549861290/scratchpad/data/'
OUT='/tmp/claude-0/s/888549861290/scratchpad/verify3/recompute/'
d=pd.read_parquet(S+'pq/NQ_1m.parquet')
loc=d.ts.dt.tz_convert('America/New_York')
mins=(loc.dt.hour*60+loc.dt.minute).to_numpy()
day=loc.dt.tz_localize(None).dt.normalize().to_numpy().astype('datetime64[D]')
# timestamp convention check: average volume around the open and the close, separately summer / winter
v=d.volume.to_numpy()
mon=loc.dt.month.to_numpy()
for nm,mask in (('Jan-Feb',(mon<=2)),('Jun-Aug',(mon>=6)&(mon<=8))):
    print(nm,'mean volume by NY minute:',{f'{m//60:02d}:{m%60:02d}':int(v[(mins==m)&mask].mean()) for m in (568,569,570,571,572,958,959,960,961,1019,1020)})
sel=(mins>=570)&(mins<960)
x=d[sel]; dd=day[sel]; mm=mins[sel]-570
days,di=np.unique(dd,return_inverse=True)
M={k:np.full((len(days),390),np.nan) for k in ('open','high','low','close','volume')}
for k in M: M[k][di,mm]=x[k].to_numpy()
cnt=np.isfinite(M['open']).sum(1)
print('days with any RTH minute',len(days),'first',days[0],'last',days[-1])
print('count distribution of minutes/day: ',np.unique(np.digitize(cnt,[1,100,200,215,331.5,380,389,390]),return_counts=True))
bad=days[cnt<0.85*390]
print('dropped days',len(bad)); print([f'{a}:{c}' for a,c in zip(bad.astype(str),cnt[cnt<0.85*390])])
print('has first minute?',np.isfinite(M['open'][:,0]).mean(),' last minute 15:59?',np.isfinite(M['open'][:,389]).mean())
np.savez(OUT+'nq_rth.npz',days=days,cnt=cnt,**M)
# calendar gaps: weekdays in the range with no RTH data at all
wd=pd.bdate_range(days[0],days[-1]).values.astype('datetime64[D]')
miss=np.setdiff1d(wd,days); print('weekdays with no session',len(miss)); print(miss.astype(str).tolist())
# OHLC sanity
print('high<low',(M['high']<M['low']).sum(),'open outside',((M['open']>M['high'])|(M['open']<M['low'])).sum())
# big overnight jumps, look for roll gaps: compare 24h continuity: last trade before 17:00 vs first after 18:00
