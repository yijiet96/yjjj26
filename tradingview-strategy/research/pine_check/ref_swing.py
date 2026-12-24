"""Independent plain-Python version of the swing-breakout rule on the same chart bars as the Pine script. Compares every trade."""
import json,sys,math
from datetime import datetime,timezone
def ema(x,n):
    a=2/(n+1); o=[]; p=None
    for v in x: p=v if p is None else a*v+(1-a)*p; o.append(p)
    return o
def atr14(B):
    o=[]; p=None; q=[]
    for i,b in enumerate(B):
        tr=b['high']-b['low'] if i==0 else max(b['high']-b['low'],abs(b['high']-B[i-1]['close']),abs(b['low']-B[i-1]['close']))
        if p is None:
            q.append(tr); p=sum(q)/14 if len(q)==14 else None
        else: p=(p*13+tr)/14
        o.append(p)
    return o
def backtest(B,tick,step,tfmin,vol=True,rv=2.,dow=True,can=False,N=5,sl=2.,tr=6.,side=0,gate=15.,risk=1.,lev=3.,cap=10000.,fee=.0007):
    A=atr14(B); day=[b['openTime']//86400000 for b in B]; dc={}
    for d,b in zip(day,B): dc[d]=b['close']
    ds=sorted(dc); e=ema([dc[d] for d in ds],20); dirn={ds[i]:(0 if i==0 else 1 if dc[ds[i-1]]>e[i-1] else -1 if dc[ds[i-1]]<e[i-1] else 0) for i in range(len(ds))}
    hist={}; H=L=None; uh=ul=False; T=[]; pos=None; pend=None; eq=cap
    def close(px,b,why):
        nonlocal eq,pos
        eq+=pos['w']*pos['q']*(px-pos['pe'])-fee*pos['q']*(px+pos['pe']); T.append({**pos,'px':px,'t1':b['openTime'],'why':why}); pos=None
    for i,b in enumerate(B):
        if pend:                                                        # fills at this open
            if pos and pos['w']==-pend['w']: close(b['open'],b,'rev')
            if not pos: pos=dict(w=pend['w'],q=pend['q'],pe=b['open'],t0=b['openTime'],st=b['open']-pend['w']*pend['r'],ext=b['open'])
            pend=None
        if pos:
            w,s=pos['w'],pos['st']
            if (w==1 and b['low']<=s) or (w==-1 and b['high']>=s): close(min(s,b['open']) if w==1 and pos['t0']!=b['openTime'] else max(s,b['open']) if w==-1 and pos['t0']!=b['openTime'] else s,b,'stop')
        if pos:                                                         # trail at the close
            w=pos['w']; pos['ext']=max(pos['ext'],b['high']) if w==1 else min(pos['ext'],b['low'])
            if A[i] is not None: pos['st']=max(pos['st'],pos['ext']-tr*A[i]) if w==1 else min(pos['st'],pos['ext']+tr*A[i])
        p=i-N
        if p-N>=0:
            if all(B[j]['high']<=B[p]['high'] for j in range(p-N,p)) and all(B[j]['high']<B[p]['high'] for j in range(p+1,i+1)): H=B[p]['high']; uh=False
            if all(B[j]['low']>=B[p]['low'] for j in range(p-N,p)) and all(B[j]['low']>B[p]['low'] for j in range(p+1,i+1)): L=B[p]['low']; ul=False
        up=H is not None and not uh and b['close']>H; dn=L is not None and not ul and b['close']<L; uh|=up; ul|=dn
        k=(b['openTime']//60000%1440)//tfmin; h=hist.setdefault(k,[]); r=b['volume']/(sum(h[-20:])/20) if len(h)>=20 and sum(h[-20:])>0 else 0.; h.append(b['volume'])
        if A[i] is None: continue
        dist=sl*A[i]; loc=(b['close']-b['low'])/(b['high']-b['low']) if b['high']>b['low'] else .5; base=2*fee*b['close']/dist*100<=gate and (not vol or r>=rv); w=0
        if up and base and side>=0 and (not dow or dirn[day[i]]>0) and (not can or loc>=.75): w=1
        if dn and base and side<=0 and (not dow or dirn[day[i]]<0) and (not can or loc<=.25): w=-1
        if w and (pos is None or pos['w']!=w):
            m2m=eq+(pos['w']*pos['q']*(b['close']-pos['pe'])-fee*pos['q']*pos['pe'] if pos else 0); q=math.floor(min(m2m*risk/100/dist,m2m*lev/b['close'])/step+1e-9)*step; tk=max(1,math.floor(dist/tick+.5))
            if q>0: pend=dict(w=w,q=q,r=tk*tick)
    return T,pos,eq
if __name__=='__main__':
    B=json.load(open(sys.argv[1])); P=json.load(open(sys.argv[2]))['closed']; tick,tf=float(sys.argv[3]),int(sys.argv[4]); kw=json.loads(sys.argv[5]) if len(sys.argv)>5 else {}
    T,op,eq=backtest(B,tick,.001,tf,**kw); f=lambda t:datetime.fromtimestamp(t/1000,timezone.utc).strftime('%Y-%m-%d %H:%M')
    A={(int(x['entry_time']),1 if x['size']>0 else -1):x for x in P}; C={(t['t0'],t['w']):t for t in T}; both=sorted(A.keys()&C.keys()); bad=[k for k in both if abs(A[k]['exit_price']-C[k]['px'])>tick*1.01 or int(A[k]['exit_time'])!=C[k]['t1']]; de=max((abs(A[k]['entry_price']-C[k]['pe']) for k in both),default=0); dq=max((abs(abs(A[k]['size'])/C[k]['q']-1) for k in both),default=0)
    print(f"{sys.argv[2].split('/')[-1]:24s} {kw} pine={len(P)} python={len(T)} matched={len(both)} onlyPine={len(A.keys()-C.keys())} onlyPython={len(C.keys()-A.keys())} | entry diff max={de:.4f} | exits that differ={len(bad)} | size diff max={100*dq:.2f}% | net pine={sum(x['profit'] for x in P):.0f} python={eq-10000:.0f}")
    for k in sorted(A.keys()-C.keys())[:5]: print('   only pine',f(k[0]),k[1],f(A[k]['exit_time']))
    for k in sorted(C.keys()-A.keys())[:5]: print('   only python',f(k[0]),k[1],C[k]['why'],f(C[k]['t1']))
    for k in bad[:6]: print('   exit differs',f(k[0]),k[1],f(A[k]['exit_time']),A[k]['exit_price'],A[k].get('exit_comment'),'| py',C[k]['why'],f(C[k]['t1']),C[k]['px'])
