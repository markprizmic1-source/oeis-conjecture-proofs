"""A160523: det(magic(n)) (MATLAB).  Claim: n^(n-1) | a(n).
Proof (notes/A160523.md):
 * odd n: DFT over Z/n gives det = +-n^(n-1) * (n^2+1)/2 * Lambda,
   Lambda = prod over cycles C of t->2t on (Z/n) minus {0} of  [n^|C| w^(-c S_C) + (-1)^(|C|+1) w^(-2 S_C)],
   c=(n+3)/2, S_C = sum of C;  Lambda is an integer prime to n.
 * n = 0 mod 4: rank <= 3;  n = 2 mod 4, n >= 6: rank <= n/2+2;  so det = 0 for even n >= 4;  a(2) = -10."""
from fractions import Fraction
import cmath, math

def magic(n):
    if n % 2 == 1:
        return [[n * ((i + j - (n + 3) // 2) % n) + ((i + 2 * j - 2) % n) + 1 for j in range(1, n + 1)] for i in range(1, n + 1)]
    if n % 4 == 0:
        M = [[(i - 1) * n + j for j in range(1, n + 1)] for i in range(1, n + 1)]
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                if (i % 4) // 2 == (j % 4) // 2:
                    M[i - 1][j - 1] = n * n + 1 - M[i - 1][j - 1]
        return M
    p = n // 2
    P = magic(p)
    M = [[0] * n for _ in range(n)]
    for i in range(p):
        for j in range(p):
            M[i][j] = P[i][j]; M[i][j + p] = P[i][j] + 2 * p * p
            M[i + p][j] = P[i][j] + 3 * p * p; M[i + p][j + p] = P[i][j] + p * p
    if n == 2:
        return M
    k = (n - 2) // 4
    cols = list(range(1, k + 1)) + list(range(n - k + 2, n + 1))
    for j in cols:
        for i in range(1, p + 1):
            M[i - 1][j - 1], M[i + p - 1][j - 1] = M[i + p - 1][j - 1], M[i - 1][j - 1]
    i = k + 1
    for j in [1, i]:
        M[i - 1][j - 1], M[i + p - 1][j - 1] = M[i + p - 1][j - 1], M[i - 1][j - 1]
    return M

def det(M):
    n = len(M); A = [[Fraction(x) for x in r] for r in M]; d = Fraction(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if A[r][c] != 0), None)
        if piv is None: return 0
        if piv != c: A[c], A[piv] = A[piv], A[c]; d = -d
        d *= A[c][c]
        for r in range(c + 1, n):
            f = A[r][c] / A[c][c]
            if f:
                for cc in range(c, n): A[r][cc] -= f * A[c][cc]
    return int(d)

def rank(M):
    n = len(M); A = [[Fraction(x) for x in r] for r in M]; rk = 0; row = 0
    for c in range(n):
        piv = next((r for r in range(row, n) if A[r][c] != 0), None)
        if piv is None: continue
        A[row], A[piv] = A[piv], A[row]
        for r in range(n):
            if r != row and A[r][c] != 0:
                f = A[r][c] / A[row][c]
                for cc in range(c, n): A[r][cc] -= f * A[row][cc]
        row += 1; rk += 1
    return rk

data = [1, -10, -360, 0, 5070000, 0, -348052801600, 0, 75035738059027200, 0]
for n in range(1, 11):
    assert det(magic(n)) == data[n - 1], n
# magic-square sanity for n>=3
for n in range(3, 31):
    M = magic(n); s = n * (n * n + 1) // 2
    assert sorted(x for r in M for x in r) == list(range(1, n * n + 1))
    assert all(sum(r) == s for r in M) and all(sum(M[i][j] for i in range(n)) == s for j in range(n))
# even n: det 0, ranks
for n in range(4, 41, 2):
    r = rank(magic(n))
    assert r == (3 if n % 4 == 0 else n // 2 + 2), (n, r)
# odd n: Lambda formula and coprimality
for n in range(3, 80, 2):
    D = det(magic(n))
    w = cmath.exp(2j * math.pi / n); c = (n + 3) // 2
    seen = set(); Lam = 1
    for t in range(1, n):
        if t in seen: continue
        C = []; u = t
        while u not in seen:
            seen.add(u); C.append(u); u = 2 * u % n
        L = len(C); S = sum(C)
        Lam *= (n ** L) * w ** (-c * S) + (-1) ** (L + 1) * w ** (-2 * S)
    q = Fraction(D, n ** (n - 1) * (n * n + 1) // 2)
    assert q.denominator == 1, n
    q = int(q)
    assert abs(abs(Lam) - abs(q)) <= 1e-6 * abs(q), (n, Lam, q)
    assert math.gcd(q, n) == 1, n
    if n < 16: print(n, "det/(n^(n-1)(n^2+1)/2) =", q)
print("A160523: n^(n-1) | det(magic(n)) verified for n <= 79 (odd) and det = 0 for even 4..40; Lambda formula matches")
