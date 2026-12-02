import sys,time
from halfint_uniform_prover import prove_halfint
from halfint_cases import cases
for k,(n,d) in cases.items():
    t=time.time()
    r=prove_halfint(n,d)
    ok=all(not v['bad'] for v in r.values())
    print(k,'PROVED' if ok else 'FAIL',{p:(v['P1'],v['M'],v['nclasses'],v['bad'][:3]) for p,v in r.items()},'%.0fs'%(time.time()-t),flush=True)
