"""Ninth freeze, test A: fixed-level daily rule on QQQ / SPY regular-session daily bars, fresh window 2025-08-01..2026-12-23."""
import sys,json,os,urllib.request; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
from tx_daily_noise import *
def get(s):
    f=f'{R}/data/us_recent/{s}_daily.json'
    if not os.path.exists(f):
        r=urllib.request.urlopen(f'https://api.finmindtrade.com/api/v4/data?dataset=USStockPrice&data_id={s}&start_date=2014-06-01&end_date=2026-12-23',timeout=60).read(); assert json.loads(r)['status']==200; open(f,'wb').write(r)
    d=pd.DataFrame(json.load(open(f))['data']); d['date']=pd.to_datetime(d.date); x=d.set_index('date').sort_index().rename(columns=dict(Open='open',High='high',Low='low',Close='close',Volume='volume'))[['open','high','low','close','volume']].astype(float); x=x[~x.index.duplicated()]; x['pc']=x.close.shift(1); return x
W=(('2015-01-01','2020-01-01'),('2020-01-01','2025-08-01'),('2025-08-01','2027-01-01'))
if __name__=='__main__':
    n=nq(); N=fromP(n)
    for s in ('QQQ','SPY'):
        x=get(s); bad=((x.high<x[['open','close']].max(axis=1)-1e-6)|(x.low>x[['open','close']].min(axis=1)+1e-6)); print(s,'rows',len(x),x.index[0].date(),x.index[-1].date(),'bad OHLC rows',int(bad.sum()),'gaps >6 days',int((x.index.to_series().diff().dt.days>6).sum())); x=x[~bad]; x['pc']=x.close.shift(1)
        if s=='QQQ':
            j=x.join(N,rsuffix='_nq',how='inner'); a=(j.close/j.open-1); b=(j.close_nq/j.open_nq-1); print('  open-to-close return correlation with NQ minute file',round(a.corr(b),4),'median abs diff bp',round(1e4*(a-b).abs().median(),1),'n',len(j))
        t=rule(x,1.); [show(f'{s} daily',t,*w) for w in W]; y=t.assign(y=t.d.dt.year).groupby('y').g.agg(['size','mean']); y['mean']=(1e4*y['mean']).round(1); print(y.T.to_string())
        z=t[t.d>='2025-08-01']; q=z.g.sort_values(); print(f'  fresh window: best 3 {[round(1e4*v) for v in q.tail(3)]} worst 3 {[round(1e4*v) for v in q.head(3)]} bp; median {1e4*z.g.median():.1f}; without best 3 {1e4*q.iloc[:-3].mean():+.1f}; by half-year', (1e4*z.groupby(z.d.dt.to_period("Q")).g.mean()).round(1).to_dict())
    t=rule(N,1.); [show('NQ minute file (check)',t,*w) for w in W[:2]]
