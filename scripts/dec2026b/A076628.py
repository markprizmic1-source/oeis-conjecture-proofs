#!/usr/bin/env python3
"""A076628: a(n) = 2^(2^(n-1)) b(n), b(1) = 1/2, b(n+1) = b(n) - b(n)^2, equals Prod_{k<=n} A100441(k) (Bala).
Proof in notes/dec2026b/A076628.md."""
from fractions import Fraction as Fr

A076628 = [1, 1, 3, 39, 8463, 483008799, 1841209495473815103,
           30574267942866411492610617989187955839]
A100441 = [1, 1, 3, 13, 217, 57073, 3811958497, 16605534578235736513]
N = 12

b = [None, Fr(1, 2)]
for n in range(1, N):
    b.append(b[n] - b[n]**2)
a = [None] + [2**(2**(n - 1)) * b[n] for n in range(1, N + 1)]
assert all(t.denominator == 1 for t in a[1:])
assert [int(t) for t in a[1:len(A076628) + 1]] == A076628

f = [None, Fr(2)]
for k in range(1, N):
    F = 1
    S = 0
    for i in range(1, k + 1):
        F *= f[i]
        S += f[i]
    assert S == F                                    # Step 1
    x = S / (F - 1)                                  # x + S = x F
    f.append(x)
den = [f[k].denominator for k in range(1, N + 1)]
assert den[:len(A100441)] == A100441
for k in range(2, N + 1):
    assert f[k].numerator == 2**(2**(k - 2)) and f[k].denominator % 2 == 1   # Step 3
F = 1
prod = 1
for n in range(1, N + 1):
    F *= f[n]
    prod *= den[n - 1]
    assert 1 / b[n] == F                             # Step 2
    assert a[n] == prod                              # the theorem
print("a(n) = Prod_{k<=n} A100441(k) for n <= %d, with Steps 1-3: OK" % N)
print("OK")
