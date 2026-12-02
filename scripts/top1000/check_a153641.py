"""A153641 (rank 1130): Bala's conjectural o.g.f. for the Swiss-Knife polynomials,
Sum_n W_n(x) t^n = Sum_k a_k Sum_j (-1)^j C(k,j)/(1-(j+x)t), a_k = 2^(-(k-1)/2) cos((k+1)Pi/4).
Proof: the e.g.f. of the right side is e^(xt) G(1-e^t) with G(u) = sum a_k u^k = (1-u)/(1-u+u^2/2), and
G(1-e^t) = 2e^t/(1+e^(2t)) = sech t; Luschny's definition gives e.g.f. e^((x+1)t) H(1-e^t) = e^(xt) sech t."""
import sympy as sp
from math import comb
t, u, x = sp.symbols('t u x')
a = lambda k: sp.nsimplify(sp.sqrt(2) ** (1 - k) * sp.cos((k + 1) * sp.pi / 4))
G = (1 - u) / (1 - u + u**2 / 2)
Gs = sp.series(G, u, 0, 60).removeO()
assert all(sp.simplify(Gs.coeff(u, k) - a(k)) == 0 for k in range(60))
Ex = sp.symbols('E', positive=True)            # E = e^t;  sech t = 2E/(1+E^2)
assert sp.cancel(G.subs(u, 1 - Ex) - 2*Ex/(1 + Ex**2)) == 0
# Luschny's definition (Maple procedure w in the entry): chen(k) = 0 if 4 | k+1, else 1/((-1)^floor((k+1)/4) 2^floor(k/2))
c = lambda k: 0 if (k + 1) % 4 == 0 else sp.Rational(1, (-1) ** ((k + 1) // 4) * 2 ** (k // 2))
H = (1 + u + u**2 / 2) / (1 + u**4 / 4)
Hs = sp.series(H, u, 0, 60).removeO()
assert all(Hs.coeff(u, k) == c(k) for k in range(60))
assert sp.cancel(Ex * H.subs(u, 1 - Ex) - 2*Ex/(1 + Ex**2)) == 0
# polynomials: definition vs conjectured formula vs data
def W_def(n): return sp.expand(sum(c(k) * sum((-1)**v * comb(k, v) * (x + v + 1)**n for v in range(k + 1)) for k in range(n + 1)))
def W_conj(n): return sp.expand(sum(a(k) * sum((-1)**j * comb(k, j) * (x + j)**n for j in range(k + 1)) for k in range(n + 1)))
row = []
for n in range(0, 16):
    w = W_def(n); assert sp.expand(w - W_conj(n)) == 0, n
    assert sp.expand(w - sp.series(sp.exp(x*t) / sp.cosh(t), t, 0, n + 1).removeO().coeff(t, n) * sp.factorial(n)) == 0
    row += [cf for cf in sp.Poly(w, x).all_coeffs() if cf != 0]
data = [1,1,1,-1,1,-3,1,-6,5,1,-10,25,1,-15,75,-61,1,-21,175,-427,1,-28,350,-1708,1385,1,-36,630,-5124,12465,
        1,-45,1050,-12810,62325,-50521,1,-55,1650,-28182,228525,-555731,1,-66,2475,-56364,685575,-3334386,2702765,1]
assert row[:len(data)] == data
# the formula as printed in %F (c_k = (-1)^floor(k/4)/2^floor(k/2) [4 does not divide k]) gives W_0 = 0, not 1:
cp = lambda k: 0 if k % 4 == 0 else sp.Rational((-1) ** (k // 4), 2 ** (k // 2))
W_printed = lambda n: sp.expand(sum(cp(k) * sum((-1)**v * comb(k, v) * (x + v + 1)**n for v in range(k + 1)) for k in range(n + 1)))
assert W_printed(0) == 0 and W_printed(2) != W_def(2)
print("A153641: G(1-e^t) = sech t = e^t H(1-e^t); definition = conjectured formula = e.g.f. e^(xt) sech t for n < 16; data OK")
