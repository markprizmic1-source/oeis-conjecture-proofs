"""Rigorous enclosure of the Waldspurger constant kappa for A286885.
For squarefree N = 1 (mod 6), D=-8N, twist of 54b1 by chi_D has conductor q=1728 N^2.
If c(N)!=0 then L(1)!=0, so the root number is +1 and
   L(1) = 2 sum_{n>=1} a_n chi(n)/n exp(-2 pi n/sqrt q).
Tail: |a_n| <= d(n) sqrt n <= 2n, so |tail| <= 4 r^{M+1}/(1-r), r=exp(-2 pi/sqrt q).
Ball arithmetic (python-flint / Arb) throughout. One N per class mod 8 fixes kappa on that class."""
from flint import arb, ctx
from math import isqrt, gcd
ctx.prec = 200
def primes(n):
    s=bytearray([1])*(n+1); s[0:2]=b'\0\0'
    for i in range(2,isqrt(n)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
def leg(a,p):
    a%=p
    return 0 if a==0 else (1 if pow(a,(p-1)//2,p)==1 else -1)
def kron(D,p):
    if p==2: return 0 if D%2==0 else (1 if D%8 in(1,7) else -1)
    return leg(D,p)
# y^2+xy+y=x^3-x^2+x-1 : b2=-3, b4=3, b6=-3 ; #affine via 4x^3+b2x^2+2b4x+b6
def ap(p):
    if p in(2,3): return None  # chi(2)=0; additive at 3
    sq=bytearray(p)
    for i in range(1,p//2+1): sq[i*i%p]=1
    s=0
    for x in range(p):
        v=(((4*x-3)*x+6)*x-3)%p
        if v: s+= 1 if sq[v] else -1
    return -s
def rep(form,N):
    c=0
    if form==1:
        z=0
        while 54*z*z<=N:
            y=0
            while 54*z*z+3*y*y<=N:
                r=N-54*z*z-3*y*y; x=isqrt(r)
                if x*x==r: c+=(1 if x==0 else 2)*(1 if y==0 else 2)*(1 if z==0 else 2)
                y+=1
            z+=1
    else:
        # 3x^2+7y^2-6yz+9z^2
        B=isqrt(N)+2
        for y in range(-B,B+1):
            for z in range(-B,B+1):
                r=N-(7*y*y-6*y*z+9*z*z)
                if r>=0 and r%3==0:
                    x=isqrt(r//3)
                    if 3*x*x==r: c+=1 if x==0 else 2
    return c
Ns=[73,97,43,67,37,61,7,31]
M=60000
P=primes(M); A={p:ap(p) for p in P if p<=M and p<=60000}
assert [A[p] for p in(5,7,11,13)]==[-3,-1,3,-4] or print("a_p:",[A[p] for p in(5,7,11,13)])
a=[0]*(M+1); a[1]=1
spf=list(range(M+1))
for p in P:
    if p*p>M: break
    for k in range(p*p,M+1,p):
        if spf[k]==k: spf[k]=p
for n in range(2,M+1):
    p=spf[n]; m=n; e=0
    while m%p==0: m//=p; e+=1
    if p in(2,3): a[n]=0; continue
    if m>1: a[n]=a[m]*a[n//m]
    else: a[n]=A[p]*a[n//p]-(p*a[n//p//p] if e>=2 else 0)
for N in Ns:
    D=-8*N; c=rep(1,N)-rep(2,N)
    ch=[0]*(M+1); ch[1]=1
    cp={p:kron(D,p) for p in P}
    for n in range(2,M+1): p=spf[n]; ch[n]=cp[p]*ch[n//p]
    r=(-2*arb.pi()/arb(1728*N*N).sqrt()).exp(); L=arb(0); t=arb(1)
    for n in range(1,M+1):
        t*=r
        if a[n] and ch[n]: L+=t*(a[n]*ch[n])/n
    tail=4*t*r/(1-r); L=2*L; L=L+arb(0,float(tail.upper())*1.01)
    if c==0: print(N,N%8,'c=0'); continue
    k=arb(c*c)/(arb(N).sqrt()*L)
    print(f"N={N} mod8={N%8} c={c} kappa in {k.str(30)}  <1.5517405537: {bool(k<arb('1.5517405537'))}")
