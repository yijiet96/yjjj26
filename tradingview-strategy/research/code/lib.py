"""Shared research library: resampling, indicators (Pine-compatible), swing structure, event-driven backtester.
All signals are known only at the close of their bar; fills happen on the next execution bar's open."""
import os, numpy as np, pandas as pd
from numba import njit
BASE=os.environ.get('RBASE','/tmp/claude-0/s/888549861290/scratchpad/data')
CRYPTO12="BTCUSDT ETHUSDT XRPUSDT LTCUSDT LINKUSDT BCHUSDT YFIUSDT SUSHIUSDT XLMUSDT ADAUSDT EOSUSDT BNBUSDT".split()

def load5m(sym):
    d=pd.read_parquet(f'{BASE}/pq/{sym}_5m.parquet')
    d['t']=d.ts.astype('datetime64[ms, UTC]').astype('int64')//1000   # epoch seconds
    return d

def resample(d,minutes):
    """OHLCV bars labelled by open time (epoch-aligned like TradingView for 24/7 markets)."""
    s=minutes*60; b=d.t.to_numpy()//s*s
    chg=np.r_[True,b[1:]!=b[:-1]]; i0=np.flatnonzero(chg); i1=np.r_[i0[1:],len(b)]
    o=d.open.to_numpy()[i0]; c=d.close.to_numpy()[i1-1]
    h=np.maximum.reduceat(d.high.to_numpy(),i0); l=np.minimum.reduceat(d.low.to_numpy(),i0)
    v=np.add.reduceat(d.volume.to_numpy(float),i0)
    tb=np.add.reduceat(d.taker_buy_volume.to_numpy(float),i0) if 'taker_buy_volume' in d else np.full(len(i0),np.nan)
    return dict(t=b[i0],o=o,h=h,l=l,c=c,v=v,tb=tb,i0=i0,i1=i1,sec=s)

@njit(cache=True)
def rma(x,n):
    out=np.full(len(x),np.nan); s=0.0; k=0; prev=np.nan
    for i in range(len(x)):
        if np.isnan(prev):
            if np.isnan(x[i]): continue
            s+=x[i]; k+=1
            if k==n: prev=s/n; out[i]=prev
        else:
            prev=(prev*(n-1)+x[i])/n; out[i]=prev
    return out
@njit(cache=True)
def sma(x,n):
    out=np.full(len(x),np.nan); s=0.0
    for i in range(len(x)):
        s+=x[i]
        if i>=n: s-=x[i-n]
        if i>=n-1: out[i]=s/n
    return out
def ema(x,n):
    a=2/(n+1); out=np.empty_like(x); return _ema(x,a,out)
@njit(cache=True)
def _ema(x,a,out):
    p=x[0]; out[0]=p
    for i in range(1,len(x)):
        p=a*x[i]+(1-a)*p; out[i]=p
    return out
def true_range(b):
    pc=np.r_[np.nan,b['c'][:-1]]
    tr=np.fmax(b['h']-b['l'],np.fmax(np.abs(b['h']-pc),np.abs(b['l']-pc))); tr[0]=b['h'][0]-b['l'][0]
    return tr
def atr(b,n=14): return rma(true_range(b),n)

@njit(cache=True)
def tod_mean(v,slot,nslot,days):
    """average volume of the previous `days` bars at the same time-of-day slot (current bar excluded)"""
    buf=np.zeros((nslot,days)); cnt=np.zeros(nslot,np.int64); s=np.zeros(nslot); out=np.full(len(v),np.nan)
    for i in range(len(v)):
        k=slot[i]
        if cnt[k]>=days: out[i]=s[k]/days
        p=cnt[k]%days
        s[k]+=v[i]-(buf[k,p] if cnt[k]>=days else 0.0); buf[k,p]=v[i]; cnt[k]+=1
    return out

@njit(cache=True)
def swings(h,l,L,R):
    """Confirmed pivots. Returns, per bar, the last two confirmed swing highs/lows as known at that bar's close."""
    n=len(h); sh1=np.full(n,np.nan); sh2=np.full(n,np.nan); sl1=np.full(n,np.nan); sl2=np.full(n,np.nan)
    newh=np.zeros(n,np.bool_); newl=np.zeros(n,np.bool_)
    a=b=c=d=np.nan
    for i in range(n):
        p=i-R
        if p-L>=0:
            ph=True; pl=True
            for j in range(p-L,i+1):
                if j==p: continue
                if j<p:
                    if h[j]>h[p]: ph=False
                    if l[j]<l[p]: pl=False
                else:
                    if h[j]>=h[p]: ph=False
                    if l[j]<=l[p]: pl=False
                if not ph and not pl: break
            if ph: b=a; a=h[p]; newh[i]=True
            if pl: d=c; c=l[p]; newl[i]=True
        sh1[i]=a; sh2[i]=b; sl1[i]=c; sl2[i]=d
    return sh1,sh2,sl1,sl2,newh,newl

@njit(cache=True)
def dow_state(c,sh1,sh2,sl1,sl2):
    """+1 higher-high & higher-low, -1 lower-high & lower-low; voided to 0 when price closes through the last swing against it"""
    n=len(c); st=np.zeros(n,np.int64)
    for i in range(n):
        s=0
        if not np.isnan(sh2[i]) and not np.isnan(sl2[i]):
            if sh1[i]>sh2[i] and sl1[i]>sl2[i]: s=1
            elif sh1[i]<sh2[i] and sl1[i]<sl2[i]: s=-1
            if s==1 and c[i]<sl1[i]: s=0
            if s==-1 and c[i]>sh1[i]: s=0
        st[i]=s
    return st

@njit(cache=True)
def breakouts(c,sh1,sl1,newh,newl):
    """first close beyond the latest confirmed swing level; each level can fire once"""
    n=len(c); up=np.zeros(n,np.bool_); dn=np.zeros(n,np.bool_); uh=False; ul=False
    for i in range(n):
        if newh[i]: uh=False
        if newl[i]: ul=False
        if not uh and not np.isnan(sh1[i]) and c[i]>sh1[i]:
            up[i]=not newh[i] or True; uh=True
        if not ul and not np.isnan(sl1[i]) and c[i]<sl1[i]:
            dn[i]=True; ul=True
    return up,dn

def htf_align(b,H,val):
    """value of the last CLOSED higher-timeframe bar at each lower-timeframe bar close"""
    close_l=b['t']+b['sec']; close_h=H['t']+H['sec']
    k=np.searchsorted(close_h,close_l,side='right')-1
    out=np.full(len(close_l),np.nan); ok=k>=0; out[ok]=np.asarray(val,float)[k[ok]]
    return out
