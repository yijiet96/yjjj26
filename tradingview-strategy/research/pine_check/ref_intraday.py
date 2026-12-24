"""Independent plain-Python version of the intraday rule that reads the very same chart bars as the Pine script (written from the rule text, no shared code). Compares every trade."""
import json,sys,math
from datetime import datetime,timezone
from zoneinfo import ZoneInfo
from statistics import mean
CFG={'NQ':dict(tz='America/New_York',a=570,z=960,tick=.25),'TX':dict(tz='Asia/Taipei',a=525,z=825,tick=1.)}
def nth(y,m,wd,n):                                       # n-th weekday of a month, n<0 counts from the end
    from calendar import monthrange
    from datetime import date
    ds=[date(y,m,k) for k in range(1,monthrange(y,m)[1]+1) if date(y,m,k).weekday()==wd]; return ds[n-1] if n>0 else ds[n]
def us_short(d):
    from datetime import date,timedelta
    y=d.year; tg=nth(y,11,3,4); H={nth(y,1,0,3),nth(y,2,0,3),nth(y,5,0,-1),nth(y,9,0,1),tg,tg+timedelta(1),date(y,12,24),date(y,7,3)}
    for h in [date(y,7,4)]+([date(y,6,19)] if y>=2022 else []): H.add(h+timedelta({5:-1,6:1}.get(h.weekday(),0)))
    return d in H
def ends(c,ses):                                         # minute at which today's session really ends for the front contract
    d=datetime.fromtimestamp(ses[0][1]['openTime']/1000,timezone.utc).astimezone(ZoneInfo(c['tz'])).date(); return 810 if c['a']==525 and d==nth(d.year,d.month,2,3) else c['z']
def sessions(bars,c):
    S={}
    for b in bars:
        t=datetime.fromtimestamp(b['openTime']/1000,timezone.utc).astimezone(ZoneInfo(c['tz'])); m=t.hour*60+t.minute
        if c['a']<=m<c['z'] and not (c['a']==570 and us_short(t.date())): S.setdefault(t.date(),[]).append((m,b))
    return [S[k] for k in sorted(S)]
def backtest(bars,sym,tf,vol=False,dow=False,candle=False,vwap=False,side=0,look=14,ks=.5,flat=5,slip=2):
    c=CFG[sym]; S=sessions(bars,c); nxt={b['openTime']:bars[i+1] for i,b in enumerate(bars[:-1])}; closes=[]; rng=[]; moves=[]; vols=[]; T=[]; L=c['z']-c['a']; ema=None; pos=None; sl=slip*c['tick']
    for d,ses in enumerate(S):
        o0=ses[0][1]['open']; pc=closes[-1] if closes else None; adr=mean(rng[-look:]) if rng else None
        if pc is not None: ema=pc if ema is None else ema+(pc-ema)*2/21
        mv={}; cv={}; v=pv=0.; hi=-1e18; lo=1e18; pend=None
        for k,(m,b) in enumerate(ses):
            since=m+tf-c['a']; hi=max(hi,b['high']); lo=min(lo,b['low']); v+=b['volume']; pv+=b['volume']*(b['high']+b['low']+b['close'])/3; mv[since]=abs(b['close']/o0-1); cv[since]=v
            if pend=='x' and pos: pos.update(t1=b['openTime'],px=b['open']-pos['w']*sl,why='back'); T.append(pos); pos=None
            elif isinstance(pend,dict):
                if pos: pos.update(t1=b['openTime'],px=b['open']-pos['w']*sl,why='rev'); T.append(pos)
                e=b['open']+pend['w']*sl; pos=dict(w=pend['w'],t0=b['openTime'],pe=e,st=e-pend['w']*pend['n']*c['tick'])
            pend=None
            if pos:                                     # disaster stop, live from the entry tick
                w,s=pos['w'],pos['st']
                if (w==1 and b['low']<=s) or (w==-1 and b['high']>=s):
                    f=(min(s,b['open']) if w==1 else max(s,b['open']))-w*sl; pos.update(t1=b['openTime'],px=f,why='stop'); T.append(pos); pos=None
            last=m+tf>=ends(c,ses)-flat
            if d>=look and pc is not None and since%30==0:
                q=[x[since] for x in moves[-look:] if since in x]; 
                if q:
                    sg=mean(q); U=max(o0,pc)*(1+sg); D=min(o0,pc)*(1-sg); p=b['close']; vw=pv/v if v>0 else None; n=30//tf; w30=[x for x in bars_before(bars,b,n)]
                    H=max(x['high'] for x in w30); Lw=min(x['low'] for x in w30); loc=(p-Lw)/(H-Lw) if H>Lw else .5; qv=[x[since] for x in vols[-look:] if since in x]; rv=v/mean(qv) if qv and mean(qv)>0 else 0
                    can=since<=L-30 and not last; tr=1 if pc>ema else -1 if pc<ema else 0; w=0
                    if can and p>U and (not vwap or p>vw) and side>=0 and (not vol or rv>=1) and (not dow or tr>0) and (not candle or loc>=.75): w=1
                    if can and p<D and (not vwap or p<vw) and side<=0 and (not vol or rv>=1) and (not dow or tr<0) and (not candle or loc<=.25): w=-1
                    back=pos and ((pos['w']==1 and (p<U or (vwap and p<vw))) or (pos['w']==-1 and (p>D or (vwap and p>vw))))
                    if w and (pos is None or pos['w']!=w): pend=dict(w=w,n=max(1,math.floor(ks*adr/c['tick']+.5)))
                    elif back: pend='x'
            if last:
                pend=None
                if pos: pos.update(t1=b['openTime'],px=b['close']-pos['w']*sl,why='close'); T.append(pos); pos=None
        # half day: the usual flatten bar never came. Pending orders fill at the next chart bar's open, and anything still open is closed at that bar's close.
        nb=nxt.get(ses[-1][1]['openTime'])
        if nb and (pos or pend):
            if pend=='x' and pos: pos.update(t1=nb['openTime'],px=nb['open']-pos['w']*sl,why='back'); T.append(pos); pos=None
            elif isinstance(pend,dict):
                if pos: pos.update(t1=nb['openTime'],px=nb['open']-pos['w']*sl,why='rev'); T.append(pos)
                e=nb['open']+pend['w']*sl; pos=dict(w=pend['w'],t0=nb['openTime'],pe=e,st=e-pend['w']*pend['n']*c['tick'])
            if pos:
                w,q=pos['w'],pos['st']; hit=(w==1 and nb['low']<=q) or (w==-1 and nb['high']>=q); f=(min(q,nb['open']) if w==1 else max(q,nb['open'])) if hit else nb['close']; pos.update(t1=nb['openTime'],px=f-w*sl,why='stop' if hit else 'orphan'); T.append(pos); pos=None
        pend=None
        closes.append(ses[-1][1]['close']); rng.append(hi-lo); moves.append(mv); vols.append(cv)
    return T,pos
