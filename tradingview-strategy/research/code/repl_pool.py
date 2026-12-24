"""Pool the replication results with week-block bootstrap across markets (same-week trades of all markets are resampled together), gross and net, plus volatility-scaled R units."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
from repl import *
D={k:pd.read_parquet(f'{R}/data/repl_{k}.parquet') for k in ('JP225','HK33','DE30','510050','510300','510500','159915','588000','159845')}
def pool(nm,ks,a,z,rt=2e-4):
    t=pd.concat([D[k] for k in ks]); t=t[(t.d>=a)&(t.d<z)]; wk=(t.d-pd.Timestamp('2010-01-04')).dt.days//7; g=boot(t.g,wk)*1e4; n=boot(t.g-rt,wk)*1e4
    print(f'{nm:42s} {a[:4]}-{z[:4]} n={len(t):6d} gross={1e4*t.g.mean():+5.1f}bp [{g[0]:+.1f},{g[1]:+.1f}]  net@2bp={1e4*(t.g-rt).mean():+5.1f}bp [{n[0]:+.1f},{n[1]:+.1f}]  break-even round trip={1e4*t.g.mean():.1f}bp')
for a,z in (('2015-01-01','2020-01-01'),('2020-01-01','2027-01-01')):
    pool('futures-like: Japan+HongKong+Germany',('JP225','HK33','DE30'),a,z); pool('Asia only: Japan+HongKong',('JP225','HK33'),a,z); pool('China large cap 50/300',('510050','510300'),a,z); pool('all nine',tuple(D),a,z)
print('-- per calendar year, net @2bp'); Y=pd.DataFrame({k:(D[k].assign(y=D[k].d.dt.year).groupby('y').g.mean()*1e4-2).round(1) for k in D}); print(Y.to_string())
P=load('JP225'); print('JP225 sessions per year',pd.Series(P[0].year).value_counts().sort_index().to_dict())
