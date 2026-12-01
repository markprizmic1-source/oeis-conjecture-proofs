# Verify a(j) = -(-1)^j/2 * L_psi( x*binom((x^2-1)/24, j) ), psi = chi12*chi8 (period 24),
# L_psi(x^k) = L(-k,psi) = -24^k/(k+1) * sum_{r=1}^{24} psi(r) B_{k+1}(r/24).
import sympy as sp
x=sp.symbols('x')
def psi(n):
    n%=24
    return 1 if n in (1,5,19,23) else (-1 if n in (7,11,13,17) else 0)
Lcache={}
def L(k):
    if k not in Lcache:
        Lcache[k]=sp.Rational(-24**k, k+1)*sum(psi(r)*sp.bernoulli(k+1, sp.Rational(r,24)) for r in range(1,25))
    return Lcache[k]
def Lop(poly):
    P=sp.Poly(sp.expand(poly),x)
    return sum(c*L(m[0]) for m,c in zip(P.monoms(),P.coeffs()))
direct=[3,11,72,635,7085,95911,1528541,28044762,582314535,13500314080,345696545788,9690223054222,295132850278639]
y=(x**2-1)/24
for j in range(len(direct)):
    val=-sp.Integer(-1)**j/2*Lop(x*sp.binomial(y,j).expand(func=True))
    print(j,val,val==direct[j])
