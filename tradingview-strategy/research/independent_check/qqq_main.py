import sys,json; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/verify3/recompute/')
from core import *
S='/tmp/claude-0/s/888549861290/scratchpad/data/'
q=pd.DataFrame(json.load(open(S+'us_recent/QQQ_daily.json'))['data']); q['date']=pd.to_datetime(q.date); q=q.sort_values('date').reset_index(drop=True)
print('rows',len(q),'dup dates',q.date.duplicated().sum(),'bad OHLC',((q.High<q[['Open','Close']].max(axis=1)-1e-6)|(q.Low>q[['Open','Close']].min(axis=1)+1e-6)).sum(),'weekend',(q.date.dt.dayofweek>4).sum())
bd=pd.bdate_range('2025-07-01','2026-12-23'); print('weekdays without a QQQ row since 2025-07:',[str(x)[:10] for x in bd.difference(q.date)])
def daily_trades(q,k=14):
    o,h,l,c=(q[x].to_numpy(float) for x in ('Open','High','Low','Close')); pc,sig,rng,rngp,up,dn=levels(o,h,l,c,None,k)
    r=[]
    for i in range(len(o)):
        if not np.isfinite(sig[i]+pc[i]): continue
        if h[i]>=up[i]: r.append((i,q.date[i],1,up[i],c[i]/up[i]-1,o[i],c[i],rng[i]))
        if l[i]<=dn[i]: r.append((i,q.date[i],-1,dn[i],1-c[i]/dn[i],o[i],c[i],rng[i]))
    return pd.DataFrame(r,columns='i day side ep rn o c rng'.split())
