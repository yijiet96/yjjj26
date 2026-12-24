"""How long would a live test need, and what losses are normal? Same questions as plan.py, for the Nasdaq fixed-level rule with the .5 ADR stop (net of 2bp), week-block resampling of 2020-2025.07 trades."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
from fixed import *
t=frun(nq(),ks=.5); x=t[t.d>='2020-01-01'].copy(); x['net']=x.g-2e-4; m,sd=x.net.mean(),x.net.std(); print('mean bp',round(1e4*m,2),'sd bp',round(1e4*sd,1),'trades needed for t=2',round((2*sd/m)**2),'= years',round((2*sd/m)**2/(len(x)/((x.d.max()-x.d.min()).days/365.25)),1)); s=x.net.sort_values(); print('without best 1%',round(1e4*s.iloc[:-max(1,len(s)//100)].mean(),2),'without best 5%',round(1e4*s.iloc[:-len(s)//20].mean(),2),'median',round(1e4*s.median(),2))
wk=((x.d-pd.Timestamp('2010-01-04')).dt.days//7).to_numpy(); G=[g.to_numpy() for _,g in x.net.groupby(wk)]; rng=np.random.default_rng(1)
def path(n):
    o=[]
    while len(o)<n: o+=list(G[rng.integers(len(G))])
    return np.array(o[:n])
for n in (30,60,130):
    Q=[path(n) for _ in range(4000)]; s=np.array([q.sum() for q in Q]); dd=np.array([(np.maximum.accumulate(np.r_[0,q.cumsum()])-np.r_[0,q.cumsum()]).max() for q in Q]); print(f'n={n}: total median {100*np.median(s):+.1f}%, 5% worst {100*np.percentile(s,5):+.1f}%, chance of a loss {np.mean(s<0):.2f}; max drawdown median {100*np.median(dd):.1f}%, 95% {100*np.percentile(dd,95):.1f}% = ${56178*np.percentile(dd,95):,.0f} per MNQ at 28,089')
y=x.assign(y=x.d.dt.year).groupby('y').net.agg(['size','sum','mean']); y['sum']=(100*y['sum']).round(1); y['mean']=(1e4*y['mean']).round(1); print(y.T.to_string()); a=t[t.d<'2020']; a=a.assign(net=a.g-2e-4,y=a.d.dt.year).groupby('y').net.agg(['size','sum','mean']); a['sum']=(100*a['sum']).round(1); a['mean']=(1e4*a['mean']).round(1); print(a.T.to_string())
mo=x.set_index('d').net.resample('ME').sum(); print('losing months',round((mo<0).mean(),2),'worst month %',round(100*mo.min(),1)); q=(x.net<0).astype(int).to_numpy(); r=b=0
for v in q: r=r+1 if v else 0; b=max(b,r)
print('longest losing streak',b); eq=x.groupby('d').net.sum().cumsum(); pk=eq.cummax(); last=eq.index[0]; L=0
for d_,e,p in zip(eq.index,eq,pk):
    if e>=p: last=d_
    L=max(L,(d_-last).days)
print('longest time below the old high, days',L)
