import json
d=json.load(open('/home/claude/oma/ent/A363574.json')); r=d[0] if isinstance(d,list) else d['results'][0]
A=[int(x) for x in r['data'].split(',')]; N=len(A)-1
def mul(a,b,M):
    c=[0]*(N+1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b[:N+1-i]): c[i+j]=(c[i+j]+x*y)%M
    return c
def inv(a,M):
    r=[0]*(N+1); r[0]=1
    for m in range(1,N+1): r[m]=(-sum(a[k]*r[m-k] for k in range(1,m+1)))%M
    return r
T=[0]*(N+1); U=[0]*(N+1); th=[0]*(N+1)
for n in range(-20,22):
    e=n*n-n
    if 0<=e<=N: T[e]+=(n-1)*(-1)**(n-1)
    e2=n*n-2*n
    if 0<=e2<=N and n!=1: U[e2]+=((n-1)*(n-2)//2)*(-1)**(n-1)
    if n*n<=N: th[n*n]+=(-1)**n
print("N =",N)
print("conj(1) <=> odd-index coeffs even:", all(A[i]%2==0 for i in range(1,N+1,2)))
print("A == 1/T mod 2:", [x%2 for x in A]==inv([t%2 for t in T],2))
lhs=[(t)%4 for t in th]; AT=mul(A,T,4); A2U=mul(mul(A,A,4),U,4)
print("theta4 == -A*T + 2*A^2*U mod 4:", all((lhs[i]+AT[i]-2*A2U[i])%4==0 for i in range(N+1)))
# psi(x) = sum_{j>=0} x^{j(j+1)/2}
psi=[0]*(N+1); j=0
while j*(j+1)//2<=N: psi[j*(j+1)//2]=1; j+=1
T3=mul(mul(T,T,4),T,4); TT=mul(T,T,4)
rhs=[(2*U[i]-mul(th,TT,4)[i])%4 for i in range(N+1)]
print("A*T^3 == 2U - theta4*T^2 mod 4:", mul(A,T3,4)==[x%4 for x in rhs])
P=mul(mul(psi,psi,8),A,8)
C=[((P[i]-(1 if i==0 else 0))//2)%2 for i in range(N+1)]
print("C = (A psi^2 - 1)/2 is even mod 2:", all(C[i]==0 for i in range(1,N+1,2)))
# c_n = n [x^n] log A, check mod 4 pattern
from fractions import Fraction as Fr
L=[Fr(0)]*(N+1); Af=[Fr(a) for a in A]
for n in range(1,N+1):  # log derivative: n c_n... use A' = A * (sum c_n x^{n-1})
    s=n*Af[n]-sum(L[k]*Af[n-k] for k in range(1,n)); L[n]=s
import math
def sq_or_2sq(n):
    r=math.isqrt(n); 
    if r*r==n: return True
    if n%2==0:
        r=math.isqrt(n//2); return r*r==n//2
    return False
print("c_n mod 4 pattern:", all((L[n]%4==2)==sq_or_2sq(n) and L[n]%2==0 for n in range(1,N+1)))
lhs2=mul(A,T3,4); thT2=mul([t%4 for t in th],TT,4)
r2=[(2*U[i]-thT2[i])%4 for i in range(N+1)]
print(lhs2[:12]); print(r2[:12])
AT=mul(A,T,4); A2U=mul(mul(A,A,4),U,4)
print([(AT[i]-(2*A2U[i]-th[i]))%4 for i in range(12)])
