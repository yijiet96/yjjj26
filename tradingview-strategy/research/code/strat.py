"""Swing-breakout family on 12 perpetuals. usage: strat.py design|holdout  (hold-out only after freeze)"""
import sys, os, itertools, numpy as np, pandas as pd
sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
from lib import *; from engine import run, COLS
from concurrent.futures import ProcessPoolExecutor
P={'design':('2021-01-01','2024-01-01'),'holdout':('2024-01-01','2026-12-01')}
FEE=0.0005; SLIP=0.0002
_c={}
def prep(sym,T,L,period):
    a,z=[int(pd.Timestamp(x,tz='UTC').timestamp()) for x in P[period]]
    d=load5m(sym); d=d[(d.t>=a-150*86400)&(d.t<z)]
    b=resample(d,T); A=atr(b); D=resample(d,1440); H=resample(d,T*4)
    s=swings(b['h'],b['l'],L,L); up,dn=breakouts(b['c'],s[0],s[2],s[4],s[5])
    hs=swings(H['h'],H['l'],L,L); hst=htf_align(b,H,dow_state(H['c'],*hs[:4]))
    Dt=htf_align(b,D,np.sign(D['c']-ema(D['c'],20)))
    slot=(b['t']%86400)//b['sec']; rv=b['v']/tod_mean(b['v'],slot,86400//b['sec'],20)
    share=b['tb']/np.where(b['v']>0,b['v'],np.nan); ms=np.r_[np.nan,sma(np.nan_to_num(share,nan=.5),50)[:-1]]
    f=pd.read_parquet(f'{BASE}/pq/{sym}_funding.parquet'); ft=(f.ts.astype('datetime64[ms, UTC]').astype('int64')//1000).to_numpy(); fr=f.rate.to_numpy()
    return dict(b=b,A=A,up=up,dn=dn,s=s,hst=hst,Dt=Dt,rv=rv,dl=share-ms,ft=ft,fr=fr,a=a,z=z,
                o=d.open.to_numpy(),h=d.high.to_numpy(),l=d.low.to_numpy(),c=d.close.to_numpy(),t=d.t.to_numpy())
def signals(p,cf):
    n=len(p['A']); up=p['up'].copy(); dn=p['dn'].copy(); rv=np.nan_to_num(p['rv'],nan=0)
    if cf.get('rv',0)>0: up&=rv>=cf['rv']; dn&=rv>=cf['rv']
    if cf.get('rvmax',0)>0: up&=rv<=cf['rvmax']; dn&=rv<=cf['rvmax']
    if cf.get('tf')=='ema': up&=p['Dt']>0; dn&=p['Dt']<0
    if cf.get('tf')=='dow': up&=p['hst']>=0; dn&=p['hst']<=0
    if cf.get('tf')=='dow+': up&=p['hst']>0; dn&=p['hst']<0
    if cf.get('dl')=='pos': up&=p['dl']>0; dn&=p['dl']<0
    return up.astype(np.int64)-dn.astype(np.int64)
def bt(p,cf):
    b=p['b']; sig=signals(p,cf); A=p['A']; n=len(A)
    if cf.get('stop')=='swing':
        sl=np.where(sig==1,b['c']-p['s'][2],np.where(sig==-1,p['s'][0]-b['c'],np.nan)); sl=np.clip(sl,1.0*A,4.0*A)
    else: sl=cf.get('stopk',2.0)*A
    ex=np.zeros(n,np.int64)
    if cf.get('exit')=='struct':
        ex=np.where(p['dn'],1,np.where(p['up'],-1,0)).astype(np.int64)
    r=run(p['o'],p['h'],p['l'],p['c'],p['t'],b['i1'],b['c'],A,sig,sl,float(cf.get('trail',0)),float(cf.get('tp',0)),int(cf.get('maxb',0)),ex,
          cf.get('fee',FEE),cf.get('slip',SLIP),p['ft'],p['fr'],p['a'],p['z'],cf.get('long',True),cf.get('short',True),False)
    r=pd.DataFrame(r,columns=COLS); rf=r.risk/r.entry
    r['R0']=(r.gross)/rf; r['Rc']=r.cost/rf; r['Rf']=r.fund/rf
    sl=cf.get('slip',SLIP); r['Rs']=2*sl/rf; r['Rg']=r.R0+r.Rs     # Rg = before fees, slippage and funding
    r['R']=r.R0-r.Rc-r.Rf; r['te']=p['t'][r.ei.astype(int)]; r['tx']=p['t'][r.xi.astype(int)]
    return r
def stats(tr,months,nsym):
    if len(tr)==0: return {}
    w=tr.R>0; g=tr.sort_values('tx'); eq=g.R.cumsum(); dd=(eq.cummax()-eq).max()
    wk=(tr.te//(7*86400)); s=tr.groupby(wk).R.agg(['sum','size']); rng=np.random.default_rng(1); K=len(s)
    m=rng.multinomial(K,np.ones(K)/K,size=1000); bs=(m@s['sum'].to_numpy())/(m@s['size'].to_numpy())
    return dict(n=len(tr),pm=len(tr)/months/nsym,win=w.mean(),Rg=tr.Rg.mean(),cost=(tr.Rs+tr.Rc).mean(),fund=tr.Rf.mean(),R=tr.R.mean(),lo=np.percentile(bs,2.5),hi=np.percentile(bs,97.5),
        PF=tr.R[w].sum()/-tr.R[~w].sum(),hold_h=((tr.tx-tr.te)/3600).median(),ddR=dd,totR=tr.R.sum(),L=tr.R[tr.dir==1].mean(),S=tr.R[tr.dir==-1].mean())
def job(a):
    sym,T,L,period,cfs=a; p=prep(sym,T,L,period); out=[]
    for name,cf in cfs:
        r=bt(p,cf); r['sym']=sym; r['cfg']=name; r['T']=T; out.append(r)
    return pd.concat(out,ignore_index=True)
def sweep(jobs):
    with ProcessPoolExecutor(4) as ex: return pd.concat(list(ex.map(job,jobs)),ignore_index=True)
def table(r,period):
    a,z=[pd.Timestamp(x) for x in P[period]]; mo=(z-a).days/30.44; ns=r.sym.nunique()
    t=pd.DataFrame({k:stats(g,mo,ns) for k,g in r.groupby(['T','cfg'],sort=False)}).T
    return t
