"""Independent plain-Python version of the fixed-level mode on the same chart bars as the Pine script. Written from the rule text. Compares every trade."""
import json,sys,math
from datetime import datetime,timezone
from statistics import mean
sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/pinework')
from ref_intraday import CFG,sessions,ends
def path(b):
    o,h,l,c=b['open'],b['high'],b['low'],b['close']; return [o,h,l,c] if h-o<o-l else [o,l,h,c]
def walk(b,pos,orders,sl,T,first_active=True):
    """Move along open-high-low-close (the nearer extreme first). orders: {1:level,-1:level} resting stop entries with n stop ticks. Returns pos."""
    p=path(b); cur=p[0]
    def fill(w,px):
        nonlocal pos
        if pos: pos.update(t1=b['openTime'],px=px+w*sl,why='rev'); T.append(pos)
        e=px+w*sl; pos=dict(w=w,t0=b['openTime'],pe=e,st=e-w*orders[w][1]); del orders[w]
    def out(px): 
        nonlocal pos
        pos.update(t1=b['openTime'],px=px-pos['w']*sl,why='stop'); T.append(pos); pos=None
    # at the open
    if pos and (cur<=pos['st'] if pos['w']==1 else cur>=pos['st']): out(cur)
    for w in (1,-1):
        if w in orders and (cur>=orders[w][0] if w==1 else cur<=orders[w][0]): fill(w,cur)
    for nx in p[1:]:
        while True:
            ev=[]                                       # next event on the way from cur to nx
            up=nx>cur
            if pos and ((pos['w']==1 and not up and nx<=pos['st']) or (pos['w']==-1 and up and nx>=pos['st'])): ev.append((abs(pos['st']-cur),0,'s'))
            if up and 1 in orders and nx>=orders[1][0]: ev.append((max(0,orders[1][0]-cur),1,1))
            if not up and -1 in orders and nx<=orders[-1][0]: ev.append((max(0,cur-orders[-1][0]),1,-1))
            if not ev: break
            _,_,k=min(ev)
            if k=='s': q=pos['st']; out(q); cur=q
            else: q=orders[k][0]; fill(k,q); cur=q
        cur=nx
    return pos
def backtest(bars,sym,tf,vol=False,dow=False,candle=False,side=0,look=14,ks=.5,flat=5,slip=2,mult=1.):
    c=CFG[sym]; tk=c['tick']; S=sessions(bars,c); nxt={b['openTime']:bars[i+1] for i,b in enumerate(bars[:-1])}; T=[]; sl=slip*tk; closes=[]; rng=[]; mv=[]; vols=[]; ema=None; yl=.5
    for d,ses in enumerate(S):
        o0=ses[0][1]['open']; pc=closes[-1] if closes else None
        if pc is not None: ema=pc if ema is None else ema+(pc-ema)*2/21
        orders={}; pos=None; done=False
        if d>=look:
            s=mean(mv[-look:]); U=math.ceil(max(o0,pc)*(1+mult*s)/tk)*tk; D=math.floor(min(o0,pc)*(1-mult*s)/tk)*tk; n=max(1,math.floor(ks*mean(rng[-look:])/tk+.5))*tk
            v=vols[-1]/mean(vols[-21:-1])>1 if len(vols)>=21 else False; okL=side>=0 and (not vol or v) and (not dow or pc>ema) and (not candle or yl>=.75); okS=side<=0 and (not vol or v) and (not dow or pc<ema) and (not candle or yl<=.25)
            if okL: orders[1]=(U,n)
            if okS: orders[-1]=(D,n)
        if ses[0][0]+tf>=ends(c,ses)-flat: orders={}
        for k,(m,b) in enumerate(ses):
            if k: pos=walk(b,pos,orders,sl,T)
            if m+tf>=ends(c,ses)-flat:
                orders={}; done=True
                if pos: pos.update(t1=b['openTime'],px=b['close']-pos['w']*sl,why='close'); T.append(pos); pos=None
        nb=nxt.get(ses[-1][1]['openTime'])
        if nb and not done and (pos or orders):         # half day
            pos=walk(nb,pos,orders,sl,T)
            if pos: pos.update(t1=nb['openTime'],px=nb['close']-pos['w']*sl,why='orphan'); T.append(pos)
        h=max(b['high'] for _,b in ses); l=min(b['low'] for _,b in ses); cl=ses[-1][1]['close']; closes.append(cl); rng.append(h-l); mv.append(abs(cl/o0-1)); vols.append(sum(b['volume'] for _,b in ses)); yl=(cl-l)/(h-l) if h>l else .5
    return T
if __name__=='__main__':
    bars=json.load(open(sys.argv[1])); P=json.load(open(sys.argv[2]))['closed']; kw=json.loads(sys.argv[5]) if len(sys.argv)>5 else {}; T=backtest(bars,sys.argv[3],int(sys.argv[4]),**kw)
    A={(int(x['entry_time']),1 if x['size']>0 else -1):x for x in P}; B={(t['t0'],t['w']):t for t in T}; both=A.keys()&B.keys(); f=lambda t:datetime.fromtimestamp(t/1000,timezone.utc).strftime('%Y-%m-%d %H:%M')
    de=[k for k in both if abs(A[k]['entry_price']-B[k]['pe'])>1e-6]; bad=[k for k in both if abs(A[k]['exit_price']-B[k]['px'])>1e-6 or int(A[k]['exit_time'])!=B[k]['t1']]; g=[t['w']*(t['px']/t['pe']-1) for t in T]
    print(f"{sys.argv[2].split('/')[-1]:26s} {kw} pine={len(P)} python={len(T)} matched={len(both)} onlyPine={len(A.keys()-B.keys())} onlyPython={len(B.keys()-A.keys())} entry differs={len(de)} exit differs={len(bad)} | after slippage {1e4*mean(g) if g else 0:+.2f}bp per trade, win {sum(x>0 for x in g)/max(1,len(g)):.2f}")
    for k in sorted(A.keys()-B.keys())[:5]: print('   only pine',f(k[0]),k[1],A[k]['entry_price'],A[k]['exit_comment'],f(A[k]['exit_time']))
    for k in sorted(B.keys()-A.keys())[:5]: print('   only python',f(k[0]),k[1],B[k]['pe'],B[k]['why'],f(B[k]['t1']))
    for k in sorted(de)[:4]: print('   entry differs',f(k[0]),k[1],A[k]['entry_price'],B[k]['pe'])
    for k in sorted(bad)[:8]: print('   exit differs',f(k[0]),k[1],A[k]['exit_comment'],f(A[k]['exit_time']),A[k]['exit_price'],'| py',B[k]['why'],f(B[k]['t1']),B[k]['px'],'stop',B[k]['st'])
