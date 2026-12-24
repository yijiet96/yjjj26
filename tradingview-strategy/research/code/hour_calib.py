"""How far off is the hourly-bar version of the stop rule? Same trades on NQ minute bars (truth) and on the same bars squeezed into hours (worst / best order inside the hour)."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
from fixed import *
P=nq(); idx,o,h,l,c,v=P; n,M=c.shape; r=lambda x:pd.Series(x).rolling(14).mean().shift(1).to_numpy(); s=r(np.abs(c[:,-1]/o[:,0]-1)); pc=np.r_[np.nan,c[:-1,-1]]; adr=r(h.max(1)-l.min(1)); U=np.maximum(o[:,0],pc)*(1+s); D=np.minimum(o[:,0],pc)*(1-s); cut=[0,60,120,180,240,300,360,390]
O=np.array([o[:,a] for a in cut[:-1]]).T; H=np.array([h[:,a:b].max(1) for a,b in zip(cut,cut[1:])]).T; L=np.array([l[:,a:b].min(1) for a,b in zip(cut,cut[1:])]).T; C=np.array([c[:,b-1] for b in cut[1:]]).T
def run_h(first,pess,ks=.5):
    out=[]
    for i in range(15,n):
        if np.isnan(U[i]): continue
        for w in (1,-1):
            lv=U[i] if w==1 else D[i]; e=next((m for m in range(first,7) if (H[i,m]>=lv if w==1 else L[i,m]<=lv)),None)
            if e is None: continue
            ent=max(lv,O[i,e]) if w==1 else min(lv,O[i,e]); st=ent-w*ks*adr[i]; ex=C[i,-1]; why=0
            for m in range(e,7):
                hit=((L[i,m]<=st if w==1 else H[i,m]>=st) if (pess or m>e) else (C[i,m]<=st if w==1 else C[i,m]>=st))
                if hit: ex=st if m==e else (min(st,O[i,m]) if w==1 else max(st,O[i,m])); why=1; break
            out.append((idx[i],w,ent,ex,why))
    t=pd.DataFrame(out,columns=['d','dir','ent','ex','why']); t['g']=t.dir*(t.ex/t.ent-1); return t
T=frun(P,ks=.5); W=(A,Z)
for nm,t in (('minute bars (truth)',T),('hourly, best order',run_h(0,False)),('hourly, worst order',run_h(0,True)),('after 1st hour, best',run_h(1,False)),('after 1st hour, worst',run_h(1,True))):
    for a,z in W: x=t[(t.d>=a)&(t.d<z)]; print(f'{nm:24s} {a[:4]}-{int(z[:4])-1} n={len(x)} gross={1e4*x.g.mean():+.2f}bp stopped={(x.why==1).mean():.2f}')
