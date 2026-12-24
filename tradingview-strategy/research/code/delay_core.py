import sys; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
from fixed import *
@njit(cache=True)
def dcore(o,h,l,c,U,D,adr,first,M,ks,live,flat):
    n=o.shape[0]; out=np.empty((n*2+5,7)); k=0; E=M-flat
    for i in range(first,n):
        if np.isnan(U[i]): continue
        for w in (1,-1):
            lv=U[i] if w==1 else D[i]; e=-1
            for m in range(live,E):
                if (w==1 and h[i,m]>=lv) or (w==-1 and l[i,m]<=lv): e=m; break
            if e<0: continue
            ent=max(lv,o[i,e]) if w==1 else min(lv,o[i,e]); st=ent-w*ks*adr[i] if ks>0 else -1e18*w; ex=c[i,E-1]; xm=E-1; why=2
            for m in range(e,E):
                hit=((w==1 and (c[i,m]<=st if m==e else l[i,m]<=st)) or (w==-1 and (c[i,m]>=st if m==e else h[i,m]>=st)))
                if hit: ex=(min(st,o[i,m]) if w==1 else max(st,o[i,m])) if m>e else st; xm=m; why=1; break
            put(out,k,i,w,ent,ex,e,xm,why); k+=1
    return out[:k]
def drun(P,ks,live,flat,look=14,k=1.):
    idx,o,h,l,c,v=P; n,M=c.shape; r=lambda x:pd.Series(x).rolling(look).mean().shift(1).to_numpy(); s=r(np.abs(c[:,-1]/o[:,0]-1)); pc=np.r_[np.nan,c[:-1,-1]]; adr=r(h.max(1)-l.min(1))
    q=dcore(o,h,l,c,np.maximum(o[:,0],pc)*(1+k*s),np.minimum(o[:,0],pc)*(1-k*s),adr,look+1,M,ks,live,flat); t=pd.DataFrame(q,columns=['i','dir','ent','ex','em','xm','why']); t['d']=idx[t.i.astype(int)]; t['g']=t.dir*(t.ex/t.ent-1); return t.sort_values(['d','em']).reset_index(drop=True)
