import pandas as pd,numpy as np
t=pd.read_parquet('/tmp/claude-0/s/888549861290/scratchpad/data/tx_daily_noise.parquet'); x=t[t.d>='2013-01-01'].copy(); x['net']=x.g-2e-4; sd=x.net.std(); m=x.net.mean(); print('2013+ net mean bp',round(1e4*m,2),'sd bp',round(1e4*sd,1),'trades for t=2:',round((2*sd/m)**2),'years at 135/yr',round((2*sd/m)**2/135,1)); r=x[x.d>='2020-01-01'].net; print('2020+ sd',round(1e4*r.std(),1)); z=x[x.d>='2026-01-01'].net; print('2026 sd bp',round(1e4*z.std(),1),'n',len(z),'mean',round(1e4*z.mean(),1))
rng=np.random.default_rng(1); wk=((x.d-pd.Timestamp('2013-01-07')).dt.days//7).to_numpy(); G=[g.to_numpy() for _,g in x.net.groupby(wk)]
def path(n):
    o=[]; 
    while len(o)<n: o+=list(G[rng.integers(len(G))])
    return np.array(o[:n])
for n in (30,60,130):
    s=np.array([path(n).sum() for _ in range(4000)]); dd=np.array([(np.maximum.accumulate(np.r_[0,p.cumsum()])-np.r_[0,p.cumsum()]).max() for p in (path(n) for _ in range(4000))]); print(f'n={n}: total net % median {100*np.median(s):+.1f}, 5% worst {100*np.percentile(s,5):+.1f}, chance of loss {np.mean(s<0):.2f} | max drawdown median {100*np.median(dd):.1f}, 95% {100*np.percentile(dd,95):.1f} | in points at 37,400: 5% worst {374*100*np.percentile(s,5):.0f}, dd95 {374*100*np.percentile(dd,95):.0f}')
u=t[t.d>='2024-01-01']; p=u.dir*(u.ex-u.ent); print('2024-26 per trade pts mean',round(p.mean(),1),'sd',round(p.std()),'2026 mean',round(p[u.d>='2026-01-01'].mean(),1),'sd',round(p[u.d>='2026-01-01'].std()))
for c in (4.7,5.2,7.2): print('cost points',c,'bp at 37391',round(1e4*c/37391,2),'share of 4.5bp gross',round(1e4*c/37391/4.51,2))
