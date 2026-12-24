"""One table: the swing script's default rule (volume x2 + daily EMA20 side, 2 ATR stop, 6 ATR trail) on the three coin sets."""
import os,sys; os.environ['RBASE']='/tmp/claude-0/s/888549861290/scratchpad/data/third'
import warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
from strat import *
from strat import stats
R0='/tmp/claude-0/s/888549861290/scratchpad/data'; T3="SOLUSDT ORDIUSDT AVAXUSDT TRBUSDT DOGEUSDT 1000BONKUSDT OPUSDT TIAUSDT MATICUSDT BIGTIMEUSDT INJUSDT 1000LUNCUSDT".split(); cf=dict(stopk=2.0,trail=6.0,rv=2,tf='ema')
def jb(a):
    s,T=a; r=bt(prep(s,T,5,'holdout'),cf); r['sym']=s; r['T']=T; return r
if __name__=='__main__':
    X=[('A 12 majors 2021-23',pd.read_parquet(f'{R0}/final_design.parquet'),36.),('A 12 majors 2024-26',pd.read_parquet(f'{R0}/final_holdout.parquet'),35.),('B next 12 2021-23',pd.read_parquet(f'{R0}/reserve5m/reserve_design.parquet'),36.),('B next 12 2024-26',pd.read_parquet(f'{R0}/reserve5m/reserve_holdout.parquet'),35.)]
    X=[(n,x[x.cfg=='RVOL>=2+EMA|t6'],m) for n,x,m in X]
    with ProcessPoolExecutor(2) as ex: X.append(('C 12 new coins 2024-26',pd.concat(list(ex.map(jb,[(s,T) for T in (120,240) for s in T3]))),35.))
    for n,x,m in X:
        for T in (120,240):
            q=x[(x['T']==T)&np.isfinite(x.R)]; s=stats(q,m,12); top=np.sort(q.R)[::-1]; k=max(1,int(.01*len(top))); print(f"{n:24s} {T//60}h n={s['n']:4d} /coin/mo={s['pm']:.1f} win={s['win']:.2f} net={s['R']:+.3f}R [{s['lo']:+.3f},{s['hi']:+.3f}] PF={s['PF']:.2f} hold={s['hold_h']:.0f}h cost={(q.Rs+q.Rc+q.Rf).mean():.3f}R without best 1%={(q.R.sum()-top[:k].sum())/(len(q)-k):+.3f}R coins up={int((q.groupby('sym').R.sum()>0).sum())}/12")
