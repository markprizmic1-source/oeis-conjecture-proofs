import json
from fractions import Fraction as Fr
from math import comb
N=10
def series_exp(c):  # exp of power series c (c[0]=0)
    e=[Fr(0)]*N; e[0]=Fr(1)
    for n in range(1,N): e[n]=sum(k*c[k]*e[n-k] for k in range(1,n+1))/n
    return e
def mul(a,b): return [sum(a[i]*b[n-i] for i in range(n+1)) for n in range(N)]
def pw(a,p):
    r=[Fr(1)]+[Fr(0)]*(N-1)
    for _ in range(p): r=mul(r,a)
    return r
def theta(m,k):
    # D = exp(sum C(mn,kn)/(mn) t^n); solve D(t)=F(t D^m) for F
    D=series_exp([Fr(0)]+[Fr(comb(m*n,k*n),m*n) for n in range(1,N)])
    u=[Fr(0)]+mul([Fr(1)]+[Fr(0)]*(N-1),pw(D,m))[:N-1]  # u = t D^m
    F=[Fr(0)]*N; F[0]=Fr(1)
    for n in range(1,N):
        # coefficient n of F(u) must equal D[n]; F(u)=sum F_j u^j
        s=sum(F[j]*pw(u,j)[n] for j in range(1,n))
        F[n]=D[n]-s  # u^n has leading coeff 1
    return F
names={'A274052':(7,2),'A274244':(9,2),'A274256':(11,2),'A274257':(7,3),'A274258':(8,3),'A274259':(10,3)}
for a,(m,k) in names.items():
    r=json.load(open(f'/home/claude/oma/ent/{a}.json'))[0]
    data=[int(v) for v in r['data'].split(',')][:N]
    F=theta(m,k)
    lag=all(pw(F,m*n)[n]==comb(m*n,k*n) for n in range(1,N))
    print(a, [int(f) for f in F]==data, 'Bala [x^n]F^(mn)=C(mn,kn):',lag)
