import pandas as pd
R='/tmp/claude-0/s/888549861290/scratchpad'
def out(d,f): d.to_json(f,orient='records'); print(f.split('/')[-1],len(d),pd.to_datetime(d.openTime.iloc[[0,-1]],unit='ms').tolist())
def res(x,rule):
    a=x.resample(rule,origin='epoch').agg(open=('open','first'),high=('high','max'),low=('low','min'),close=('close','last'),volume=('volume','sum')).dropna(subset=['open']); a['openTime']=a.index.as_unit('ms').astype('int64'); return a.reset_index(drop=True)
for s in ('BTCUSDT','ETHUSDT'):
    d=pd.read_parquet(f'{R}/data/pq/{s}_5m.parquet'); d.index=pd.to_datetime(d.ts,utc=True).dt.tz_localize(None)
    out(res(d['2022-01-01':'2026-11-30'],'2h'),f'{R}/pinework/{s[:3].lower()}_2h.json'); out(res(d['2021-01-01':'2026-11-30'],'4h'),f'{R}/pinework/{s[:3].lower()}_4h.json')
    if s=='BTCUSDT': out(res(d['2026-06-01':'2026-11-30'],'15min'),f'{R}/pinework/btc_15m.json')
# TX: front month by daily volume, all sessions, 30-minute bars aligned to 08:45 / 15:00
t=pd.read_parquet(f'{R}/data/pq/TX_ticks_1m.parquet'); t=t[(t.c=='TX')&(t.exp.str.len()==6)].copy(); t['day']=(t.m+pd.Timedelta(hours=9)).dt.normalize(); v=t.groupby(['day','exp']).volume.sum().reset_index().sort_values('volume').groupby('day').tail(1).set_index('day').exp; t=t[t.exp==t.day.map(v)].sort_values('m'); print('front months',v.value_counts().to_dict())
h=t.m.dt.hour*60+t.m.dt.minute; dayS=(h>=525)&(h<825); base=t.m.dt.normalize()+pd.to_timedelta(dayS.map({True:525,False:0}),unit='m'); k=((t.m-base).dt.total_seconds()//1800).astype(int); t['b']=base+pd.to_timedelta(k*30,unit='m')
a=t.groupby('b').agg(open=('open','first'),high=('high','max'),low=('low','min'),close=('close','last'),volume=('volume','sum')).reset_index(); a['openTime']=(a.b.dt.tz_localize('Asia/Taipei').dt.tz_convert('UTC').dt.tz_localize(None)).astype('datetime64[ms]').astype('int64'); out(a.drop(columns='b'),f'{R}/pinework/tx_30m.json'); print(a.groupby(a.b.dt.strftime('%H:%M')).size().to_dict())
