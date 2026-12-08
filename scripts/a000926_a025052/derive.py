"""A000926 (idoneal numbers) and A025052: the lists are complete.

Plain Python 3, no packages. Runs in under a minute.

Logic (see notes/a000926_a025052_idoneal_complete.md):
  A. If n is idoneal, Cl(-4n) has exponent <= 2 (Cox, Thm 3.22). Cl(O) -> Cl(O_K)
     is onto, so the fundamental discriminant dK of -4n also has exponent <= 2.
     Weinberger (1973), Thm 1, under a zero-free hypothesis that GRH for Dirichlet
     L-functions implies (now a theorem, Alpoge, Lean, certified 21 Nov 2026), gives
     |dK| <= 5460.
  B. Write -4n = f^2 dK. Exponent <= 2 means h(-4n) = 2^(mu-1), the number of genera.
     h(f^2 dK) >= h(dK) phi(f)/u and 2^(mu-1) <= 2^(omega(n)+1) <= 2^(omega(f)+omega(dK)+1),
     so phi(f)/2^omega(f) <= u 2^(omega(dK)+1)/h(dK). That leaves finitely many f,
     all enumerated below.
  C. Every candidate is checked exactly with the class number formula for orders.
     The result is exactly Euler's 65 numbers.
  D. A025052 is contained in A000926 (Rains' criterion), so it is the subset of the
     65 not of the form xy+yz+zx with 1 <= x <= y <= z: exactly its 18 terms.
"""
from math import gcd

IDONEAL = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 15, 16, 18, 21, 22, 24, 25, 28, 30, 33, 37, 40,
           42, 45, 48, 57, 58, 60, 70, 72, 78, 85, 88, 93, 102, 105, 112, 120, 130, 133, 165, 168,
           177, 190, 210, 232, 240, 253, 273, 280, 312, 330, 345, 357, 385, 408, 462, 520, 760,
           840, 1320, 1365, 1848]
A025052 = [1, 2, 4, 6, 10, 18, 22, 30, 42, 58, 70, 78, 102, 130, 190, 210, 330, 462]


def factorint(n):
    n = abs(n)
    out, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def h_forms(D):
    """Class number of the negative discriminant D: count of primitive reduced forms."""
    cnt, a = 0, 1
    while 3 * a * a <= -D:
        for b in range(-a + 1, a + 1):
            if (b * b - D) % (4 * a):
                continue
            c = (b * b - D) // (4 * a)
            if c < a or (b < 0 and a == c) or gcd(gcd(a, abs(b)), c) != 1:
                continue
            cnt += 1
        a += 1
    return cnt


def kron(d, p):
    if p == 2:
        return 0 if d % 2 == 0 else (1 if d % 8 in (1, 7) else -1)
    r = d % p
    return 0 if r == 0 else (1 if pow(r, (p - 1) // 2, p) == 1 else -1)


def is_fund(D):
    if D % 4 == 1:
        return all(e == 1 for e in factorint(D).values())
    if D % 4 == 0 and (D // 4) % 4 in (2, 3):
        return all(e == 1 for e in factorint(D // 4).values())
    return False


def mu(D):
    """2^(mu-1) = number of genera of discriminant D (Cox, Prop. 3.11)."""
    if D % 4 == 1:
        return len(factorint(D))
    n = -D // 4
    r = len([p for p in factorint(n) if p != 2])
    if n % 4 == 3:
        return r
    if n % 4 in (1, 2) or n % 8 == 4:
        return r + 1
    return r + 2


def h_order(dK, f, hK):
    u = 1 if f == 1 else (3 if dK == -3 else (2 if dK == -4 else 1))
    num, den = hK * f, u
    for p in factorint(f):
        num *= p - kron(dK, p)
        den *= p
    assert num % den == 0
    return num // den


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b'\x00\x00'
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def conductors(B):
    """All f with prod_{p^a || f} phi(p^a)/2 <= B."""
    P = primes_upto(int(2 * B) + 3)
    out = []

    def dfs(i, f, G):
        out.append(f)
        for j in range(i, len(P)):
            p = P[j]
            pa, g = p, (p - 1) / 2
            if G * g > B and p > 3:
                break
            while G * g <= B:
                dfs(j + 1, f * pa, G * g)
                pa *= p
                g *= p
    dfs(0, 1, 1.0)
    return out


def rep_xyz(n):
    x = 1
    while 3 * x * x <= n:
        y = x
        while 2 * x * y + y * y <= n:  # smallest value for this (x, y) is at z = y
            if (n - x * y) % (x + y) == 0 and (n - x * y) // (x + y) >= y:
                return True
            y += 1
        x += 1
    return False


if __name__ == '__main__':
    # Step A
    FA = [d for d in range(-3, -5461, -1) if is_fund(d) and h_forms(d) == 2 ** (mu(d) - 1)]
    print('fundamental discriminants, |d| <= 5460, exponent <= 2:', len(FA))
    # Steps B, C
    found, ncand = set(), 0
    for dK in FA:
        hK = h_forms(dK)
        u = 3 if dK == -3 else (2 if dK == -4 else 1)
        for f in conductors(u * 2 ** (len(factorint(dK)) + 1) / hK):
            D = f * f * dK
            if D % 4:
                continue
            ncand += 1
            if h_order(dK, f, hK) == 2 ** (mu(D) - 1):
                found.add(-D // 4)
    print('candidates checked:', ncand)
    print('idoneal numbers derived = Euler/Gauss list of 65:', sorted(found) == IDONEAL)
    # Step D
    print('A025052 derived:', [n for n in IDONEAL if not rep_xyz(n)] == A025052)
