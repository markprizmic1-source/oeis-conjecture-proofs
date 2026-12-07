#!/usr/bin/env python3
"""A013324: arccosh(e^x - tanh x) = sum c_n x^n/(2^n n!) with c_n even integers.
G(2t) = 2 arcsinh(z(t)), z = e^t sinh t / sqrt(cosh 2t), a Hurwitz series.  Proof in notes/dec2026b/A013324.md."""
import sympy as sp

x, t = sp.symbols('x t')
DATA = [1, 1, -1, -7, 3, 631, 37, -12731, -37481, 771163, 590381, -195597517, -8025539, -205204695149,
        5456117628779, 3973785585851, -3056850228539, -168086791499223239, -9866880358157117,
        54656458858357274573, 46277293443235907417, -897444645367092125921, -50186029142809108262729]
N = 30

# identity e^(2t) - tanh(2t) = 1 + 2 z^2
lhs = sp.exp(2*t) - sp.tanh(2*t)
rhs = 1 + 2*sp.exp(2*t)*sp.sinh(t)**2/sp.cosh(2*t)
assert sp.simplify((lhs - rhs).rewrite(sp.exp)) == 0
print("e^x - tanh x = 1 + 2 z^2 (x = 2t): OK")

z = sp.exp(t)*sp.sinh(t)/sp.sqrt(sp.cosh(2*t))
H = sp.series(2*sp.asinh(z), t, 0, N + 1).removeO()
c = [sp.factorial(n)*H.coeff(t, n) for n in range(N + 1)]
assert c[0] == 0 and all(ci.is_integer and ci % 2 == 0 for ci in c[1:])
assert c[1:7] == [2, 4, -6, -56, 90, 2524]
print("c_n even integers for n <= %d, first values as in the comment: OK" % N)

# direct comparison with the Taylor series of arccosh(e^x - tanh x) (analytic branch) to order 12
G = sp.series(sp.acosh(sp.exp(x) - sp.tanh(x)), x, 0, 13).removeO()
for n in range(1, 13):
    assert G.coeff(x, n) == sp.Rational(c[n], 2**n*sp.factorial(n)), n
print("2 asinh(z(t)) matches the series of arccosh(e^x - tanh x) to x^12: OK")

nums = [sp.Rational(c[n], 2**n*sp.factorial(n)).p for n in range(1, len(DATA) + 1)]
assert nums == DATA
print("the %d listed numerators: OK" % len(DATA))

# Hurwitz property of the building blocks
for j in range(0, 16):
    coef = (-1)**j*sp.binomial(2*j, j)*sp.factorial(2*j)/2**j            # h(s) = (1+2s^2)^(-1/2)
    assert coef.is_integer
for k in range(0, 16):
    coef = (-1)**k*sp.factorial(2*k)/(4**k*sp.factorial(k)**2*(2*k + 1))*sp.factorial(2*k + 1)   # arcsinh
    assert coef == (-1)**k*sp.factorial2(2*k - 1)**2
print("Hurwitz coefficients of h and arcsinh: OK")
print("OK")
