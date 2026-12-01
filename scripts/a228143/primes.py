# test p | b((p-1)/2) where b(n)=det[B_{i+j}]_{0..n}, B = A005258; also a(n) analog with A005259
from math import comb
from sympy import primerange
def detmod(M,p):
    M=[[x%p for x in r] for r in M]; n=len(M); d=1
    for c in range(n):
        piv=next((r for r in range(c,n) if M[r][c]),None)
        if piv is None: return 0
        if piv!=c: M[c],M[piv]=M[piv],M[c]; d=-d
        d=d*M[c][c]%p; inv=pow(M[c][c],-1,p)
        for r in range(c+1,n):
            f=M[r][c]*inv%p
            if f:
                for k in range(c,n): M[r][k]=(M[r][k]-f*M[c][k])%p
    return d%p
def Bm(n,p): return sum(comb(n,k)**2*comb(n+k,k) for k in range(n+1))%p
def Am(n,p): return sum(comb(n,k)**2*comb(n+k,k)**2 for k in range(n+1))%p
def cond(p): return p>=10 and (p//10)%2==1 and p%40 not in (31,39)
def _main():
  pass
if __name__=="__main__":
    res=[]
    for p in primerange(3,400):
        m=(p-1)//2
        Bv=[Bm(k,p) for k in range(2*m+1)]
        db=detmod([[Bv[i+j] for j in range(m+1)] for i in range(m+1)],p)
        Av=[Am(k,p) for k in range(2*m+1)]
        da=detmod([[Av[i+j] for j in range(m+1)] for i in range(m+1)],p)
        res.append((p,p%40,cond(p),db==0,da==0))
    mis=[r for r in res if r[2] and not r[3]]
    print('conjecture failures:',mis)
    print('p | b((p-1)/2):',[ (r[0],r[1]) for r in res if r[3]])
    print('p | a((p-1)/2):',[ (r[0],r[1]) for r in res if r[4]])