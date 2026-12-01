# find t(q) = q prod (1-q^n)^{5 (n/5)} and f(q)=sum b_n t^n ; decompose log f
from math import comb
N=60
def leg5(n): return [0,1,-1,-1,1][n%5]
def mul(a,b):
    r=[0]*N
    for i,x in enumerate(a):
        if x:
            for j in range(N-i): r[i+j]+=x*b[j]
    return r
def powser_prod(exps):  # prod_{n>=1} (1-q^n)^{e(n)}, rational exps ok via Fraction
    from fractions import Fraction
    # log = sum e(n) log(1-q^n) = -sum_n e(n) sum_k q^{nk}/k
    L=[Fraction(0)]*N
    for n in range(1,N):
        for k in range(1,(N-1)//n+1): L[n*k]-=Fraction(exps(n),k)
    # exp
    E=[Fraction(0)]*N; E[0]=Fraction(1)
    for m in range(1,N): E[m]=sum(k*L[k]*E[m-k] for k in range(1,m+1))/m
    return E
P=powser_prod(lambda n:5*leg5(n))
t=[0]+P[:N-1]
B=[sum(comb(n,k)**2*comb(n+k,k) for k in range(n+1)) for n in range(N)]
f=[0]*N; tp=[1]+[0]*(N-1)
from fractions import Fraction
for n in range(N):
    for i in range(N): f[i]+=B[n]*tp[i]
    tp=mul(tp,t)
print('f first:',[int(x) for x in f[:15]])
# log f decomposition: f = prod (1-q^n)^{c(n)}; recover c(n)
from fractions import Fraction
Lf=[Fraction(0)]*N
# log via recursion: f' / f
g=[Fraction(x) for x in f]
for m in range(1,N):
    Lf[m]=(m*g[m]-sum(k*Lf[k]*g[m-k] for k in range(1,m)))/m
# Lf[m] = -sum_{d|m} c(d)/(m/d) => m*Lf[m] = -sum_{d|m} d c(d)
c={}
for m in range(1,N):
    s=-m*Lf[m]-sum(d*c[d] for d in range(1,m) if m%d==0)
    c[m]=s/m
print('c(n):',[str(c[n]) for n in range(1,26)])
