# Independent check of Q* (A005258) and Q*' (A005259) at N = +-p^nu, exact big-integer arithmetic.
#  Q*:  B(pN)-B(N) == 3 d3 N^3 (2B(N)-B(N-1))           mod p^(3nu+6)
#  Q*': B'(pN)-B'(N) == (d3/2) N^3 (17B'(N)-B'(N-1))     mod p^(3nu+6)
# B(x) for negative x via B(-1-n) = (-1)^n B(n), B'(-1-n) = B'(n) (proved symmetry), avoiding generalized binomials.
import sys
from math import comb
from gammap import dcoeffs, v
from fractions import Fraction as Fr
def apery_upto(n,sq):
    # incremental row computation would be faster; direct sums fine for n<=1400
    out={}
    return out
cache={}
def B(n,sq):
    if n<0:
        m=-1-n
        return ((-1)**m if sq==1 else 1)*B(m,sq)
    key=(n,sq)
    if key not in cache:
        cache[key]=sum(comb(n,k)**2*comb(n+k,k)**(2 if sq==2 else 1) for k in range(n+1))
    return cache[key]
cases=[(7,2),(11,2),(5,2),(5,3)]
for p,nu in cases:
    d3=dcoeffs(p,3,3*nu+12)[3]
    for sgn in (1,-1):
        N=sgn*p**nu
        lhs=B(p*N,1)-B(N,1); rhs=3*d3*N**3*(2*B(N,1)-B(N-1,1))
        lhs2=B(p*N,2)-B(N,2); rhs2=d3/2*N**3*(17*B(N,2)-B(N-1,2))
        print(f'p={p} N={N:+d}: v(Q* resid)={v(lhs-rhs,p)}  v(Q*\' resid)={v(lhs2-rhs2,p)}  required {3*nu+6}',flush=True)
