#!/usr/bin/env python3
"""Hanna's prime-power and iteration series: A393868, A395842 (new) and
A381353/A381355, A393866/A393867, A177775 (independent proofs).
Write-up: notes/dec2026b/hanna_prime_powers_iterates.md."""
from sympy import prime


def mul(u, v, n):
    r = [0] * (n + 1)
    for i, ui in enumerate(u[:n + 1]):
        if ui:
            for j in range(n + 1 - i):
                if v[j]:
                    r[i + j] += ui * v[j]
    return r


def power(u, e, n):
    res, b = [1] + [0] * n, (u + [0] * (n + 1))[:n + 1]
    while e:
        if e & 1:
            res = mul(res, b, n)
        e >>= 1
        if e:
            b = mul(b, b, n)
    return res


def logder(A, N):
    """c_k = [x^k] A'/A for k < N - 1 (A[0] = 1)."""
    dA = [(k + 1) * A[k + 1] for k in range(N - 1)]
    c = []
    for k in range(N - 1):
        c.append(dA[k] - sum(A[j] * c[k - j] for j in range(1, k + 1)))
    return c


# A393866: [x^n] A^p (1 - p x) = 0, p = prime(n), n >= 1
N = 130
A = [1]
for n in range(1, N):
    p = prime(n)
    B = power(A, p, n)
    num = p * B[n - 1] - B[n]
    assert num % p == 0
    A.append(num // p)
assert A[:11] == [1, 1, 2, 10, 82, 1610, 21103, 557487, 10593462, 339062614, 13734633778]
assert all(A[2 * k] % 2 == A[2 * k + 1] % 2 for k in range(N // 2))
runs, cur, ln = [], A[0] % 2, 0
for x in A:
    if x % 2 == cur:
        ln += 1
    else:
        runs.append(ln)
        cur, ln = x % 2, 1
A393868 = [2, 4, 2, 4, 8, 2, 6, 4, 10, 6, 4, 2, 2, 2, 4, 4, 2, 2, 6, 2, 2, 2, 8, 2, 2, 4, 2, 6, 2, 12, 2, 2, 2]
assert runs[:len(A393868)] == A393868 and all(r % 2 == 0 for r in runs)
c = logder(A, N)
assert c[:10] == [1, 3, 25, 287, 7601, 116337, 3740017, 80014415, 2949026857, 133787267943]
assert all(x % 2 == 1 for x in c)
assert all(c[n - 1] % prime(n) == 0 for n in range(2, N))
print('A393866/A393867/A393868: a(2k) = a(2k+1) mod 2 for k <', N // 2, '; runs even; A393867 odd and '
      'divisible by prime(n), n <', N)

# A381353: [x^n] A^p = 0 for n > 1, p = prime(n), a(0) = a(1) = 1
N = 70
A = [1, 1]
for n in range(2, N):
    p = prime(n)
    B = power(A, p, n)
    assert B[n] % p == 0
    A.append(-B[n] // p)
assert A[:14] == [1, 1, -1, 2, -5, 13, -31, 48, 129, -2035, 12963, -20703, -782282, 14675113]
c = logder(A, N)
assert c[:12] == [1, -3, 10, -35, 121, -390, 1037, -1083, -14030, 137837, -382106, -8791718]
assert all(c[n - 1] % prime(n) == 0 for n in range(2, N))
print('A381353/A381355: integral, and prime(n) | [x^(n-1)] A\'/A for 2 <= n <', N)


# A177775 and A395842: iteration
def compose(f, g, N):
    res, pw = [0] * (N + 1), [1] + [0] * N
    for k in range(1, N + 1):
        pw = mul(pw, g, N)
        if f[k]:
            for j in range(N + 1):
                res[j] += f[k] * pw[j]
    return res


def iterate(f, k, N):
    r = [0, 1] + [0] * (N - 1)
    for _ in range(k):
        r = compose(f, r, N)
    return r


N = 34
G = [0, 1, 1] + [0] * (N - 2)
for n in range(3, N + 1):
    Gn = G[:n] + [0] * (N + 1 - n)
    G[n] = -(iterate(Gn, n, n)[n] - iterate(Gn, n - 1, n)[n])
assert G[1:11] == [1, 1, -4, 39, -580, 11480, -285116, 8617217, -311138320, 13245849264]
assert all((G[n] % 2 == 1) == (n & (n - 1) == 0) for n in range(1, N + 1))
b = [iterate(G[:n + 1] + [0] * (N - n), n, n)[n] for n in range(1, N + 1)]
assert b[:10] == [1, 2, -6, 66, -1100, 24430, -679756, 22919008, -917372412, 42968761980]
assert all(x % 2 == 0 for x in b[1:])
print('A177775: a(n) odd iff n is a power of 2; A395842: even after the first term; n <=', N)
