import sys; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
from tx_daily_noise import *
d=pd.read_parquet(f'{R}/data/pq/TX_daily_all.parquet'); d=d[(d.c=='TX')&(d.exp.astype(str).str.fullmatch(r'\d{6}'))&(d.sess.fillna('D')=='D')]; tv=d.assign(date=pd.to_datetime(d.date)).groupby('date').volume.sum()
T=tx(); ret=(T.close/T.pc).fillna(1.); C=ret.cumprod()*1000; F=C/T.close; H,L,O=T.high*F,T.low*F,T.open*F
ema=C.ewm(span=20,adjust=False).mean(); trend=np.sign(C-ema).shift(1)
def struct(H,L,N=5):
    h,l=H.to_numpy(),L.to_numpy(); ph=[];pl=[]; out=np.zeros(len(h))
    for i in range(len(h)):
        p=i-N
        if p-N>=0:
            if h[p]>=h[p-N:p].max() and h[p]>h[p+1:i+1].max(): ph.append(h[p])
            if l[p]<=l[p-N:p].min() and l[p]<l[p+1:i+1].min(): pl.append(l[p])
        if len(ph)>1 and len(pl)>1: out[i]=1 if ph[-1]>ph[-2] and pl[-1]>pl[-2] else -1 if ph[-1]<ph[-2] and pl[-1]<pl[-2] else 0
    return pd.Series(out,H.index).shift(1)
st=struct(H,L); rv=(tv/tv.rolling(20).mean().shift(1)).reindex(T.index).shift(1); loc=((T.close-T.low)/(T.high-T.low).replace(0,np.nan)).shift(1); rg=(T.high-T.low)/T.open; nr=(rg<=rg.rolling(7).min()+1e-15).shift(1); s=(T.close/T.open-1).abs().rolling(14).mean().shift(1); hv=s>s.rolling(250).median().shift(1)
t=rule(T,1.); i=t.d
X={'1 Dow direction EMA20':trend[i].to_numpy()==t.dir,'2 Dow structure 5/5':st[i].to_numpy()==t.dir,'3 Yesterday volume >avg':rv[i].to_numpy()>1,'4 Yesterday strong close':np.where(t.dir==1,loc[i].to_numpy()>=.75,loc[i].to_numpy()<=.25),'5 Narrow day NR7':nr[i].to_numpy().astype(float)==1,'6 High volatility':hv[i].to_numpy()}
W=(('1998-07-01','2007-01-01'),('2007-01-01','2013-01-01'),('2013-01-01','2020-01-01'),('2020-01-01','2027-01-01'),('2013-01-01','2027-01-01'))
def dboot(g,f,wk,B=4000,seed=5):
    rng=np.random.default_rng(seed); u,inv=np.unique(wk,return_inverse=True); n=len(u); a=np.zeros((4,n)); np.add.at(a[0],inv,g*f); np.add.at(a[1],inv,f*1.); np.add.at(a[2],inv,g*~f); np.add.at(a[3],inv,(~f)*1.); J=rng.integers(0,n,(B,n)); q=a[:,J].sum(2); return np.percentile(1e4*(q[0]/q[1]-q[2]/q[3]),[2.5,97.5])
for nm,f in X.items():
    print(nm)
    for a,z in W:
        m=((t.d>=a)&(t.d<z)).to_numpy(); g=t.g.to_numpy()[m]; q=np.asarray(f)[m].astype(bool); wk=((t.d[m]-pd.Timestamp('1998-01-05')).dt.days//7).to_numpy(); lo,hi=dboot(g,q,wk); print(f'   {a[:4]}-{int(z[:4])-1} with n={q.sum():4d} {1e4*g[q].mean():+6.1f}bp | without n={(~q).sum():4d} {1e4*g[~q].mean():+6.1f}bp | diff {1e4*(g[q].mean()-g[~q].mean()):+6.1f} [{lo:+.1f},{hi:+.1f}]')
print('-- account view, 1x notional'); 
def acct(nm,x,cost):
    net=x.g-cost(x); day=net.groupby(x.d).sum(); yrs=(x.d.max()-x.d.min()).days/365.25; e=day.cumsum(); dd=(e.cummax().clip(lower=0)-e).max(); w=net>0; k=m=0
    for v in w: k=0 if v else k+1; m=max(m,k)
    lo,hi=1e4*boot(net,(x.d-pd.Timestamp('1998-01-05')).dt.days//7); print(f'{nm:44s} n={len(x):4d} net={1e4*net.mean():+5.1f}bp [{lo:+.1f},{hi:+.1f}] win={w.mean():.2f} PF={net[w].sum()/-net[~w].sum():.2f} per year={100*net.sum()/yrs:+.1f}% maxDD={100*dd:.1f}% losing streak={m} worst day={100*day.min():.1f}% best 5% days share={100*day.sort_values()[-int(.05*len(day)):].sum()/day.sum():.0f}%')
for a,z in W[2:]:
    x=t[(t.d>=a)&(t.d<z)]; acct(f'{a[:4]}-{int(z[:4])-1} cost 2bp',x,lambda q:2e-4); acct(f'{a[:4]}-{int(z[:4])-1} cost 5.2 points as of that day',x,lambda q:5.2/q.ent)
    acct(f'{a[:4]}-{int(z[:4])-1} long only 2bp',x[x.dir==1],lambda q:2e-4); acct(f'{a[:4]}-{int(z[:4])-1} high-vol only 2bp',x[np.asarray(X['6 High volatility'])[x.index].astype(bool)],lambda q:2e-4)
# contract picked with yesterday's volume instead of today's
q=d.assign(date=pd.to_datetime(d.date)).dropna(subset=['open','close']); q=q[(q.open>0)&(q.volume>0)].sort_values(['exp','date']); q['pc']=q.groupby('exp').close.shift(1); q['pv']=q.groupby('exp').volume.shift(1); q=q.dropna(subset=['pv']); y=q.loc[q.groupby('date').pv.idxmax()].set_index('date').sort_index(); show('picked by prior volume',rule(y,1.),'2013-01-01','2027-01-01')
