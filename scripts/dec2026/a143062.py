N=80
def mul(a,b):
    c=[0]*N
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b[:N-i]): c[i+j]+=x*y
    return c
def inv(a):
    b=[0]*N; b[0]=1  # a[0]==1
    for n in range(1,N): b[n]=-sum(a[k]*b[n-k] for k in range(1,n+1))
    return b
def mono(e,c=1):
    v=[0]*N
    if 0<=e<N: v[e]=c
    return v
def add(a,b,s=1): return [x+s*y for x,y in zip(a,b)]
def poch_neg(step,start,n):  # prod_{k=0}^{n-1} (1+x^{start+step*k})
    p=mono(0)
    for k in range(n):
        p=mul(p,add(mono(0),mono(start+step*k)))
    return p
# target
tgt=[0]*N
for k in range(0,20):
    for e,s in [((3*k*k+k)//2,1),((3*k*k-k)//2,-1)]:
        if k==0 and s==-1: continue
        if e<N: tgt[e]+=s
print('target',tgt[:20])
# (b): (1/(1+x)) * (2 - sum_{n>=0} (-1)^n x^{3n}/prod_{k=1}^n (1+x^{2k}))
S=[0]*N
for n in range(0,30):
    S=add(S,mul(mono(3*n,(-1)**n),inv(poch_neg(2,2,n))))
b=mul(inv(add(mono(0),mono(1))),add(mono(0,2),S,-1))
print('(b) ok:',b==tgt)
# (a): 1 + sum_{n>=0} (-1)^n x^{2n-1}/prod_{k=1..n}(1+x^{2k-1}) ; drop n=0 (x^-1) and also try n>=1
A=mono(0)
for n in range(1,40):
    A=add(A,mul(mono(2*n-1,(-1)**n),inv(poch_neg(2,1,n))))
print('(a) with n>=1, 1+...:',A==tgt, A[:12])
A2=mono(0)
for n in range(1,40):
    A2=add(A2,mul(mono(2*n-1,(-1)**n),inv(poch_neg(2,1,n))))
A2=add(A2,mono(0,0))
# maybe intended x^(2n+1)? test
A3=mono(0)
for n in range(0,40):
    A3=add(A3,mul(mono(2*n+1,(-1)**(n+1)),inv(poch_neg(2,1,n+1))))
print('(a) variant 2n+1:',A3==tgt, A3[:12])
# P_j = x^{T_j}/(-x;x)_j
def P(j): return mul(mono(j*(j+1)//2),inv(poch_neg(1,1,j)))
E=[0]*N; O=[0]*N
for j in range(0,14):
    if j%2==0: E=add(E,P(j))
    else: O=add(O,P(j))
lhs=add(E,mono(0),-1); rhs=mul(add(mono(0),mono(1),-1),O)
print('E-1 == (1-x)O :',lhs==rhs)
print('G==1-O:', add(mono(0),O,-1)==tgt)
