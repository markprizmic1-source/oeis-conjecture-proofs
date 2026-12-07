"""A308745 (Peter Bala's conjectured continued-fraction identity, Dec 18 2020).
L(t,u) := 1 - t x(1+ux)/(1 - t x^2(1+ux^2)/(...)),   R(t,u) := 1 + u - (u+tx)/(1 - t x^2/(1 + u - (u+tx^3)/(1 - t x^4/...))).
Claim 1/L = 1/R.  Proof: R(t,u) = 1 - tx(R3+ux)/(R3 - tx^2) with R3 = R(tx^2,u)  (i);
key lemma (**): R(s,ux) = (1+ux)(R(sx,u) - sx)/(R(sx,u) + ux), proved by x-adic induction (ii);
(i)+(**) give R(t,u) = 1 - tx(1+ux)/R(tx,ux), the defining equation of L (unique solution)."""
import sympy as sp
t, u, x, s, A, C = sp.symbols('t u x s A C')
R3 = sp.Symbol('R3')
# (i)
R1 = 1 + u - (u + t * x) / (1 - t * x**2 / R3)
assert sp.simplify(R1 - (1 - t * x * (R3 + u * x) / (R3 - t * x**2))) == 0
# (ii) induction step: A = R(s x^3, u);  C = R(s x^2, u x) = (1+ux)(A - s x^3)/(A + ux) (hypothesis)
B = 1 + u - (u + s * x**2) / (1 - s * x**3 / A)              # R(sx, u) by definition
Cval = (1 + u * x) * (A - s * x**3) / (A + u * x)
lhs = 1 + u * x - (u * x + s * x) / (1 - s * x**2 / Cval)       # R(s, ux) by definition
rhs = (1 + u * x) * (B - s * x) / (B + u * x)
assert sp.simplify(lhs - rhs) == 0
# contraction: d lhs/dC is O(x^3)
lhsC = 1 + u * x - (u * x + s * x) / (1 - s * x**2 / C)
dl = sp.simplify(sp.diff(lhsC, C))
print("d(LHS)/dC =", sp.factor(dl))
# (iii) (**) at s = tx plus (i) gives the functional equation of L
Rtx_ux = (1 + u * x) * (R3 - t * x**2) / (R3 + u * x)
assert sp.simplify((1 - t * x * (1 + u * x) / Rtx_ux) - (1 - t * x * (R3 + u * x) / (R3 - t * x**2))) == 0
print("algebraic steps verified")
# series check to x^16, and A308745 specialisation t=u=1
N = 16
def ser(e): return sp.series(e, x, 0, N + 1).removeO()
def cf(levels):
    T = sp.Integer(1)
    for num, den in reversed(levels):
        T = sp.expand(ser(den - num / T))
    return sp.expand(ser(1 / T))
Lv = cf([(t * x**n * (1 + u * x**n), 1) for n in range(1, N + 2)])
Rv = cf([((u + t * x**n), 1 + u) if n % 2 else (t * x**n, 1) for n in range(1, N + 3)])
assert sp.expand(Lv - Rv) == 0
a = [sp.expand(Lv.subs({t: 1, u: 1})).coeff(x, n) for n in range(N + 1)]
assert a == [1,1,2,4,8,17,36,76,161,342,726,1542,3276,6960,14788,31422,66767]
print("series identity verified to x^%d; A308745 data reproduced" % N)
