import sys,json,math; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/pinework'); import pandas as pd,numpy as np
R='/tmp/claude-0/s/888549861290/scratchpad'
src=open(f'{R}/pinework/ref_swing.py').read().split("if __name__=='__main__':")[0].replace("pos=dict(w=pend['w'],q=pend['q'],","pos=dict(w=pend['w'],q=pend['q'],r0=pend['r'],"); ns={}; exec(src,ns); bt=ns['backtest']
D=pd.concat([pd.read_parquet(f'{R}/data/final_design.parquet').assign(per='design'),pd.read_parquet(f'{R}/data/final_holdout.parquet').assign(per='holdout')]); D=D[D.cfg=='RVOL>=2+EMA|t6']; print(D.columns.tolist(),D.dtypes.te)
for f,s,T,tick in (('btc_2h','BTCUSDT',120,.1),('eth_2h','ETHUSDT',120,.01),('btc_4h','BTCUSDT',240,.1),('eth_4h','ETHUSDT',240,.01)):
    B=json.load(open(f'{R}/pinework/{f}.json')); X,_,_=bt(B,tick,1e-6,T,gate=1e9); X=pd.DataFrame(X); X['R']=X.w*(X.px-X.pe)/X.r0-.0007*(X.px+X.pe)/X.r0; X['te']=pd.to_datetime(X.t0,unit='ms')
    d=D[(D.sym==s)&(D['T']==T)].copy(); d['te2']=pd.to_datetime(d.te,unit='s' if d.te.dtype.kind in 'if' and d.te.max()<1e11 else None) if d.te.dtype.kind in 'if' else pd.to_datetime(d.te).dt.tz_localize(None); a=max(X.te.min(),d.te2.min()); d=d[d.te2>=a]; x=X[X.te>=a]; m=x.merge(d,left_on='te',right_on='te2',suffixes=('_p','_r'))
    print(f'{f}: script rule n={len(x)} mean R={x.R.mean():+.3f} | research n={len(d)} mean R={d.R.mean():+.3f} (research may include funding) | same entry time {len(m)} corr of R {np.corrcoef(m.R_p,m.R_r)[0,1]:.3f} mean diff {(m.R_p-m.R_r).mean():+.3f}')
