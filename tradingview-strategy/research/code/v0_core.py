"""v0 rule used by the Pine script: hold while price is outside the noise band at each 30-minute check, flat when back inside, flat at the close.
Filters (off by default): vwap side, cumulative volume vs 14-session average, daily EMA20 side, strong 30-minute close. Optional disaster stop in units of the 14-session average daily range, checked on the 1-minute path (stop price or worse open)."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
from repl import *
from numba import njit
def nq():
    d=pd.read_parquet(f'{R}/data/pq/NQ_1m.parquet'); et=pd.to_datetime(d.ts,utc=True).dt.tz_convert('America/New_York'); d['td']=et.dt.tz_localize(None).dt.normalize(); d['mod']=et.dt.hour*60+et.dt.minute; return grid(d,[(570,960)])
@njit(cache=True)
def put(q,k,a,b,cc,d,e,f,g):
    q[k,0]=a; q[k,1]=b; q[k,2]=cc; q[k,3]=d; q[k,4]=e; q[k,5]=f; q[k,6]=g
@njit(cache=True)
def core(o,h,l,c,u,lo,vw,rc,tr,adr,step,M,fv,fr,ft,fc,ks,first,side):
    n=o.shape[0]; out=np.empty((n*8,7)); k=0
    for i in range(first,n):
        pos=0; ent=0.; em=0; st=0.
        for m in range(step-1,M,step):
            if pos!=0 and ks>0:            # disaster stop over the last 30 one-minute bars
                a=max(em,m-step+1); hit=-1
                for j in range(a,m+1):
                    if (pos==1 and l[i,j]<=st) or (pos==-1 and h[i,j]>=st): hit=j; break
                if hit>=0:
                    px=min(st,o[i,hit]) if pos==1 else max(st,o[i,hit]); put(out,k,i,pos,ent,px,em,hit,1); k+=1; pos=0
            if m>=M-1: break
            p=c[i,m]; f=o[i,m+1]; U=max(u[i,m],vw[i,m]) if fv else u[i,m]; L=min(lo[i,m],vw[i,m]) if fv else lo[i,m]
            if pos==1 and p<U: put(out,k,i,1,ent,f,em,m+1,0); k+=1; pos=0
            elif pos==-1 and p>L: put(out,k,i,-1,ent,f,em,m+1,0); k+=1; pos=0
            if pos==0 and m<M-30:
                w=1 if p>U else -1 if p<L else 0
                if w!=0 and side!=0 and w!=side: w=0
                if w!=0 and fr and not rc[i,m]>=1.: w=0
                if w!=0 and ft and tr[i]*w<=0: w=0
                if w!=0 and fc:
                    H=h[i,m-step+1:m+1].max(); Q=l[i,m-step+1:m+1].min(); z=(p-Q)/max(H-Q,1e-9); z=z if w==1 else 1-z
                    if z<.75: w=0
                if w!=0: pos=w; ent=f; em=m+1; st=ent-w*ks*adr[i]
        if pos!=0: put(out,k,i,pos,ent,c[i,M-1],em,M-1,2); k+=1
    return out[:k]
def run(P,look=14,step=30,mult=1.,vwap=False,vol=False,trend=False,candle=False,ks=0.,side=0):
    idx,o,h,l,c,v=P; n,M=c.shape; roll=lambda x:np.vstack([np.full((look,)+x.shape[1:],np.nan),np.array((np.cumsum(np.vstack([np.zeros((1,)+x.shape[1:]),x]),0)[look:n]-np.cumsum(np.vstack([np.zeros((1,)+x.shape[1:]),x]),0)[:n-look])/look)])
    mv=np.abs(c/o[:,[0]]-1); sg=roll(mv); pc=np.r_[np.nan,c[:-1,-1]]; u=np.maximum(o[:,0],pc)[:,None]*(1+mult*sg); lo=np.minimum(o[:,0],pc)[:,None]*(1-mult*sg)
    cv=np.cumsum(v,1); vw=np.cumsum((h+l+c)/3*v,1)/np.maximum(cv,1e-9); rc=cv/np.maximum(roll(cv),1e-9); ema=pd.Series(c[:,-1]).ewm(span=20,adjust=False).mean().to_numpy(); tr=np.r_[0,np.sign(c[:-1,-1]-ema[:-1])]
    adr=roll((h.max(1)-l.min(1))[:,None])[:,0]; q=core(o,h,l,c,u,lo,vw,rc,tr,adr,step,M,vwap,vol,trend,candle,ks,look+1,side)
    t=pd.DataFrame(q,columns=['i','dir','ent','ex','em','xm','why']); t['d']=idx[t.i.astype(int)]; t['g']=t.dir*(t.ex/t.ent-1); t['adr']=adr[t.i.astype(int)]/t.ent; return t
def line(nm,t,cost,a,z):
    x=t[(t.d>=a)&(t.d<z)]; rt=2*cost/x.ent if cost>1e-3 else cost; net=x.g-rt; w=net>0; lo,hi=1e4*boot(net,(x.d-pd.Timestamp('2010-01-04')).dt.days//7); yrs=(x.d.max()-x.d.min()).days/365.25; day=net.groupby(x.d).sum().reindex(pd.bdate_range(x.d.min(),x.d.max())).fillna(0); eq=day.cumsum(); s=np.sign(net.to_numpy()); r=mx=0
    for q in s: r=r+1 if q<0 else 0; mx=max(mx,r)
    print(f'{nm:30s} {a[:4]}-{z[:4]} n={len(x):4d} /mo={len(x)/yrs/12:4.1f} win={w.mean():.2f} gross={1e4*x.g.mean():+5.2f} net={1e4*net.mean():+5.2f}bp [{lo:+.1f},{hi:+.1f}] PF={net[w].sum()/-net[~w].sum():.2f} ann={100*net.sum()/yrs:+5.1f}% DD={100*(eq.cummax()-eq).max():4.1f}% Sh={day.mean()/day.std()*252**.5:+.2f} worst={1e4*net.min():+.0f}bp maxLoseStreak={mx} hold={((x.xm-x.em).mean()):.0f}m stopped={100*(x.why==1).mean():.0f}%')
A=('2015-01-01','2020-01-01'); Z=('2020-01-01','2027-01-01')
if __name__=='__main__':
    P=nq(); V=[('BASE no VWAP',{}),('+VWAP side at entry',dict(vwap=True)),('+volume so far >= avg',dict(vol=True)),('+daily EMA20 trend',dict(trend=True)),('+strong 30m close',dict(candle=True)),('+trend+strong close',dict(trend=True,candle=True)),('long only',dict(side=1)),('short only',dict(side=-1))]+[(f'disaster stop {k} x ADR14',dict(ks=k)) for k in (.25,.5,.75,1.)]
    for nm,k in V:
        t=run(P,**k)
        for w in (A,Z): line(nm,t,1.0,*w)
