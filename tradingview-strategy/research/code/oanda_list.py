import json,urllib.request,sys
ids={'JP225':'OANDA_JP225USD_Japan-225','HK33':'OANDA_HK33HKD_Hong-Kong-33','DE30':'OANDA_DE30EUR_Germany-30'}
for k,i in ids.items():
    out=[]; u=f'https://huggingface.co/api/datasets/bunqi/{i}/tree/main/1?limit=1000'
    while u:
        r=urllib.request.urlopen(u,timeout=30); out+=json.load(r); l=r.headers.get('Link') or ''; u=l.split('<')[1].split('>')[0] if 'rel="next"' in l else None
    p=[x['path'] for x in out if x['path'].endswith('.parquet')]; q=[x for x in p if x.split('_1_')[-1][:4]>='2014']
    print(k,len(p),len(q),q[:1],q[-1:],sum(x['size'] for x in out if x['path'] in set(q))//10**6,'MB',file=sys.stderr)
    for x in q: print(k,f'https://huggingface.co/datasets/bunqi/{i}/resolve/main/{x}',x.split('/')[-1])
