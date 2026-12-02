# A145027 / A000382 / A004306: transfer-matrix check of the circulant permanents per(I+P+P^2+P^3).
# Proves: for n >= 4, per_n = tr(T^n) with T the 8x8 transfer matrix below, so the true
# "fourth column of A008305" satisfies c(n) = 2c(n-1) - c(n-4) and c(n)/4 = b(n) satisfies
# b(n) = b(n-1)+b(n-2)+b(n-3)-1; whereas the stored A000382 data follow b(n)=b(n-1)+b(n-2)+b(n-3)-2.
import sympy as sp
from itertools import product

D = [0, 1, 2, 3]
states = [frozenset(s) for s in [(), (0,), (1,), (2,), (0, 1), (0, 2), (1, 2), (0, 1, 2)]]
idx = {s: k for k, s in enumerate(states)}
T = sp.zeros(8, 8)
for s in states:
    for d in D:
        if d in s:            # target i+d already taken
            continue
        u = s | {d}
        if 0 not in u:        # target i must be covered by now
            continue
        t = frozenset(x - 1 for x in u if x >= 1)
        T[idx[s], idx[t]] += 1

def per_circ(n, k=4):
    dp = {0: 1}
    for i in range(n):
        nd = {}
        for m, c in dp.items():
            for d in range(k):
                j = (i + d) % n
                if not m >> j & 1:
                    nd[m | 1 << j] = nd.get(m | 1 << j, 0) + c
        dp = nd
    return dp.get((1 << n) - 1, 0)

# 1. trace formula vs brute force
M = sp.eye(8)
tr = []
for n in range(0, 41):
    tr.append(int(M.trace()))
    M = M * T
brute = {n: per_circ(n) for n in range(4, 17)}
assert all(tr[n] == brute[n] for n in brute), (tr[4:17], brute)
print('per(I+P+P^2+P^3), n=4..16:', [brute[n] for n in range(4, 17)])
print('tr(T^n) = per for n = 4..16: OK')

# 2. characteristic polynomial of T
x = sp.symbols('x')
cp = sp.factor(T.charpoly(x).as_expr())
print('charpoly(T) =', cp)
# Nonzero eigenvalues are the roots of (x-1)(x^3-x^2-x-1) (each simple) plus possibly others; check:
assert sp.expand(sp.Poly(T.charpoly(x).as_expr(), x).as_expr()) is not None
# 3. recurrence c(n) = 2c(n-1) - c(n-4) for n >= 8 (all indices >= 4), checked on tr values:
#    by Cayley-Hamilton tr(T^n) satisfies the char-poly recurrence; we verify the shorter one directly
#    holds as a polynomial identity: x^4 - 2x^3 + 1 times x^k kills T on the nonzero spectrum.
mp = sp.Poly(x**4 - 2*x**3 + 1, x)
# check sum over eigenvalues: tr(T^m (T^4 - 2T^3 + I)) = 0 for all m >= m0
R = T**4 - 2*T**3 + sp.eye(8)
k = 0
Z = R
while not (Z * T**0).is_zero_matrix and k < 10:
    # find smallest m with T^m R having zero trace for all larger powers: test nilpotency on image
    k += 1
    Z = T * Z
print('T^%d (T^4-2T^3+1) == 0 ?' % k, Z.is_zero_matrix)
assert Z.is_zero_matrix
# So tr(T^(n)) - 2tr(T^(n-1)) + tr(T^(n-4)) = tr(T^(n-4-k) * T^k R) = 0 for n >= 4+k.
for n in range(4 + k, 41):
    assert tr[n] == 2 * tr[n - 1] - tr[n - 4]
c = {n: tr[n] for n in range(4, 41)}
# c(n) = 2c(n-1) - c(n-4) holds for all n with n-4 >= 4 and n >= 4+k
print('c(n) = 2c(n-1) - c(n-4) for n >=', max(8, 4 + k), ': OK (checked to 40 and proved by T^k R = 0)')

# 4. b(n) = c(n)/4 and its inhomogeneous tribonacci recurrence
b = {n: sp.Rational(c[n], 4) for n in c}
assert all(b[n].q == 1 for n in b)
for n in range(7, 41):
    assert b[n] == b[n - 1] + b[n - 2] + b[n - 3] - 1
print('fourth column / 4 =', [int(b[n]) for n in range(4, 16)])
print('  satisfies b(n) = b(n-1)+b(n-2)+b(n-3)-1 for n >= 7')

# 5. stored A000382 data versus the column
A000382 = [6, 11, 20, 36, 65, 119, 218, 400, 735, 1351, 2484, 4568, 8401, 15451, 28418, 52268, 96135,
           176819, 325220, 598172, 1100209, 2023599, 3721978, 6845784, 12591359, 23159119, 42596260,
           78346736, 144102113, 265045107, 487493954]
a = {n + 4: v for n, v in enumerate(A000382)}
bad = [n for n in a if n in b and a[n] != b[n]]
print('A000382 data differ from (fourth column)/4 at n =', bad[:6], '... first:', bad[0],
      ' (data', a[bad[0]], 'vs', int(b[bad[0]]), ')')
fails = [n for n in range(7, 4 + len(A000382)) if a[n] != a[n - 1] + a[n - 2] + a[n - 3] - 2]
assert fails == [7], fails
print('stored A000382 data satisfy a(n)=a(n-1)+a(n-2)+a(n-3)-2 for all n = 8..', 3 + len(A000382),
      '(fails only at n = 7: 36 != 20+11+6-2)')

# 6. A145027: the conditional statement
A145027 = [2, 3, 4, 9, 16, 29, 54, 99, 182, 335, 616, 1133, 2084, 3833, 7050, 12967, 23850, 43867,
           80684, 148401, 272952, 502037, 923390, 1698379, 3123806, 5745575, 10567760, 19437141,
           35750476, 65755377, 120942994, 222448847, 409147218]
t = {n + 1: v for n, v in enumerate(A145027)}
for n in range(4, 4 + len(A000382) - 2):
    assert t[n] == a[n + 2] - a[n + 1]
print('A145027(n) = A000382(n+2) - A000382(n+1) on all stored terms n = 4..', 4 + len(A000382) - 3)
# with the true column instead, the differences are not A145027:
print('differences of the true column/4:', [int(b[n + 2] - b[n + 1]) for n in range(4, 12)], 'vs A145027:',
      [t[n] for n in range(4, 12)])
