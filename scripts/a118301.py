N=50
def mul(a,b):
    r=[0]*N
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b[:N-i]): r[i+j]+=x*y
    return r
def inv(a):
    r=[0]*N; r[0]=1
    for n in range(1,N): r[n]=-sum(a[k]*r[n-k] for k in range(1,n+1))
    return r
def oddpoch(m):  # 1/(x;x^2)_m
    r=[1]+[0]*(N-1)
    for k in range(1,m+1):
        c=[0]*N; c[0]=1
        if 2*k-1<N: c[2*k-1]=-1
        r=mul(r,inv(c))
    return r
A=[0]*N; Bq=[0]*N
for j in range(N):
    if 4*j+1<N:
        t=oddpoch(2*j+1); s=[0]*N
        for i in range(N-4*j-1): s[i+4*j+1]=t[i]
        A=[a+b for a,b in zip(A,s)]
    if 4*j+3<N:
        t=oddpoch(2*j+2); s=[0]*N
        for i in range(N-4*j-3): s[i+4*j+3]=t[i]
        Bq=[a+b for a,b in zip(Bq,s)]
# brute: distinct partitions with largest part parity == n parity
from functools import lru_cache
def brute(n,want_same):
    c=0
    def rec(rem,maxp,first,L):
        nonlocal c
        if rem==0:
            if (L%2==n%2)==want_same: c+=1
            return
        for p in range(min(rem,maxp),0,-1):
            rec(rem-p,p-1,False,L if not first else p)
    rec(n,n,True,0); return c
print('sum x^(4j+1)/(x;x^2)_{2j+1}:',A[:25])
print('brute same parity        :',[brute(n,True) for n in range(25)])
print('sum x^(4j+3)/(x;x^2)_{2j+2}:',Bq[:25])
print('brute diff parity        :',[brute(n,False) for n in range(25)])
