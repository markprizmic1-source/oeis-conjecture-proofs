"""A122249 (rank 1053): numerator of h_n = det[1/(2(i+j)+1)]_{0<=i,j<=n} is 4^A122247(n),
A122247(n) = sum_{k=1..n} sum_{j>=0} floor(k/2^j) = sum_{k<=n} (2k - s_2(k)).
Proof: Cauchy determinant h_n = prod_{i<j} 4(j-i)^2 / prod_{i,j} (2(i+j)+1); the odd part of
prod_{i<j}(j-i)^2 = sf(n)^2 divides the (odd) denominator by a tent-function comparison."""
from fractions import Fraction as Fr
from math import prod
import sympy as sp

def h(n):
    return sp.Matrix(n + 1, n + 1, lambda i, j: sp.Rational(1, 2 * (i + j) + 1)).det()
def A122247(n):
    return sum(sum(k >> j for j in range(n + 1)) for k in range(1, n + 1))
data = [1,4,256,65536,1073741824,70368744177664,73786976294838206464,309485009821345068724781056,
        332306998946228968225951765070086144,1427247692705959881058285969449495136382746624,
        98079714615416886934934209737619787751599303819750539264]
for n in range(0, 11):
    v = h(n)
    cauchy = Fr(prod(4 * (j - i) ** 2 for i in range(n + 1) for j in range(i + 1, n + 1)),
                prod(2 * (i + j) + 1 for i in range(n + 1) for j in range(n + 1)))
    assert sp.Rational(cauchy.numerator, cauchy.denominator) == v
    assert v.p == 4 ** A122247(n) == data[n], n
for n in range(11, 120):
    cauchy = Fr(prod(4 * (j - i) ** 2 for i in range(n + 1) for j in range(i + 1, n + 1)),
                prod(2 * (i + j) + 1 for i in range(n + 1) for j in range(n + 1)))
    assert cauchy.numerator == 4 ** A122247(n), n
print("numerator(h_n) = 4^A122247(n): determinant for n <= 10 (= entry data), Cauchy formula for n < 120")
# the key inequality: for odd q, #{(i,j) in [0,n]^2 : q | 2(i+j)+1} >= 2*sum_{k<=n} floor(k/q)
for n in range(0, 80):
    for q in range(3, 2 * n + 3, 2):
        N = sum(1 for i in range(n + 1) for j in range(n + 1) if (2 * (i + j) + 1) % q == 0)
        assert N >= 2 * sum(k // q for k in range(1, n + 1)), (n, q)
print("tent inequality checked for n < 80 and all odd q (proof in note)")
