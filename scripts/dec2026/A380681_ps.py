from fractions import Fraction
N=14
def mul(a,b):
    c=[0]*N
    for i,x in enumerate(a):
        if x:
            for j in range(N-i): 
                if b[j]: c[i+j]+=x*b[j]
    return c
def inv(a):
    a0=a[0]; r=[0]*N; r[0]=Fraction(1,1)/a0
    for k in range(1,N):
        r[k]=-sum(a[j]*r[k-j] for j in range(1,k+1))/a0
    return r
def pw(a,e):
    if e<0: a=inv(a); e=-e
    r=[1]+[0]*(N-1)
    while e:
        if e&1: r=mul(r,a)
        a=mul(a,a); e>>=1
    return r
def shift(a,k):  # multiply by x^k, k may be negative only if a has zeros
    if k>=0: return [0]*k+a[:N-k]
    assert all(v==0 for v in a[:-k]); return a[-k:]+[0]*(-k)
def X(k): return shift([1]+[0]*(N-1),k)
def add(*s): return [sum(t) for t in zip(*s)]
def sc(c,a): return [c*v for v in a]
