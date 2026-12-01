from math import comb
import sys
def vp(x,p):
    if x==0: return 999
    v=0
    while x%p==0: x//=p; v+=1
    return v
def a(n):
    s=0; c2=1
    for k in range(n+1):
        if k>0: c2=c2*(2*k)*(2*k-1)//(k*k)
        s+=(-1)**k*comb(n,k)**2*c2
    return s
for p,nmax in [(7,60),(11,40),(13,30),(17,20),(19,15)]:
    fails=[n for n in range(1,nmax+1) if vp(a(p*n)-a(n),p) < 3+3*vp(n,p)]
    print(p,'n<=',nmax,'fails',fails); sys.stdout.flush()
