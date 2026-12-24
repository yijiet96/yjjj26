import sys,glob,os,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/verify3/recompute/')
from core import *
S='/tmp/claude-0/s/888549861290/scratchpad/data/'
f0=sorted(glob.glob(S+'oanda/JP225/*'))[-1]; x=pd.read_parquet(f0); print(os.path.basename(f0),x.shape,list(x.columns)); print(x.iloc[[0,-1]].to_string())
def sess(df,tcol,tz,parts,minfrac=.85):
    ts=pd.to_datetime(df[tcol]); 
    if tz is not None: ts=(ts.dt.tz_localize('UTC') if ts.dt.tz is None else ts).dt.tz_convert(tz).dt.tz_localize(None)
    m=(ts.dt.hour*60+ts.dt.minute).to_numpy(); keep=np.zeros(len(m),bool); tot=0
    for a,b in parts: keep|=(m>=a)&(m<b); tot+=b-a
    d=df[keep].assign(day=ts[keep].dt.normalize().to_numpy(),t=ts[keep].to_numpy()).sort_values('t'); d=d.drop_duplicates('t')
    g=d.groupby('day').agg(o=('open','first'),h=('high','max'),l=('low','min'),c=('close','last'),n=('open','size')).reset_index()
    return g[g.n>=minfrac*min(tot,g.n.median())].reset_index(drop=True)
def rule(g):
    o,h,l,c=(g[k].to_numpy(float) for k in 'ohlc'); pc,sig,rng,_,up,dn=levels(o,h,l,c); r=[]
    for i in range(len(o)):
        if not np.isfinite(sig[i]+pc[i]): continue
        if h[i]>=up[i]: r.append((g.day[i],1,c[i]/up[i]-1))
        if l[i]<=dn[i]: r.append((g.day[i],-1,1-c[i]/dn[i]))
    return pd.DataFrame(r,columns='day side rn'.split())
res={}
def rep(nm,t):
    a=t[(t.day>='2015')&(t.day<'2025-08-01')]; b=t[t.day>='2025-08-01']; res[nm]=(1e4*(b.rn-2e-4).mean() if len(b) else np.nan,len(b),1e4*(a.rn-2e-4).mean() if len(a) else np.nan)
    print(line(a.rn,a.day,lab=nm+' 2015..2025-07')) if len(a) else None; print(line(b.rn,b.day,lab=nm+' fresh 2025-08..')) if len(b) else None
for nm,tz,parts in (('JP225','Asia/Tokyo',[(540,900)]),('HK33','Asia/Hong_Kong',[(570,720),(780,960)]),('DE30','Europe/Berlin',[(540,1050)])):
    fs=[f for f in sorted(glob.glob(S+f'oanda/{nm}/*')) if f.endswith('.parquet')]; df=pd.concat([pd.read_parquet(f) for f in fs],ignore_index=True); tc=[k for k in df.columns if 'time' in k.lower() or k.lower() in('ts','date','datetime')][0]; df.columns=[k.lower() if k!=tc else k for k in df.columns]
    if df[tc].dtype.kind in 'iuf': df[tc]=pd.to_datetime(df[tc],unit='s' if df[tc].max()<1e11 else 'ms')
    g=sess(df,tc,tz,parts); print(nm,'sessions',len(g),g.day.min().date(),g.day.max().date()); rep(nm,rule(g))
for f in sorted(glob.glob(S+'cn_etf/*.parquet')):
    df=pd.read_parquet(f); g=sess(df,'timestamp',None,[(570,690),(780,901)]); rep(os.path.basename(f)[:6],rule(g))
Q=pd.read_pickle(OUT+'T_qqq.pkl'); rep('QQQ',Q); X=pd.read_pickle(OUT+'T_tx.pkl'); rep('TX(gross-2bp)',X.assign(rn=X.gross))
R=pd.DataFrame(res,index=['fresh_net2bp','n_fresh','before_net2bp']).T.sort_values('fresh_net2bp',ascending=False); print(R.round(1).to_string())
# S&P 500 futures, sibling US index
e=pd.read_parquet(S+'pq/ES_1m.parquet'); g=sess(e,'ts','America/New_York',[(570,960)]); t=rule(g); T=pd.read_pickle(OUT+'T_nq.pkl'); lo,hi=t.day.min(),t.day.max(); T=T[(T.day>=lo)&(T.day<=hi)]; print('ES minute file',lo.date(),hi.date()); print(line(t.rn,t.day,lab='ES no stop')); print(line(T.rn,T.day,lab='NQ no stop, same dates'))
