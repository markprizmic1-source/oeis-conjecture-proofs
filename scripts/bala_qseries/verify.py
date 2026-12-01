# Numerical verification of Bala's q-series "exponent" conjectures (target #4).
N=600
def mul(a,b):
    c=[0]*N
    for i,x in enumerate(a):
        if x:
            for j in range(N-i):
                if b[j]: c[i+j]+=x*b[j]
    return c
def one(): a=[0]*N; a[0]=1; return a
def tailprod(start,sign=1):  # prod_{k>=start} (1 - sign^k q^k)
    p=one()
    for k in range(max(start,1),N):
        s=(sign**k)
        p=[p[i]-(s*p[i-k] if i>=k else 0) for i in range(N)]
    return p
def inv(a):  # a[0]=1
    b=[0]*N; b[0]=1
    for n in range(1,N): b[n]=-sum(a[k]*b[n-k] for k in range(1,n+1))
    return b
def finprod_plus(ks):  # prod (1+q^k)
    p=one()
    for k in ks:
        if k<N: p=[p[i]+(p[i-k] if i>=k else 0) for i in range(N)]
    return p
def shift(a,m,c=1): b=[0]*N; 
def S(terms):
    s=[0]*N
    for t in terms:
        for i in range(N): s[i]+=t[i]
    return s
def sh(a,m,c=1):
    b=[0]*N
    for i in range(N-m): b[i+m]=c*a[i]
    return b
res={}
# A039825: sum_{n>=1} q^{3n} prod_{k>=2n}(1-q^k)
res['A039825']=S([sh(tailprod(2*n),3*n) for n in range(1,N//3+1)])
res['A054925']=S([sh(tailprod(2*n+1),3*n) for n in range(0,N//3+1)])
res['A132411']=S([sh(tailprod(2*n+2,-1),2*n) for n in range(0,N//2+1)])
res['A165718']=S([sh(inv(finprod_plus([1])),1)]+[sh(inv(finprod_plus([2*k-1 for k in range(1,n+2)])),2*n-1,(-1)**n) for n in range(1,N//2+1)])
res['A174114']=S([sh(tailprod(2*n),n) for n in range(1,N)])
res['A266883']=S([sh(tailprod(2*n-1),n) for n in range(1,N)])
res['A268539']=S([sh(inv(finprod_plus(range(1,2*n+2))),n) for n in range(0,N)])
for k,v in res.items():
    nz=[(i,v[i]) for i in range(N) if v[i]]
    print(k,nz[:16], 'all |c|=1:',all(abs(c)==1 for _,c in nz))
import json; json.dump({k:[(i,v[i]) for i in range(N) if v[i]] for k,v in res.items()},open('series.json','w'))
