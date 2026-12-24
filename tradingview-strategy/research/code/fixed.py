import sys; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
from v0_core import *
@njit(cache=True)
def fcore(o,h,l,c,U,D,adr,first,M,ks,opp,cut):
    n=o.shape[0]; out=np.empty((n*2+5,7)); k=0
    for i in range(first,n):
        if np.isnan(U[i]): continue
        for w in (1,-1):
            lv=U[i] if w==1 else D[i]; e=-1
            for m in range(M-cut):
                if (w==1 and h[i,m]>=lv) or (w==-1 and l[i,m]<=lv): e=m; break
            if e<0: continue
            ent=max(lv,o[i,e]) if w==1 else min(lv,o[i,e]); st=-1e18*w; ex=c[i,M-1]; xm=M-1; why=2
            if ks>0: st=ent-w*ks*adr[i]
            if opp: st=D[i] if w==1 else U[i]
            for m in range(e,M):
                # same minute as the entry: only count the stop if the minute closes beyond it (order inside the minute is unknown)
                hit=((w==1 and (c[i,m]<=st if m==e else l[i,m]<=st)) or (w==-1 and (c[i,m]>=st if m==e else h[i,m]>=st)))
                if hit: ex=(min(st,o[i,m]) if w==1 else max(st,o[i,m])) if m>e else st; xm=m; why=1; break
            put(out,k,i,w,ent,ex,e,xm,why); k+=1
    return out[:k]
def frun(P,k=1.,ks=0.,opp=False,cut=1,look=14):
    idx,o,h,l,c,v=P; n,M=c.shape; r=lambda x:pd.Series(x).rolling(look).mean().shift(1).to_numpy(); s=r(np.abs(c[:,-1]/o[:,0]-1)); pc=np.r_[np.nan,c[:-1,-1]]; adr=r(h.max(1)-l.min(1))
    q=fcore(o,h,l,c,np.maximum(o[:,0],pc)*(1+k*s),np.minimum(o[:,0],pc)*(1-k*s),adr,look+1,M,ks,opp,cut); t=pd.DataFrame(q,columns=['i','dir','ent','ex','em','xm','why']); t['d']=idx[t.i.astype(int)]; t['g']=t.dir*(t.ex/t.ent-1); return t.sort_values(['d','em']).reset_index(drop=True)
if __name__=='__main__':
    k=sys.argv[1]; 
    if k=='TAIEX':
        from taiex import taiex; P=taiex()
    else: P=nq() if k=='NQ' else load(k)
    W=(A,Z) if k!='TAIEX' else (Z,); print('==',k)
    for nm,f in (('30-minute checks, stop .5',lambda:run(P,ks=.5)),('fixed level, no stop',lambda:frun(P)),('fixed level, stop .5 ADR',lambda:frun(P,ks=.5)),('fixed level, stop opposite',lambda:frun(P,opp=True)),('fixed, stop .5, no last hour',lambda:frun(P,ks=.5,cut=60))):
        t=f(); [line(nm,t,2e-4,*w) for w in W if ((t.d>=w[0])&(t.d<w[1])).sum()>50]
