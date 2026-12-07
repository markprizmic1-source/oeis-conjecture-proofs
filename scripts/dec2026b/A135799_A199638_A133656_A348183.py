from fractions import Fraction
from math import comb, factorial
import itertools, sympy as sp
# ---- A135799: o.g.f. = D(x)(1+2x)/(1+x)^2, where a(n) = (n+1) c(n), c = A000757
N=40
D=[1,0]
for n in range(2,N+2): D.append((n-1)*(D[-1]+D[-2]))
c=[1]
for n in range(0,N+1): c.append(D[n]-c[n])            # c(n+1) = D(n) - c(n)
cdata=[1,0,0,1,1,8,36,229,1625,13208]
assert c[:10]==cdata
a=[(n+1)*c[n] for n in range(N)]
assert a[:10]==[1,0,0,4,5,48,252,1832,14625,132080]
# D(x)*(1+2x)/(1+x)^2 coefficients
w=[(-1)**i*(i+1) for i in range(N)]               # 1/(1+x)^2
w2=[w[i]+(2*w[i-1] if i>=1 else 0) for i in range(N)]
prod=[sum(D[j]*w2[i-j] for j in range(i+1)) for i in range(N)]
assert prod==a
# ---- A199638: largest odd m whose Collatz trajectory has exactly E even terms
def evens(m):
    e=0
    while m!=1:
        if m%2==0: e+=1; m//=2
        else: m=3*m+1
    return e
best={}
for m in range(1,2**22,2):
    E=evens(m)
    if E<=22: best[E]=max(best.get(E,0),m)
for E in range(4,22):
    if E%2==0: f=(2**E-1)//3
    else: e1=(E-4)%6; f=(2**E-2**e1-3)//9
    assert best[E]==f,(E,best[E],f)
seq=[best[E] for E in range(4,23)]
assert seq[:8]==[5,3,21,13,85,53,341,227]
for i in range(8,len(seq)): assert seq[i]==4*seq[i-2]+seq[i-6]-4*seq[i-8]
# ---- A133656: 1 + x g'/g = sum A348474(n) x^n
M=16
g=[1]+[0]*M
x=sp.symbols('x')
for it in range(M+2):
    G=sum(g[i]*x**i for i in range(M+1))
    rhs=sp.series(1+x*G**2+x*G/(1-x**2*G**2),x,0,M+1).removeO()
    g=[int(rhs.coeff(x,i)) for i in range(M+1)]
assert g[:8]==[1,2,6,23,99,456,2199,10962]
G=sum(g[i]*x**i for i in range(M+1))
L=sp.series(1+x*sp.diff(G,x)/G,x,0,M).removeO()
lhs=[int(L.coeff(x,i)) for i in range(M)]
def a348474(n):  # compositions of n into 2n nonnegative parts, positive odd-indexed parts odd
    F=(1+x-x**2)/((1-x)**2*(1+x))
    return int(sp.series(F**n,x,0,n+1).removeO().coeff(x,n)) if n>0 else 1
def brute(n):
    cnt=0
    for parts in itertools.product(range(n+1),repeat=2*n):
        if sum(parts)!=n: continue
        if all(p==0 or p%2==1 for i,p in enumerate(parts) if i%2==0): cnt+=1
    return cnt
for n in range(1,5): assert brute(n)==a348474(n)
assert lhs[:10]==[a348474(n) for n in range(10)]
# ---- A348183: det = 0 for 4|n (period n/2); rank = n/2 FAILS first at n = 48 (rank 22)
X=sp.symbols('X')
bad=[]
for n in range(4,201,4):
    h=n//2
    assert all(((s+h)**2)%n==(s*s)%n for s in range(n))          # period n/2 -> det 0
    P=sp.Poly([((s*s)%n) for s in range(h)][::-1],X)
    d=sp.gcd(P,sp.Poly(X**h-1,X)).degree()
    if d: bad.append((n,h-d))
assert bad[0]==(48,22)
M=sp.Matrix(48,48,lambda i,j: ((i+j)**2)%48)
assert M.rank()==22 and M.det()==0
print("A135799, A199638, A133656 verified; A348183: det 0 for 4|n, rank counterexamples",bad)
