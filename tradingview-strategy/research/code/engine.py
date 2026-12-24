"""Event-driven backtester. Signals on closed bars (timeframe T), fills and stops on 5m path."""
import numpy as np
from numba import njit
@njit
def put(out,m,ei,xi,d,ent,px,risk,g,cost,fund,mfe,reason,sb):
    out[m,0]=ei; out[m,1]=xi; out[m,2]=d; out[m,3]=ent; out[m,4]=px; out[m,5]=risk; out[m,6]=g; out[m,7]=cost; out[m,8]=fund; out[m,9]=mfe; out[m,10]=reason; out[m,11]=sb
@njit(cache=True)
def run(o5,h5,l5,c5,t5,i1, C,A, sig, stopd, trail_k, tp_r, maxbars, exitsig, fee, slip, ft, fr, t_start, t_end, long_ok, short_ok, trail_from_close):
    """i1[i] = index of the first 5m bar AFTER signal bar i (its close == open of that 5m bar).
    exitsig[i] = +1 closes longs, -1 closes shorts, 2 closes both (at next open).
    Returns trade matrix: entry_i5, exit_i5, dir, entry, exit, stop0, gross_frac, cost_frac, fund_frac, mfe_R, reason, sigbar"""
    n5=len(o5); nb=len(C); out=np.zeros((nb,12)); m=0
    pos=0; ent=stop=tp=risk=ext=0.0; ei=0; sb=0; bars=0; fund=0.0; mfe=0.0
    pend=0; pend_exit=False; ps=0.0; psb=0
    fi=0
    b=0                                    # index of the next signal bar to close
    while b<nb and i1[b]<=0: b+=1
    for k in range(n5):
        # signal bars that closed exactly at the open of this 5m bar
        while b<nb and i1[b]==k:
            if pos!=0:
                bars+=1
                if trail_k>0:
                    if pos==1:
                        ns=ext-trail_k*A[b]
                        if ns>stop: stop=ns
                    else:
                        ns=ext+trail_k*A[b]
                        if ns<stop: stop=ns
                if maxbars>0 and bars>=maxbars: pend_exit=True
                if exitsig[b]==2 or exitsig[b]==pos: pend_exit=True
            s=sig[b]
            if s!=0 and t5[k]>=t_start and t5[k]<t_end and not np.isnan(stopd[b]) and stopd[b]>0:
                if (s==1 and long_ok) or (s==-1 and short_ok):
                    if pos==0 or s==-pos: pend=s; ps=stopd[b]; psb=b
            b+=1
        # exits decided on the signal bar close, filled at this open
        if pos!=0 and (pend_exit or (pend!=0 and pend==-pos)):
            px=o5[k]*(1-slip*pos); r=1.0
            g=pos*(px/ent-1); put(out,m,ei,k,pos,ent,px,risk,g,fee*(1+px/ent),fund,mfe,1.0,sb); m+=1; pos=0
        pend_exit=False
        if pos==0 and pend!=0:
            pos=pend; ent=o5[k]*(1+slip*pos); risk=ps; stop=ent-pos*ps; tp=ent+pos*tp_r*ps if tp_r>0 else np.nan
            ei=k; sb=psb; bars=0; fund=0.0; mfe=0.0; ext=ent
            while fi<len(ft) and ft[fi]<=t5[k]: fi+=1
        pend=0
        if pos!=0:
            # funding stamps strictly after entry
            while fi<len(ft) and ft[fi]<=t5[k]:
                if ft[fi]>t5[ei]: fund+=pos*fr[fi]
                fi+=1
            hit=False
            if pos==1:
                if o5[k]<=stop and k>ei: px=o5[k]; hit=True; rs=2.0
                elif l5[k]<=stop: px=stop; hit=True; rs=2.0
                elif tp_r>0 and h5[k]>=tp: px=tp; hit=True; rs=3.0
            else:
                if o5[k]>=stop and k>ei: px=o5[k]; hit=True; rs=2.0
                elif h5[k]>=stop: px=stop; hit=True; rs=2.0
                elif tp_r>0 and l5[k]<=tp: px=tp; hit=True; rs=3.0
            if hit:
                if rs==2.0: px=px*(1-slip*pos)
                g=pos*(px/ent-1); put(out,m,ei,k,pos,ent,px,risk,g,fee*(1+px/ent),fund,mfe,rs,sb); m+=1; pos=0
            else:
                if trail_from_close: 
                    if pos==1 and c5[k]>ext: ext=c5[k]
                    if pos==-1 and c5[k]<ext: ext=c5[k]
                else:
                    if pos==1 and h5[k]>ext: ext=h5[k]
                    if pos==-1 and l5[k]<ext: ext=l5[k]
                f=(pos*(c5[k]-ent))/risk
                if f>mfe: mfe=f
            if pos!=0 and t5[k]>=t_end+30*86400: # never carry far beyond the window
                px=c5[k]; g=pos*(px/ent-1); put(out,m,ei,k,pos,ent,px,risk,g,fee*(1+px/ent),fund,mfe,4.0,sb); m+=1; pos=0
        if m>=nb-1: break
    if pos!=0:
        px=c5[n5-1]; g=pos*(px/ent-1); put(out,m,ei,n5-1,pos,ent,px,risk,g,fee*(1+px/ent),fund,mfe,4.0,sb); m+=1
    return out[:m]
COLS=['ei','xi','dir','entry','exit','risk','gross','cost','fund','mfe','reason','sb']
