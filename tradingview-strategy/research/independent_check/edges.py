import sys,json,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/verify3/recompute/')
from core import *
from tx_main import build,tx_trades
S='/tmp/claude-0/s/888549861290/scratchpad/data/'
D=load_nq(); T=pd.read_pickle(OUT+'T_nq.pkl'); Q=pd.read_pickle(OUT+'T_qqq.pkl'); F=Q[Q.day>='2025-08-01']; H=pd.read_pickle(OUT+'T_qqqh_good.pkl'); X=pd.read_pickle(OUT+'T_tx.pkl')
print('[1] interval edge of NQ 2020-25 with stop, last-minute entries dropped (n=752)')
t=T[(T.day>='2020')&(T.j<389)]; r=t.rs-2e-4; print(' mean',round(r.mean()*1e4,2),'low ends over 10 seeds',[round(boot(r,t.day,seed=s,B=10000)[0],2) for s in range(10)]); 
def bootb(r,day,k,B=20000,seed=1):
    w=(week_id(day).astype('datetime64[D]').astype(int)//7)//k; r=np.asarray(r)*1e4; u,ix=np.unique(w,return_inverse=True); s=np.bincount(ix,weights=r);n=np.bincount(ix); g=np.random.default_rng(seed); p=g.integers(0,len(u),(B,len(u))); return np.percentile(s[p].sum(1)/n[p].sum(1),[2.5,97.5]).round(2)
print(' blocks of 1/2/4/13 weeks',[bootb(r,t.day,k).tolist() for k in (1,2,4,13)]); r1=T[(T.day<'2020')&(T.j<389)]; print(' 2015-19 n=734 mean',round((r1.rs-2e-4).mean()*1e4,2),boot(r1.rs-2e-4,r1.day).round(2))
print(' fresh no stop blocks 1/2/4/8 weeks',[bootb(F.rn-2e-4,F.day,k).tolist() for k in (1,2,4,8)])
print('[2] roll / adjustment check: NQ close divided by QQQ close by year')
o,h,l,c=day_stats(D); q=pd.DataFrame(json.load(open(S+'us_recent/QQQ_daily.json'))['data']); q['day']=pd.to_datetime(q.date); n=pd.DataFrame({'day':pd.to_datetime(D['days']),'o':o,'c':c}).merge(q,on='day'); n['ratio']=n.c/n.Close; print(n.groupby(n.day.dt.year).ratio.agg(['min','max']).round(2).T.to_string())
n['g']=n.o/n.c.shift(1)-n.Open/n.Close.shift(1); j=n.g.abs()>.004; print(' days with overnight gap differing by >0.4% between NQ and QQQ:',j.sum(),[(str(a)[:10],round(b*1e4)) for a,b in zip(n.day[j],n.g[j])][:40])
bad=set(n.day[j]); b=T.day.isin(bad); print(' NQ with stop without those days',round(1e4*(T.rs[~b]-2e-4).mean(),2),'n dropped',b.sum())
print('[3] slippage stress on NQ minutes: fill at the WORST price of the touch minute')
O=[]; 
for a in T.itertuples():
    w=D['high'][a.i,a.j] if a.side>0 else D['low'][a.i,a.j]; C=D['close'][a.i,a.j]; O.append((a.side*(w/a.ep-1),a.side*(C/a.ep-1)))
O=np.array(O)*1e4; y=(T.day>='2020').to_numpy(); print(' worst-of-minute minus level (bp): mean 15-19',O[~y,0].mean().round(2),'20-25',O[y,0].mean().round(2),'median',np.median(O[:,0]).round(2),'| close-of-minute minus level mean',O[:,1].mean().round(2))
print(' net after 2bp AND worst-of-minute entry: 15-19',round((T.rs[~y]*1e4).mean()-2-O[~y,0].mean(),2),'20-25',round((T.rs[y]*1e4).mean()-2-O[y,0].mean(),2),'all',round((T.rs*1e4).mean()-2-O[:,0].mean(),2))
print('[4] fresh window pieces (QQQ no stop net 2bp)'); z=F.assign(q=F.day.dt.to_period('Q')).groupby('q').rn.agg(n='size',m=lambda r:1e4*(r-2e-4).mean()); print(z.round(1).T.to_string())
u=F[F.day<'2026-10-01']; print(line(u.rn,u.day,lab=' without 2026Q4')); hh=H[H.day<'2026-10-01']; print(line(hh.rs,hh.day,lab=' hourly with stop without 2026Q4'))
g=np.random.default_rng(4); s=np.where(g.random((20000,len(F)))<.5,1,-1); m=(s*F.rn.to_numpy()).mean(1); print(' random direction, fresh: share >= actual',np.mean(m>=F.rn.mean()),' TX 2015+:',end=' '); x=X[X.day>='2015']; s=np.where(g.random((10000,len(x)))<.5,1,-1); print(np.mean((s*x.gross.to_numpy()).mean(1)>=x.gross.mean()))
P34=Q[(Q.day>='2024-03-01')]; print(line(P34.rn,P34.day,lab=' last 34 months QQQ no stop')); v=Q[(Q.day>='2024-03-01')&(Q.day<'2025-08-01')]; print(line(v.rn,v.day,lab=' 17 months just before fresh')); vv=T[T.day>='2024-03-01']; print(line(vv.rs,vv.day,lab=' NQ with stop, same 17 months'))
print('[5] Taiwan extras'); k=X[X.day>='2013']; third=(k.day.dt.dayofweek==2)&(k.day.dt.day.between(15,21)); print(line(k.net[~third],k.day[~third],0,lab=' TX real cost without 3rd Wednesdays')); print(' TX cost 2026',round(k.costbp[k.day>='2026'].mean(),2))

def joint(a,ra,b,rb,B=20000,seed=9):
    wa,wb=week_id(a.day),week_id(b.day); u=np.unique(np.r_[wa,wb]); ia,ib=np.searchsorted(u,wa),np.searchsorted(u,wb)
    Sa=np.bincount(ia,weights=ra,minlength=len(u));Na=np.bincount(ia,minlength=len(u));Sb=np.bincount(ib,weights=rb,minlength=len(u));Nb=np.bincount(ib,minlength=len(u)); g=np.random.default_rng(seed); o=[]
    for _ in range(B//2000):
        p=g.integers(0,len(u),(2000,len(u))); o.append(Sa[p].sum(1)/Na[p].sum(1)-Sb[p].sum(1)/Nb[p].sum(1))
    return np.concatenate(o)*1e4
q5=Q[Q.day>='2015']; U=pd.concat([T[['day','rs']],H[['day','rs']]])
for lab,a,ra in (('QQQ no stop',q5,q5.rn),('Nasdaq with stop joined',U,U.rs)):
    for cq,ct in ((2,2),(1,2),(1.4,2),(.6,2)):
        d=joint(a,(ra-cq*1e-4).to_numpy(),x,(x.gross-ct*1e-4).to_numpy()); print(f' 2015-2026 {lab} {cq}bp vs TX {ct}bp: {1e4*ra.mean()-cq:+.2f} vs {1e4*x.gross.mean()-ct:+.2f} diff {1e4*(ra.mean()-x.gross.mean())-cq+ct:+.2f} [{np.percentile(d,2.5):+.2f},{np.percentile(d,97.5):+.2f}] P<=0 {np.mean(d<=0):.3f} se {d.std():.2f}')
fx=x[x.day>='2025-08-01']; d=joint(H,(H.rs-2e-4).to_numpy(),fx,(fx.gross-2e-4).to_numpy()); print(' fresh: hourly with stop vs TX 2bp diff',round(1e4*(H.rs.mean()-fx.gross.mean()),2),np.percentile(d,[2.5,97.5]).round(2),'P<=0',np.mean(d<=0).round(3))
