"""Turn Binance monthly zips into one parquet per symbol, with integrity checks."""
import sys, os, glob, zipfile, io
import pandas as pd, numpy as np
from concurrent.futures import ProcessPoolExecutor
BASE=sys.argv[1]
COLS=['open_time','open','high','low','close','volume','close_time','quote_volume','count','taker_buy_volume','taker_buy_quote_volume','ignore']
def norm_ms(s):
    s=s.astype('int64')
    return np.where(s>10**14, s//1000, s)   # tolerate microsecond stamps
def one(sym):
    fs=sorted(glob.glob(os.path.join(BASE,'binance5m',f'{sym}-*.zip')))
    parts=[]
    for f in fs:
        z=zipfile.ZipFile(f); raw=z.read(z.namelist()[0])
        hdr=0 if raw[:9]==b'open_time' else None
        d=pd.read_csv(io.BytesIO(raw),header=hdr,names=COLS)
        parts.append(d)
    d=pd.concat(parts,ignore_index=True)
    d['ts']=pd.to_datetime(norm_ms(d.open_time),unit='ms',utc=True)
    dup=int(d.ts.duplicated().sum()); d=d.drop_duplicates('ts').sort_values('ts')
    full=pd.date_range(d.ts.iloc[0],d.ts.iloc[-1],freq='5min')
    gaps=len(full)-len(d)
    bad=int(((d.high<d[['open','close']].max(axis=1)-1e-12)|(d.low>d[['open','close']].min(axis=1)+1e-12)).sum())
    zero=int((d.volume==0).sum())
    d=d[['ts','open','high','low','close','volume','quote_volume','count','taker_buy_volume','taker_buy_quote_volume']].reset_index(drop=True)
    d.to_parquet(os.path.join(BASE,'pq',f'{sym}_5m.parquet'))
    # funding
    ff=[]
    for f in sorted(glob.glob(os.path.join(BASE,'funding',f'{sym}-*.zip'))):
        z=zipfile.ZipFile(f); raw=z.read(z.namelist()[0])
        x=pd.read_csv(io.BytesIO(raw))
        ff.append(x)
    x=pd.concat(ff,ignore_index=True); x['ts']=pd.to_datetime(norm_ms(x['calc_time']),unit='ms',utc=True)
    x=x.rename(columns={'last_funding_rate':'rate','funding_interval_hours':'hours'})[['ts','rate','hours']].drop_duplicates('ts').sort_values('ts')
    x.to_parquet(os.path.join(BASE,'pq',f'{sym}_funding.parquet'))
    return f"{sym:10s} files={len(fs)} bars={len(d)} {d.ts.iloc[0]:%Y-%m-%d}->{d.ts.iloc[-1]:%Y-%m-%d} dup={dup} gaps={gaps} badOHLC={bad} zeroVol={zero} | funding n={len(x)} mean8h={x.rate.mean()*1e4:.3f}bp"
if __name__=='__main__':
    syms=sorted({os.path.basename(f).split('-')[0] for f in glob.glob(os.path.join(BASE,'binance5m','*.zip'))})
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(one,syms): print(r,flush=True)
