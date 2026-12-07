#!/usr/bin/env python3
"""A072987 (FIBMOD numbers) and A395419 (k = x + y with sigma(x) + sigma(y) = 2k).
Write-up: notes/dec2026b/A072987_A395419.md."""


def sigma(n):
    s, d = 0, 1
    while d * d <= n:
        if n % d == 0:
            s += d + (n // d if d * d != n else 0)
        d += 1
    return s


# A072987: a(1) = a(2) = 1, a(n) = a(n-1) mod (n-1) + a(n-2) mod (n-2);  A096534: b(1) = 0, b(2) = 1, b(n) = (b(n-1)+b(n-2)) mod n
N = 20000
a = [None, 1, 1]
b = [None, 0, 1]
for n in range(3, N + 1):
    a.append(a[n - 1] % (n - 1) + a[n - 2] % (n - 2))
    b.append((b[n - 1] + b[n - 2]) % n)
assert a[1:27] == [1, 1, 1, 2, 3, 5, 8, 6, 7, 13, 10, 13, 11, 12, 23, 20, 12, 16, 28, 25, 14, 19, 33, 29, 15, 20]
assert b[1:30] == [0, 1, 1, 2, 3, 5, 1, 6, 7, 3, 10, 1, 11, 12, 8, 4, 12, 16, 9, 5, 14, 19, 10, 5, 15, 20, 8, 0, 8]
assert all(a[n] % n == b[n] for n in range(1, N + 1))                    # the key step: b(n) = a(n) mod n
assert all(a[n] == b[n - 1] + b[n - 2] for n in range(3, N + 1))         # hence a(n) = b(n-1) + b(n-2)
assert all(a[n] < 2 * n for n in range(1, N + 1))
# Sloane's form: with both g.f.s written as sum t(n) x^(n-1), A(x) = (1 + x)(1 + x G(x))
G = b[1:]                                                                 # G(x) = sum b(n) x^(n-1)
P = [1] + G                                                               # 1 + x G(x)
A = [P[0]] + [P[m] + P[m - 1] for m in range(1, len(P))]                 # (1 + x)(1 + x G(x))
assert A[:N] == a[1:N + 1]
print('A072987: b(n) = a(n) mod n, a(n) = b(n-1) + b(n-2) (n >= 3) and the g.f. identity: checked to n = %d' % N)

# A395419 and A383268, to 4000
K = 4000
sig = [0] + [sigma(n) for n in range(1, 2 * K + 1)]
A395419 = [k for k in range(2, 2 * K + 1) if any(sig[x] + sig[k - x] == 2 * k for x in range(1, k))]
A383268 = [k for k in range(1, K + 1) if any(sig[k - x] + sig[k + x] == 4 * k for x in range(0, k))]
assert A395419[:23] == [12, 17, 23, 26, 30, 34, 37, 43, 51, 55, 56, 61, 66, 67, 69, 75, 77, 78, 79, 84, 87, 91, 93]
assert A383268[:23] == [6, 13, 15, 17, 28, 33, 39, 42, 50, 51, 53, 54, 55, 57, 59, 61, 65, 66, 69, 71, 77, 78, 82]
assert [k for k in A395419 if k % 2 == 0] == [2 * m for m in A383268]
print('A395419: the even terms are exactly twice the terms of A383268, checked to 2*%d' % K)
print('OK')
