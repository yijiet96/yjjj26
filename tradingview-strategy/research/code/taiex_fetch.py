"""TAIEX 5-second index (FinMind open API, free tier documented as 300 requests/hour). Newest day first, one day per request, 12.4 s apart; keeps 1-minute bars only. Stops on repeated refusals."""
import json,os,sys,time,urllib.request,urllib.error
R='/tmp/claude-0/s/888549861290/scratchpad'; days=[l.strip() for l in open(f'{R}/data/taiex_days.txt')]; out=f'{R}/data/taiex'; bad=0; t0=time.time()
for d in days:
    f=f'{out}/{d}.csv'
    if os.path.exists(f): continue
    if time.time()-t0>7050: print('time budget reached',flush=True); break
    s=time.time()
    try:
        r=json.load(urllib.request.urlopen(f'https://api.finmindtrade.com/api/v4/data?dataset=TaiwanVariousIndicators5Seconds&start_date={d}',timeout=40)); x=r.get('data',[]); bad=0
        m={}
        for q in x:
            k=q['date'][11:16]; v=float(q['TAIEX']); b=m.setdefault(k,[v,v,v,v]); b[1]=max(b[1],v); b[2]=min(b[2],v); b[3]=v
        with open(f,'w') as h: h.writelines(f'{k},{",".join(map(str,b))}\n' for k,b in m.items())
        if not x: print(d,'empty',r.get('msg'),flush=True)
    except urllib.error.HTTPError as e:
        bad+=1; print(d,'HTTP',e.code,e.read()[:160],flush=True)
        if bad>=5: print('stopping after repeated refusals'); break
        time.sleep(540)
    except Exception as e:
        bad+=1; print(d,repr(e)[:160],flush=True)
        if bad>=8: break
        time.sleep(30)
    time.sleep(max(0,19-(time.time()-s)))
print('done',len(os.listdir(out)))
