from math import comb, factorial
from fractions import Fraction
import itertools, sympy as sp
# ---- A380912 / A089942
def T3(n,k):
    if k<0 or k>2*n: return 0
    return sum(comb(n,j)*comb(n-j,k-2*j) for j in range(0,k//2+1) if k-2*j<=n-j)
N=40
# A089942 from its g.f. G=(1+z-q)/((1+z)(2z-t+tz+tq)), q=sqrt(1-2z-3z^2): compute Riordan array ((1+zM)/(1+z), zM)
M=[0]*(N+2); M[0]=1
for n in range(1,N+2): M[n]=M[n-1]+sum(M[i]*M[n-2-i] for i in range(0,n-1))   # Motzkin
zM=[0]+M[:N]                       # z*M(z)
def mul(a,b): 
    c=[0]*(N+1)
    for i,x in enumerate(a):
        if x:
            for j in range(N+1-i): c[i+j]+=x*b[j]
    return c
inv1pz=[(-1)**i for i in range(N+1)]
base=mul([1+zM[0]]+zM[1:],inv1pz)   # (1+zM)/(1+z)
col=base[:]; A=[[0]*(N+1) for _ in range(N+1)]
for k in range(N+1):
    for m in range(N+1): A[m][k]=col[m]
    col=mul(col,zM)
data89942=[1,0,1,1,1,1,1,3,2,1,3,6,6,3,1,6,15,15,10,4,1,15,36,40,29,15,5,1]
flat=[A[m][k] for m in range(7) for k in range(m+1)]
assert flat==data89942, flat
for m in range(N+1):
    for k in range(m+1): assert A[m][k]==T3(m,m+k)-T3(m,m+k+1)
for n in range(0,N//2+1):
    row=[T3(2*n,2*n+k)-T3(2*n,2*n+k+1) for k in range(2*n+1)]
    assert row==[A[2*n][k] for k in range(2*n+1)]
assert T3(2,0)-T3(2,1)==-1   # the printed %F formula A027907(2n,k)-A027907(2n,k+1) gives -1 at n=1,k=0 (misprint)
# ---- A085734: rows from the defining recurrence vs e.g.f. sec(x)^y, and the zeta polynomial
R=[[1]]
for n in range(1,9):
    row=[]
    for k in range(0,n+1):
        s=0
        for j in range(max(0,1-k),n-k+1):
            kk=k-1+j
            if 0<=kk<len(R[n-1]): s+=2**j*(comb(k+j,1+j)+comb(k+j+1,1+j))*R[n-1][kk]
        row.append(s)
    R.append(row)
assert R[1]==[2,3] and R[2]==[16,30,15]
x,y=sp.symbols('x y')
ser=sp.series(sp.exp(y*sp.log(sp.sec(x))),x,0,2*8+3).removeO()
for n in range(0,8):
    poly=sp.expand(sp.factorial(2*n+2)*ser.coeff(x,2*n+2))
    assert [poly.coeff(y,k+1) for k in range(n+1)]==R[n],n
# zeta polynomial of even-size subsets of [2n+2]: multichains = ordered set partitions into m even blocks
for n in range(0,3):
    Nn=2*n+2
    for m in range(1,5):
        cnt=sum(1 for lab in itertools.product(range(m),repeat=Nn) if all(lab.count(b)%2==0 for b in range(m)))
        val=sum((-1)**(n-k)*R[n][k]*m**(k+1) for k in range(n+1))
        assert cnt==val,(n,m,cnt,val)
print("A380912 = even rows of A089942 (m<=40); A085734 triangle = sec(x)^y and zeta polynomial checks passed")
