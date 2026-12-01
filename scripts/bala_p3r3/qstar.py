from math import comb
from fractions import Fraction as Fr
from gammap import dcoeffs, v
def gbin(x,k):  # generalized binomial C(x,k) for integer x, k>=0
    r=Fr(1)
    for i in range(k): r=r*(x-i)/(i+1)
    return int(r)
def BB(x,sq=1):  # frak B(x) = sum_k C(x,k)^2 C(x+k,k)^sq
    K=max(x,-1-x)
    return sum(gbin(x,k)**2*gbin(x+k,k)**sq for k in range(K+1))
assert all(BB(-1-n)==(-1)**n*BB(n) for n in range(15))
assert all(BB(-1-n,2)==BB(n,2) for n in range(15))
for p in [5,7,11,13]:
    d3=dcoeffs(p,3,14)[3]
    out=[]
    for N in [1,-1,2,-2,3,-3,p,-p,2*p,-2*p,3*p,-p-1, p+1]:
        if abs(p*N)>200: continue
        D=BB(p*N)-BB(N)
        R=D-3*d3*N**3*(2*BB(N)-BB(N-1))
        Rp=BB(p*N,2)-BB(N,2)-Fr(1,2)*d3*N**3*(17*BB(N,2)-BB(N-1,2))
        out.append((N, v(D,p), v(R,p)-3*v(N,p), v(Rp,p)-3*v(N,p)))
    print(p,'(N, v(D), v(resid)-3v(N) [B], same [B\'])',out)