IDX=None
def bars_before(bars,b,n):
    global IDX
    if IDX is None or IDX[0] is not bars: IDX=(bars,{x['openTime']:i for i,x in enumerate(bars)})
    i=IDX[1][b['openTime']]; return bars[max(0,i-n+1):i+1]
if __name__=='__main__':
    bars=json.load(open(sys.argv[1])); P=json.load(open(sys.argv[2]))['closed']; kw=json.loads(sys.argv[5]) if len(sys.argv)>5 else {}; T,op=backtest(bars,sys.argv[3],int(sys.argv[4]),**kw)
    A={(int(x['entry_time']),1 if x['size']>0 else -1):x for x in P}; B={(t['t0'],t['w']):t for t in T}; both=A.keys()&B.keys(); f=lambda t:datetime.fromtimestamp(t/1000,timezone.utc).strftime('%Y-%m-%d %H:%M')
    de=max((abs(A[k]['entry_price']-B[k]['pe']) for k in both),default=0); dx=[(abs(A[k]['exit_price']-B[k]['px']),k) for k in both]; bad=[k for e,k in dx if e>1e-6]; bt=[k for k in both if int(A[k]['exit_time'])!=B[k]['t1']]
    print(f"{sys.argv[2].split('/')[-1]:26s} {kw} pine={len(P)} python={len(T)} matched={len(both)} onlyPine={len(A.keys()-B.keys())} onlyPython={len(B.keys()-A.keys())} | max entry price diff={de:.4f} | exit price differs={len(bad)} | exit bar differs={len(bt)}")
    for k in sorted(A.keys()-B.keys())[:6]: print('   only pine',f(k[0]),k[1],A[k]['exit_comment'],f(A[k]['exit_time']))
    for k in sorted(B.keys()-A.keys())[:6]: print('   only python',f(k[0]),k[1],B[k]['why'],f(B[k]['t1']))
    for k in bad[:8]: print('   exit differs',f(k[0]),k[1],A[k]['exit_comment'],f(A[k]['exit_time']),A[k]['exit_price'],'| py',B[k]['why'],f(B[k]['t1']),B[k]['px'],'stop',B[k]['st'])
