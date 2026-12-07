from fractions import Fraction
from itertools import product
data=[0,1,2,12,100,1120,15606,260344]
def recurrent(f):
    n=len(f); rec=set()
    for x in range(n):
        y=x
        for _ in range(n): y=f[y]
        # y is now on a cycle
        z=y
        while True:
            rec.add(z); z=f[z]
            if z==y: break
    return len(rec)
def cycles_ok(f):  # odd number of odd cycles and no even cycles
    n=len(f); seen=set(); lens=[]
    for x in range(n):
        y=x
        for _ in range(n): y=f[y]
        if y in seen: continue
        L=0; z=y
        while True:
            seen.add(z); L+=1; z=f[z]
            if z==y: break
        lens.append(L)
    return all(l%2 for l in lens) and len(lens)%2==1
for n in range(1,7):
    F=list(product(range(n),repeat=n))
    oddrec=sum(1 for f in F if recurrent(f)%2==1)
    assert sum(1 for f in F if cycles_ok(f))==data[n]
    print(n, "A202013:",data[n]," #odd recurrent:",oddrec)
# exact proportion of endofunctions with an odd number of recurrent elements
def prop_odd(n):
    tot=0; fall=1
    for k in range(1,n+1):
        fall*= (n-k+1)
        if k%2: tot+=fall*k*n**(n-k-1) if n-k-1>=0 else fall*k//n
    return Fraction(tot,n**n)
for n in (10,100,1000,3000):
    print(n, float(prop_odd(n)))
