"""Fourth freeze: the unchanged noise-area rule on markets it was never tuned on. arg1 = market."""
import sys,glob,warnings; warnings.filterwarnings('ignore')
import numpy as np, pandas as pd
R='/tmp/claude-0/s/888549861290/scratchpad'
SES={'JP225':('Asia/Tokyo',[(540,900)]),'HK33':('Asia/Hong_Kong',[(570,720),(780,960)]),'DE30':('Europe/Berlin',[(540,1050)]),'CN':(None,[(570,690),(780,900)])}
def grid(d,ses):
    """day x minute matrices; minute index = trading minutes only; needs >=85% of the minutes present"""
    cols=[m for a,b in ses for m in range(a,b)]; d=d[d['mod'].isin(cols)]
    pv=lambda c:d.pivot_table(index='td',columns='mod',values=c,aggfunc='last').reindex(columns=cols)
    O,H,L,C,V=[pv(c) for c in ('open','high','low','close','volume')]; g=(C.notna().mean(axis=1)>.85)&C.iloc[:,:5].notna().any(axis=1)&C.iloc[:,-5:].notna().any(axis=1)
    O,H,L,C,V=[x[g] for x in (O,H,L,C,V)]; C=C.ffill(axis=1).bfill(axis=1); O=O.fillna(C); H=H.fillna(C); L=L.fillna(C); V=V.fillna(0)
    return O.index,*[x.to_numpy(float) for x in (O,H,L,C,V)]
def load(k):
    if k in ('JP225','HK33','DE30'):
        d=pd.concat([pd.read_parquet(f) for f in sorted(glob.glob(f'{R}/data/oanda/{k}/*.parquet'))]).drop_duplicates('time').sort_values('time'); tz,ses=SES[k]
        t=pd.to_datetime(d.time,unit='s',utc=True).dt.tz_convert(tz).dt.tz_localize(None); d['td']=t.dt.normalize(); d['mod']=t.dt.hour*60+t.dt.minute; return grid(d,ses)
    d=pd.read_parquet(f'{R}/data/cn_etf/{k}.parquet'); t=pd.to_datetime(d.timestamp); d['td']=t.dt.normalize(); m=t.dt.hour*60+t.dt.minute
    # bars are labelled by their END minute (09:30 = auction, 09:31..11:30, 13:01..15:00; 13:00 kept if present) -> start minute
    d['mod']=np.where(m==570,570,m-1); d=d.sort_values('timestamp'); a=d.groupby(['td','mod'],as_index=False).agg(open=('open','first'),high=('high','max'),low=('low','min'),close=('close','last'),volume=('volume','sum')); return grid(a,SES['CN'][1])
def noise(P,look=14,mult=1.0,trail='vwap',step=30,delay=0,off=0):
    idx,o,h,l,c,v=P; n,M=c.shape; pc=np.r_[np.nan,c[:-1,-1]]; mv=np.abs(c/o[:,[0]]-1); cs=np.cumsum(np.vstack([np.zeros(M),mv]),0); sg=np.full_like(mv,np.nan); sg[look:]=(cs[look:n]-cs[:n-look])/look
    tp=(h+l+c)/3; w=v if trail=='vwap' else np.ones_like(v); vw=np.cumsum(tp*w,1)/np.maximum(np.cumsum(w,1),1e-9); out=[]
    for i in range(look+1,n):
        u0=max(o[i,0],pc[i]); l0=min(o[i,0],pc[i]); pos=0; ent=0.
        for m in range(step-1+off,M-1,step):
            px=c[i,m]; f=o[i,min(m+1+delay,M-1)]; ub=u0*(1+mult*sg[i,m]); lb=l0*(1-mult*sg[i,m]); hi=ub if trail=='none' else max(ub,vw[i,m]); lo=lb if trail=='none' else min(lb,vw[i,m])
            if pos==1 and px<hi: out.append((idx[i],1,ent,f)); pos=0
            elif pos==-1 and px>lo: out.append((idx[i],-1,ent,f)); pos=0
            if pos==0 and m<M-30:
                pos=1 if px>ub else -1 if px<lb else 0
                if pos: ent=f
        if pos: out.append((idx[i],pos,ent,c[i,-1]))
    t=pd.DataFrame(out,columns=['d','dir','ent','ex']); t['g']=t.dir*(t.ex/t.ent-1); return t
def boot(x,wk,B=2000):
    s=pd.DataFrame(dict(x=x.to_numpy(),w=np.asarray(wk))).groupby('w').x.agg(['sum','size']); K=len(s); m=np.random.default_rng(1).multinomial(K,np.ones(K)/K,size=B); b=(m@s['sum'].to_numpy())/(m@s['size'].to_numpy()); return np.percentile(b,[2.5,97.5])
def summ(nm,t,rt=2e-4,a=None,z=None):
    if a: t=t[(t.d>=a)&(t.d<z)]
    if len(t)<40: print(f'{nm:34s} n={len(t)} too few'); return
    net=t.g-rt; w=net>0; wk=(t.d-pd.Timestamp('2010-01-04')).dt.days//7; lo,hi=1e4*boot(net,wk); yrs=(t.d.max()-t.d.min()).days/365.25; day=net.groupby(t.d).sum().reindex(pd.bdate_range(t.d.min(),t.d.max())).fillna(0); eq=day.cumsum()
    print(f'{nm:34s} n={len(t):5d} /mo={len(t)/yrs/12:4.1f} win={w.mean():.2f} gross={1e4*t.g.mean():+5.1f}bp net={1e4*net.mean():+5.1f}bp [{lo:+.1f},{hi:+.1f}] PF={net[w].sum()/-net[~w].sum():.2f} annual={100*net.sum()/yrs:+5.1f}% maxDD={100*(eq.cummax()-eq).max():4.1f}% Sharpe={day.mean()/day.std()*252**.5:+.2f}')
if __name__=='__main__':
    k=sys.argv[1]; P=load(k); r=np.diff(np.log(P[4][:,-1])); print(f'== {k}: {len(P[0])} sessions {P[0][0].date()}..{P[0][-1].date()}, minutes/day {P[4].shape[1]}, median |open-close| {1e4*np.median(np.abs(P[4][:,-1]/P[1][:,0]-1)):.0f}bp, zero-volume minutes {100*(P[5]==0).mean():.1f}%, worst close-to-close {100*r.min():.1f}%/{100*r.max():.1f}%')
    t=noise(P); t['m']=k; t.to_parquet(f'{R}/data/repl_{k}.parquet')
    summ('2015-2019',t,2e-4,'2015-01-01','2020-01-01'); summ('2020-2026',t,2e-4,'2020-01-01','2027-01-01'); summ('all, long only',t[t.dir==1]); summ('all, short only',t[t.dir==-1])
    for nm,kw in (('no VWAP exit',dict(trail='none')),('time-average instead of VWAP',dict(trail='twap')),('5 min late',dict(delay=5)),('decide at :15/:45',dict(off=15)),('band x1.5',dict(mult=1.5))): summ('  all, '+nm,noise(P,**kw))
