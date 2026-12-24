"""Main strategy (Nasdaq, fixed level, .5 ADR stop, net of 2bp) next to simply holding QQQ: by year, by period, daily correlation; draws images/nq_yearly.png with --draw.
Until 2025-07-25: NQ minute data. From 2025-08-01: QQQ hourly bars (order inside the entry hour taken as favourable; calibration says this is off by less than 1bp per trade)."""
import sys,io,json,contextlib; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
with contextlib.redirect_stdout(io.StringIO()):
    from us_hourly import *
from fixed import nq,frun
a=frun(nq(),ks=.5)[['d','g']]; b=run_h(0,False)[['d','g']]; t=pd.concat([a[pd.to_datetime(a.d)<='2025-07-25'],b]); t['day']=pd.to_datetime(t.d); t['net']=t.g-2e-4
q=pd.DataFrame(json.load(open('/tmp/claude-0/s/888549861290/scratchpad/data/us_recent/QQQ_daily.json'))['data']); q['date']=pd.to_datetime(q.date); c=q.sort_values('date').set_index('date').Close.astype(float); r=c.pct_change()
s=t.groupby('day').net.sum().reindex(r.index).fillna(0.); rows=[]
print('year  strategy%  hold%   (sum of the year; hold = price only)')
for y in range(2015,2027):
    p=c[c.index<f'{y}-01-01'].iloc[-1]; e=c.loc[:f'{y}-12-31'].iloc[-1]; rows.append((y,100*s.loc[str(y)].sum(),100*(e/p-1))); print(y,'%+.1f'%rows[-1][1],'%+.1f'%rows[-1][2])
print('2025 until 07-25 %+.1f, from 08-01 %+.1f'%(100*s.loc['2025-01-01':'2025-07-31'].sum(),100*s.loc['2025-08-01':'2025-12-31'].sum()))
f=lambda v:100*(1-v/v.cummax()).max()
for u,z in (('2015-01-01','2019-12-31'),('2020-01-01','2025-07-25'),('2015-01-01','2025-07-25'),('2015-01-01','2026-12-23')):
    x=s.loc[u:z]; h=r.loc[u:z].fillna(0); n=len(x)/252; e=(1+x).cumprod(); w=(1+h).cumprod(); k=t[(t.day>=u)&(t.day<=z)]; pk=(1+k.sort_values('day').net).cumprod()
    print(u[:7],z[:7],'trades',len(k),'net/trade %+.2fbp'%(1e4*k.net.mean()),'| strategy/yr %+.1f maxDD %.1f (trade by trade %.1f) | hold/yr %+.1f maxDD %.1f | daily corr %.2f'%(100*(e.iloc[-1]**(1/n)-1),f(e),f(pk),100*(w.iloc[-1]**(1/n)-1),f(w),np.corrcoef(x,h)[0,1]))
    bad=h[h<=-.02].index; print('     days QQQ fell 2%% or more: %d, strategy mean %+.2f%%, made money on %.0f%% of them'%(len(bad),100*s.reindex(bad).mean(),100*(s.reindex(bad)>0).mean()))
m=s.loc['2015':].groupby(s.loc['2015':].index.to_period('M')).sum(); print('months with a loss %.0f%%'%(100*(m<0).mean()),'| worst month %.1f%%'%(100*m.min()),'| share of all profit from the best 3 years %.0f%%'%(100*sum(sorted(x[1] for x in rows)[-3:])/sum(x[1] for x in rows)))
if '--draw' in sys.argv:
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    plt.rcParams['font.family']='WenQuanYi Zen Hei'; plt.rcParams['axes.unicode_minus']=False; INK,INK2,GRID,S1,S2='#191919','#666666','#e6e6e6','#257de0','#c4c4c4'
    F,ax=plt.subplots(figsize=(11,5.6),dpi=200); F.subplots_adjust(left=.055,right=.985,top=.775,bottom=.165); x=np.arange(len(rows)); w=.36; A=np.array([k[1] for k in rows]); B=np.array([k[2] for k in rows])
    ax.bar(x-w/2-.015,A,w,color=S1,zorder=3,label='日內動能策略（扣成本）'); ax.bar(x+w/2+.015,B,w,color=S2,zorder=3,label='一直抱著 QQQ')
    for i,v in enumerate(A): ax.text(i-w/2-.015,v+(1.1 if v>=0 else -1.1),f'{v:+.0f}'if abs(v)>=1 else f'{v:+.1f}',ha='center',va='bottom' if v>=0 else 'top',fontsize=10.5,color=INK)
    for i,v in enumerate(B):
        if v<-20 or v>45: ax.text(i+w/2+.015,v+(1.1 if v>=0 else -1.1),f'{v:+.0f}',ha='center',va='bottom' if v>=0 else 'top',fontsize=10,color=INK2)
    ax.axhline(0,color=INK2,lw=1.1,zorder=4); ax.set_xticks(x); ax.set_xticklabels([str(k[0]) for k in rows]); ax.set_xlim(-.6,len(rows)-.4); ax.set_ylim(-40,62); ax.set_yticks([-40,-20,0,20,40,60]); ax.set_yticklabels([f'{v}%' for v in (-40,-20,0,20,40,60)]); ax.grid(axis='y',color=GRID,lw=.8,zorder=0); ax.tick_params(colors=INK2,length=0,labelsize=10.5); [k.set_visible(False) for k in ax.spines.values()]
    ax.legend(loc='upper left',bbox_to_anchor=(-.005,1.115),ncol=2,frameon=False,fontsize=11,labelcolor=INK,handlelength=1.1,handleheight=1.1,columnspacing=1.8)
    F.text(.03,.95,'平時小賺小賠，靠大波動的年份賺錢',fontsize=16,color=INK,weight='bold',va='center'); F.text(.03,.89,'那斯達克每年報酬（%），不開槓桿。策略長期賺得比抱著少，長處是大跌的日子常常賺錢',fontsize=11,color=INK2,va='center')
    F.text(.03,.05,'策略扣 2 bp 成本，含災難停損；QQQ 只算價格，不含股息；2026 年算到 12/23。2025 年 7 月以前用期貨 1 分鐘資料，8 月以後用 QQQ 小時線推估。\n資料：Hugging Face 公開 1 分鐘資料集、FinMind、Yahoo Finance；自行計算',fontsize=9,color=INK2,va='center'); F.savefig(sys.argv[-1],facecolor='white')
