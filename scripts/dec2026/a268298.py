from math import comb
from sympy import divisors
def C(a,b): return comb(a,b) if 0<=b<=a else 0
def a(N):
    s=0
    for d in divisors(N):
        e=N//d
        s+=(-1)**(e-1)*C(3*d,e-1)+(-1)**d*C(e,3*d-1)
    return s
vals=[a(n) for n in range(1,400)]
print(vals[:30])
ones=[n for n in range(1,400) if vals[n-1]==1]; print('ones',ones)
print('mod 3 of non-powers:',sorted(set(vals[n-1]%3 for n in range(1,400) if n not in (1,3,9,27,81,243))))
print('mod 9 values for non-powers', sorted(set(vals[n-1]%9 for n in range(1,400) if n not in (1,3,9,27,81,243))))
def v3(n):
    k=0
    while n%3==0: n//=3;k+=1
    return k
def ared(N):
    k=v3(N); s=0
    for d in divisors(N):
        if v3(d)!=k: continue
        e=N//d; s+=(-1)**(e-1)*C(3*d,e-1)+(-1)**d*C(e,3*d-1)
    return s
assert all(ared(N)==a(N) for N in range(1,400))
ones=[N for N in range(1,6000) if ared(N)==1]
print('reduced formula ok; a(N)=1 for N<6000 exactly at',ones)
from sympy import factorint
res={}
for N in range(2,3000):
    k=v3(N); M=N//3**k
    if M==1: continue
    S=ared(N)-1
    ps=list(factorint(M))
    good=[p for p in ps if S%p!=0]
    res.setdefault('some prime of M fails to divide S',0)
    if good: res['some prime of M fails to divide S']+=1
    else: res.setdefault('all divide',[]).append(N)
print(res.get('some prime of M fails to divide S'), res.get('all divide',[])[:20])
