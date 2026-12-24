import sys,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
import io,contextlib,numpy as np,pandas as pd
with contextlib.redirect_stdout(io.StringIO()):
    import fixed
    P=fixed.nq(); O=fixed.frun(P,ks=.5)
M=pd.read_pickle('/tmp/claude-0/s/888549861290/scratchpad/verify3/recompute/T_nq.pkl'); M=M[M.j<389]
O['day']=pd.to_datetime(O.d); j=O.merge(M,left_on=['day','dir'],right_on=['day','side'],how='outer',indicator=True); print(j._merge.value_counts().to_dict()); b=j[j._merge=='both'].copy(); b['df']=(b.g-b.rs)*1e4
print('identical within 0.01bp',(b.df.abs()<.01).sum(),'of',len(b),' entry price differs',((b.ent/b.ep-1).abs()>1e-7).sum()); x=b[b.df.abs()>=.01]; print(x[['day','dir','j','ent','ep','g','rs','stopped','df']].round(5).to_string())
