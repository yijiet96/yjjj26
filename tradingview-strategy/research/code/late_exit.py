"""Exploratory: fixed-level NQ rule with later exits, so a person in Taiwan could close in the morning. RTH bars give the levels; 16:00-16:54 and 18:00-19:00 New York bars extend the path (nothing trades 17:00-18:00)."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
from v0_core import *
d=pd.read_parquet(f'{R}/data/pq/NQ_1m.parquet'); et=pd.to_datetime(d.ts,utc=True).dt.tz_convert('America/New_York'); d['td']=et.dt.tz_localize(None).dt.normalize(); d['mod']=et.dt.hour*60+et.dt.minute
P=grid(d,[(570,960)]); idx,o,h,l,c,v=P; n,M=c.shape; X=list(range(960,1015))+list(range(1080,1141)); e=d[d['mod'].isin(X)&d.td.isin(idx)]
pv={k:e.pivot_table(index='td',columns='mod',values=k,aggfunc='last').reindex(index=idx,columns=X) for k in ('open','high','low','close')}; seen=pv['close'].notna().to_numpy(); C=pd.concat([pd.DataFrame(c[:,-1],index=idx),pv['close']],axis=1).ffill(axis=1).iloc[:,1:].to_numpy(float); fil=lambda k:np.where(seen,pv[k].to_numpy(float),C); O2,H2,L2=fil('open'),fil('high'),fil('low')
o3,h3,l3,c3=[np.hstack(q) for q in ((o,O2),(h,H2),(l,L2),(c,C))]; r=lambda x,k=14:pd.Series(x).rolling(k).mean().shift(1).to_numpy(); s=r(np.abs(c[:,-1]/o[:,0]-1)); pc=np.r_[np.nan,c[:-1,-1]]; adr=r(h.max(1)-l.min(1)); U=np.maximum(o[:,0],pc)*(1+s); D=np.minimum(o[:,0],pc)*(1-s); wd=pd.DatetimeIndex(idx).weekday.to_numpy(); has19=seen[:,55:].sum(1)>30
print('days',n,'with 18:00-19:00 bars',int(has19.sum()),'by weekday',{int(k):int((has19&(wd==k)).sum()) for k in range(5)})
@njit(cache=False)
def go(o,h,l,c,U,D,adr,end,M,live,ks,first):
    n=o.shape[0]; out=np.empty((n*2+5,7)); k=0
    for i in range(first,n):
        if np.isnan(U[i]) or end[i]<0: continue
        for w in (1,-1):
            lv=U[i] if w==1 else D[i]; e=-1
            for m in range(live,M-1):
                if (w==1 and h[i,m]>=lv) or (w==-1 and l[i,m]<=lv): e=m; break
            if e<0: continue
            ent=max(lv,o[i,e]) if w==1 else min(lv,o[i,e]); st=ent-w*ks*adr[i]; ex=c[i,end[i]]; xm=end[i]; why=2
            for m in range(e,end[i]+1):
                hit=((w==1 and (c[i,m]<=st if m==e else l[i,m]<=st)) or (w==-1 and (c[i,m]>=st if m==e else h[i,m]>=st)))
                if hit: ex=(min(st,o[i,m]) if w==1 else max(st,o[i,m])) if m>e else st; xm=m; why=1; break
            out[k,0]=i; out[k,1]=w; out[k,2]=ent; out[k,3]=ex; out[k,4]=e; out[k,5]=xm; out[k,6]=why; k+=1
    return out[:k]
a16=np.full(n,M-1); a1654=np.full(n,M+54); a19=np.where(has19,M+55+60,M+54); a19x=np.where(has19,M+55+60,-1)
for nm,end in (('close 16:00 (rule)',a16),('exit 16:54',a1654),('exit 19:00, Fri 16:54',a19),('exit 19:00, no Fri trades',a19x),('close 16:00, no Fri trades',np.where(has19,M-1,-1))):
    q=go(o3,h3,l3,c3,U,D,adr,end.astype(np.int64),M,30,.5,15); t=pd.DataFrame(q,columns=['i','dir','ent','ex','em','xm','why']); t['d']=idx[t.i.astype(int)]; t['g']=t.dir*(t.ex/t.ent-1); [line(nm,t,2e-4,*w) for w in (A,Z)]
