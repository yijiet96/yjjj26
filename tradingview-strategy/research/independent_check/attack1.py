import sys,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/verify3/recompute/')
from core import *
D=load_nq(); T=pd.read_pickle(OUT+'T_nq.pkl'); o,h,l,c=day_stats(D); days=pd.to_datetime(D['days']); yr=days.year.to_numpy()
# exclude last-minute entries to see whether that is the n difference
print('n if entries in the last session minute are dropped:',(T[(T.j<389)].day<'2020').sum(),(T[(T.j<389)].day>='2020').sum())
C=pd.DataFrame(D['close']).ffill(axis=1).to_numpy()
r2c=c[:,None]/C-1            # return from the close of minute j to the session close, every day
yy=np.unique(yr); dr={y:r2c[yr==y].mean(0) for y in yy}
T['y']=T.day.dt.year; T['drift']=[dr[y][j] for y,j in zip(T.y,T.j)]
P={'15-19':T.day<'2020','20-25':T.day>='2020','all':T.day>'1900'}; dP={'15-19':days<'2020','20-25':days>='2020','all':days>'1900'}
print('\n[A] direction vs drift (NQ minute)')
for k,m in P.items():
    t=T[m]; dd=dP[k]; oc=(c/o-1)[dd]
    print(line(oc,days[dd],lab=f'{k} buy every open, sell close'))
    print(line(t.rs[t.side>0],t.day[t.side>0],lab=f'{k} rule long  (stop)')); print(line(t.rs[t.side<0],t.day[t.side<0],lab=f'{k} rule short (stop)'))
    print(line(t.side*t.rn,t.day,lab=f'{k} always LONG from entry minute')); 
    print(line(t.rn-t.side*t.drift,t.day,lab=f'{k} no stop minus same-minute drift')); print(line(t.rs-t.side*t.drift,t.day,lab=f'{k} stop minus same-minute drift'))
    g=np.random.default_rng(3); a=t.rs.to_numpy();b=t.ropp.to_numpy(); act=a.mean()*1e4
    # random direction: flip per week-block to respect clustering, and per trade
    u,ix=np.unique(week_id(t.day),return_inverse=True)
    f1=g.random((10000,len(t)))<.5; m1=np.where(f1,a,b).mean(1)*1e4
    f2=(g.random((10000,len(u)))<.5)[:,ix]; m2=np.where(f2,a,b).mean(1)*1e4
    print(f'   random direction same moment, same stop: mean gross {m1.mean():+.2f} sd {m1.std():.2f}; actual gross {act:+.2f}; share of random draws >= actual: per trade {np.mean(m1>=act):.4f}, per week {np.mean(m2>=act):.4f}')
print('\n[B] few days')
for k,m in P.items():
    r=(T[m].rs-2e-4).sort_values(ascending=False).to_numpy()*1e4; n=len(r)
    f=lambda q:r[int(np.ceil(q*n)):].mean(); g_=lambda q:r[int(np.ceil(q*n)):n-int(np.ceil(q*n))].mean()
    print(k,'mean',round(r.mean(),2),'| drop best 1%',round(f(.01),2),'best 5%',round(f(.05),2),'| drop best AND worst 1%',round(g_(.01),2),'5%',round(g_(.05),2),'| median',round(np.median(r),2),'sd',round(r.std(),1),'| trades needed to remove to reach zero:',int(np.argmax(np.cumsum(r)>=r.sum()))+1,'of',n)
q=pd.read_pickle(OUT+'T_qqq.pkl'); F=q[q.day>='2025-08-01']; r=np.sort((F.rn-2e-4).to_numpy()*1e4)[::-1]; n=len(r)
print('fresh QQQ no stop mean',round(r.mean(),2),'drop best 1% (2)',round(r[2:].mean(),2),'drop best 5% (10)',round(r[10:].mean(),2),'drop both tails 1%',round(r[2:-2].mean(),2),'5%',round(r[10:-10].mean(),2),'median',round(np.median(r),2),'remove to zero:',int(np.argmax(np.cumsum(r)>=r.sum()))+1)
Fh=pd.read_pickle(OUT+'T_qqqh_good.pkl'); r=np.sort((Fh.rs-2e-4).to_numpy()*1e4)[::-1]; print('fresh QQQ hourly with stop mean',round(r.mean(),2),'drop best 1%',round(r[2:].mean(),2),'5%',round(r[10:].mean(),2),'both 5%',round(r[10:-10].mean(),2))
x=T.assign(net=(T.rs-2e-4)*1e4,nn=(T.rn-2e-4)*1e4).sort_values('net'); s=lambda z:[(str(a)[:10],int(b),int(j),round(v),round(w)) for a,b,j,v,w in zip(z.day,z.side,z.j,z.net,z.nn)]
print('best 8 (day,side,minute,net stop,net no stop)',s(x.tail(8)[::-1])); print('worst 6',s(x.head(6)))
b=(T.rs-2e-4)*1e4; w=T.y.isin([2018,2022]); print('2018+2022 mean',round(b[w].mean(),2),'n',w.sum(),'sum% ',round(b[w].sum()/100,1),'| all other years mean',round(b[~w].mean(),2),'n',(~w).sum(),'ci',boot(T.rs[~w]-2e-4,T.day[~w]).round(2))
z=T[T.day.isin(pd.to_datetime(['2025-04-07','2025-04-09']))]; print(z[['day','side','j','ep','rs','rn','stopped']].to_string())
b25=(T.rs-2e-4)[T.y==2025]*100; print('2025 sum',round(b25.sum(),2))
print('\n[F] stop size and band width on NQ (net 2bp): 15-19 / 20-25 / whole')
def two(t,col='rs'): a=t[t.day<'2020'];b=t[t.day>='2020']; return f'{1e4*(a[col]-2e-4).mean():+.2f} / {1e4*(b[col]-2e-4).mean():+.2f} / {1e4*(t[col]-2e-4).mean():+.2f}'
for k in (.25,.35,.5,.65,.75,1.0,1.5): print(' stop',k,two(simulate(D,stopk=k)))
print(' none',two(T,'rn'))
import core
base=core.levels
for m in (.5,.75,1.25,1.5,2.0):
    def lv(o,h,l,c,pc=None,k=14,m=m):
        pc,sig,rng,rp,_,_=base(o,h,l,c,pc,k); return pc,sig,rng,rp,np.maximum(o,pc)*(1+m*sig),np.minimum(o,pc)*(1-m*sig)
    core.levels=lv; t=core.simulate(D); print(' band x',m,'n',len(t),two(t),' no stop',two(t,'rn'))
core.levels=base
