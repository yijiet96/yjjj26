"""How concentrated is the newest-data result? Quarter by quarter, with and without the disaster stop (net of 2bp), plus the 17 months just before."""
import sys,io,contextlib; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
with contextlib.redirect_stdout(io.StringIO()):
    from us_hourly import *
from fixed import nq,frun
rng=np.random.default_rng(7)
def ci(t):
    k=pd.to_datetime(t.d).dt.to_period('W'); G=[g.to_numpy() for _,g in t.net.groupby(k)]; m=[np.concatenate([G[i] for i in rng.integers(0,len(G),len(G))]).mean() for _ in range(4000)]; return np.percentile(m,[2.5,97.5])
def say(nm,t):
    a,b=ci(t); print(f'{nm:46s} n={len(t):4d} net={1e4*t.net.mean():+6.1f}bp [{1e4*a:+.1f},{1e4*b:+.1f}] sum={100*t.net.sum():+.1f}%')
T={}
for nm,a in (('with .5 ADR stop (hourly, order in entry hour favourable)',(0,False)),('no stop',(0,False,1e9))):
    t=run_h(*a); t['net']=t.g-2e-4; t['q']=pd.to_datetime(t.d).dt.to_period('Q'); T[nm]=t; print('==',nm); say('all 2025-08-01..2026-12-23',t)
    print(pd.DataFrame({'n':t.groupby('q').size(),'net_bp':(1e4*t.groupby('q').net.mean()).round(1),'sum_pct':(100*t.groupby('q').net.sum()).round(1)}).T.to_string())
    say('without 2026 Q4',t[t.q!='2026Q4']); [say('  long' if w>0 else '  short',t[t.dir==w]) for w in (1,-1)]; s=t.net.sort_values(); print('   best 5 trades sum %.1f%% of a total of %.1f%%'%(100*s.tail(5).sum(),100*s.sum()))
t=frun(nq(),ks=.5).copy(); t['net']=t.g-2e-4; t['d']=pd.to_datetime(t.d); x=t[(t.d>='2024-03-01')&(t.d<='2025-07-25')]; print('== minute data, with stop'); say('17 months before: 2024-03-01..2025-07-25',x); y=t[(t.d>='2015')&(t.d<='2025-07-25')]; say('2015..2025-07',y); yr=y.d.dt.year; say('2015..2025-07 without 2018 and 2022',y[~yr.isin([2018,2022])]); print('share of all net profit from 2018 and 2022: %.0f%%'%(100*y[yr.isin([2018,2022])].net.sum()/y.net.sum()))
