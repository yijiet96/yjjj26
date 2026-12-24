import sys,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/verify3/recompute/')
from core import *
from math import erf,sqrt,log
T=pd.read_pickle(OUT+'T_nq.pkl'); Q=pd.read_pickle(OUT+'T_qqq.pkl'); Q=Q[Q.day>='2015']; X=pd.read_pickle(OUT+'T_tx.pkl'); X=X[X.day>='2015']; X2=pd.read_pickle(OUT+'T_tx_prev.pkl'); X2=X2[X2.day>='2015']; H=pd.read_pickle(OUT+'T_qqqh_good.pkl')
fresh=pd.Timestamp('2025-08-01')
print('[C] fresh window vs every other 17-month window')
def windows(t,col,last,months=17):
    r=[]; s=pd.Timestamp('2015-01-01')
    while s+pd.DateOffset(months=months)<=last:
        e=s+pd.DateOffset(months=months); m=(t.day>=s)&(t.day<e); r.append((s,1e4*(t[col][m]-2e-4).mean(),m.sum(),100*(t[col][m]-2e-4).sum())); s+=pd.DateOffset(months=1)
    return pd.DataFrame(r,columns='start mean n sum'.split())
f=1e4*(Q.rn[Q.day>=fresh]-2e-4).mean(); W=windows(Q,'rn',fresh)
print(f'QQQ no stop: {len(W)} windows before the fresh one; mean of windows {W["mean"].mean():+.2f} sd {W["mean"].std():.2f} min {W["mean"].min():+.2f} max {W["mean"].max():+.2f}; share negative {np.mean(W["mean"]<0):.2f}; windows >= fresh {f:+.2f}: {(W["mean"]>=f).sum()} -> starts {[str(x)[:7] for x in W.start[W["mean"]>=f]]}')
WN=windows(T,'rs',pd.Timestamp('2025-08-01')); fh=1e4*(H.rs-2e-4).mean()
print(f'NQ with stop: {len(WN)} windows mean {WN["mean"].mean():+.2f} sd {WN["mean"].std():.2f} min {WN["mean"].min():+.2f} max {WN["mean"].max():+.2f}; share negative {np.mean(WN["mean"]<0):.2f}; >= fresh hourly-with-stop {fh:+.2f}: {(WN["mean"]>=fh).sum()} ({np.mean(WN["mean"]>=fh):.2f})')
print('non-overlapping going back from 2025-08:',[(str((fresh-pd.DateOffset(months=17*k)))[:7],round(1e4*(Q.rn[(Q.day>=fresh-pd.DateOffset(months=17*k))&(Q.day<fresh-pd.DateOffset(months=17*(k-1)))]-2e-4).mean(),1)) for k in range(7,0,-1)])
b=Q[Q.day<fresh]; a=Q[Q.day>=fresh]; d=boot(a.rn,a.day,ret=True,seed=5)-boot(b.rn,b.day,ret=True,seed=6); print('fresh minus before (QQQ no stop):',round(1e4*(a.rn.mean()-b.rn.mean()),2),np.percentile(d,[2.5,97.5]).round(2),'share<=0',np.mean(d<=0).round(3))
print('\n[D/E] same period, same cost, no stop everywhere (daily data): Nasdaq=QQQ, Taiwan=TX')
def joint(a,ra,b,rb,B=20000,seed=9):
    wa,wb=week_id(a.day),week_id(b.day); u=np.unique(np.r_[wa,wb]); ia,ib=np.searchsorted(u,wa),np.searchsorted(u,wb)
    Sa=np.bincount(ia,weights=ra,minlength=len(u));Na=np.bincount(ia,minlength=len(u));Sb=np.bincount(ib,weights=rb,minlength=len(u));Nb=np.bincount(ib,minlength=len(u)); g=np.random.default_rng(seed); o=[]
    for _ in range(B//2000):
        p=g.integers(0,len(u),(2000,len(u))); o.append(Sa[p].sum(1)/Na[p].sum(1)-Sb[p].sum(1)/Nb[p].sum(1))
    return np.concatenate(o)*1e4
def cmp(lab,a,ra,b,rb):
    d=joint(a,ra,b,rb); print(f'{lab:<64s} NQ {1e4*ra.mean():+.2f} (n={len(ra)}) TX {1e4*rb.mean():+.2f} (n={len(rb)}) diff {1e4*(ra.mean()-rb.mean()):+.2f} [{np.percentile(d,2.5):+.2f},{np.percentile(d,97.5):+.2f}] P(diff<=0)={np.mean(d<=0):.3f}')
end=pd.Timestamp('2025-07-25')
for nm,x in (('TX today-volume',X),('TX yesterday-volume',X2)):
    for lo,hi,lab in (('2015-01-01','2027-01-01','2015-2026'),('2015-01-01','2025-07-26','2015-2025/07 (before fresh window)'),('2015-01-01','2020-01-01','2015-2019'),('2020-01-01','2025-07-26','2020-2025/07'),('2025-08-01','2027-01-01','fresh window')):
        q=Q[(Q.day>=lo)&(Q.day<hi)]; z=x[(x.day>=lo)&(x.day<hi)]; cmp(f'{nm} {lab} both 2bp',q,(q.rn-2e-4).to_numpy(),z,(z.gross-2e-4).to_numpy())
    cmp(f'{nm} 2015-2026 QQQ 2bp vs TX real cost',Q,(Q.rn-2e-4).to_numpy(),x,x.net.to_numpy())
    for k in (.6,1.0,1.4): cmp(f'{nm} 2015-2026 QQQ {k}bp vs TX real cost',Q,(Q.rn-k*1e-4).to_numpy(),x,x.net.to_numpy())
t0=X[X.day<='2025-07-25']
cmp('NQ minute WITH stop 2bp vs TX no stop 2bp 2015-2025/07',T,(T.rs-2e-4).to_numpy(),t0,(t0.gross-2e-4).to_numpy()); cmp('NQ minute NO stop 2bp vs TX no stop 2bp 2015-2025/07',T,(T.rn-2e-4).to_numpy(),t0,(t0.gross-2e-4).to_numpy())
cmp('NQ minute WITH stop 1bp vs TX real 2015-2025/07',T,(T.rs-1e-4).to_numpy(),t0,t0.net.to_numpy())
ya=Q.groupby(Q.day.dt.year).rn.mean()*1e4; yb=X.groupby(X.day.dt.year).gross.mean()*1e4; print('gross by year QQQ',ya.round(1).to_dict()); print('gross by year TX',yb.round(1).to_dict()); print('years Nasdaq better at equal cost',(ya>yb).sum(),'of',len(ya))
print('per-trade sd bp: QQQ',round(Q.rn.std()*1e4,1),'NQ stop',round(T.rs.std()*1e4,1),'TX',round(X.gross.std()*1e4,1),' mean/sd net2bp: QQQ',round((Q.rn-2e-4).mean()/Q.rn.std(),4),'NQ stop',round((T.rs-2e-4).mean()/T.rs.std(),4),'TX',round((X.gross-2e-4).mean()/X.gross.std(),4))
U=pd.concat([T[['day','rs']],H[['day','rs']]]); 
for k in (0,.6,1,1.4,2,3): print(line(U.rs,U.day,k*1e-4,lab=f'Nasdaq with stop joined 2015-2026 cost {k}bp'))
cu=(U.sort_values('day').rs-1e-4).cumsum(); cu=cu*100; dd=(cu-cu.cummax()); i=int(np.argmin(dd.to_numpy())); dts=U.sort_values('day').day.to_numpy(); pk=int(np.argmax(cu.to_numpy()[:i+1])); print('max drawdown of cumulative % at 1bp cost',round(dd.min(),1),'from',str(dts[pk])[:10],'to',str(dts[i])[:10],' total',round(cu.iloc[-1],1))
print('\n[G] how many tries')
def norm_p(t): return .5*(1-erf(t/sqrt(2)))
for lab,r,dy in (('fresh QQQ no stop',a.rn-2e-4,a.day),('fresh QQQ hourly with stop',H.rs-2e-4,H.day),('all QQQ no stop 2015-2026',Q.rn-2e-4,Q.day),('all Nasdaq with stop joined',U.rs-2e-4,U.day),('NQ stop 2020-25',T.rs[T.day>='2020']-2e-4,T.day[T.day>='2020'])):
    bs=boot(r,dy,ret=True,B=40000,seed=11); se=bs.std(); m=r.mean()*1e4; p=norm_p(m/se); pb=max(np.mean(bs-bs.mean()>=m),1/40000)
    N=lambda q,p=p:log(1-q)/log(1-p)
    print(f'{lab:<30s} mean {m:+.2f} se {se:.2f} t {m/se:.2f} one-sided p {p:.4f} (bootstrap {pb:.4f}) | tries giving 5%/20%/50% chance of one this good by luck: {N(.05):.1f} / {N(.2):.1f} / {N(.5):.1f}')
g=np.random.default_rng(2); se=boot(a.rn-2e-4,a.day,ret=True).std()
print('expected best of N worthless rules in a window this noisy (net bp):',{n:round(float(g.normal(0,se,(20000,n)).max(1).mean()),1) for n in (1,2,3,5,8,10,20,40)})
print('oc mean fresh window',end=' '); 
import json; q=pd.DataFrame(json.load(open('/tmp/claude-0/s/888549861290/scratchpad/data/us_recent/QQQ_daily.json'))['data']); q['day']=pd.to_datetime(q.date); q=q[q.day>=fresh]; print(line(q.Close/q.Open-1,q.day,lab='QQQ every day open->close long')); print(line(a.side*a.rn,a.day,lab='fresh: always long from entry level'))
