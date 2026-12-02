import numpy as np
N=1500
def mul(a,b):
    r=np.convolve(a.astype(np.int64),b.astype(np.int64))[:N]%2
    return r.astype(np.int8)
def sq(a):
    r=np.zeros(N,np.int8); r[0:N:2]=a[:(N+1)//2]; return r
def X(k): r=np.zeros(N,np.int8); r[k]=1; return r
def inv(a):  # a[0]=1
    r=np.zeros(N,np.int8); r[0]=1
    for k in range(1,N):
        r[k]=np.dot(a[1:k+1].astype(np.int64),r[k-1::-1][:k].astype(np.int64))%2
    return r
def comp(a,b):  # a(b), b[0]=0, Horner
    r=np.zeros(N,np.int8)
    for c in a[::-1]:
        r=mul(r,b); r[0]^=c
    return r
G=np.zeros(N,np.int8)
for _ in range(15):
    G=(X(1)+X(2)+mul(X(2),sq(G)))%2
S=set(); m=0
while 3*2**m-2<N: S.add(3*2**m-2); S.add(4*2**m-2); m+=1
print('G support ok', set(np.nonzero(G)[0].tolist())==S-{0} or set(np.nonzero(G)[0].tolist()))
# A380678 equation check: A(x + A^2/(1+A^2)) = x
one=X(0)
phi=(X(1)+mul(sq(G),inv((one+sq(G))%2)))%2
print('A380678 eq', np.array_equal(comp(G,phi),X(1)))
Ah=(X(1)+mul(mul(X(2),G),inv((one+X(1))%2)))%2
A=sq(Ah)
lhs=comp(A,(X(1)+A)%2); rhs=mul(X(2),inv((one+X(2))%2))
print('A380558 eq', np.array_equal(lhs,rhs))
def ok(m):
    b=bin(m)[2:]; return m==1 or b.startswith('11')
print('A380558 support', set(np.nonzero(A)[0].tolist())=={2*m for m in range(1,N//2) if ok(m)})
