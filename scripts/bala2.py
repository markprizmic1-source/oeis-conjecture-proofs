#!/usr/bin/env python3
"""Checks for: Bala's periodicity conjectures for A179929, A276371, A365777, A365782, A365794.
Requires sympy (only for the e.g.f. series check)."""
from math import comb, factorial, gcd
import sympy as sp
ok=True
def check(c,m):
    global ok
    if not c: ok=False; print("FAIL",m)
N=640
S=[[0]*(N+2) for _ in range(N+2)]; S[0][0]=1
for n in range(1,N+2):
    for k in range(1,n+1): S[n][k]=k*S[n-1][k]+S[n-1][k-1]
def Pk(k,c):
    p=1
    for j in range(k): p*=4*j+c
    return p
P={c:[Pk(k,c) for k in range(N+1)] for c in (1,3)}
SEQ={'A276371':(-1,1),'A365777':(-1,3),'A365782':(1,1),'A365794':(1,3)}
OEIS={'A276371':[1,1,3,19,177,2161,32643,587539,12273537,291853441,7782998883],
      'A365777':[1,3,15,117,1257,17163,284055,5522877,123344817,3111071283],
      'A365782':[1,1,7,79,1273,26761,694207,21426679,766897873,31228168561],
      'A365794':[1,3,27,369,6849,160803,4566987,152204769,5822610849,251445000483],
      'A179929':[1,2,2,-6,-30,42,882,954,-39870,-203958,2300562,29677914,-120958110]}
a={}
for name,(sg,c) in SEQ.items():
    a[name]=[sum((2*sg)**(n-k)*P[c][k]*S[n][k] for k in range(n+1)) for n in range(N)]
a['A179929']=[sum((-1)**(n+k)*3**(n-k)*2**k*factorial(k)*S[n][k] for k in range(n+1)) for n in range(N)]
for name in OEIS: check(a[name][:len(OEIS[name])]==OEIS[name],f"data {name}")
# e.g.f. check
x=sp.symbols('x')
E={'A276371':sp.exp(x/2)*(2-sp.exp(2*x))**sp.Rational(-1,4),'A365777':(sp.exp(2*x)/(2-sp.exp(2*x)))**sp.Rational(3,4),
   'A365782':(3-2*sp.exp(2*x))**sp.Rational(-1,4),'A365794':(3-2*sp.exp(2*x))**sp.Rational(-3,4),'A179929':3/(1+2*sp.exp(-3*x))}
for name,f in E.items():
    ser=sp.series(f,x,0,12).removeO()
    check(all(sp.nsimplify(ser.coeff(x,n)*sp.factorial(n))==a[name][n] for n in range(12)),f"egf {name}")
# k=4: a(n+2)-a(n) == 2 mod 4 for all n (so no eventual period dividing phi(4)=2)
for name in SEQ: check(all((a[name][n+2]-a[name][n])%4==2 for n in range(N-2)),f"mod4 counterexample {name}")
# P_m periodic with period 2^(e-1) mod 2^e (e>=3)
for c in (1,3):
    for e in range(3,10):
        L=2**(e-1); check(all((P[c][m+L]-P[c][m])%2**e==0 for m in range(N-L)),f"P period c={c} e={e}")
# GKP (6.43): S(x,x-i)=sum_j E2(i,j) C(x+i-1-j,2i)
E2=[[1]]
for i in range(1,12):
    row=[0]*(i+1)
    for j in range(i+1):
        row[j]=(j+1)*(E2[i-1][j] if j<i else 0)+(2*i-1-j)*(E2[i-1][j-1] if j>=1 else 0)
    E2.append(row)
for i in range(1,12):
    for X in range(i,60): check(S[X][X-i]==sum(E2[i][j]*comb(X+i-1-j,2*i) for j in range(i)),f"GKP i={i} x={X}")
# critical polynomial V(n): V(n+L)-V(n) == 0 mod 2^e for e>=3
for name,(sg,c) in SEQ.items():
    V=lambda n: (4*n-8+c)*(4*n-4+c)+sg*(4*n-8+c)*n*(n-1)+n*(n-1)*(n-2)*(3*n-5)//6
    for e in range(3,25):
        L=2**(e-1); check(all((V(n+L)-V(n))%2**e==0 for n in range(2,300)),f"V {name} e={e}")
    check(all(a[name][n]%2==1 for n in range(N)),f"odd {name}")
# main 2-adic statement and full conjecture
def phi(k): return sum(1 for i in range(1,k+1) if gcd(i,k)==1)
for name in SEQ:
    for e in range(3,9):
        L=2**(e-1); check(all((a[name][n+L]-a[name][n])%2**e==0 for n in range(e,N-L)),f"2-adic {name} e={e}")
    for k in range(1,201):
        if k==4: continue
        f=phi(k); check(all((a[name][n+f]-a[name][n])%k==0 for n in range(60,N-f)),f"conj {name} k={k}")
# A179929: 3-adic vanishing and full conjecture
def v3(z):
    if z==0: return 99
    c=0
    while z%3==0: z//=3; c+=1
    return c
check(all(v3(a['A179929'][n])>=min(n//2-n.bit_length(),40) for n in range(1,N)),"A179929 3-adic growth")
for k in range(1,201):
    f=phi(k); check(all((a['A179929'][n+f]-a['A179929'][n])%k==0 for n in range(60,N-f)),f"conj A179929 k={k}")
print("all checks passed" if ok else "SOME CHECKS FAILED")
