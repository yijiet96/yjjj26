"""How far beyond a level is the first real trade? Official TX ticks, day session, last 30 days. Random levels 0.3-2.0% away from the open, both directions."""
import zipfile,glob,sys,io
import numpy as np,pandas as pd
R='/tmp/claude-0/s/888549861290/scratchpad'; rng=np.random.default_rng(3); S=[]; S2=[]
for f in sorted(glob.glob(f'{R}/data/taifex_tick/*.zip')):
    z=zipfile.ZipFile(f); d=pd.read_csv(io.BytesIO(z.read(z.namelist()[0])),encoding='cp950',header=0,dtype=str,low_memory=False); d.columns=[c.strip() for c in d.columns]; c=d.columns
    d=d[(d[c[1]].str.strip()=='TX')&(d[c[2]].str.strip().str.fullmatch(r'\d{6}'))]; t=d[c[3]].str.strip().str.zfill(6).astype(int); d=d.assign(t=t,p=d[c[4]].astype(float),q=d[c[5]].astype(float)); d=d[(d.t>=84500)&(d.t<=134500)]
    if d.empty: continue
    e=d.groupby(c[2]).q.sum().idxmax(); p=d[d[c[2]]==e].p.to_numpy(); o=p[0]; hi=np.maximum.accumulate(p); lo=np.minimum.accumulate(p)
    for x in np.arange(.003,.0201,.0005):
        U=o*(1+x+rng.uniform(0,.0005)); D=o*(1-x-rng.uniform(0,.0005))
        i=np.searchsorted(hi,U); 
        if i<len(p): S.append(p[i]-U); S2.append(p[min(i+3,len(p)-1)]-U)
        i=np.searchsorted(-lo,-D)
        if i<len(p): S.append(D-p[i]); S2.append(D-p[min(i+3,len(p)-1)])
S=np.array(S); S2=np.array(S2); print('crossings',len(S),'first trade beyond level: mean',S.mean().round(2),'median',np.median(S).round(2),'p90',np.percentile(S,90).round(2),'p99',np.percentile(S,99).round(1),'points | 3 trades later: mean',S2.mean().round(2),'p90',np.percentile(S2,90).round(2))
