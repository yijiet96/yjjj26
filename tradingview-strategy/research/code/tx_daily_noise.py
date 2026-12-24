import sys; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
from v0_core import *
def tx():
    d=pd.read_parquet(f'{R}/data/pq/TX_daily_all.parquet'); d=d[(d.c=='TX')&(d.exp.astype(str).str.fullmatch(r'\d{6}'))&(d.sess.fillna('D')=='D')].copy(); d['date']=pd.to_datetime(d.date); d=d.dropna(subset=['open','high','low','close']); d=d[(d.open>0)&(d.volume>0)].sort_values(['exp','date']); d['pc']=d.groupby('exp').close.shift(1)
    f=d.loc[d.groupby('date').volume.idxmax()].set_index('date').sort_index(); return f[['open','high','low','close','pc','volume','exp']]
def fromP(P):
    idx,o,h,l,c,v=P; x=pd.DataFrame(dict(open=o[:,0],high=h.max(1),low=l.min(1),close=c[:,-1]),index=idx); x['pc']=x.close.shift(1); return x
def rule(x,k,look=14):
    x=x.copy(); s=(x.close/x.open-1).abs().rolling(look).mean().shift(1); U=np.maximum(x.open,x.pc)*(1+k*s); D=np.minimum(x.open,x.pc)*(1-k*s); a=x[x.high>=U]; b=x[x.low<=D]
    t=pd.concat([pd.DataFrame(dict(d=a.index,dir=1,ent=U[a.index].to_numpy(),ex=a.close.to_numpy())),pd.DataFrame(dict(d=b.index,dir=-1,ent=D[b.index].to_numpy(),ex=b.close.to_numpy()))]).sort_values('d',kind='stable').reset_index(drop=True); t['g']=t.dir*(t.ex/t.ent-1); return t.dropna()
def show(nm,t,a,z,rt=2e-4):
    x=t[(t.d>=a)&(t.d<z)]
    if len(x)<60: return
    wk=(x.d-pd.Timestamp('1998-01-05')).dt.days//7; g=1e4*boot(x.g,wk); pts=x.dir*(x.ex-x.ent); yrs=(x.d.max()-x.d.min()).days/365.25; net=x.g-rt; w=net>0
    print(f'{nm:22s} {a[:4]}-{int(z[:4])-1} n={len(x):4d} ({len(x)/yrs:4.0f}/yr) win={(x.g>0).mean():.2f} gross={1e4*x.g.mean():+6.1f}bp [{g[0]:+.1f},{g[1]:+.1f}] = {pts.mean():+6.1f} pts/trade | net@2bp {1e4*net.mean():+5.1f} PF={net[w].sum()/-net[~w].sum():.2f} | long {1e4*x.g[x.dir==1].mean():+5.1f} short {1e4*x.g[x.dir==-1].mean():+5.1f}')
if __name__=='__main__':
    T=tx(); print('TX day sessions',len(T),T.index[0].date(),T.index[-1].date(),'missing pc',int(T.pc.isna().sum())); W=(('1998-07-01','2007-01-01'),('2007-01-01','2013-01-01'),('2013-01-01','2020-01-01'),('2020-01-01','2027-01-01'),('2013-01-01','2027-01-01'))
    for k in (1.,.5):
        print(f'-- TX official day session, k={k}'); t=rule(T,k); [show(f'TX k={k}',t,*w) for w in W]
        if k==1.: t.to_parquet(f'{R}/data/tx_daily_noise.parquet'); y=t.assign(y=t.d.dt.year).groupby('y').g.agg(['size','mean']); y['mean']=(1e4*y['mean']).round(1); print(y.T.to_string())
