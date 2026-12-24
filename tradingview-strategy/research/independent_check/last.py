import sys,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/verify3/recompute/')
from core import *
T=pd.read_pickle(OUT+'T_nq.pkl');H=pd.read_pickle(OUT+'T_qqqh_good.pkl');Q=pd.read_pickle(OUT+'T_qqq.pkl');Q=Q[Q.day>='2015'];X=pd.read_pickle(OUT+'T_tx.pkl');X=X[X.day>='2015']
print('sd NQ stop / no stop',round(T.rs.std()*1e4,1),round(T.rn.std()*1e4,1)); U=pd.concat([T[['day','rs']],H[['day','rs']]])
a=U.groupby(U.day.dt.year).rs.mean()*1e4; b=X.groupby(X.day.dt.year).gross.mean()*1e4; q=Q.groupby(Q.day.dt.year).rn.mean()*1e4
print('with-stop Nasdaq gross by year',a.round(1).to_dict()); print('TX gross by year',b.round(1).to_dict()); print('years better, stop version',(a>b).sum(),'no-stop version',(q>b).sum(),'of',len(b))
sa=(U.assign(y=U.day.dt.year).groupby('y').rs.apply(lambda r:(r-2e-4).sum()*100)); sb=(X.assign(y=X.day.dt.year).groupby('y').gross.apply(lambda r:(r-2e-4).sum()*100)); sq=(Q.assign(y=Q.day.dt.year).groupby('y').rn.apply(lambda r:(r-2e-4).sum()*100)); print('yearly sum % at 2bp: Nasdaq stop',sa.round(1).to_dict(),'| QQQ no stop',sq.round(1).to_dict(),'| TX',sb.round(1).to_dict()); print('by yearly sum better: stop',(sa>sb).sum(),'no stop',(sq>sb).sum())
print('break-even total cost bp: NQ stop 2015-2025/07',round(T.rs.mean()*1e4,2),' joined',round(U.rs.mean()*1e4,2),' TX 2015-2026',round(X.gross.mean()*1e4,2),' TX 2013-2026',round(pd.read_pickle(OUT+'T_tx.pkl').query("day>='2013'").gross.mean()*1e4,2))
o=X[(X.day.dt.year!=2018)&(X.day.dt.year!=2022)]; qq=Q[~Q.day.dt.year.isin([2018,2022])]; print(line(o.gross,o.day,lab='TX 2bp without 2018/2022')); print(line(qq.rn,qq.day,lab='QQQ no stop 2bp without 2018/2022')); uu=U[~U.day.dt.year.isin([2018,2022])]; print(line(uu.rs,uu.day,lab='Nasdaq stop joined 2bp w/o 2018/2022'))
p=.0158; print({n:round(1-(1-p)**n,3) for n in (3,10,14,43)}); print('fresh months',(pd.Timestamp('2026-12-23')-pd.Timestamp('2025-08-01')).days/30.44)
