# Bala's general conjecture (A278070): b(n) = n! [x^n] exp(x G(x)) F(x)^n, F(0)=G(0)=1 integer series => b(n+k) == b(n) mod k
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
    N=n
    # exp(x G) = sum_j x^j G^j / j!
    tot=Fr(0); Fn=pw(F,n,N)
    Gj=[1]+[0]*N
    for j in range(0,n+1):
        # x^j G^j /j! * F^n, coefficient of x^n
        prod=mul(Gj,Fn,N)
        tot+=Fr(prod[n-j],factorial(j))
        Gj=mul(Gj,G,N)
    v=tot*factorial(n); assert v.denominator==1; return int(v)
random.seed(1)
bad=0
for trial in range(6):
    F=[1]+[random.randint(-3,3) for _ in range(30)]
    G=[1]+[random.randint(-3,3) for _ in range(30)]
    vals=[b(n,F,G) for n in range(0,26)]
    for k in range(1,13):
        for n in range(0,26-k):
            if (vals[n+k]-vals[n])%k: bad+=1
print("random F,G trials: violations =",bad)
