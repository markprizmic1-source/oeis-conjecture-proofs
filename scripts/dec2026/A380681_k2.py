from A380681_k0 import Sig, N
from fractions import Fraction
def solve(p):
    F=[Fraction(1)]+[Fraction(0)]*(N-1)
    for k in range(1,N-1):
        s=Sig(F,p,p); F[k]=-Fraction(s[k+1])/p
    return F
for p in range(2,13):
    F=solve(p); bad=[(k,F[k]) for k in range(N-1) if F[k].denominator!=1]
    print(p, [str(x) for x in F[:6]], 'first nonint:', bad[:1])
