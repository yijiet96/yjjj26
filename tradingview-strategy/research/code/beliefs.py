import sys; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
import importlib.util
from repl import *
def nq():
    d=pd.read_parquet(f'{R}/data/pq/NQ_1m.parquet'); et=pd.to_datetime(d.ts,utc=True).dt.tz_convert('America/New_York'); d['td']=et.dt.tz_localize(None).dt.normalize(); d['mod']=et.dt.hour*60+et.dt.minute; return grid(d,[(570,960)])
def attrs(P,look=14,step=30):
    idx,o,h,l,c,v=P; n,M=c.shape; cv=np.cumsum(v,1); csum=np.cumsum(np.vstack([np.zeros(M),cv]),0); av=np.full_like(cv,np.nan); av[look:]=(csum[look:n]-csum[:n-look])/look; rc=cv/np.maximum(av,1e-9)
    ema=pd.Series(c[:,-1]).ewm(span=20,adjust=False).mean().to_numpy(); tr=np.r_[0,np.sign(c[:-1,-1]-ema[:-1])]; pc=np.r_[np.nan,c[:-1,-1]]
    mv=np.abs(c/o[:,[0]]-1); cs=np.cumsum(np.vstack([np.zeros(M),mv]),0); sg=np.full_like(mv,np.nan); sg[look:]=(cs[look:n]-cs[:n-look])/look
    tp=(h+l+c)/3; vw=np.cumsum(tp*v,1)/np.maximum(cv,1e-9); out=[]
    for i in range(max(look+1,25),n):
        u0=max(o[i,0],pc[i]); l0=min(o[i,0],pc[i]); pos=0
        for m in range(step-1,M-1,step):
            px=c[i,m]; f=o[i,m+1]; ub=u0*(1+sg[i,m]); lb=l0*(1-sg[i,m]); hi=max(ub,vw[i,m]); lo=min(lb,vw[i,m])
            if (pos==1 and px<hi) or (pos==-1 and px>lo): out.append((*ent,f)); pos=0
            if pos==0 and m<M-30:
                pos=1 if px>ub else -1 if px<lb else 0
                if pos:
                    a=m-step+1; H=h[i,a:m+1].max(); L=l[i,a:m+1].min(); loc=(px-L)/max(H-L,1e-9); ent=(idx[i],pos,f,rc[i,29],rc[i,m],tr[i]*pos,loc if pos==1 else 1-loc,m)
        if pos: out.append((*ent,c[i,-1]))
    t=pd.DataFrame(out,columns=['d','dir','ent','rv30','rvc','trend','loc','m','ex']); t['g']=t.dir*(t.ex/t.ent-1); return t
def diff(t,mask,B=2000):
    wk=((t.d-pd.Timestamp('2010-01-04')).dt.days//7).to_numpy(); W=pd.factorize(wk)[0]; K=W.max()+1; g=t.g.to_numpy(); q=mask.to_numpy(); s=lambda x:np.bincount(W,x,K); A=s(g*q),s(q*1.),s(g*~q),s(~q*1.); m=np.random.default_rng(2).multinomial(K,np.ones(K)/K,size=B); d=(m@A[0])/(m@A[1])-(m@A[2])/(m@A[3]); return 1e4*np.percentile(d,[2.5,97.5])
if __name__=='__main__':
    k=sys.argv[1]; P=nq() if k=='NQ' else load(k); t=attrs(P); t.to_parquet(f'{R}/data/bel_{k}.parquet')
    for a,z in (('2015-01-01','2020-01-01'),('2020-01-01','2027-01-01')):
        x=t[(t.d>=a)&(t.d<z)]
        if len(x)<100: continue
        for nm,q in (('volume first 30m >= avg',x.rv30>=1),('volume so far >= avg',x.rvc>=1),('with daily EMA20 trend',x.trend>0),('decision bar strong close',x['loc']>=.75)):
            lo,hi=diff(x,q); print(f'{k:7s}{a[:4]}+ {nm:27s} yes {1e4*x.g[q].mean():+6.1f}bp (n={q.sum():4d})  no {1e4*x.g[~q].mean():+6.1f}bp (n={(~q).sum():4d})  diff {1e4*(x.g[q].mean()-x.g[~q].mean()):+6.1f} [{lo:+.1f},{hi:+.1f}]')
