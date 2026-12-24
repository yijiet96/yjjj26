import sys; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/verify3/recompute/')
from core import *
D=load_nq(); T=simulate(D); T.to_pickle(OUT+'T_nq.pkl')
P={'2015-2019':(T.day<'2020-01-01'),'2020-01..2025-07-25':(T.day>='2020-01-01'),'all':T.day>'1900'}
print('valid days',len(D['days']),'trades',len(T))
for k,m in P.items():
    t=T[m]; print(line(t.rs,t.day,lab=k+' with stop')); print(line(t.rn,t.day,lab=k+' no stop'))
y=T.groupby(T.day.dt.year).rs.agg(n='size',s=lambda r:(r-2e-4).sum()*100,m=lambda r:(r-2e-4).mean()*1e4); y['nostop']=T.groupby(T.day.dt.year).rn.apply(lambda r:(r-2e-4).sum()*100)
print(y.round(2).T.to_string())
print('stopped share',T.stopped.mean().round(3),'both sides same day',(T.groupby('i').size()==2).sum(),'avg stop distance bp',(T.R*0.5*1e4).mean().round(1),'median entry minute',T.j.median(), 'entries in first 5 min',(T.j<5).mean().round(3))
# alternative readings
def show(lab,t):
    a=t[t.day<'2020-01-01'];b=t[t.day>='2020-01-01']
    print(f'{lab:<42s} 15-19 n={len(a)} {1e4*(a.rs-2e-4).mean():+.2f} | 20-25 n={len(b)} {1e4*(b.rs-2e-4).mean():+.2f} | 2025 {100*(b[b.day>="2025"].rs-2e-4).sum():+.1f}%')
show('base',T)
show('stop may hit inside the entry minute',simulate(D,entrybar_stop=True))
show('range as % of price',simulate(D,rng_mode='pct'))
show('act 1 minute later (open of next bar)',simulate(D,delay=1))
show('act 2 minutes later',simulate(D,delay=2))
show('act 5 minutes later',simulate(D,delay=5))
# previous close taken from the previous calendar session even if it was a half day
z=np.load(OUT+'nq_rth.npz'); A={k:z[k] for k in ('open','high','low','close')}; oa,ha,la,ca=day_stats(A); ok=z['cnt']>=0.85*390
pca=np.r_[np.nan,ca[:-1]][ok]
show('prev close incl. half days',simulate(D,pc=pca))
D2=load_nq(0.0); show('keep half days/holidays as sessions',simulate(D2))
for k in (10,20): show(f'lookback {k}',simulate(D,k=k))
