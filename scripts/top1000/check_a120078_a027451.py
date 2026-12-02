"""A120078 (rank 97) and A027451.
(1) A027451(n) = T(n,n) of A027447 = L_n/n^3, where L_n = least common denominator of row n of A^3
    (A[i,j] = 1/i for j<=i).  We check L_n = n*lcm(1..n)^2, i.e. A027451(n) = (lcm(1..n)/n)^2 (Meijer).
(2) A120078: rows = lcm(1..n)^2 * (1, f(2), ..., f(n)), f(k) = 1/k^2 - 1/(k-1)^2; the o.g.f. of column n of
    1/n^2 - 1/m^2 is -Li2(x) + x*P(n,x)/(lcm(1..n)^2 (1-x)); A(n) = lcm(1..n)^2/n^2 = A027451(n);
    signed row sums = A027451(n).
(3) Detlefs's guess A027451(n) = denominator(n^2 * H_n^(2)) fails, first at n = 11."""
from fractions import Fraction as Fr
from math import lcm
from functools import reduce
import sympy as sp

def row_A3(n):
    # (A^3)[n,j] = (1/n) * sum_{j<=k<=i<=n} 1/(i k)
    out = []
    for j in range(1, n + 1):
        s = Fr(0); h = Fr(0)
        for i in range(j, n + 1):
            h += Fr(1, i)              # sum_{k=j..i} 1/k
            s += h / i
        out.append(s / n)
    return out

data = [1,1,4,9,144,100,3600,11025,78400,63504,6350400,5336100,768398400,662547600,577152576,
        2029052025,519437318400,463325262400,150117385017600,135480939978384,122885206329600,
        111967718990400,54192375991353600,49770428644836900]
for n in range(1, 61):
    r = row_A3(n)
    L = reduce(lcm, (x.denominator for x in r))
    Ln = reduce(lcm, range(1, n + 1))
    assert L == n * Ln ** 2, n
    assert (r[-1] * L) == Fr(Ln ** 2, n ** 2)                      # T(n,n) = (lcm/n)^2
    if n <= len(data): assert data[n - 1] == (Ln // n) ** 2
print("L_n = n*lcm(1..n)^2 and A027451(n) = (lcm(1..n)/n)^2 for n <= 60; matches the entry's data")

x = sp.symbols('x')
for n in range(1, 13):
    Ln2 = reduce(lcm, range(1, n + 1)) ** 2
    f = lambda k: 1 if k == 1 else Fr(1, k * k) - Fr(1, (k - 1) ** 2)
    row = [Ln2 * f(k) for k in range(1, n + 1)]
    assert all(v.denominator == 1 for v in row)
    assert sum(row) == Fr(Ln2, n * n) == data[n - 1]                 # signed row sum
    # least common denominator of (1, f(2..n)) is lcm(1..n)^2:
    assert reduce(lcm, (f(k).denominator if k > 1 else 1 for k in range(1, n + 1))) == Ln2
    # o.g.f. identity: sum_{m>n} (1/n^2 - 1/m^2) x^m = -Li2(x) + x*P(n,x)/(Ln2 (1-x)), P = sum row[k] x^(k-1)
    P = sum(sp.Rational(int(row[k - 1])) * x ** (k - 1) for k in range(1, n + 1))
    lhs = sum((sp.Rational(1, n * n) - sp.Rational(1, m * m)) * x ** m for m in range(n + 1, n + 40))
    li2 = sum(x ** m / sp.Integer(m * m) for m in range(1, n + 40))
    rhs = sp.series(-li2 + x * P / (Ln2 * (1 - x)), x, 0, n + 40).removeO()
    assert sp.expand(lhs - rhs) == 0, n
print("A120078: rows, LCD = lcm(1..n)^2, A(n) = A027451(n), signed row sums, and the o.g.f. identity (n <= 12)")

bad = [n for n in range(1, 200) if Fr(n * n) * sum(Fr(1, k * k) for k in range(1, n + 1)) != 0 and
       (Fr(n * n) * sum(Fr(1, k * k) for k in range(1, n + 1))).denominator != (reduce(lcm, range(1, n + 1)) // n) ** 2]
print("Detlefs's guess fails for n =", bad[:12], "...")
assert bad[0] == 11
v = (Fr(121) * sum(Fr(1, k * k) for k in range(1, 12))).denominator
print('n = 11: denominator(121*H_11^(2)) =', v, 'but A027451(11) =', data[10])
