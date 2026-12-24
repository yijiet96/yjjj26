import sys; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
from beliefs import *
K=('NQ','JP225','HK33','DE30','510050','510300','510500','159915','588000','159845'); D={k:pd.read_parquet(f'{R}/data/bel_{k}.parquet') for k in K}
def sets(ks,a,z):
    o=[]
    for k in ks:
        t=D[k][(D[k].d>=a)&(D[k].d<z)].copy()
        if len(t)<100: continue
        t['g']=t.g/t.g.std(); o.append(t)   # scale each market to unit volatility so noisy markets do not dominate
    return pd.concat(o)
for gn,ks in (('all ten',K),('open futures-like: NQ+JP+HK+DE',K[:4]),('without NQ',K[1:])):
    for a,z in (('2015-01-01','2020-01-01'),('2020-01-01','2027-01-01')):
        t=sets(ks,a,z)
        for nm,q in (('volume first 30m',t.rv30>=1),('volume so far',t.rvc>=1),('daily trend',t.trend>0),('strong close',t['loc']>=.75)):
            lo,hi=diff(t,q); lo,hi=lo/1e4,hi/1e4; y,n=t.g[q].mean(),t.g[~q].mean(); print(f'{gn:32s} {a[:4]}+ {nm:17s} yes {y:+.3f}  no {n:+.3f}  diff {y-n:+.3f} sd [{lo:+.3f},{hi:+.3f}] {"*" if lo*hi>0 else ""}')
print('sign count of market-level differences (positive / cells)')
for nm,f in (('volume first 30m',lambda t:t.rv30>=1),('volume so far',lambda t:t.rvc>=1),('daily trend',lambda t:t.trend>0),('strong close',lambda t:t['loc']>=.75)):
    c={}
    for a,z in (('2015-01-01','2020-01-01'),('2020-01-01','2027-01-01')):
        s=[]
        for k in K:
            t=D[k][(D[k].d>=a)&(D[k].d<z)]
            if len(t)>=100: q=f(t); s.append(t.g[q].mean()>t.g[~q].mean())
        c[a[:4]]=f'{sum(s)}/{len(s)}'
    print(f'  {nm:17s}',c)
