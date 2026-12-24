import sys; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/verify3/recompute/')
from core import *
S='/tmp/claude-0/s/888549861290/scratchpad/data/'
t=pd.read_parquet(S+'pq/TX_daily_all.parquet'); t['exp']=t.exp.astype(str).str.strip()
t=t[(t.c.str.strip()=='TX')&t.exp.str.fullmatch(r'\d{6}')&(t.sess.isna()|(t.sess=='D'))&(t.volume>0)].copy(); t['date']=pd.to_datetime(t.date)
num=lambda s: pd.to_numeric(s.astype(str).str.replace(',','').str.strip(),errors='coerce')
t['bid']=num(t['最後最佳買價']); t['ask']=num(t['最後最佳賣價'])
t=t.sort_values(['date','exp']).reset_index(drop=True)
print('rows',len(t),'dup date/exp',t.duplicated(['date','exp']).sum(),'dates',t.date.nunique(),t.date.min(),t.date.max(),'nan ohlc',t[['open','high','low','close']].isna().sum().to_dict())
t['pc_same']=t.groupby('exp').close.shift(1)
def build(sel='volume'):
    if sel=='volume': m=t.loc[t.groupby('date').volume.idxmax()].copy()
    else:   # contract chosen with YESTERDAY's volume (knowable before today's open)
        top=t.loc[t.groupby('date').volume.idxmax()].set_index('date').exp; days=top.index; prev=pd.Series(top.values[:-1],index=days[1:]); a=t.set_index(['date','exp']); keep=[]
        for dd,e in prev.items():
            if (dd,e) in a.index: keep.append((dd,e))
            else: keep.append((dd,top[dd]))
        m=a.loc[keep].reset_index()
    return m.sort_values('date').reset_index(drop=True)
def tx_trades(m,k=14):
    o,h,l,c=(m[x].to_numpy(float) for x in ('open','high','low','close')); pc,sig,rng,_,up,dn=levels(o,h,l,c,m.pc_same.to_numpy(float),k); r=[]
    for i in range(len(o)):
        if not np.isfinite(sig[i]+pc[i]): continue
        if h[i]>=up[i]: r.append((i,m.date[i],1,up[i],o[i],c[i],m.bid[i],m.ask[i],rng[i],m.exp[i],h[i],l[i]))
        if l[i]<=dn[i]: r.append((i,m.date[i],-1,dn[i],o[i],c[i],m.bid[i],m.ask[i],rng[i],m.exp[i],h[i],l[i]))
    x=pd.DataFrame(r,columns='i day side lev o c bid ask rng exp h l'.split())
    x['gross']=x.side*(x.c/x.lev-1)
    x['ep']=np.where(x.side>0,np.ceil(x.lev-1e-9)+1,np.floor(x.lev+1e-9)-1)
    xp=np.where(x.side>0,x.bid,x.ask); x['badq']=~np.isfinite(xp)|(xp<=0); xp=np.where(x.badq,x.c-x.side,xp); x['xp']=xp
    pts=x.side*(xp-x.ep)-1-0.00002*(x.ep+xp); x['net']=pts/x.ep; x['costbp']=(x.gross-x.net)*1e4
    return x
if __name__=='__main__':
    m=build(); X=tx_trades(m); X.to_pickle(OUT+'T_tx.pkl'); X2=tx_trades(build('prev')); X2.to_pickle(OUT+'T_tx_prev.pkl')
    print('missing quotes on exit since 2013:',X[X.day>='2013'].badq.sum(),' exit quote vs close (bp) mean',(X[X.day>='2013'].side*(X.c-X.xp)/X.c*1e4).mean().round(2))
    for lab,x in (('most traded today',X),('most traded yesterday',X2)):
        print('==',lab)
        for a,b in (('2013','2027'),('2013','2020'),('2020','2027'),('2015','2027'),('2015','2020'),('2020-01-01','2025-07-26'),('2025-08-01','2027')):
            u=x[(x.day>=a)&(x.day<b)]; print(line(u.net,u.day,0,lab=f'TX real cost {a}..{b}'),'cost',u.costbp.mean().round(2)); 
        for a,b in (('2013','2027'),('2015','2027'),('2015','2020'),('2020-01-01','2025-07-26'),('2025-08-01','2027')):
            u=x[(x.day>=a)&(x.day<b)]; print(line(u.gross,u.day,2e-4,lab=f'TX flat 2bp {a}..{b}'))
    u=X[X.day>='2013']; print(u.groupby(u.day.dt.year).agg(n=('net','size'),sum=('net',lambda r:r.sum()*100),mean=('net',lambda r:r.mean()*1e4),cost=('costbp','mean')).round(2).T.to_string())
    for s in (1,-1): w=u[u.side==s]; print(line(w.net,w.day,0,lab=f'TX side {s} 2013-2026')); w=w[w.day>='2015']; print(line(w.net,w.day,0,lab=f'TX side {s} 2015-2026'))
    # which days differ between the two contract choices, settlement-day check
    k=build(); k2=build('prev'); z=k.merge(k2,on='date'); print('days with different contract',(z.exp_x!=z.exp_y).sum(),'of',len(z)); 
