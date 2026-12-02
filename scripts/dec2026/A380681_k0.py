from A380681_ps import *
from fractions import Fraction
import json
def Sig(F,p,c):  # sum (-1)^n x^{pn}(F+x^n)^{pn} - c*x
    tot=[0]*N
    one=[1]+[0]*(N-1)
    for n in range(-N,N+1):
        if n==0: t=one
        elif n>0:
            if p*n>=N: continue
            t=shift(pw(add(F,X(n)),p*n),p*n)
        else:
            m=-n
            # (-1)^m x^{pm(m-1)} (1+x^m F)^{-pm}
            if p*m*(m-1)>=N: continue
            t=shift(pw(add(one,shift(F,m)),-p*m),p*m*(m-1))
        tot=add(tot,sc((-1)**n,t))
    tot[1]-=c; return tot
def solve(p,c):
    F=[Fraction(1)]+[Fraction(0)]*(N-1)
    for k in range(1,N-1):
        s=Sig(F,p,c)
        # coefficient of f(k) at x^{k+1} is p
        F[k]=-s[k+1]/p
    return F
