"""More TX chart shapes for the Pine check: 15-minute bars (all sessions), 30-minute bars with the day session only, 15-minute day session only, and the old TradingView grid (30-minute bars at 08:30, 09:00, ...)."""
import pandas as pd
R='/tmp/claude-0/s/888549861290/scratchpad'
def out(d,f): d.to_json(f,orient='records'); print(f.split('/')[-1],len(d),pd.to_datetime(d.openTime.iloc[[0,-1]],unit='ms').tolist())
t=pd.read_parquet(f'{R}/data/pq/TX_ticks_1m.parquet'); t=t[(t.c=='TX')&(t.exp.str.len()==6)].copy(); t['day']=(t.m+pd.Timedelta(hours=9)).dt.normalize(); v=t.groupby(['day','exp']).volume.sum().reset_index().sort_values('volume').groupby('day').tail(1).set_index('day').exp; t=t[t.exp==t.day.map(v)].sort_values('m')
h=t.m.dt.hour*60+t.m.dt.minute; t['m']=t.m.where(~h.isin([825,300]),t.m-pd.Timedelta(minutes=1)); h=t.m.dt.hour*60+t.m.dt.minute; dayS=(h>=525)&(h<825); print('minutes outside both sessions',int((~dayS&(h>=300)&(h<900)).sum()))
def bars(x,n,grid=False):
    x=x.copy(); hh=x.m.dt.hour*60+x.m.dt.minute; ds=(hh>=525)&(hh<825); base=x.m.dt.normalize()+pd.to_timedelta((ds.map({True:525,False:0}) if not grid else 0),unit='m'); k=((x.m-base).dt.total_seconds()//(60*n)).astype(int); x['b']=base+pd.to_timedelta(k*n,unit='m')
    a=x.groupby('b').agg(open=('open','first'),high=('high','max'),low=('low','min'),close=('close','last'),volume=('volume','sum')).reset_index(); a['openTime']=(a.b.dt.tz_localize('Asia/Taipei').dt.tz_convert('UTC').dt.tz_localize(None)).astype('datetime64[ms]').astype('int64'); print(a.groupby(a.b.dt.strftime('%H:%M')).size().to_dict()); return a.drop(columns='b')
out(bars(t,15),f'{R}/pinework/tx_15m.json'); out(bars(t[dayS],30),f'{R}/pinework/tx_30m_day.json'); out(bars(t[dayS],15),f'{R}/pinework/tx_15m_day.json'); out(bars(t,30,True),f'{R}/pinework/tx_30m_oldgrid.json')
