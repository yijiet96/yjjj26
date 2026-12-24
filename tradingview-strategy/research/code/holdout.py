import sys; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
from strat import *
pd.set_option('display.width',250)
b=dict(stopk=2.0)
C=[('no volume filter|t3',{**b,'trail':3.0}),('RVOL>=2|t3',{**b,'trail':3.0,'rv':2}),('RVOL>=2+EMA|t3 (PRIMARY)',{**b,'trail':3.0,'rv':2,'tf':'ema'}),('RVOL<1+EMA|t3',{**b,'trail':3.0,'rvmax':1.0,'tf':'ema'}),
   ('EMA only|t3',{**b,'trail':3.0,'tf':'ema'}),('RVOL>=2+EMA|t6',{**b,'trail':6.0,'rv':2,'tf':'ema'}),('EMA only|t6',{**b,'trail':6.0,'tf':'ema'})]
if __name__=='__main__':
    for per in ('design','holdout'):
        r=sweep([(s,T,5,per,C) for T in (15,60,120,240) for s in CRYPTO12]); r.to_parquet(f'{BASE}/final_{per}.parquet'); print('=====',per,P[per])
        print(table(r,per).round(3)[['n','pm','win','Rg','cost','fund','R','lo','hi','PF','hold_h','ddR','totR','L','S']].to_string())
