"""Per-trade result after costs with 95% interval, Nasdaq versus Taiwan futures. Numbers come from notes/fixed.txt, notes/fresh_quarters.txt and notes/tx_roll.txt."""
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams['font.family']='WenQuanYi Zen Hei'; plt.rcParams['axes.unicode_minus']=False
INK,INK2,GRID,S1='#191919','#666666','#e6e6e6','#257de0'
R=[('那斯達克期貨','2015–2019',2.68,-1.2,6.8,734),('那斯達克期貨','2020–2025/7',4.94,.2,9.9,752),('那斯達克期貨','2025/8–2026/12（推估）',8.5,-1.8,18.8,191),('台指期（小台）','2013–2019',.7,-2.2,3.6,971),('台指期（小台）','2020–2026',1.9,-2.8,6.9,922)]
Y=[5.6,4.6,3.6,1.6,.6]; f,a=plt.subplots(figsize=(10,5.2),dpi=200); f.subplots_adjust(left=.27,right=.80,top=.79,bottom=.15)
for y,(g,p,m,l,h,n) in zip(Y,R):
    a.plot([l,h],[y,y],color=S1,lw=2.4,solid_capstyle='round',zorder=3); a.scatter([m],[y],s=95,color=S1,edgecolor='white',lw=1.6,zorder=4)
    a.text(-7.0,y,p,ha='right',va='center',fontsize=11.5,color=INK); a.text(26.2,y,f'{m:+.1f}（{l:+.1f} 到 {h:+.1f}）',ha='left',va='center',fontsize=11,color=INK); 
for y,t in ((6.35,'那斯達克，扣 2 bp 成本'),(2.35,'台指期小台，扣較保守的成本')): a.text(-7.0,y,t,ha='right',va='center',fontsize=11.5,color=INK,weight='bold')
a.axvline(0,color=INK2,lw=1.1,zorder=2); a.text(0,6.75,'不賺不賠',ha='center',va='bottom',fontsize=10,color=INK2)
a.set_xlim(-6,25); a.set_ylim(.1,6.7); a.set_yticks([]); a.set_xticks([-5,0,5,10,15,20,25]); a.grid(axis='x',color=GRID,lw=.8,zorder=0); a.tick_params(colors=INK2,length=0,labelsize=10.5); [s.set_visible(False) for s in a.spines.values()]
f.text(.03,.945,'扣掉成本後，兩個市場都只剩一點點；那斯達克多一些',fontsize=15.5,color=INK,weight='bold',va='center'); f.text(.03,.885,'每筆平均報酬與 95% 區間（bp＝萬分之一）。區間碰到 0，代表還分不出有沒有賺',fontsize=11,color=INK2,va='center')
f.text(.03,.055,'同一套規則：碰到上下緣進場、收盤平倉。那斯達克含災難停損：前兩列用期貨 1 分鐘資料，第三列用 QQQ 小時線推估。台指期用日行情，沒有停損。\n兩個市場的差距在統計上還分不出來。資料：Hugging Face 公開 1 分鐘資料集、Yahoo Finance、臺灣期貨交易所；自行計算',fontsize=9,color=INK2,va='center'); f.savefig('/home/user/yjjj26/tradingview-strategy/images/net_by_market.png',facecolor='white')
