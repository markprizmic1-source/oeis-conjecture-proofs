"""A165686: Siegel cusp forms of genus 2, weight 2k, minus Saito-Kurokawa lifts.
Igusa: M_even(Sp4(Z)) = C[psi4, psi6, chi10, chi12]; Phi: M_2k(Gamma_2) -> M_2k(SL2(Z)) onto, kernel S_2k(Gamma_2);
Maass space (SK lifts) in S_2k(Gamma_2) has dimension dim S_{4k-2}(SL2(Z)).  Barker's conjectured g.f.:
-x^10 (x^7 + x^6 - x^2 - x - 1) / ((1-x^2)(1-x^3)(1-x^5)(1-x^6))."""
import sympy as sp
x, y = sp.symbols('x y')
D = (1 - x**2) * (1 - x**3) * (1 - x**5) * (1 - x**6)
M2 = 1 / D                                   # sum_k dim M_2k(Gamma_2) x^k  (Igusa)
M1 = 1 / ((1 - x**2) * (1 - x**3))           # sum_k dim M_2k(SL2(Z)) x^k (E4, E6)
S2 = sp.cancel(M2 - M1)                      # sum_k dim S_2k(Gamma_2) x^k
assert sp.simplify(S2 - (-x**5 * (x**6 - x - 1) / D)) == 0
f = y**6 / ((1 - y**2) * (1 - y**3))         # sum_m dim S_2m(SL2(Z)) y^m
odd = sp.cancel(y * (f - f.subs(y, -y)) / 2) # sum_k dim S_{2(2k-1)} y^(2k)
SK = sp.cancel(odd.subs(y, sp.sqrt(x)))      # sum_k dim S_{4k-2}(SL2) x^k
A = sp.cancel(S2 - SK)
barker = -x**10 * (x**7 + x**6 - x**2 - x - 1) / D
assert sp.simplify(A - barker) == 0
print("Igusa - Phi - Maass space: g.f. of A165686 = Barker's conjectured g.f. (exact rational identity)")
def taylor(expr, var, N):            # exact Taylor coefficients of a rational function via polynomial division
    num, den = sp.fraction(sp.cancel(expr))
    pn = sp.Poly(num, var).all_coeffs()[::-1]; pd = sp.Poly(den, var).all_coeffs()[::-1]
    out = []
    for i in range(N):
        v = (pn[i] if i < len(pn) else 0) - sum(pd[j] * out[i - j] for j in range(1, min(i, len(pd) - 1) + 1))
        out.append(sp.Rational(v, pd[0]))
    return out
tb = taylor(barker, x, 60); ts2 = taylor(S2, x, 60); tf = taylor(f, y, 80)
data = [0,0,0,0,0,0,0,0,0,1,1,2,2,3,4,5,6,8,8,11,12,14,16,19,20,24,26,29,32]
assert tb[1:30] == data
for k in range(2, 60):
    n = 2 * k - 5
    assert tb[k] == ts2[k] - ((n // 2 - n // 3) if n >= 0 else 0)
print("data (29 terms) and the formula a(k) = A165684(k) - A008615(2k-5) agree for k < 60")
for m in range(4, 80):
    assert tf[m] == (m - 4) // 2 - (m - 4) // 3
print("dim S_2m(SL2(Z)) from y^6/((1-y^2)(1-y^3)) matches A008615(m-4)")
