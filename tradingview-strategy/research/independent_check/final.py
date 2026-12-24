import sys,json,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/verify3/recompute/')
from core import *
S='/tmp/claude-0/s/888549861290/scratchpad/data/'
D=load_nq(); T=pd.read_pickle(OUT+'T_nq.pkl'); T2=T[T.j<389]; print('[1] by year, last-minute entries dropped (sum % net 2bp):',(T2.groupby(T2.day.dt.year).rs.apply(lambda r:(r-2e-4).sum()*100)).round(1).to_dict())
q=pd.DataFrame(json.load(open(S+'us_recent/QQQ_daily.json'))['data']); q['date']=pd.to_datetime(q.date); q=q.sort_values('date').reset_index(drop=True)
def hourly(bars,q,closehit,stopk=.5):
    """closehit=True: inside the entry hour count the stop only if the hour CLOSES beyond it (the original's favourable count)"""
    o,h,l,c=(q[x].to_numpy(float) for x in ('Open','High','Low','Close')); pc,sig,rng,_,up,dn=levels(o,h,l,c); G={k:v for k,v in bars.groupby('date')}; r=[]
    for i in range(len(o)):
        b=G.get(q.date[i])
        if b is None or not np.isfinite(sig[i]+pc[i]): continue
        bo,bh,bl,bc=(b[x].to_numpy() for x in 'ohlc')
        for s,lev in ((1,up[i]),(-1,dn[i])):
            hit=np.flatnonzero(bh>=lev) if s>0 else np.flatnonzero(bl<=lev)
            if len(hit)==0: continue
            j=hit[0]; ep=max(lev,bo[j]) if s>0 else min(lev,bo[j]); sp=ep-s*stopk*rng[i]; x=c[i]
            if closehit and s*(bc[j]-sp)<=0: x=sp
            else:
                k=np.flatnonzero(bl[j+1:]<=sp) if s>0 else np.flatnonzero(bh[j+1:]>=sp)
                if len(k): kk=j+1+k[0]; x=min(sp,bo[kk]) if s>0 else max(sp,bo[kk])
            r.append((q.date[i],s,s*(x/ep-1),s*(c[i]/ep-1)))
    return pd.DataFrame(r,columns='day side rs rn'.split())
R=json.load(open(S+'us_recent/h.json'))['chart']['result'][0]; ts=pd.to_datetime(R['timestamp'],unit='s',utc=True).tz_convert('America/New_York').tz_localize(None); u=R['indicators']['quote'][0]
B=pd.DataFrame({'ts':ts,'o':u['open'],'h':u['high'],'l':u['low'],'c':u['close']}).dropna(); m=B.ts.dt.hour*60+B.ts.dt.minute; B=B[(m>=570)&(m<960)]; B['date']=B.ts.dt.normalize()
print('[2] fresh window WITH stop on hourly bars')
res={}
for nm,ch in (('stop ignored inside entry hour',False),('stop counted if entry hour closes beyond',True)):
    t=hourly(B,q,ch); t=t[t.day>='2025-08-01']; res[ch]=t; print(line(t.rs,t.day,2e-4,lab=nm)); print(line(t.rs,t.day,1e-4,lab='   same at 1bp cost'))
    z=t.assign(p=t.day.dt.to_period('Q')).groupby('p').agg(n=('rs','size'),stop=('rs',lambda r:round(1e4*(r-2e-4).mean(),1)),nostop=('rn',lambda r:round(1e4*(r-2e-4).mean(),1))); print(z.T.to_string())
    w=t[t.day<'2026-10-01']; print(line(w.rs,w.day,lab='   without Oct-Dec 2026')); w=t[t.side>0]; print(line(w.rs,w.day,lab='   long')); w=t[t.side<0]; print(line(w.rs,w.day,lab='   short'))
t=res[True].sort_values('rs'); print('   top 6 trades',[(str(a)[:10],int(s),round(1e4*b)) for a,s,b in zip(t.day.tail(6),t.side.tail(6),t.rs.tail(6))][::-1])
print('[3] calibration error of the hourly method on NQ, over 17-month windows')
o,h,l,c=day_stats(D); e=[0,60,120,180,240,300,360,390]; hb=[]
for i in range(len(D['days'])):
    for a,b in zip(e[:-1],e[1:]):
        O=D['open'][i,a:b]; f=np.flatnonzero(np.isfinite(O))
        if len(f): hb.append((pd.Timestamp(D['days'][i]),O[f[0]],np.nanmax(D['high'][i,a:b]),np.nanmin(D['low'][i,a:b]),D['close'][i,a:b][f[-1]]))
