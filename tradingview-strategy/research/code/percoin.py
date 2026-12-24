import sys; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
from strat import *
pd.set_option('display.width',220)
A=pd.concat([pd.read_parquet(f'{BASE}/final_design.parquet').assign(per='2021-23'),pd.read_parquet(f'{BASE}/final_holdout.parquet').assign(per='2024-26')])
for T in (120,240):
    for c in ('RVOL>=2+EMA|t6','RVOL>=2|t3'):
        g=A[(A['T']==T)&(A.cfg==c)]; t=g.groupby(['sym','per']).R.agg(['size','mean','sum']).unstack(); print(f'\n{T}m {c}  net R by coin'); print(t.round(2).to_string())
        tot=g.groupby('per').R.sum(); print('total',tot.round(1).to_dict())
        # concentration: share of total profit from the best 5% of trades
        x=np.sort(g.R.to_numpy())[::-1]; k=max(1,int(.05*len(x))); print(f'   n={len(x)} mean={x.mean():.3f} median={np.median(x):.2f} best 5% of trades sum={x[:k].sum():.0f}R, rest={x[k:].sum():.0f}R; mean hold h={((g.tx-g.te)/3600).mean():.0f}; longest losing streak BTC={max(len(list(q)) for v,q in __import__("itertools").groupby((g[g.sym=="BTCUSDT"].sort_values("te").R>0)) if not v)}')
        yr=pd.to_datetime(g.te,unit='s').dt.year; print('   by year',g.groupby(yr).R.agg(['size','mean','sum']).round(2).to_dict('index'))
