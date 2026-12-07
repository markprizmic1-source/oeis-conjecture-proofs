# A258377..A258381: A^k = 1/(1-z) * (BINOMIAL(BINOMIAL(A)))^(k-1), k = 2..6, where BINOMIAL(BINOMIAL(A))(z) = A(z/(1-2z))/(1-2z).
# Theorem: B(z) = 2/(2+z) * A(z/(2+z)) satisfies B^k = (B(z/(1-z))/(1-z))^(k-1), hence B in Z[[z]] and
# a(n) = sum_j 2^j b_j C(n,j).  Consequences checked below.
from math import comb
from fractions import Fraction
N=600
def series_pow(A,e,N):
    # A integer list with A[0]=1, e rational -> power series coefficients (Fractions)
    R=[Fraction(0)]*(N+1); R[0]=Fraction(1)
    for n in range(1,N+1):  # J.C.P. Miller recurrence
        s=Fraction(0)
        for k in range(1,n+1):
            if A[k]: s+=(e*k-(n-k))*A[k]*R[n-k]
        R[n]=s/n
    return R
def solve_A(k,N):
    # solve A^k = (BB(A)/(1-z))... directly via the B-recursion then convert back: a(n) = sum_j 2^j b_j C(n,j)
    b=[1]
    for n in range(1,N+1):
        b.append(0)
        # f(b) = [z^n] (B^k - (B(z/(1-z))/(1-z))^(k-1)) is linear in b_n with coefficient k-(k-1)=1
        Bk=series_pow(b,Fraction(k),n)[n]
        C=[sum(comb(m,j)*b[j] for j in range(m+1)) for m in range(n+1)]   # [z^m] B(z/(1-z))/(1-z) = sum_j C(m,j) b_j
        Ck=series_pow(C,Fraction(k-1),n)[n]
        val=Bk-Ck
        assert val.denominator==1
        b[n]=-int(val)
    a=[sum(2**j*b[j]*comb(n,j) for j in range(n+1)) for n in range(N+1)]
    return a,b
data={2:[1,3,13,79,649,6955,93813,1539991],3:None,4:None,5:None,6:None}
for k in range(2,7):
    a,b=solve_A(k,140)
    # check a satisfies the ORIGINAL equation over Q: A^k == (A(z/(1-2z))/(1-2z))^(k-1)/(1-z)
    M=40
    lhs=series_pow(a,Fraction(k),M)
    T=[sum(comb(m,j)*2**(m-j)*a[j] for j in range(m+1)) for m in range(M+1)]   # [z^m] A(z/(1-2z))/(1-2z)
    rhs=series_pow(T,Fraction(k-1),M)
    rhs=[sum(rhs[:m+1]) for m in range(M+1)]                                   # times 1/(1-z)
    assert lhs==rhs, k
    if k==2: assert a[:8]==data[2]
    # periodicity mod 2^K with period 2^(K-1), n < 140
    for K in range(1,8):
        P=2**(K-1)
        assert all((a[n+P]-a[n])%(2**K)==0 for n in range(140-P))
    print("k=%d (A2583%02d): a[:6]=%s b[:6]=%s  odd:%s  mod4 set:%s mod8 set:%s"%(k,75+k,a[:6],b[:6],all(x%2 for x in a),sorted(set(x%4 for x in a)),sorted(set(x%8 for x in a))))
