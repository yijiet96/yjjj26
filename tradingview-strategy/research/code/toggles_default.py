"""The three belief switches exactly as the script applies them in its default (resting-order) mode, Nasdaq, .5 ADR stop, net of 2bp.
volume: yesterday's volume above the average of the 20 days before it; Dow: previous close on the trade's side of the daily EMA20; candle: yesterday closed in the extreme 25% of its range on the trade's side."""
import sys,io,contextlib; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
with contextlib.redirect_stdout(io.StringIO()):
    from us_hourly import *
from fixed import nq,frun
rng=np.random.default_rng(5)
def diff(t,m,B=5000):
    g=pd.DataFrame({'w':pd.to_datetime(t.d).dt.to_period('W'),'a':np.where(m,t.net,0.),'na':m.astype(float),'b':np.where(m,0.,t.net),'nb':(~m).astype(float)}).groupby('w').sum().to_numpy(); i=rng.integers(0,len(g),(B,len(g))); q=g[i].sum(1); return np.percentile(q[:,0]/q[:,1]-q[:,2]/q[:,3],[2.5,97.5])
def table(nm,t,D):
    y=D.shift(1); loc=(y.close-y.low)/(y.high-y.low); vol=y.volume/D.volume.rolling(20).mean().shift(2); ema=D.close.ewm(span=20,adjust=False).mean().shift(1); side=np.sign(y.close-ema); k=pd.to_datetime(t.d); L=k.map(loc).to_numpy(); V=k.map(vol).to_numpy(); S=k.map(side).to_numpy(); d=t.dir.to_numpy()
    print(f'== {nm}: all n={len(t)} net={1e4*t.net.mean():+.1f}bp')
    for a,m in (('volume',V>1),('Dow EMA20',S*d>0),('candle 25%',np.where(d>0,L>=.75,L<=.25))):
        lo,hi=diff(t,m); print(f'   {a:11s} switch on: n={m.sum():4d} net={1e4*t.net[m].mean():+6.1f}bp | filtered out: n={(~m).sum():4d} net={1e4*t.net[~m].mean():+6.1f}bp | difference {1e4*(t.net[m].mean()-t.net[~m].mean()):+6.1f} [{1e4*lo:+.1f},{1e4*hi:+.1f}]')
P=nq(); idx,o,h,l,c,v=P; Dn=pd.DataFrame(dict(open=o[:,0],high=h.max(1),low=l.min(1),close=c[:,-1],volume=np.nansum(v,1)),index=pd.DatetimeIndex(idx)); t=frun(P,ks=.5).copy(); t['net']=t.g-2e-4; t['d']=pd.to_datetime(t.d)
table('NQ minutes 2015-2019',t[(t.d>='2015')&(t.d<'2020')].reset_index(drop=True),Dn); table('NQ minutes 2020-2025/7',t[(t.d>='2020')].reset_index(drop=True),Dn)
u=run_h(0,False); u['net']=u.g-2e-4; u['d']=pd.to_datetime(u.d); Fq=F.copy(); table('QQQ hourly 2025/8-2026/12',u.reset_index(drop=True),Fq)
a=pd.concat([t[t.d>='2015'],u]); 
for nm,x in (('2015-2019',t[(t.d>='2015')&(t.d<'2020')]),('2020-2025/7',t[t.d>='2020'])):
    s=(x.why==1).mean(); r=.5*(Dn.high-Dn.low).rolling(14).mean().shift(1)/Dn.open; r=r[r.index.isin(x.d)]; print(nm,'stopped %.0f%%'%(100*s),'stop distance %% of price: median %.2f max %.2f on %s'%(100*r.median(),100*r.max(),r.idxmax().date()),'| long net %+.1f short net %+.1f'%(1e4*x.net[x.dir>0].mean(),1e4*x.net[x.dir<0].mean()))
