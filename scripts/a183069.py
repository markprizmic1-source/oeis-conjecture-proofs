#!/usr/bin/env python3
"""Checks for: a(np) = a(n) mod p^3 and a(np^2) = a(np) mod p^6 for OEIS A183069 (p >= 5).
a(n) = sum_k (n-k)/n * C(n+k-1,k)^2.  Standard library only."""
from math import comb
from fractions import Fraction as Fr
ok=True; nchk=0
def check(c,msg):
    global ok,nchk
    nchk+=1
    if not c: ok=False; print("FAIL",msg)
def vp(x,p):
    x=Fr(x)
    if x==0: return 10**9
    a,b,c=x.numerator,x.denominator,0
    while a%p==0:a//=p;c+=1
    while b%p==0:b//=p;c-=1
    return c
def t(N,k): return Fr((N-k)*comb(N+k-1,k)**2,N)
A={}
def a(N):
    if N not in A: A[N]=sum(t(N,k) for k in range(N+1))
    return A[N]
# data
check([int(a(n)) for n in range(1,9)]==[1,3,19,163,1626,17769,206487,2508195],"data")
# forms of t
for N in range(1,25):
    for k in range(1,N+1):
        check(t(N,k)==Fr(N*(N-k),k*k)*comb(N+k-1,k-1)**2,"form1")
        check(t(N,k)==Fr(N*(N-k),(N+k)**2)*comb(N+k,k)**2,"form2")
# Theorems A and B
for p in [5,7,11,13]:
    for n in range(1,(60//p)+2):
        check((a(n*p)-a(n))%p**3==0,f"thmA p={p} n={n}")
    for n in range(1,4 if p<11 else 2):
        check(vp(a(n*p*p)-a(n*p),p)>=6,f"thmB p={p} n={n}")
# Lemma Gamma: c_j = coefficient of t^j in g(t)=log(-Gamma_p(1+pt)) (formula via Faulhaber), odd j>=3 => v>=3
from math import factorial
def bern(nmax):
    B=[Fr(0)]*(nmax+1); B[0]=Fr(1)
    for m in range(1,nmax+1):
        B[m]=-sum(comb(m+1,k)*B[k] for k in range(m))/(m+1)
    return B   # B[1]=-1/2
BB=bern(80)
for p in [5,7,11]:
    S=lambda e: sum(Fr(1,y**e) for y in range(1,p))
    Ss={e:S(e) for e in range(1,70)}
    for j in range(2,16):
        c=Fr(0)
        for e in range(max(j-1,1),70):
            c+=Fr((-1)**(e+1)*p**e,e*(e+1))*Ss[e]*comb(e+1,j)*BB[e+1-j]
        if j%2==1 and j>=3: check(vp(c,p)>=3,f"c_j v>=3 p={p} j={j}")
        if j%2==0: check(vp(c,p)>=40,f"c_j even vanishes (to truncation) p={p} j={j}")
# Jacobsthal ratio vs exp(g(a)-g(b)-g(a-b)) is implied by the Gamma_p identity; check consequence used:
# Delta(u) = (rho_u^2-1)/p^4 satisfies sum_x Delta(jp+x)/x = 0 mod p  (N1 = mp)
for p in [5,7,11]:
    for m in range(1,4):
        N1=m*p
        for j in range(m):
            s=Fr(0)
            for x in range(1,p):
                u=j*p+x
                rho=Fr(comb(p*(N1+u),p*u),comb(N1+u,u))
                D=(rho*rho-1)/p**4
                check(vp(D,p)>=0,"Delta integral")
                s+=D/x
            check(vp(s,p)>=1,f"Delta sum p={p} m={m} j={j}")
# Part II and the two pieces of a(N2)-a(N1)
for p in [5,7,11]:
    for m in range(1,3):
        N1=m*p; N2=p*N1
        NM2=sum(t(N2,k) for k in range(1,N2+1) if k%p)
        check(vp(NM2,p)>=6,f"(I2) p={p} m={m}")
        II=sum(t(N1,u)*(Fr(comb(p*(N1+u),p*u),comb(N1+u,u))**2-1) for u in range(1,N1+1) if u%p)
        check(vp(II,p)>=6,f"(II) p={p} m={m}")
        top=sum(t(N1,p*K)*(Fr(comb(p*(N1+p*K),p*p*K),comb(N1+p*K,p*K))**2-1) for K in range(0,m+1))
        check(vp(top,p)>=6,f"top p={p} m={m}")
        check(a(N2)-a(N1)==NM2+II+top,"decomposition")
# per-block formula of the proof of (I2): sum_{p∤z} F(z) == -S2*[p*sum M^2 (y+1/2) + (2N+u0) sum M^2]  mod p^4
for p in [5,7,11]:
    S2=sum(Fr(1,x*x) for x in range(1,p))
    for m in range(1,3):
        N=p*p*m
        for j in range(0,3):
            u0=p*p*j
            def Q(z):
                q=Fr(1)
                for i in range(1,z): q*=1+Fr(N,u0+i)
                return q
            lhs=sum(Fr(u0+z-N,(u0+z)**2)*Q(z)**2 for z in range(1,p*p) if z%p)
            check(vp(lhs,p)>=4,f"block p={p} m={m} j={j}")
            def M(y):
                q=Fr(1)
                for i in range(1,y+1): q*=1+Fr(p*m,p*j+i)
                return q
            rhs=-S2*(p*sum(M(y)**2*(y+Fr(1,2)) for y in range(p))+(2*N+u0)*sum(M(y)**2 for y in range(p)))
            check(vp(lhs-rhs,p)>=4,f"block formula p={p} m={m} j={j}")
            check(vp(sum(M(y)**2*(y+Fr(1,2)) for y in range(p)),p)>=2,"sum M^2(y+1/2)")
# harmonic facts
for p in [5,7,11,13,17]:
    H=[sum(Fr(1,i) for i in range(1,y+1)) for y in range(p)]
    check(vp(sum(H[y]*(y+Fr(1,2)) for y in range(p)),p)>=1,"sum H_y(y+1/2)")
    check(vp(sum(H[y] for y in range(p))-1,p)>=1,"sum H_y")
# consequences: A003161(2n-1) = C(2n-1,n) a(n)  (identity checked, not proved)
def S3(mm): return sum((comb(mm,k)-(comb(mm,k-1) if k else 0))**3 for k in range(mm//2+1))
for n in range(1,40): check(S3(2*n-1)==comb(2*n-1,n)*a(n),"S3 identity")
print(f"{nchk} checks;", "all checks passed" if ok else "SOME CHECKS FAILED")
