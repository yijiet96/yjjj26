"""What the TradingView continuous chart does to the 28-year TX rule: it switches to the next month at 15:00 on the day before the last trading day, so (without back-adjustment) the settlement-day 'previous close' belongs to the old contract.
Also: more conservative fills (whole-point entry, exit at the official last best bid/ask)."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
from tx_daily_noise import *
d=pd.read_parquet(f'{R}/data/pq/TX_daily_all.parquet'); d=d[(d.c=='TX')&(d.exp.astype(str).str.fullmatch(r'\d{6}'))&(d.sess.fillna('D')=='D')].copy(); d['date']=pd.to_datetime(d.date); d=d.dropna(subset=['open','high','low','close']); d=d[(d.open>0)&(d.volume>0)].sort_values(['exp','date'])
d['pc']=d.groupby('exp').close.shift(1); d['bid']=pd.to_numeric(d['最後最佳買價'],errors='coerce'); d['ask']=pd.to_numeric(d['最後最佳賣價'],errors='coerce'); last=d.groupby('exp').date.max(); d['last']=d.exp.map(last)
# TradingView style: nearest contract whose last trading day is AFTER today
tv=d[d['last']>d.date].sort_values(['date','exp']).groupby('date').first().sort_index(); tv['roll']=tv.exp!=tv.exp.shift(1); raw=tv.copy(); raw['pc']=raw.close.shift(1); op=raw.copy(); op.loc[op.roll,'pc']=op.open[op.roll]
base=tx(); W=(('1998-07-01','2007-01-01'),('2007-01-01','2013-01-01'),('2013-01-01','2020-01-01'),('2020-01-01','2027-01-01'),('2013-01-01','2027-01-01'))
print('roll days',int(tv.roll.sum()),' fake gap (|new open contract prev close - old close|) 2026 median', round((tv.pc-raw.pc)[tv.roll&(tv.index>='2026')].abs().median(),0),' 2020+ median',round((tv.pc-raw.pc)[tv.roll&(tv.index>='2020')].abs().median(),0))
for nm,x in (('research: most active contract',base),('TV chart, back-adjusted',tv),('TV chart, not adjusted',raw),('TV chart, open only on roll day',op)):
    t=rule(x,1.); [show(nm[:32],t,*w) for w in W]; q=t[t.d.isin(tv.index[tv.roll])]; z=q[q.d>='2013']; print('    roll days only 2013+: n',len(z),'gross bp',round(1e4*z.g.mean(),1))
# conservative fills
f=d.loc[d.groupby('date').volume.idxmax()].set_index('date').sort_index(); t=rule(base,1.); t['bid']=t.d.map(f.bid); t['ask']=t.d.map(f.ask); ok=(t.bid>0)&(t.ask>0)&(t.ask>=t.bid)&((t.ask-t.bid)/t.ex<.01); t['ent2']=np.where(t.dir>0,np.ceil(t.ent),np.floor(t.ent)); t['ex2']=np.where(ok,np.where(t.dir>0,t.bid,t.ask),t.ex)
print('trades with usable last bid/ask',int(ok.sum()),'of',len(t)); u=t.copy(); u['ent'],u['ex']=u.ent2,u.ex2; u['g']=u.dir*(u.ex/u.ent-1); [show('whole-point entry, bid/ask exit',u,*w) for w in W]
for nm,extra in (('MTX: 1.0 pt first trade + 1.0 pt commission + tax',2.0),('TX: 1.7 pt first trade + 0.5 pt commission + tax',2.2),('TMF: 1.0 pt first trade + 3.0 pt commission + tax',4.0)):
    v=u.copy(); v['ex']=v.ex-v.dir*(extra+4e-5*v.ex); v['g']=v.dir*(v.ex/v.ent-1); print('all-in',nm); [show('   net',v,a,z,0) for a,z in (('2013-01-01','2020-01-01'),('2020-01-01','2027-01-01'),('2021-12-24','2027-01-01'),('2013-01-01','2027-01-01'))]
    for a in ('2020-01-01','2021-12-24'):
        x=v[v.d>=a]; wk=(x.d-pd.Timestamp('1998-01-05')).dt.days//7; pts=(x.dir*(x.ex-x.ent)); b=boot(pts/1.,wk); print(f'      points per trade since {a}: {pts.mean():+.1f} [{b[0]:+.1f},{b[1]:+.1f}] n={len(x)}')
