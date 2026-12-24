import os, sys; os.environ['RBASE']='/tmp/claude-0/s/888549861290/scratchpad/data/reserve5m'
sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
from strat import *
R="DOTUSDT UNIUSDT ZILUSDT AAVEUSDT EGLDUSDT THETAUSDT TRXUSDT ETCUSDT COMPUSDT WAVESUSDT FILUSDT CRVUSDT".split()
pd.set_option('display.width',250); b=dict(stopk=2.0)
C=[(f'{n}|t{k}',{**b,**f,'trail':float(k)}) for k in (3,6) for n,f in (('no volume filter',{}),('RVOL>=2',{'rv':2}),('RVOL<1',{'rvmax':1.0}),('EMA only',{'tf':'ema'}),('RVOL>=2+EMA',{'rv':2,'tf':'ema'}),('RVOL<1+EMA',{'rvmax':1.0,'tf':'ema'}))]
if __name__=='__main__':
    for per in ('design','holdout'):
        r=sweep([(s,T,5,per,C) for T in (60,120,240) for s in R]); r=r[np.isfinite(r.R)]; r.to_parquet(f'{BASE}/reserve_{per}.parquet'); print('===== RESERVE COINS',P[per])
        print(table(r,per).round(3)[['n','pm','win','Rg','cost','fund','R','lo','hi','PF','hold_h','ddR','totR','L','S']].to_string())
