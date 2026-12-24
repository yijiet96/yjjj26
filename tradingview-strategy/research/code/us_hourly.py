"""Ninth freeze: second source for the QQQ daily bars, and test C (hourly bars with the disaster stop)."""
import sys,json; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
from us_recent import *
def yh(f,intra):
    r=json.load(open(f))['chart']['result'][0]; q=r['indicators']['quote'][0]; t=pd.to_datetime(r['timestamp'],unit='s',utc=True).tz_convert('America/New_York').tz_localize(None); x=pd.DataFrame({k:q[k] for k in ('open','high','low','close','volume')},index=t).dropna(subset=['open','close']); return x if intra else x.set_index(x.index.normalize())
F=get('QQQ'); Y=yh(f'{R}/data/us_recent/y.json',False); j=F.join(Y,rsuffix='_y',how='inner').loc['2025-08-01':'2026-12-23']; print('days in both',len(j),'FinMind days',len(F.loc['2025-08-01':'2026-12-23'])); [print('  ',k,'max difference bp',round(1e4*(j[k]/j[k+'_y']-1).abs().max(),2),'days over 1bp',int(((j[k]/j[k+'_y']-1).abs()>1e-4).sum())) for k in ('open','high','low','close')]
x=Y.copy(); f2=F.copy(); f2.loc[x.index.intersection(f2.index),['open','high','low','close']]=x[['open','high','low','close']]; f2['pc']=f2.close.shift(1); show('QQQ daily, Yahoo bars',rule(f2,1.),*W[2])
H=yh(f'{R}/data/us_recent/h.json',True); H=H[(H.index.time>=pd.Timestamp('09:30').time())&(H.index.time<pd.Timestamp('16:00').time())]; H['d']=H.index.normalize(); print('hourly bars',len(H),H.index[0],H.index[-1],'bars per day',H.groupby('d').size().value_counts().to_dict())
s=(F.close/F.open-1).abs().rolling(14).mean().shift(1); adr=(F.high-F.low).rolling(14).mean().shift(1); U=np.maximum(F.open,F.pc)*(1+s); D=np.minimum(F.open,F.pc)*(1-s)
def run_h(first,pess,ks=.5):
    out=[]
    for d,g in H.groupby('d'):
        if d<pd.Timestamp('2025-08-01') or d>pd.Timestamp('2026-12-23') or d not in U.index or np.isnan(U[d]): continue
        o,h,l,c=[g[k].to_numpy() for k in ('open','high','low','close')]; n=len(c)
        for w in (1,-1):
            lv=U[d] if w==1 else D[d]; e=next((m for m in range(first,n) if (h[m]>=lv if w==1 else l[m]<=lv)),None)
            if e is None: continue
            ent=max(lv,o[e]) if w==1 else min(lv,o[e]); st=ent-w*ks*adr[d]; ex=c[-1]; why='close'
            for m in range(e,n):
                if m==e: hit=((l[m]<=st if w==1 else h[m]>=st) if pess else (c[m]<=st if w==1 else c[m]>=st))
                else: hit=l[m]<=st if w==1 else h[m]>=st
                if hit: ex=st if m==e else (min(st,o[m]) if w==1 else max(st,o[m])); why='stop'; break
            out.append((d,w,ent,ex,why))
    t=pd.DataFrame(out,columns=['d','dir','ent','ex','why']); t['g']=t.dir*(t.ex/t.ent-1); return t
for nm,a in (('stop .5, order in hour unknown: worst',(0,True)),('stop .5, order in hour unknown: best',(0,False)),('live after first hour, worst',(1,True)),('live after first hour, best',(1,False)),('no stop (check)',(0,False,1e9))):
    t=run_h(*a); print(nm,'stopped',round((t.why=='stop').mean(),2)); show('   QQQ hourly',t,*W[2])