if __name__=='__main__':
    A=daily_trades(q); A.to_pickle(OUT+'T_qqq.pkl'); F=A[A.day>='2025-08-01']
    print(line(F.rn,F.day,lab='QQQ daily no stop fresh window'))
    print(line(F.rn[F.side>0],F.day[F.side>0],lab='  long')); print(line(F.rn[F.side<0],F.day[F.side<0],lab='  short'))
    for a,b in (('2015-01-01','2020-01-01'),('2020-01-01','2025-07-26'),('2015-01-01','2025-07-26'),('2015-01-01','2027-01-01')):
        t=A[(A.day>=a)&(A.day<b)]; print(line(t.rn,t.day,lab=f'QQQ daily no stop {a[:7]}..{b[:7]}'))
    y=A[A.day>='2015'].groupby(A.day.dt.year).rn.agg(n='size',s=lambda r:(r-2e-4).sum()*100,m=lambda r:(r-2e-4).mean()*1e4); print(y.round(1).T.to_string())
    # half days in fresh window (US early closes) removed
    hd=pd.to_datetime(['2025-11-28','2025-12-24','2026-11-27']); q2=q[~q.date.isin(hd)].reset_index(drop=True); B=daily_trades(q2); B=B[B.day>='2025-08-01']; print(line(B.rn,B.day,lab='  fresh without early-close days'))
    # NQ minute vs QQQ daily in the overlap
    T=pd.read_pickle(OUT+'T_nq.pkl'); D=load_nq(); o,h,l,c=day_stats(D); n=pd.DataFrame({'date':pd.to_datetime(D['days']),'oc':c/o-1,'cc':np.r_[np.nan,c[1:]/c[:-1]-1]}).merge(q.assign(oc2=q.Close/q.Open-1,cc2=q.Close.pct_change()),on='date')
    print('overlap days',len(n),'corr open-close',round(n.oc.corr(n.oc2),4),'corr close-close',round(n.cc.corr(n.cc2),4),'mean abs diff open-close bp',round((n.oc-n.oc2).abs().mean()*1e4,2))
    j=T.merge(A[['day','side','rn']],on=['day','side'],how='outer',suffixes=('','_q'),indicator=True); j=j[(j.day>='2015-02-01')&(j.day<'2025-07-25')]; print(j._merge.value_counts().to_dict(),'mean on common: NQ no stop',round(j[j._merge=='both'].rn.mean()*1e4,2),'QQQ',round(j[j._merge=='both'].rn_q.mean()*1e4,2),'| only QQQ mean',round(j[j._merge=='right_only'].rn_q.mean()*1e4,2),'only NQ mean',round(j[j._merge=='left_only'].rn.mean()*1e4,2))
    # hourly
    R=json.load(open(S+'us_recent/h.json'))['chart']['result'][0]; ts=pd.to_datetime(R['timestamp'],unit='s',utc=True).tz_convert('America/New_York'); u=R['indicators']['quote'][0]
    H=pd.DataFrame({'ts':ts,'o':u['open'],'h':u['high'],'l':u['low'],'c':u['close'],'v':u['volume']}); print('hour bars',len(H),'nan rows',H.o.isna().sum(),H.ts.iloc[0],H.ts.iloc[-1],'clock times',H.ts.dt.strftime('%H:%M').value_counts().to_dict())
    H=H.dropna(subset=['o']); H['date']=H.ts.dt.tz_localize(None).dt.normalize()
    g=H.groupby('date').agg(o=('o','first'),h=('h','max'),l=('l','min'),c=('c','last'),n=('o','size')).join(q.set_index('date')[['Open','High','Low','Close']],how='outer').loc['2025-07-31':]
    print('days hourly',g.n.notna().sum(),'days daily',g.Open.notna().sum(),'missing hourly',[str(x)[:10] for x in g.index[g.n.isna()]],'short days',{str(k)[:10]:int(v) for k,v in g.n[g.n<7].items()})
    for a,b in (('o','Open'),('h','High'),('l','Low'),('c','Close')): d=(g[a]/g[b]-1)*1e4; print(' hourly vs daily',b,'mean abs bp',round(d.abs().mean(),2),'max',round(d.abs().max(),1))
    def hourly(H,q,mode,stopk=0.5,usedaily=True):
        o,h,l,c=(q[x].to_numpy(float) for x in ('Open','High','Low','Close')); pc,sig,rng,_,up,dn=levels(o,h,l,c); G={k:v for k,v in H.groupby('date')}; r=[]; amb=0
        for i in range(len(o)):
            b=G.get(q.date[i]); 
            if b is None or not np.isfinite(sig[i]+pc[i]): continue
            bo,bh,bl,bc=(b[x].to_numpy() for x in 'ohlc')
            for s,lev in ((1,up[i]),(-1,dn[i])):
                hit=np.flatnonzero(bh>=lev) if s>0 else np.flatnonzero(bl<=lev)
                if len(hit)==0: continue
                j=hit[0]; ep=max(lev,bo[j]) if s>0 else min(lev,bo[j]); sp=ep-s*stopk*rng[i]; x=c[i]; st=0
                inb=(bl[j]<=sp) if s>0 else (bh[j]>=sp); amb+=inb
                if mode=='bad' and inb: x=sp; st=1
                else:
                    k=np.flatnonzero(bl[j+1:]<=sp) if s>0 else np.flatnonzero(bh[j+1:]>=sp)
                    if len(k): kk=j+1+k[0]; x=min(sp,bo[kk]) if s>0 else max(sp,bo[kk]); st=1
                r.append((q.date[i],s,ep,s*(x/ep-1),s*(c[i]/ep-1),st))
        return pd.DataFrame(r,columns='day side ep rs rn st'.split()),amb
    for m in ('good','bad'):
        t,amb=hourly(H,q,m); t=t[t.day>='2025-08-01']; print(line(t.rs,t.day,lab=f'QQQ hourly with stop, entry hour {m}'),'stopped',t.st.sum(),'ambiguous',amb); t.to_pickle(OUT+f'T_qqqh_{m}.pkl')
    print(line(t.rn,t.day,lab='  same trades no stop'))
    # calibration: collapse NQ minutes to the same 7 bars and compare with the exact minute answer
    e=[0,60,120,180,240,300,360,390]; hb=[]
    for i in range(len(D['days'])):
        for a,b in zip(e[:-1],e[1:]):
            O=D['open'][i,a:b]; f=np.flatnonzero(np.isfinite(O))
            if len(f): hb.append((pd.Timestamp(D['days'][i]),O[f[0]],np.nanmax(D['high'][i,a:b]),np.nanmin(D['low'][i,a:b]),D['close'][i,a:b][f[-1]]))
    NH=pd.DataFrame(hb,columns='date o h l c'.split()); NQd=pd.DataFrame({'date':pd.to_datetime(D['days']),'Open':o,'High':h,'Low':l,'Close':c})
    for m in ('good','bad'):
        t,amb=hourly(NH,NQd,m)
        print('NQ collapsed to hours',m,'ambiguous',amb,'mean',{k:round(1e4*(t.rs[x]-2e-4).mean(),2) for k,x in (('15-19',t.day<'2020'),('20-25',t.day>='2020'),('2024-07..2025-07',t.day>='2024-07'))},' exact minutes',{k:round(1e4*(T.rs[x]-2e-4).mean(),2) for k,x in (('15-19',T.day<'2020'),('20-25',T.day>='2020'),('2024-07..2025-07',T.day>='2024-07'))})
