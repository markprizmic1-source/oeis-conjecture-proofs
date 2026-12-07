# A215890: e.g.f. tanh(y), y = sum (2n+1)^(2n) x^(2n+1)/(2n+1)!. Claim: terms not divisible by 2 or 3.
# mod 2: tanh(y) == y.  mod 3: tanh(y) == sinh(y); solve S' = C y', C' = S y' in the finite algebra HA(3,M).
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lib'))
from hurwitz_modp import HA
from fractions import Fraction
from math import comb, factorial
def solve_mod_p_system(A,b,p):
    # A: list of rows (lists), b: list; returns one solution or None
    n=len(A[0]); rows=[r[:]+[v] for r,v in zip(A,b)]; piv=[]; r=0
    for c in range(n):
        pr=next((i for i in range(r,len(rows)) if rows[i][c]%p),None)
        if pr is None: continue
        rows[r],rows[pr]=rows[pr],rows[r]; inv=pow(rows[r][c],p-2,p)
        rows[r]=[(x*inv)%p for x in rows[r]]
        for i in range(len(rows)):
            if i!=r and rows[i][c]%p:
                m=rows[i][c]; rows[i]=[(x-m*y)%p for x,y in zip(rows[i],rows[r])]
        piv.append(c); r+=1
    for i in range(r,len(rows)):
        if rows[i][n]%p: return None
    sol=[0]*n
    for i,c in enumerate(piv): sol[c]=rows[i][n]
    return sol
p=3
for M in (3,9,27):
    H=HA(p,M)
    y=H.from_seq(lambda m: (1 if (m%2==1 and m%3!=0) else 0))
    dy=H.D(y)
    keys=[(i,c) for c in range(p) for i in range(M)]; K=len(keys); idx={k:t for t,k in enumerate(keys)}
    def vec(el): v=[0]*K; [v.__setitem__(idx[k],val) for k,val in el.items()]; return v
    def mat(f):   # columns = images of basis
        cols=[vec(f({k:1})) for k in keys]; return [[cols[j][i] for j in range(K)] for i in range(K)]
    Dm=mat(H.D); Mm=mat(lambda e: H.mul(e,dy))
    # unknown [S;C]; equations: D S - M C = 0 ; D C - M S = 0 ; S(0)=0, C(0)=1
    A=[]; b=[]
    for i in range(K): A.append(Dm[i]+[(-x)%p for x in Mm[i]]); b.append(0)
    for i in range(K): A.append([(-x)%p for x in Mm[i]]+Dm[i]); b.append(0)
    ev=[1 if c==0 and i==0 else (1 if (i==0) else 0) for (i,c) in keys]   # value at x=0: coefficient n=0 of g(i,c) is [i==0]
    A.append(ev+[0]*K); b.append(0)
    A.append([0]*K+ev); b.append(1)
    sol=solve_mod_p_system(A,b,p)
    print("M=",M,"solution found:",sol is not None)
    if sol is not None:
        S={keys[t]:v for t,v in enumerate(sol[:K]) if v}
        seqS=H.seq(S,400)
        break
# exact tanh(y) via f' = (1 - f^2) y' with rational power series (ordinary coefficients)
from fractions import Fraction
N=61
yc=[Fraction(0)]*(N+1)
for n in range(0,N//2+1):
    if 2*n+1<=N: yc[2*n+1]=Fraction((2*n+1)**(2*n),factorial(2*n+1))
dy=[ (k+1)*yc[k+1] for k in range(N)]
f=[Fraction(0)]*(N+1)
for n in range(0,N):
    # coefficient of x^n in (1-f^2)y'
    f2=sum(f[i]*f[n-i-j] for i in range(n+1) for j in [0] if n-i>=0) if False else None
    sq=[sum(f[i]*f[k-i] for i in range(k+1)) for k in range(n+1)]
    c=dy[n]-sum(sq[k]*dy[n-k] for k in range(n+1))
    f[n+1]=c/(n+1)
a=[f[2*n+1]*factorial(2*n+1) for n in range(N//2)]
assert all(v.denominator==1 for v in a)
a=[int(v) for v in a]
assert a[:5]==[1,7,461,84827,30648697], a[:5]
for n,v in enumerate(a):
    assert v%2==1 and v%3!=0
    assert v%3==seqS[2*n+1]%3
assert all(seqS[m]!=0 for m in range(1,400,2))
print("A215890: mod-3 closed form found (M=3); odd-index coefficients never 0 mod 3; matches exact terms n<30")
