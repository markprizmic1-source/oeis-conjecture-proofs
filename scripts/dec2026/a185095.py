# Check A185095: R_q(n) = sum_{j=1..q} (2cos(j pi/(2q+1)))^(2n) equals coefficients of N_q/D_q,
# and conjecture 1 with upper limit n+1 fails (q=1,n=1).
from math import comb, cos, pi
def series(q,N):
    D=[(-1)**s*comb(2*q-s,s) for s in range(q+1)]
    Nn=[(q-r)*(-1)**r*comb(2*q-r,r) for r in range(q)]
    a=[0]*N
    for n in range(N):
        v=(Nn[n] if n<len(Nn) else 0)-sum(D[s]*a[n-s] for s in range(1,min(n,q)+1))
        a[n]=v
    return a
for q in range(1,6):
    a=series(q,8)
    R=[round(sum((2*cos(j*pi/(2*q+1)))**(2*n) for j in range(1,q+1))) for n in range(8)]
    assert a==R,(q,a,R)
print("power-sum formula OK for q<=5, n<=7")
q,n=1,1
print("conj1 with j<=n+1 at q=1,n=1:",round(4**n*sum(cos(j*pi/(2*q+1))**(2*n) for j in range(1,n+2))),"vs R=",series(1,2)[1])
