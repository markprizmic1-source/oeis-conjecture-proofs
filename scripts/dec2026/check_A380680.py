# compute A(x)=sum_{n in Z} x^{n^2}(2-x^n)^n/(1-2x^n)^n to N terms, integer coefficients
N=400
def mul(a,b):
    c=[0]*N
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b[:N-i]): c[i+j]+=x*y
    return c
def inv(a):  # a[0]=±1
    r=[0]*N; r[0]=a[0]
    for k in range(1,N):
        s=sum(a[j]*r[k-j] for j in range(1,k+1)); r[k]=-s*a[0]
    return r
A=[0]*N
import math
n=0
for n in range(-30,31):
    if n==0: A[0]+=1; continue
    if n>0:
        if n*n>=N: continue
        num=[0]*N; num[0]=2; num[n]=-1
        den=[0]*N; den[0]=1; den[n]=-2
        f=mul(num,inv(den)); p=[1]+[0]*(N-1)
        for _ in range(n): p=mul(p,f)
        for i in range(N-n*n): A[i+n*n]+=p[i]
    else:
        m=-n  # x^{m^2} ((1-2x^{-m})/(2-x^{-m}))^m = x^{m^2} ((x^m-2)/(2x^m-1))^m
        if m*m>=N: continue
        num=[0]*N; num[0]=-2; num[m]=1
        den=[0]*N; den[0]=-1; den[m]=2
        f=mul(num,inv(den)); p=[1]+[0]*(N-1)
        for _ in range(m): p=mul(p,f)
        for i in range(N-m*m): A[i+m*m]+=p[i]
print(A[:20])
print('mod4==2:',[i for i in range(1,N) if A[i]%4==2])
print('odd:',[i for i in range(1,N) if A[i]%2])
