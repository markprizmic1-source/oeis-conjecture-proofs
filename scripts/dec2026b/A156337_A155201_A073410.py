from fractions import Fraction
from math import factorial, comb
from itertools import permutations, combinations
# A156337 generalization: exp(sum m^e(n) x^n/n) integral, e(n)=floor((n^2+1)/2), for m in -6..8, n<=40
def exp_int(b,N):
    a=[Fraction(1)]
    for n in range(1,N+1): a.append(sum(b[k]*a[n-k] for k in range(1,n+1))/n)
    return a
for m in range(-6,9):
    b=[0]+[m**((n*n+1)//2) for n in range(1,41)]
    a=exp_int(b,40); assert all(x.denominator==1 for x in a),m
# Dold-congruence check used in the proof: b_{Np} == b_N mod p^{v_p(Np)}
def vp(n,p):
    k=0
    while n%p==0: n//=p; k+=1
    return k
for m in range(-6,9):
    for p in (2,3,5,7):
        for N in range(1,40):
            k=vp(N*p,p); e1=(N*N*p*p+1)//2; e0=(N*N+1)//2
            assert (pow(m,e1,p**k)-pow(m,e0,p**k))%(p**k)==0
# A155201 generalization: exp(sum (m^n+y)^n x^n/n) in Z[y][[x]]; polynomials in y as dicts
def padd(P,Q,c=1):
    R=dict(P)
    for k,v in Q.items(): R[k]=R.get(k,0)+c*v
    return {k:v for k,v in R.items() if v}
def pmul(P,Q):
    R={}
    for i,u in P.items():
        for j,v in Q.items(): R[i+j]=R.get(i+j,0)+u*v
    return {k:v for k,v in R.items() if v}
for m in (-3,-1,2,3,5):
    N=14
    b=[None]+[{j:Fraction(comb(n,j)*m**(n*(n-j))) for j in range(n+1)} for n in range(1,N+1)]
    a=[{0:Fraction(1)}]
    for n in range(1,N+1):
        s={}
        for k in range(1,n+1): s=padd(s,pmul(b[k],a[n-k]))
        a.append({k:v/n for k,v in s.items()})
        assert all(v.denominator==1 for v in a[-1].values()),(m,n)
# A073410: a(n)=0 for n==1,2 mod 4 and a(4k)=4k a(4k-1); brute force small n and formula
def brute(n):
    return sum(1 for p in permutations(range(1,n+1)) if sum(i*(-1)**p[i-1] for i in range(1,n+1))==0)
def formula(n):
    if (n*(n+1))%4: return 0
    t=n*(n+1)//4; h=(n+1)//2
    S=sum(1 for O in combinations(range(1,n+1),h) if sum(O)==t)
    return S*factorial(h)*factorial(n-h)
for n in range(1,9): assert brute(n)==formula(n)
vals=[formula(n) for n in range(0,25)]
for n in range(1,25):
    if n%4 in (1,2): assert vals[n]==0
    if n%4==0: assert vals[n]==n*vals[n-1]
print("A156337, A155201 (general m), A073410: checks passed")
