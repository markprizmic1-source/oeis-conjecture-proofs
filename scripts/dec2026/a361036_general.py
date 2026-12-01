from fractions import Fraction as Fr
from math import factorial
import random
def mul(a,b,N):
    c=[0]*(N+1)
    for i,x in enumerate(a[:N+1]):
        if x:
            for j,y in enumerate(b[:N+1-i]): c[i+j]+=x*y
    return c
def pw(a,e,N):
    r=[1]+[0]*N
    for _ in range(e): r=mul(r,a,N)
    return r
def b(n,F,G):
    N=n; Fn=pw(F,n,N); Gn=pw(G,n,N); tot=Fr(0); Gj=[1]+[0]*N
    for j in range(n+1):
        tot+=Fr(mul(Gj,Fn,N)[n-j],factorial(j)); Gj=mul(Gj,Gn,N)
    v=tot*factorial(n); assert v.denominator==1; return int(v)
random.seed(7); bad=0
for t in range(4):
    F=[1]+[random.randint(-2,2) for _ in range(20)]; G=[1]+[random.randint(-2,2) for _ in range(20)]
    vals=[b(n,F,G) for n in range(20)]
    bad+=sum((vals[n+k]-vals[n])%k!=0 for k in range(1,10) for n in range(20-k))
print("A361036 general: violations =",bad)
