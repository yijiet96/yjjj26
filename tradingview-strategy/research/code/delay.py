import sys; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
from delay_core import *
k=sys.argv[1]
if k=='TAIEX':
    from taiex import taiex; P=taiex()
else: P=nq() if k=='NQ' else load(k)
print('==',k)
for ks in (.5,0.):
    for live,flat in ((0,0),(1,0),(5,0),(15,0),(30,0),(5,5),(30,5)):
        t=drun(P,ks,live,flat); [line(f'stop {ks} live after {live}m flat {flat}m early',t,2e-4,*w) for w in ((A,Z) if k!='TAIEX' else (Z,)) if ((t.d>=w[0])&(t.d<w[1])).sum()>50]
