# Verify Conjecture Q and the three Bala conjectures (r>=2) for p<=23 (r=2), p<=7 (r=3).
from gammap import dcoeffs, v
from fractions import Fraction as Fr
from math import comb
import sys
def apery_list(N, sq):
    return [sum(comb(n,k)**2*comb(n+k,k)**(2 if sq else 1) for k in range(n+1)) for n in range(N+1)]
cases=[(p,2) for p in [5,7,11,13,17,19,23]]+[(5,3),(7,3)]
Nmax=max(p**r for p,r in cases)
B=apery_list(Nmax,False); Bp=apery_list(Nmax,True)
allok=True
for p,r in cases:
    d3=dcoeffs(p,3,3*r+8)[3]; t=d3*Fr(p)**(3*(r-1)); N=p**r; Q=N//p; tgt=3*r+3
    q=[v(B[N]-B[Q]-15*t,p), v(B[N-1]-B[Q-1]+15*t,p), v(Bp[N]-Bp[Q]-42*t,p), v(Bp[N-1]-Bp[Q-1]+6*t,p)]
    c=[v((B[N]+B[N-1])-(B[Q]+B[Q-1]),p), v(B[N]**3*B[N-1]-B[Q]**3*B[Q-1],p), v(Bp[N]**5*Bp[N-1]**7-Bp[Q]**5*Bp[Q-1]**7,p)]
    ok=all(x>=tgt for x in q+c); allok&=ok
    print(f'p={p} r={r} target={tgt} Q-residuals={q} conj(A352655*2,A357506,A357507)={c} {"OK" if ok else "FAIL"}')
print('ALL OK' if allok else 'SOME FAIL')
