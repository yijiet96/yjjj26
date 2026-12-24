"""Nasdaq and Taiwan futures on the same terms: same years, same 2bp cost, no stop on either side; plus the combined Nasdaq number with the stop."""
import sys,io,contextlib; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
with contextlib.redirect_stdout(io.StringIO()):
    from us_hourly import *
    import tx_daily_noise as X
from fixed import nq,frun
rng=np.random.default_rng(11)
def boot(d,v,B=6000):
    g=pd.DataFrame({'w':pd.to_datetime(d).dt.to_period('W'),'v':v}).groupby('w').v.agg(['sum','size']).to_numpy(float); i=rng.integers(0,len(g),(B,len(g))); return g[i,0].sum(1)/g[i,1].sum(1)
def say(nm,t): b=boot(t.d,t.net); print(f'{nm:52s} n={len(t):5d} net={1e4*t.net.mean():+5.2f}bp [{1e4*np.percentile(b,2.5):+.1f},{1e4*np.percentile(b,97.5):+.1f}]'); return b
a=frun(nq(),ks=.5)[['d','g']]; a=a[pd.to_datetime(a.d)<='2025-07-25']; h=run_h(0,False)[['d','g']]; t=pd.concat([a,h]); t['d']=pd.to_datetime(t.d); t['net']=t.g-2e-4; say('Nasdaq with stop, 2015..2026-12, minute + hourly',t)
s=t.net.sort_values(ascending=False).to_numpy(); print('   trades to remove from the top until the total is zero:',int(np.argmax(np.cumsum(s)>=s.sum())+1),'of',len(s))
def prep(q): q=q[['d','g']].copy(); q['d']=pd.to_datetime(q.d); q['net']=q.g-2e-4; return q[(q.d>='2015-01-01')&(q.d<='2026-12-23')]
n0=prep(rule(F,1.)); x0=prep(X.rule(X.tx(),1.))
print('\nsame years, 2bp cost, no stop on either side')
for z,nm in (('2026-12-23','2015-01..2026-12'),('2025-07-31','2015-01..2025-07')):
    A_=n0[n0.d<=z]; B_=x0[x0.d<=z]; u=say(f'  Nasdaq (QQQ daily) {nm}',A_); v=say(f'  Taiwan futures     {nm}',B_); w=u-v; print(f'     difference {1e4*(A_.net.mean()-B_.net.mean()):+.2f}bp [{1e4*np.percentile(w,2.5):+.1f},{1e4*np.percentile(w,97.5):+.1f}]')
yn,yx,ys=[100*q.groupby(q.d.dt.year).net.sum() for q in (n0,x0,t)]; T=pd.DataFrame({'Nasdaq no stop':yn,'Nasdaq with stop':ys,'Taiwan no stop':yx}).round(1); print(T.T.to_string()); print('years Nasdaq ahead: no stop',int((yn>yx).sum()),'with stop',int((ys>yx).sum()),'of',len(yx))
D_=pd.concat([t.groupby('d').net.sum().rename('n'),x0.groupby('d').net.sum().rename('x')],axis=1).fillna(0); print('daily correlation Nasdaq (stop) / Taiwan %.2f, monthly %.2f'%(D_.n.corr(D_.x),D_.groupby(D_.index.to_period('M')).sum().corr().iloc[0,1]))
