import sys; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code'); k=sys.argv[1]
from delay_core import *
if k=='TAIEX':
    from taiex import taiex; P=taiex()
else: P=nq() if k=='NQ' else load(k)
V={'check30 stop.5':run(P,ks=.5),'fixed live30 stop.5':drun(P,.5,30,0),'fixed live30 no stop':drun(P,0.,30,0),'fixed live1 stop.5':drun(P,.5,1,0)}
Y=pd.DataFrame({n:(1e4*t.groupby(t.d.dt.year).g.mean()).round(1) for n,t in V.items()}); N=pd.DataFrame({n+' n':t.groupby(t.d.dt.year).size() for n,t in V.items()}); print('==',k,'gross bp per trade by year'); print(pd.concat([Y,N.iloc[:,:2]],axis=1).T.to_string())
if k=='NQ':
    import json; from datetime import datetime,timezone; sys.path.insert(0,f'{R}/pinework')
    from ref_fixed import backtest
    for f in ('nq_a','nq_b'):
        T=pd.DataFrame(backtest(json.load(open(f'{R}/pinework/{f}.json')),'NQ',30,slip=0)); T['d']=pd.to_datetime(T.t0,unit='ms',utc=True).dt.tz_convert('America/New_York').dt.tz_localize(None).dt.normalize(); T['g']=T.w*(T.px/T.pe-1); m=V['fixed live30 stop.5'].copy(); m=m[(m.d>=T.d.min())&(m.d<=T.d.max())]
        j=T.merge(m,left_on=['d','w'],right_on=['d','dir'],suffixes=('_bar','_min')); j['df']=1e4*(j.g_bar-j.g_min)
        print(f,'30-min bars n',len(T),'gross',round(1e4*T.g.mean(),2),'| minute engine n',len(m),'gross',round(1e4*m.g.mean(),2),'| both',len(j),'mean diff',round(j.df.mean(),2),'bp, trades differing >5bp',int((j.df.abs()>5).sum()),'| only bars',len(T)-len(j),'only minutes',len(m)-len(j)); q=j[j.df.abs()>5]; print('   stop in entry bar (bars):',int((q.t0==q.t1).sum()),' sum of differences bp',round(j.df.sum()),' exits',q.why_bar.value_counts().to_dict())
