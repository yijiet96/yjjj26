# own engine (numpy only). returns are fractions of the entry price, gross of cost
import numpy as np, pandas as pd
OUT='/tmp/claude-0/s/888549861290/scratchpad/verify3/recompute/'
def load_nq(minfrac=0.85):
    z=np.load(OUT+'nq_rth.npz'); ok=z['cnt']>=minfrac*390
    D={k:z[k][ok] for k in ('open','high','low','close','volume')}; D['days']=z['days'][ok]
    return D
def day_stats(D):
    O=D['open'];C=D['close'];n=len(O)
    f=np.isfinite(O)
    first=f.argmax(1); last=389-f[:,::-1].argmax(1)
    o=O[np.arange(n),first]; c=C[np.arange(n),last]
    h=np.nanmax(D['high'],1); l=np.nanmin(D['low'],1)
    return o,h,l,c
def prev_mean(x,k=14):
    s=pd.Series(x).rolling(k).mean().shift(1); return s.to_numpy()
def levels(o,h,l,c,pc=None,k=14):
    if pc is None: pc=np.r_[np.nan,c[:-1]]
    sig=prev_mean(np.abs(c/o-1),k); rng=prev_mean(h-l,k); rngp=prev_mean((h-l)/o,k)
    return pc,sig,rng,rngp,np.maximum(o,pc)*(1+sig),np.minimum(o,pc)*(1-sig)
def run_out(D,i,j0,side,ep,stop,close,entrybar_stop=False):
    """hold from entry (bar j0 of day i, price ep) to the close, with optional stop price. returns exit price, stopped flag"""
    if stop is None: return close,0
    L=D['low'][i];H=D['high'][i];O=D['open'][i]
    s=j0 if entrybar_stop else j0+1
    if side>0: hit=np.flatnonzero(L[s:]<=stop)
    else: hit=np.flatnonzero(H[s:]>=stop)
    if len(hit)==0: return close,0
    j=s+hit[0]
    if j==j0: return stop,1
    return (min(stop,O[j]) if side>0 else max(stop,O[j])),1
def simulate(D,k=14,stopk=0.5,delay=0,entrybar_stop=False,rng_mode='pts',pc=None):
    o,h,l,c=day_stats(D); pc,sig,rng,rngp,up,dn=levels(o,h,l,c,pc,k)
    rows=[]
    for i in range(len(o)):
        if not np.isfinite(sig[i]+pc[i]): continue
        H=D['high'][i];L=D['low'][i];O=D['open'][i];C=D['close'][i]
        for side,lev in ((1,up[i]),(-1,dn[i])):
            hit=np.flatnonzero(H>=lev) if side>0 else np.flatnonzero(L<=lev)
            if len(hit)==0: continue
            j=hit[0]
            ep=max(lev,O[j]) if side>0 else min(lev,O[j])
            if delay:   # act only at the open of a later bar
                jj=j+delay
                while jj<390 and not np.isfinite(O[jj]): jj+=1
                if jj>=390: continue
                j=jj; ep=O[j]
            R=rng[i] if rng_mode=='pts' else rngp[i]*ep
            sp=ep-side*stopk*R
            xs,st=run_out(D,i,j,side,ep,sp,c[i],entrybar_stop or delay>0)
            # opposite direction from the same moment, own stop on the other side
            xo,so=run_out(D,i,j,-side,ep,ep+side*stopk*R,c[i],entrybar_stop or delay>0)
            rows.append((i,D['days'][i],side,j,ep,side*(xs/ep-1),side*(c[i]/ep-1),-side*(xo/ep-1),st,o[i],pc[i],sig[i],R/ep,c[i]))
    T=pd.DataFrame(rows,columns='i day side j ep rs rn ropp stopped o pc sig R c'.split())
    T['day']=pd.to_datetime(T.day); return T
def week_id(day):
    d=pd.to_datetime(pd.Series(np.asarray(day))); return (d-pd.to_timedelta(d.dt.dayofweek,unit='D')).to_numpy()
def boot(r,day,B=20000,seed=1,q=(2.5,97.5),ret=False):
    """resample whole weeks (only weeks with trades), ratio mean, in bp"""
    r=np.asarray(r)*1e4; w=week_id(day); u,ix=np.unique(w,return_inverse=True)
    S=np.bincount(ix,weights=r); N=np.bincount(ix)
    g=np.random.default_rng(seed); out=np.empty(B)
    for a in range(0,B,2000):
        p=g.integers(0,len(u),(min(2000,B-a),len(u))); out[a:a+len(p)]=S[p].sum(1)/N[p].sum(1)
    if ret: return out
    return np.percentile(out,q)
def line(r,day,cost=2e-4,lab=''):
    r=np.asarray(r)-cost
    if len(r)==0: return lab+' n=0'
    lo,hi=boot(r,day); se=boot(r,day,ret=True,B=4000).std()
    return f'{lab:<34s} n={len(r):5d} net={r.mean()*1e4:+6.2f} [{lo:+6.2f},{hi:+6.2f}] t={r.mean()*1e4/se:+5.2f} win={np.mean(r>0)*100:4.1f}% sum={r.sum()*100:+6.1f}%'
