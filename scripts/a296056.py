#!/usr/bin/env python3
"""Checks for the proof that the 'Catbert' determinants (OEIS A296056) are integers.
Requires sympy."""
from fractions import Fraction as Fr
from math import factorial as F, comb
from sympy import Matrix, catalan, rf, Rational, gamma, simplify, symbols, gammasimp
ok=True
def check(c,m):
    global ok
    if not c: ok=False; print("FAIL",m)
# data and the ratio formula
a=[None,Fr(1)]
for n in range(2,17):
    M=Matrix(n,n,lambda i,j: Fr(1,int(catalan(i+j))))
    a.append(1/M.det())
check([int(x) for x in a[1:6]]==[1,-2,-1400,-679140000,-122489812645200000],"data")
def R(n): return Fr(F(4*n)*F(4*n-2)*F(n-1)*F(n-2),12*F(n)*F(n+1)*F(2*n)*F(2*n-1)*F(2*n-2)*F(2*n-4))
for n in range(2,16): check(a[n+1]/a[n]==R(n),f"ratio n={n}")
# moments: 1/C_k = (2)_k/((1/2)_k 4^k)
for k in range(30): check(Fr(1,int(catalan(k)))==Fr(rf(2,k))/(Fr(rf(Rational(1,2),k).p,rf(Rational(1,2),k).q)*4**k),"moments")
# Hankel product formula for generic parameters
def hdet(n,A,B): return Matrix(n,n,lambda i,j: rf(A,i+j)/rf(B,i+j)).det()
def hform(n,A,B):
    p=Rational(1)
    for i in range(n): p*=F(i)*rf(A,i)*rf(B-A,i)/(rf(B+i-1,i)*rf(B,2*i))
    return p
for A,B in [(Rational(2),Rational(1,2)),(Rational(3,7),Rational(5,3)),(Rational(-2,5),Rational(9,4)),(Rational(11,3),Rational(-7,2))]:
    for n in range(1,8): check(simplify(hdet(n,A,B)-hform(n,A,B))==0,f"Hankel A={A} B={B} n={n}")
# the Hankel formula is the product of monic Jacobi norms (DLMF Table 18.3.1), after x=(1+y)/2
A,B,i=symbols('A B i',positive=True)
al,be=B-A-1,A-1
h=2**(al+be+1)*gamma(i+al+1)*gamma(i+be+1)/((2*i+al+be+1)*gamma(i+al+be+1)*gamma(i+1))
k=gamma(2*i+al+be+1)/(2**i*gamma(i+1)*gamma(i+al+be+1))
norm=4**(-i)*2**(1-B)*h/k**2*gamma(B)/(gamma(A)*gamma(B-A))
target=gamma(i+1)*(gamma(A+i)/gamma(A))*(gamma(B-A+i)/gamma(B-A))/((gamma(B+2*i-1)/gamma(B+i-1))*(gamma(B+2*i)/gamma(B)))
check(simplify(gammasimp(norm/target))==1,"Jacobi norm identity")
# ratio from the product formula equals R(n)
for n in range(2,30):
    val=Rational(4)**(2*n)*rf(Rational(1,2)+n-1,n)*rf(Rational(1,2),2*n)/(F(n)*rf(2,n)*rf(Rational(-3,2),n))
    check(Fr(val.p,val.q)==R(n),f"R from product n={n}")
# integrality: closed form R = 4 Cat(2n-1)^2 (4n-1)(2n-1)^2(2n-3)/(3(n+1)), and R integer
def cat(m): return comb(2*m,m)//(m+1)
for n in range(2,3000):
    check(R(n)==Fr(4*cat(2*n-1)**2*(4*n-1)*(2*n-1)**2*(2*n-3),3*(n+1)),"R closed form")
    check(R(n).denominator==1,f"R integer n={n}")
print("all checks passed" if ok else "SOME CHECKS FAILED")
