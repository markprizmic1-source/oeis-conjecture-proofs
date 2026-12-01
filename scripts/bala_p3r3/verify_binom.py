# Theorem 1 check: u_{m,k}(n) = C((m+2)n,(k+1)n) - C(m,k) C((m+2)n,n); u(p^r) == u(p^{r-1}) mod p^{3r+3}
from math import comb
from gammap import v
def u(m,k,n): return comb((m+2)*n,(k+1)*n)-comb(m,k)*comb((m+2)*n,n)
bad=[];cnt=0;exact=0
for m in range(1,9):
  for k in range(1,m+1):
    for p,r in [(5,2),(7,2),(11,2),(13,2),(5,3)]:
      d=u(m,k,p**r)-u(m,k,p**(r-1)); cnt+=1
      vv=v(d,p)
      if vv<3*r+3: bad.append((m,k,p,r,vv))
      if vv==3*r+3: exact+=1
print('cases',cnt,'failures',bad,'sharp (v = 3r+3 exactly):',exact)
# r=1 for reference (Theorem gives mod p^4 only; Helou-Terjanian gives p^5 for p>=7)
print('r=1 min valuation p=5,7,11:',[min(v(u(m,k,p)-u(m,k,1),p) for m in range(1,9) for k in range(1,m+1)) for p in (5,7,11)])
