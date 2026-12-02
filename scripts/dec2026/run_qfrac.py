from qfrac_factorial_prover import *
from fractions import Fraction as F
from math import lcm, gcd
import sys,time
def prove_entry(num,den):
    num=[F(x) for x in num]; den=[F(x) for x in den]
    Q=1
    for c in num+den: Q=lcm(Q,c.denominator)
    report={}
    for s in range(Q):
        T=setup(num,den,Q,s)
        A=max(t['a'] for t in T); B=max(t['b'] for t in T); qm=max(t['q'] for t in T)
        M=1
        for t in T: M=lcm(M,t['a'],t['q'])
        P1=8*A*A*(A+B+qm+2)*qm
        bad=[]
        for p in primes_upto(P1):
            m=margin_general(T,p)
            if not isinstance(m,int) or m<0: bad.append((p,m)); 
            if len(bad)>3: break
        reps=0
        for r in range(M):
            if gcd(r,M)!=1: continue
            x=P1+1+((r-P1-1)%M)
            while not isprime(x): x+=M
            m=margin_general(T,x); reps+=1
            if not isinstance(m,int) or m<0: bad.append(('class',r,x,m))
        report[s]=dict(P1=P1,M=M,reps=reps,bad=bad)
    return report
cases={
 'A295437/A364172 (n/3)':([6,F(1,3)],[3,2,F(4,3)]),
 'A295445 (n/3)':([6,F(2,3)],[3,2,F(5,3)]),
 'A276101':([10,F(1,3)],[5,F(10,3),2]),
 'A276102':([6,F(1,5)],[3,2,F(6,5)]),
 'A295477 (n/4)':([6,F(1,4)],[3,2,F(5,4)]),
 'A295456 (n/3)':([10,F(5,3),F(4,3)],[5,4,F(10,3),F(2,3)]),
 'A295458 (n/3)':([10,F(5,3),F(4,3)],[5,F(10,3),F(8,3),2]),
 'A295460 (n/4)':([F(15,2),F(3,4),F(1,2)],[F(15,4),F(5,2),F(3,2),1]),
}
if __name__=='__main__':
    sel=sys.argv[1:] or list(cases)
    for k in sel:
        t=time.time(); n,d=cases[k]
        r=prove_entry(n,d)
        ok=all(not v['bad'] for v in r.values())
        print(k,'PROVED' if ok else 'FAIL',{s:(v['P1'],v['M'],v['reps'],v['bad'][:3]) for s,v in r.items()},'%.0fs'%(time.time()-t),flush=True)
