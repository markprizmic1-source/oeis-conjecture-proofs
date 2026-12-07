"""A102539: T(n,k) = prod_{1<=i<=j<=k} (n+i+j-1)/(i+j-1) equals
   prod_{i=1}^{floor((k+1)/2)} C(n+k+2i-1-e, 4i-1-2e) / prod_{i=0}^{floor((k-1)/2)} C(2k-2i-1, 2i),  e = k mod 2,
i.e. A102539(n,k) = A073165(n+k,k) (Somos' definition of A073165).
Proof: both sides equal prod_t ((n+t)/t)^{mult(t)}; checks the multiplicity formulas and the identity."""
from fractions import Fraction
from math import comb

def lhs(n, k):
    r = Fraction(1)
    for i in range(1, k + 1):
        for j in range(i, k + 1):
            r *= Fraction(n + i + j - 1, i + j - 1)
    return r

def rhs(n, k):
    e = k % 2
    num = 1
    for i in range(1, (k + 1) // 2 + 1):
        num *= comb(n + k + 2 * i - 1 - e, 4 * i - 1 - 2 * e)
    den = 1
    for i in range(0, (k - 1) // 2 + 1):
        den *= comb(2 * k - 2 * i - 1, 2 * i)
    return Fraction(num, den)

for n in range(0, 25):
    for k in range(0, 25):
        assert lhs(n, k) == rhs(n, k), (n, k)

# multiplicities: m(t+1) = #{(i,j): 1<=i<=j<=k, i+j=t+1};  mu(t) = #{i : |t-k| <= 2i-1-e}
for k in range(1, 400):
    e = k % 2
    for t in range(1, 2 * k + 6):
        m = sum(1 for i in range(1, k + 1) if i <= t + 1 - i <= k)
        mu = sum(1 for i in range(1, (k + 1) // 2 + 1) if abs(t - k) <= 2 * i - 1 - e)
        assert m == mu, (k, t)
        if 1 <= t <= 2 * k - 1:
            assert m == ((t + 1) // 2 if t <= k else k + 1 - (t + 2) // 2)
# n = 0 normalisation: products of binomials coincide term by term
for k in range(1, 400):
    e = k % 2
    A = sorted(comb(k + 2 * i - 1 - e, 4 * i - 1 - 2 * e) for i in range(1, (k + 1) // 2 + 1))
    B = sorted(comb(2 * k - 2 * i - 1, 2 * i) for i in range(0, (k - 1) // 2 + 1))
    assert A == B
print("A102539 identity verified: exact for n,k < 25; multiplicity/normalisation lemmas for k < 400")
