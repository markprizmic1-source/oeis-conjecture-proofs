"""Checks for notes/a262242_a117547.md (requires sympy).

A262242: triangular numbers of the form 2^x + 2^y (Barker's closed form, recurrence, g.f.).
A117547: k such that 2k^2 + 1 is a perfect power (Barker's recurrence and g.f.).
"""
from math import comb, isqrt
from sympy import symbols, series, divisors, Rational, simplify, primerange

x = symbols('x')

# ---------------- A262242 ----------------
# Szalay: 2^a + 2^b + 1 = z^2, a >= b >= 1  <=>  (a,b) in {(2s,s+1)} u {(5,4),(9,4)}.
# Triangular t = 2^X + 2^Y  <=>  8t+1 = 2^(X+3) + 2^(Y+3) + 1 is a square, so a = X+3 >= b = Y+3 >= 3.
S = set()
for (a, b) in [(5, 4), (9, 4)] + [(2 * s, s + 1) for s in range(1, 60)]:
    if b >= 3:
        S.add(2 ** (a - 3) + 2 ** (b - 3))
A = sorted(S)[:50]
# brute force: triangular numbers with exactly two 1-bits, or a single 1-bit doubled (2^(x+1)), up to 2^40
brute = sorted({k * (k + 1) // 2 for k in range(1, 1 << 21)
                if bin(k * (k + 1) // 2).count('1') == 2
                or (bin(k * (k + 1) // 2).count('1') == 1 and k * (k + 1) // 2 >= 2)})
lim = 2 ** 40
assert [t for t in A if t < lim] == [t for t in brute if t < lim], "A262242 data mismatch"
a = [None] + A  # 1-indexed
assert all(a[n] == 2 ** (n - 5) * (2 ** n + 4) for n in range(6, 50))
assert all(a[n] == 6 * a[n - 1] - 8 * a[n - 2] for n in range(8, 50))
G = sum(a[n] * x ** n for n in range(1, 50))
num = x * (240 * x**6 + 28 * x**5 - 70 * x**4 + 24 * x**3 - 2 * x**2 - 12 * x + 3)
prod = series(G * (2 * x - 1) * (4 * x - 1), x, 0, 49).removeO()
assert simplify(prod - num) == 0
print("A262242: terms", A[:8], "- closed form, recurrence and g.f. verified (n < 50)")

# ---------------- A117547 ----------------
# Finite part of the proof: for odd primes p <= 13, the equation
#   sum_{k>=1} C(p,2k) (-2c)^k = 0   (a = +1; forces c | p(p-1)), or
#   sum_{k>=1} C(p,2k) (-2c)^k = -2  (a = -1; forces c = 1, and 1 | p(p-1)),  c = b^2 >= 1,
# has only (p, c, a) = (5, 1, +1).
sols = []
for p in primerange(3, 14):
    for c in divisors(p * (p - 1)):
        t = sum(comb(p, 2 * k) * (-2 * c) ** k for k in range(1, (p - 1) // 2 + 1))
        if t == 0:
            sols.append((p, c, +1))      # a = +1
        if t == -2:
            sols.append((p, c, -1))      # a = -1 (then c = 1 is forced)
assert sols == [(5, 1, +1)], sols
# (1 + sqrt(-2))^5 = 1 - 11 sqrt(-2): x = 11, y = 3, 2*11^2+1 = 243 = 3^5
re, im = 1, 0
for _ in range(5):
    re, im = re * 1 - 2 * im * 1, re * 1 + im * 1
assert (re, im) == (1, -11)
print("A117547: odd primes p <= 13 give only p = 5, b^2 = 1 (x = 11)")

# Pell part and sequence
pell = [0, 2]
while len(pell) < 40:
    pell.append(6 * pell[-1] - pell[-2])
seq = sorted(set(pell) | {11})
def perfect_power(m):
    if m == 1:
        return True
    for e in range(2, m.bit_length() + 1):
        r = round(m ** (1 / e))
        for c in (r - 1, r, r + 1):
            if c > 1 and c ** e == m:
                return True
    return False
brute = [k for k in range(0, 200000) if perfect_power(2 * k * k + 1)]
assert brute == [t for t in seq if t < 200000], brute
b = [None] + seq
assert all(b[n] == 6 * b[n - 1] - b[n - 2] for n in range(6, 38))
G = sum(b[n] * x ** n for n in range(1, 38))
prod = series(G * (1 - 6 * x + x ** 2), x, 0, 37).removeO()
assert simplify(prod - x**2 * (2 - x - 52 * x**2 + 9 * x**3)) == 0
print("A117547: terms", seq[:9], "- brute force to 2*10^5, recurrence and g.f. verified")
