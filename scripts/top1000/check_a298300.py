"""A298300 (rank 1080): f(t) = Sum_{n>=2} a(n) t^(n-2), a(n) = A002426(n-1) + A290380(n), satisfies
3t + 2 + (3t^2+5t-2) f + (3t^3-t^2) f^2 = 0.
A290380(n) = Sum_i (n-2)/i C(2i-2,i-1) C(n-2,2i-2) = (n-2) Motzkin(n-2); so
f = 1/(t S) - 1/t + t M'(t), S = sqrt(1-2t-3t^2), M = (1-t-S)/(2t^2)."""
import sympy as sp
from math import comb
t = sp.symbols('t')
S = sp.sqrt(1 - 2*t - 3*t**2)
M = (1 - t - S) / (2*t**2)
f = 1/(t*S) - 1/t + t*sp.diff(M, t)
expr = sp.simplify(3*t + 2 + (3*t**2 + 5*t - 2)*f + (3*t**3 - t**2)*f**2)
assert expr == 0, expr
print("algebraic equation holds identically")
# coefficient check against the definition and the data
T = lambda m: sum(comb(m, 2*k) * comb(2*k, k) for k in range(m//2 + 1))
A290380 = lambda n: sum(sp.Rational(n - 2, i) * comb(2*i - 2, i - 1) * comb(n - 2, 2*i - 2) for i in range(1, n//2 + 1))
a = lambda n: T(n - 1) + (A290380(n) if n >= 3 else 0)
data = [1,4,11,31,87,246,699,1996,5723,16468,47533,137567,399073,1160082,3378483,9855207,28790403,84218052,
        246651729,723165765,2122391109,6234634266,18330019029,53932825926,158802303429,467898288676,1379485436579,4069450219561]
assert [a(n) for n in range(2, 2 + len(data))] == data
ser = sp.series(f, t, 0, 30).removeO()
assert [ser.coeff(t, k) for k in range(28)] == data
print("series of f = data (28 terms)")
