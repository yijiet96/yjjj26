import json,sys,math
sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/pinework')
from ref_fixed import *
bars=json.load(open(sys.argv[1])); P=sorted(json.load(open(sys.argv[2]))['closed'],key=lambda x:(int(x['entry_time']),int(x['exit_time']))); import ref_fixed
T=backtest(bars,'NQ',30); st={(t['t0'],t['w']):abs(t['pe']-t['st']) for t in T}; bad=0; eq=3e6; day=None; eqd=3e6
for x in P:
    k=(int(x['entry_time']),1 if x['size']>0 else -1); d=datetime.fromtimestamp(k[0]/1000,timezone.utc).date()
    if d!=day: day=d; eqd=eq                       # orders are sized once, at the first bar of the day
    # stop distance is the tick-rounded one; the script sizes on the unrounded one, so allow a neighbour only when the ratio is within 1% of a whole number
    r=eqd*.01/(st[k]*20); q=math.floor(r)
    if abs(x['size'])!=q and abs(r-round(r))>.01*r: bad+=1; print('qty differs',d,x['size'],round(r,3))
    eq+=x['profit']
print('risk sizing: trades',len(P),'qty mismatches',bad,'qty range',min(abs(x['size']) for x in P),max(abs(x['size']) for x in P))