NH=pd.DataFrame(hb,columns='date o h l c'.split()); NQd=pd.DataFrame({'date':pd.to_datetime(D['days']),'Open':o,'High':h,'Low':l,'Close':c})
for ch in (False,True):
    t=hourly(NH,NQd,ch); er=[]
    for s in pd.date_range('2015-02-01','2024-03-01',freq='MS'):
        e2=s+pd.DateOffset(months=17); er.append(1e4*(t.rs[(t.day>=s)&(t.day<e2)].mean()-T.rs[(T.day>=s)&(T.day<e2)].mean()))
    er=np.array(er); print('  close-hit' if ch else '  ignore','hourly minus exact: 15-19',round(1e4*(t.rs[t.day<'2020'].mean()-T.rs[T.day<'2020'].mean()),2),'20-25',round(1e4*(t.rs[t.day>='2020'].mean()-T.rs[T.day>='2020'].mean()),2),'| 17-month windows min',er.min().round(1),'max',er.max().round(1),'sd',er.std().round(2),'share |err|>1bp',np.mean(np.abs(er)>1).round(2))
print('[4] buy and hold QQQ (dividend adjusted)'); p=q.set_index('date').Adj_Close; 
for a,b in (('2015-01-02','2025-07-25'),('2015-01-02','2026-12-23'),('2025-08-01','2026-12-23')):
    x=p[a:b]; yrs=(x.index[-1]-x.index[0]).days/365.25; print('  ',a,b,'total %',round(100*(x.iloc[-1]/x.iloc[0]-1),1),'per year %',round(100*((x.iloc[-1]/x.iloc[0])**(1/yrs)-1),1))
U=pd.concat([T[['day','rs']],res[False][['day','rs']]]); yrs=(pd.Timestamp('2026-12-23')-pd.Timestamp('2015-01-23')).days/365.25
for k in (1,2): print('   rule with stop, 1x notional, per year % at',k,'bp:',round((U.rs-k*1e-4).sum()*100/yrs,1))
print('[5] mechanical look-ahead test: scramble every bar after the entry minute and all later days, re-derive entry')
g=np.random.default_rng(8); ok=0; N=300
for r in T.iloc[g.choice(len(T),N,replace=False)].itertuples():
    i=r.i; a=max(0,i-15); E={k:D[k][a:i+1].copy() for k in ('open','high','low','close')}
    f=1+g.normal(0,.03,390-(r.j+1)) if r.j<389 else np.array([])
    for k in E: E[k][-1,r.j+1:]*=f
    E['high'][-1,r.j+1:]=np.fmax(E['high'][-1,r.j+1:],np.fmax(E['open'][-1,r.j+1:],E['close'][-1,r.j+1:])); E['low'][-1,r.j+1:]=np.fmin(E['low'][-1,r.j+1:],np.fmin(E['open'][-1,r.j+1:],E['close'][-1,r.j+1:])); E['days']=D['days'][a:i+1]
    s=simulate(E); s=s[(s.i==i-a)&(s.side==r.side)]; ok+=(len(s)==1 and s.j.iloc[0]==r.j and abs(s.ep.iloc[0]-r.ep)<1e-6)
print('  entries unchanged',ok,'of',N)
print('[6] odds: at least one of N independent worthless markets this good (p=.0158):',{n:round(1-(1-.0158)**n,2) for n in (1,2,3,5,8,11,12,22)})
for d,se in ((1.2,2.51),(2.2,2.51),(2.81,2.42)): print('  years of data for a true gap of',d,'bp to reach the 95% line:',round(12*(1.96*se/d)**2))
print('[7] excluding 2018/2022 at 1bp:',end=' '); w=T.day.dt.year.isin([2018,2022]); print(line(T.rs[~w],T.day[~w],1e-4)); print('   2018+2022 share of all net profit 2015-2025/07 (2bp):',round((T.rs[w]-2e-4).sum()/(T.rs-2e-4).sum(),2))
