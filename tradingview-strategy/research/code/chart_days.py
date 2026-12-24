"""Two real Nasdaq days: the last winner and the last day that hit the disaster stop in the minute data (fixed rule for picking, so no cherry-picking)."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
from fixed import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
P=nq(); idx,o,h,l,c,v=P; n,M=c.shape; t=frun(P,ks=.5)
r=lambda x:pd.Series(x).rolling(14).mean().shift(1).to_numpy(); sg=r(np.abs(c[:,-1]/o[:,0]-1)); pc=np.r_[np.nan,c[:-1,-1]]; adr=r(h.max(1)-l.min(1)); U=np.maximum(o[:,0],pc)*(1+sg); D=np.minimum(o[:,0],pc)*(1-sg)
cnt=t.groupby('i').size(); one=t[t.i.map(cnt)==1]
one=one[one.em>=30]                                   # entries the resting orders could really have caught (placed 30 minutes after the open)
print(one.tail(12)[['d','dir','ent','ex','em','xm','why','g']].to_string())
win=one[one.g>0].iloc[-1]; los=one[one.why==1].iloc[-1]; print('win',win.d,'loss',los.d)
if '--draw' in sys.argv:
    plt.rcParams['font.family']='WenQuanYi Zen Hei'; plt.rcParams['axes.unicode_minus']=False
    INK,INK2,GRID,S1='#191919','#666666','#e6e6e6','#257de0'
    f,ax=plt.subplots(1,2,figsize=(12,5.4),dpi=200); f.subplots_adjust(left=.03,right=.985,top=.755,bottom=.17,wspace=.10)
    for a,x in zip(ax,(win,los)):
        i=int(x.i); m=np.arange(M); p=c[i]; q=int(x.xm)+1; a.plot(m[:q],p[:q],color=S1,lw=1.7,zorder=3); a.plot(m[q-1:],p[q-1:],color='#b9cfe8',lw=1.5,zorder=3)
        pts=x.dir*(x.ex-x.ent); lo=min(p.min(),D[i],x.ex); hi=max(p.max(),U[i],x.ex); pad=(hi-lo)*.13; a.set_ylim(lo-pad,hi+pad*2.3); a.set_xlim(-6,M+6)
        for y,s,va in ((U[i],f'上緣 {U[i]:,.0f}：碰到就做多','bottom'),(D[i],f'下緣 {D[i]:,.0f}：碰到就做空','top')):
            a.axhline(y,color=INK2,lw=1.1,ls=(0,(5,3)),zorder=2); a.text(0 if x.dir*(1 if s[0]=='上' else -1)<0 or x.em>150 else M,y+(pad*.12 if va=='bottom' else -pad*.12),s,ha='left' if x.dir*(1 if s[0]=='上' else -1)<0 or x.em>150 else 'right',va=va,fontsize=10.5,color=INK2)
        z=lambda k:(pd.Timestamp('2000-01-01 09:30')+pd.Timedelta(minutes=int(k)+(1 if k==M-1 else 0))).strftime('%H:%M'); up=x.dir>0
        sl=x.ent-x.dir*.5*adr[i]; a.plot([x.em,M],[sl,sl],color='#c2410c',lw=1.3,ls=(0,(1.5,2.5)),zorder=2); a.text(x.em,sl-pad*.12,f'停損價 {sl:,.0f}'+('' if x.why==1 else '（這天沒碰到）'),ha='left',va='top',fontsize=10.5,color=INK2)
        a.scatter([x.em,x.xm],[x.ent,x.ex],s=80,color=['white',INK],edgecolor=INK,lw=1.8,zorder=5)
        a.annotate(f"{z(x.em)} 進場\n{'做多' if up else '做空'} {x.ent:,.0f}",(x.em,x.ent),xytext=(0,11),textcoords='offset points',ha='center',va='bottom',fontsize=11,color=INK,linespacing=1.25)
        if x.why==1: a.annotate(f"{z(x.xm)} 停損出場 {x.ex:,.0f}",(x.xm,x.ex),xytext=(-12,-9),textcoords='offset points',ha='right',va='top',fontsize=11,color=INK)
        else: a.annotate(f"{z(x.xm)} 收盤平倉 {x.ex:,.0f}",(x.xm,x.ex),xytext=(4,20),textcoords='offset points',ha='right',va='bottom',fontsize=11,color=INK)
        a.set_title(f"{pd.Timestamp(x.d):%Y/%m/%d}　{'賺' if pts>0 else '賠'} {abs(pts):,.0f} 點（{x.g*100:+.1f}%）",fontsize=13,color=INK,loc='left',pad=8,weight='bold')
        a.set_xticks([0,90,180,270,389]); a.set_xticklabels(['09:30','11:00','12:30','14:00','16:00']); a.set_yticks([]); a.tick_params(colors=INK2,length=0,labelsize=10); [s.set_visible(False) for k,s in a.spines.items() if k!='bottom']; a.spines['bottom'].set_color(GRID)
    f.text(.03,.945,'規則長這樣：走出平常範圍就跟著做，收盤平倉；看錯就停損',fontsize=16,color=INK,weight='bold',va='center')
    f.text(.03,.88,'那斯達克期貨的兩個真實交易日，時間是紐約時間。取資料裡最後一個賺錢日和最後一個碰到停損的日子，不是挑好看的',fontsize=11,color=INK2,va='center')
    f.text(.03,.05,'只取「當天只進場一次、而且在開盤 30 分鐘後才碰到上下緣」的日子。資料：Hugging Face 公開 1 分鐘資料集（到 2025-07-25）；自行計算，未扣成本',fontsize=9,color=INK2,va='center')
    f.savefig(sys.argv[-1],facecolor='white')
