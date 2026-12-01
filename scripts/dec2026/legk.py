from math import comb
def V(n): return [comb(n,k)*comb(n+k,k) for k in range(n+1)]
def polmul(a,b,N,M):
    c=[0]*(N+1)
    for i,x in enumerate(a[:N+1]):
        if x:
            for j,y in enumerate(b[:N+1-i]): c[i+j]=(c[i+j]+x*y)%M
    return c
def polpow(a,e,N,M):
    if e<0:
        inv=[0]*(N+1); inv[0]=1
        for m in range(1,N+1): inv[m]=-sum(a[k]*inv[m-k] for k in range(1,min(m,len(a)-1)+1))%M
        a=inv; e=-e
    r=[1]+[0]*N; b=a[:N+1]
    while e:
        if e&1: r=polmul(r,b,N,M)
        b=polmul(b,b,N,M); e>>=1
    return r
def A(n,e,sign,M):
    ve=polpow([x%M for x in V(n)],e,n,M)
    return (sign**n*sum(comb(n,j)*ve[j] for j in range(n+1)))%M
def A5258(n): return sum(comb(n,k)**2*comb(n+k,k) for k in range(n+1))
if __name__=="__main__":
 for p,k in [(5,2),(7,2),(11,2),(5,3)]:
     n=p**k-1; M=p**(k+4)
     r117=A(n,n+1,1,M); r302=A(n,-n-1,-1,M)
     print(p,k,'A364117 a(p^k-1)-1 mod p^(k+3):',(r117-1)%p**(k+3),' A364302:',(r302-1)%p**(k+3),' A005258(p^k-1)-1 mod p^3:',(A5258(n)-1)%p**3)
