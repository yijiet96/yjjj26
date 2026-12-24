"""TAIFEX TX: front-month day/night sessions (daily file) and 1-minute bars from the 30-day tick files."""
import sys, os, glob, io, zipfile
import pandas as pd, numpy as np
from concurrent.futures import ProcessPoolExecutor
BASE=sys.argv[1]
def daily():
    parts=[]
    for f in sorted(glob.glob(os.path.join(BASE,'taifex_daily','TX_*.csv'))):
        t=open(f,'rb').read().decode('big5',errors='replace')
        x=pd.read_csv(io.StringIO(t),index_col=False,dtype=str); parts.append(x)
    d=pd.concat(parts,ignore_index=True); d.columns=[c.strip() for c in d.columns]
    d=d.rename(columns={'交易日期':'date','契約':'c','到期月份(週別)':'exp','開盤價':'open','最高價':'high','最低價':'low','收盤價':'close','成交量':'volume','結算價':'settle','未沖銷契約數':'oi','交易時段':'sess'})
    d['exp']=d.exp.str.strip(); d['c']=d.c.str.strip(); d=d[(d.c=='TX')&(d.exp.str.fullmatch(r'\d{6}'))]
    for k in ('open','high','low','close','volume','settle','oi'): d[k]=pd.to_numeric(d[k].str.replace(',',''),errors='coerce')
    d['date']=pd.to_datetime(d.date); d['sess']=d.sess.fillna('一般').str.strip().map({'一般':'D','盤後':'N'})
    d=d.dropna(subset=['open','close']); d=d[d.volume>0]
    # front contract = nearest expiry traded that day session, dropped on its last trading day -> choose by day-session volume of the PREVIOUS day (no look-ahead)
    print('rows',len(d),d.date.min(),d.date.max(),d.sess.value_counts().to_dict())
    d.to_parquet(os.path.join(BASE,'pq','TX_daily_all.parquet'))
def tick(f):
    z=zipfile.ZipFile(f); raw=z.read(z.namelist()[0]).decode('big5',errors='replace')
    x=pd.read_csv(io.StringIO(raw),dtype=str,index_col=False); x.columns=['d','c','exp','t','p','q','near','far','auc'][:len(x.columns)]
    x['c']=x.c.str.strip(); x['exp']=x.exp.str.strip(); x=x[x.c.isin(['TX','MTX','TMF'])&x.exp.str.fullmatch(r'\d{6}')]
    x['p']=pd.to_numeric(x.p,errors='coerce'); x['q']=pd.to_numeric(x.q,errors='coerce')/2
    x['ts']=pd.to_datetime(x.d.str.strip()+x.t.str.strip().str.zfill(6),format='%Y%m%d%H%M%S')
    x=x.sort_index(); x['m']=x.ts.dt.floor('min')
    g=x.groupby(['c','exp','m'],sort=True)
    b=g.agg(open=('p','first'),high=('p','max'),low=('p','min'),close=('p','last'),volume=('q','sum'),n=('p','size')).reset_index()
    return b
if __name__=='__main__':
    daily()
    with ProcessPoolExecutor(4) as ex: r=list(ex.map(tick,sorted(glob.glob(os.path.join(BASE,'taifex_tick','*.zip')))))
    b=pd.concat(r,ignore_index=True); b.to_parquet(os.path.join(BASE,'pq','TX_ticks_1m.parquet'))
    print(b.groupby(['c','exp']).volume.sum().sort_values(ascending=False).head(12)); print(b.m.min(),b.m.max(),len(b))
