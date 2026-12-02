import numpy as np
N=4200
def mul(a,b): return (np.convolve(a.astype(np.int64),b.astype(np.int64))[:N]%2).astype(np.int8)
def sq(a):
    r=np.zeros(N,np.int8); r[0:N:2]=a[:(N+1)//2]; return r
def additive_comp(svec,b):
    # A(b) where A = sum s_j x^{2^j}: sum s_j b^{2^j}
    r=np.zeros(N,np.int8); p=b.copy()
    for s in svec:
        if s: r^=p
        p=sq(p)
        if not p.any(): break
    return r
J=13
def s(j): return 1 if j==0 else (1 if j>=2 and bin(j)[3]=='0' else 0)
svec=[s(j) for j in range(J)]
A=np.zeros(N,np.int8)
for j in range(J):
    if svec[j] and 2**j<N: A[2**j]=1
c=np.zeros(N,np.int8)
for i in range(J):
    if 2**i<N: c[2**i]=1
lhs=additive_comp(svec,(A^c))
x2=np.zeros(N,np.int8); x2[2]=1
print('candidate satisfies eq to deg',N, np.array_equal(lhs,x2))
print('support exps',[j for j in range(J) if svec[j]])
A279430=[0,2,4,5,8,9,10,16,17,18,19,22,32,33,34,35,36,37,40,41,44]
print('A279430 head',A279430)
