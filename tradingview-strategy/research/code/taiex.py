"""Unchanged noise-band rule on the official TAIEX 5-second index (1-minute bars), 09:00-13:30. The 09:00:00 print is yesterday's close, so the open is the last value of the first minute."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
from v0_core import *
def taiex():
    X=[]; idx=[]
    for f in sorted(glob.glob(f'{R}/data/taiex/*.csv')):
        try: d=pd.read_csv(f,header=None,names=['m','o','h','l','c'])
        except pd.errors.EmptyDataError: continue
        k=d.m.str[:2].astype(int)*60+d.m.str[3:].astype(int); d.index=k
        if len(d)<255: print('short day',f[-14:-4],len(d)); continue
        g=d.reindex(range(540,811)); g['c']=g.c.ffill(); g.loc[540,['o','h','l']]=g.loc[540,'c']; g['o']=g.o.fillna(g.c); g['h']=g.h.fillna(g.c); g['l']=g.l.fillna(g.c)
        a=g[['o','h','l','c']].to_numpy(float); a[269,3]=a[270,3]; a[269,1]=max(a[269,1],a[270,1]); a[269,2]=min(a[269,2],a[270,2]); X.append(a[:270]); idx.append(pd.Timestamp(f[-14:-4]))
    X=np.array(X); return pd.DatetimeIndex(idx),X[:,:,0],X[:,:,1],X[:,:,2],X[:,:,3],np.ones(X.shape[:2])
def delayed(P,t,k):
    idx,o=P[0],P[1]; n=o.shape[1]; pos={d:i for i,d in enumerate(idx)}; i=[pos[d] for d in t.d]; e=o[i,np.minimum(t.em.astype(int)+k,n-1)]; x=np.where(t.why==2,t.ex,o[i,np.minimum(t.xm.astype(int)+k,n-1)]); return t.assign(ent=e,ex=x,g=t.dir*(x/e-1))
def rep(nm,t,rt=2e-4):
    net=t.g-rt; w=net>0; lo,hi=1e4*boot(net,(t.d-pd.Timestamp('2010-01-04')).dt.days//7); print(f'{nm:34s} n={len(t):4d} win={w.mean():.2f} gross={1e4*t.g.mean():+6.1f}bp net@{1e4*rt:.0f}bp={1e4*net.mean():+6.1f} [{lo:+.1f},{hi:+.1f}] PF={net[w].sum()/-net[~w].sum():.2f} total={100*net.sum():+.1f}% median={1e4*net.median():+.1f} best3={100*np.sort(net)[-3:].sum():+.1f}% worst={1e4*net.min():+.0f}bp')
if __name__=='__main__':
    P=taiex(); c=P[4]; print('sessions',len(P[0]),P[0][0].date(),P[0][-1].date(),'median |open-close| bp',round(1e4*np.median(np.abs(c[:,-1]/P[1][:,0]-1))),'median range bp',round(1e4*np.median((P[2].max(1)-P[3].min(1))/P[1][:,0])))
    b=run(P); rep('base (no stop)',b); rep('disaster stop 0.5',run(P,ks=.5)); [rep(f'fills {k} min late',delayed(P,b,k)) for k in (1,2,5)]
    rep('band x0.75',run(P,mult=.75)); rep('band x1.5',run(P,mult=1.5)); rep('look 7',run(P,look=7)); rep('look 28',run(P,look=28)); rep('trend filter',run(P,trend=True)); rep('strong close',run(P,candle=True)); rep('long',run(P,side=1)); rep('short',run(P,side=-1))
    q=b.assign(m=b.d.dt.to_period('Q')).groupby('m').g.agg(['size','mean']); q['mean']*=1e4; print(q.round(1).T.to_string())
