from math import comb
def D(n): return sum(comb(n,k)**2*comb(2*k,k)*comb(2*n-2*k,n-k) for k in range(n+1))
def v(x,p):
    if x==0: return 99
    c=0
    while x%p==0: x//=p; c+=1
    return c
for p in [2,3,5,7]:
    worst=None
    for m in range(1,20):
        for r in range(1,5 if p==2 else 3):
            if m*p**r>400: continue
            e=v(D(m*p**r)-D(m*p**(r-1)),p)
            ratio=(e, r)
            if worst is None or e-r<worst[0]-worst[1]: worst=(e,r,m)
    print(p,'min (v, r, m) with smallest v-r:',worst)
# exp(sum D_n x^n/(4n)) integrality check
from fractions import Fraction as Fr
N=60
c=[Fr(0)]+[Fr(D(n),4*n) for n in range(1,N)]
e=[Fr(1)]+[Fr(0)]*(N-1)
for n in range(1,N): e[n]=sum(k*c[k]*e[n-k] for k in range(1,n+1))/n
print('exp(sum D/(4n)) integral to x^59:', all(x.denominator==1 for x in e))
