# Balanced binomial-product combinations: check u(p^r) == u(p^(r-1)) mod p^(3r+3)
from math import comb
def v(d,p):
    if d==0: return 99
    c=0
    while d%p==0: d//=p; c+=1
    return c
fams={}
for k in range(1,5):
    fams['A357568 k=%d'%k]=lambda n,k=k: 9*comb(2*n,n)**k - k*2**k*comb(3*n,n)
    fams['A357569 k=%d'%k]=lambda n,k=k: 2*comb(3*n,n)**k - k*3**(k+1)*comb(2*n,n)
fams['A357509 (j,k)=(5,2)']=lambda n: 4*comb(5*n,n)-100*comb(2*n,n)
for name,f in fams.items():
    res=[(p,r,v(f(p**r)-f(p**(r-1)),p)-(3*r+3)) for p,r in [(3,2),(3,3),(5,2),(5,3),(7,2),(7,3),(11,2),(13,2)]]
    print(name, 'excess valuation over 3r+3:', res)
