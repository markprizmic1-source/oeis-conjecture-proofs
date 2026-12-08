#!/usr/bin/env python3
"""Four bitwise observations: A222423 (Mathar), A048735 (Burns), A286098 and A286099 (row 1).
Write-up: notes/dec2026b/short_results_dec8i.md."""

A222423 = [0, 1, 2, 6, 4, 11, 18, 28, 8, 21, 34, 50, 60, 79, 98, 120, 16, 41, 66, 94, 116, 147, 178]


def moser(n):                          # A000695: move bit i of n to bit 2i
    r, i = 0, 0
    while n:
        if n & 1:
            r |= 1 << (2 * i)
        n >>= 1
        i += 1
    return r


A213673 = lambda n: (n * n - moser(n)) // 4
assert [sum(n & k for k in range(n + 1)) for n in range(len(A222423))] == A222423
assert all((n * n - moser(n)) % 4 == 0 for n in range(5000))
assert all(sum(n & k for k in range(n)) == 3 * A213673(n) for n in range(3000))
# the counting step: for a bit i of n, #{k < n : bit i of k is 1} = floor(n / 2^(i+1)) * 2^i + (n mod 2^i)
assert all(sum(1 for k in range(n) if k >> i & 1) == (n >> (i + 1)) * 2 ** i + n % 2 ** i
           for n in range(1, 600) for i in range(n.bit_length()) if n >> i & 1)

# A048735: #{k in [0, 4*2^n] : (k AND floor(k/2)) = 1} = F(n+1)
F = [0, 1]
for _ in range(40):
    F.append(F[-1] + F[-2])
assert [sum(1 for k in range(4 * 2 ** n + 1) if k & (k >> 1) == 1) for n in range(18)] == [F[n + 1] for n in range(18)]

# A286098, A286099: T(n, k) = (n+k)(n+k+1)/2 + n is A001477 read as a table by descending antidiagonals
T = lambda n, k: (n + k) * (n + k + 1) // 2 + n
A286098 = [0, 1, 1, 3, 4, 3, 6, 6, 6, 6, 10, 11]
A286099 = [0, 2, 2, 5, 4, 5, 9, 9, 9, 9, 14, 13]
antidiag = lambda f, m: [f(n, s - n) for s in range(m) for n in range(s + 1)]
assert antidiag(lambda n, k: T(n & k, n | k), 5)[:12] == A286098
assert antidiag(lambda n, k: T(n | k, n & k), 5)[:12] == A286099
A084263 = lambda n: ((-1) ** n + n * n + n + 1) // 2
A162761 = lambda n: (n * n + n + (-1) ** n - 3) // 2 if n > 1 else 0     # Hasler's closed form (proved there)
assert [A084263(n) for n in range(8)] == [1, 1, 4, 6, 11, 15, 22, 28]
assert [A162761(n) for n in range(1, 9)] == [0, 2, 4, 9, 13, 20, 26, 35]
assert all(T(1 & k, 1 | k) == T(k & 1, k | 1) == A084263(k + 1) for k in range(2000))
assert all(T(1 | k, 1 & k) == T(k | 1, k & 1) == A162761(k + 2) for k in range(2000))
print('all checks passed')
