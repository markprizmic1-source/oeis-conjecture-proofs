# Verify Bala's S-fraction for egf (r+1 - r e^{sx})^{-m/s} by computing S-fraction coeffs (qd / Stieltjes) exactly.
from fractions import Fraction as Fr
from math import comb
def stirling2(N):
    S=[[0]*(N+1) for _ in range(N+1)]; S[0][0]=1
    for n in range(1,N+1):
        for k in range(1,n+1): S[n][k]=k*S[n-1][k]+S[n-1][k-1]
    return S
def seq(r,m,s,N):
    # egf (1 - r(e^{sx}-1))^{-m/s} => a_n = s^n * sum_k S(n,k) r^k (m/s)^(rising k)
    S=stirling2(N); M=Fr(m,s); out=[]
    for n in range(N+1):
        t=Fr(0); rf=Fr(1)
        for k in range(n+1):
            if k>0: rf*= (M+k-1)
            t+=S[n][k]*Fr(r)**k*rf
        out.append(t*Fr(s)**n)
    return out
def sfrac(a,K):
    # Stieltjes coefficients via the standard recursion on the moment table
    # Use J-fraction (Chebyshev algorithm) then split.
    n=len(a)
    # Hankel-based: alpha_k from ratios of Hankel dets H_k^{(0)}, H_k^{(1)}
    def det(M):
        M=[row[:] for row in M]; d=Fr(1); N=len(M)
        for i in range(N):
            p=next((j for j in range(i,N) if M[j][i]!=0),None)
            if p is None: return Fr(0)
            if p!=i: M[i],M[p]=M[p],M[i]; d=-d
            d*=M[i][i]
            for j in range(i+1,N):
                f=M[j][i]/M[i][i]
                for c in range(i,N): M[j][c]-=f*M[i][c]
        return d
    H0=lambda k: det([[a[i+j] for j in range(k)] for i in range(k)]) if k>0 else Fr(1)
    H1=lambda k: det([[a[i+j+1] for j in range(k)] for i in range(k)]) if k>0 else Fr(1)
    al=[]
    for k in range(1,K+1):
        # alpha_{2k-1} = H0(k-1) H1(k) / (H0(k) H1(k-1)); alpha_{2k} = H0(k+1) H1(k-1)/(H0(k) H1(k))
        al.append(H0(k-1)*H1(k)/(H0(k)*H1(k-1)))
        al.append(H0(k+1)*H1(k-1)/(H0(k)*H1(k)))
    return al
def predicted(r,m,s,K):
    out=[]
    for k in range(1,K+1):
        out.append(Fr(r*(m+(k-1)*s))); out.append(Fr(k*s*(r+1)))
    return out
cases=[(3,1,3),(4,1,4),(5,1,5),(6,1,6),(6,2,6),(6,5,6),(6,1,6)]  # A346982..5 (r=3..6,m/s=1/r), A365555-7 (r=6,s=6? check below)
# A346982: 1/(4-3e^x)^(1/3): r=3,s=1,m=1/3 -> scale: use s=3,m=1 equivalent? test both forms directly in rationals:
def seq_direct(r,mexp,N):  # egf (r+1 - r e^x)^(-mexp)
    S=stirling2(N); out=[]
    for n in range(N+1):
        t=Fr(0); rf=Fr(1)
        for k in range(n+1):
            if k>0: rf*=(mexp+k-1)
            t+=S[n][k]*Fr(r)**k*rf
        out.append(t)
    return out
ok=True
inst={'A346982':(3,Fr(1,3)),'A346983':(4,Fr(1,4)),'A346984':(5,Fr(1,5)),'A346985':(6,Fr(1,6)),'A365555':(6,Fr(1,3)),'A365556':(6,Fr(2,3)),'A365557':(6,Fr(5,6))}
K=6
for name,(r,e) in inst.items():
    a=seq_direct(r,e,2*K+2)
    al=sfrac(a,K)
    # Bala's form with s=1: alpha_{2k-1}= r(e+k-1), alpha_{2k}= k(r+1)
    pr=[]
    for k in range(1,K+1): pr+= [r*(e+k-1), Fr(k*(r+1))]
    print(name, a[:6], 'OK' if al==pr else ('MISMATCH',al[:4],pr[:4]))
    ok&= al==pr
# random general r,m,s
import random
for _ in range(20):
    r=random.randint(1,9); m=random.randint(1,9); s=random.randint(1,5)
    a=seq(r,m,s,2*K+2); al=sfrac(a,K); ok&= al==predicted(r,m,s,K)
print('all ok' if ok else 'FAIL')
