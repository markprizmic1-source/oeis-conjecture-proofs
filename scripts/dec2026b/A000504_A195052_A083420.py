from fractions import Fraction
from math import comb, factorial
import sympy as sp
# A000504: S2(2n+3, n) = (2n+3)!! n(n+1)(10n^2+15n+2)/810  (exact symbolic proof via block-type count)
n=sp.symbols('n',positive=True,integer=True)
def df(m): # (2m-1)!! as Gamma expression ratio: (2m)!/(2^m m!)
    return sp.factorial(2*m)/(2**m*sp.factorial(m))
N=2*n+3
typeA=sp.binomial(N,5)*df(n-1)
typeB=sp.binomial(N,4)*sp.binomial(N-4,3)*df(n-2)
typeC=sp.binomial(N,3)*sp.binomial(N-3,3)*sp.binomial(N-6,3)/6*df(n-3)
claim=df(n+2)*n*(n+1)*(10*n**2+15*n+2)/810      # (2n+3)!! = df(n+2)
ratio=sp.simplify(sp.combsimp((typeA+typeB+typeC)/claim))
print("A000504 ratio:",ratio)
assert ratio==1
# numeric cross-check against brute S2 recursion: S2(m,k)=k S2(m-1,k)+(m-1) S2(m-2,k-1)
from functools import lru_cache
@lru_cache(None)
def S2(m,k):
    if m==0 and k==0: return 1
    if m<=0 or k<=0: return 0
    return k*S2(m-1,k)+(m-1)*S2(m-2,k-1)
for j in range(1,40):
    val=Fraction(factorial(2*j+4),2**(j+2)*factorial(j+2))*j*(j+1)*(10*j*j+15*j+2)/810
    assert S2(2*j+3,j)==val
# A195052 vs spt parity (n<=400): spt g.f. sum_{n>=1} q^n/(1-q^n)^2 prod_{m>n} 1/(1-q^m)
M=401
spt=[0]*M
for k in range(1,M):
    # series q^k/(1-q^k)^2 * prod_{m>k}^{M} 1/(1-q^m)
    s=[0]*M
    for j in range(1,M):
        if j*k<M: s[j*k]+=j
    for m in range(k+1,M):
        for t in range(m,M): s[t]+=s[t-m]
    for t in range(M): spt[t]+=s[t]
assert spt[1:8]==[1,3,5,10,14,26,35], spt[1:8]
def d(x): return sum(1 for i in range(1,int(x**.5)+1) if x%i==0)*2-(1 if int(x**.5)**2==x else 0)
for t in range(1,M):
    assert (d(24*t-1)//2)%2==spt[t]%2
print("A000504 identity proved symbolically; A195052 parity = spt parity for n<=400")
# A083420: 2^(2n+1)-1 divides |Theta_{4n+3}| (data of A001676 at 7,11,15,19)
theta={7:28,11:992,15:16256,19:523264}
for k,v in theta.items(): assert v%(2**((k-3)//2+1)-1)==0
