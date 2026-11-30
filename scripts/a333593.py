"""Numerical checks for the A333593 supercongruence paper (Prizmic, Nov 2026)."""
from math import comb
import random
def v(x,p):
    if x==0: return 10**9
    c=0
    while x%p==0: x//=p; c+=1
    return c
def a(A,B,n): return 1 if n==0 else sum((-1)**(n+k)*comb(B*n+k-1,k)**2 for k in range(A*n+1))
# 1) Theorem for A=B=1 (A333593), including the p|k / p∤k split
for p,r,ms in [(5,1,range(1,9)),(7,1,range(1,7)),(11,1,range(1,5)),(13,1,range(1,4)),(5,2,range(1,5)),(7,2,range(1,3)),(5,3,[1,2]),(7,3,[1]),(5,4,[1])]:
    for m in ms:
        n=m*p**r; N=n//p
        S0=sum((-1)**(n+k)*comb(n+k-1,k)**2 for k in range(0,n+1,p))
        S1=sum((-1)**(n+k)*comb(n+k-1,k)**2 for k in range(1,n+1) if k%p)
        assert S0+S1==a(1,1,n)
        assert v(S0-a(1,1,N),p)>=3*r and v(S1,p)>=3*r, (p,r,m)
print("A333593: theorem and split verified")
# 2) generalization A,B in 1..3
for A in range(1,4):
  for B in range(1,4):
    for p in [5,7,11]:
      for r in [1,2]:
        for m in [1,2,3]:
          n=m*p**r
          if max(A,B)*n>450: continue
          assert v(a(A,B,n)-a(A,B,n//p),p)>=3*r,(A,B,p,r,m)
print("a_{A,B}: verified for 1<=A,B<=3")
# 3) Lemma (odd-symmetry) with random odd polynomials phi(x)=(2x+1)*h(x(x+1))
random.seed(1)
for trial in range(300):
    p=random.choice([5,7,11]); s=random.choice([1,2]); 
    L=random.randint(1,4)*p**random.randint(s,2); M=random.randint(1,4)*p**random.randint(s,2)
    if L>400 or M>400: continue
    h=[random.randint(-5,5) for _ in range(3)]
    phi=lambda K:(2*K+1)*sum(c*(K*(K+1))**i for i,c in enumerate(h))
    S=sum((-1)**K*comb(M+K,K)**2*phi(K) for K in range(L))
    assert v(S,p)>=min(v(L,p),v(M,p)),(p,L,M,h)
print("Lemma verified on random odd polynomials")
