import pandas as pd,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.path import Path; from matplotlib.patches import PathPatch
plt.rcParams['font.family']='WenQuanYi Zen Hei'; plt.rcParams['axes.unicode_minus']=False
t=pd.read_parquet('/tmp/claude-0/s/888549861290/scratchpad/data/tx_daily_noise.parquet'); y=1e4*t.groupby(t.d.dt.year).g.mean(); INK,INK2,GRID,S1='#191919','#666666','#e6e6e6','#257de0'
f,a=plt.subplots(figsize=(10,5.4),dpi=200); f.subplots_adjust(left=.065,right=.985,top=.80,bottom=.135)
def bar(x,v,w=.62):
    s=1 if v>=0 else -1; r=min(.10,w/2); ry=min(.9,abs(v)/2)*s; l,q=x-w/2,x+w/2
    p=Path([(l,0),(l,v-ry),(l,v),(l+r,v),(q-r,v),(q,v),(q,v-ry),(q,0),(l,0)],[1,2,3,3,2,3,3,2,79]); a.add_patch(PathPatch(p,fc=S1,ec='none',zorder=3))
for k,v in y.items(): bar(k,v)
a.set_xlim(1997.3,2026.8); a.set_ylim(-9,72); a.set_yticks([0,20,40,60]); a.grid(axis='y',color=GRID,lw=.8,zorder=0); a.axhline(0,color=INK2,lw=.9,zorder=4)
a.set_xticks(range(1998,2027,4)); a.tick_params(colors=INK2,length=0,labelsize=11); [s.set_visible(False) for s in a.spines.values()]
a.axhline(2,color=INK2,lw=1.5,ls=(0,(6,4)),zorder=5); a.annotate('目前的成本約 2 bp（推估；以前指數低，比例更高）',(2026.7,2),xytext=(2026.7,14.5),ha='right',color=INK2,fontsize=10.5,arrowprops=dict(arrowstyle='-',color=INK2,lw=.7))
for k in (1998,2011,2021): a.text(k,y[k]+(1.3 if y[k]>0 else -1.3),f'{y[k]:+.1f}',ha='center',va='bottom' if y[k]>0 else 'top',color=INK,fontsize=10.5,bbox=dict(fc='white',ec='none',pad=1.2),zorder=6)
for p,q in ((1998,2006),(2007,2012),(2013,2019),(2020,2026)):
    x=t[(t.d.dt.year>=p)&(t.d.dt.year<=q)]; a.plot([p-.3,q+.3],[66,66],color=INK2,lw=.9); a.text((p+q)/2,67,f'{p}–{q} 平均 {1e4*x.g.mean():+.1f}',ha='center',va='bottom',color=INK,fontsize=10.5)
f.text(.065,.935,'台指期日盤走出平常範圍後，平均會延續到收盤；但近年的幅度小很多',fontsize=15.5,color=INK,weight='bold',va='center'); f.text(.065,.875,f'每筆平均報酬（扣成本前，bp＝萬分之一），逐年。共 {len(t):,} 筆交易，{int((y>0).sum())} 個年度為正、{int((y<=0).sum())} 個為負',fontsize=11,color=INK2,va='center')
f.text(.065,.035,'資料：臺灣期貨交易所每日行情，一般交易時段，1998-07 至 2026-12；自行計算',fontsize=9.5,color=INK2); f.savefig('/home/user/yjjj26/tradingview-strategy/images/tx_yearly.png',facecolor='white')
