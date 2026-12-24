import sys; sys.path.insert(0,'/tmp/claude-0/s/888549861290/scratchpad/code')
from tx_daily_noise import *
k=sys.argv[1]; x=fromP(nq() if k=='NQ' else load(k))
for q in (1.,.5):
    t=rule(x,q); [show(f'{k} k={q}',t,*w) for w in (('2015-01-01','2020-01-01'),('2020-01-01','2027-01-01'))]
