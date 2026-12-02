"""A249457 / A249458 (ranks 146/147): the curvatures C_n = 5(X(n)+3^n)/(7*3^n) (larger segment) and
5(X'(n)+7^n)/(3*7^n) (smaller segment) are already in lowest terms, so the denominators are
A005032 = 7*3^n and A169634 = 3*7^n.  X = A249862 (34,-9 recurrence), X' = A249864 (26,-49 recurrence);
Lang's derivation (in A249862/A249864) gives the curvature formulas."""
from math import gcd
def rec(a0, a1, p, q, N):
    a = [a0, a1]
    for _ in range(N): a.append(p*a[-1] + q*a[-2])
    return a
N = 400
X = rec(1, 17, 34, -9, N); Xp = rec(1, 13, 26, -49, N)
def oeis(a):
    t = open(f'/home/claude/data/oeisdata/seq/{a[:4]}/{a}.seq').read()
    return [int(v) for v in ''.join(l[11:].strip() for l in t.splitlines() if l[:2] in ('%S','%T','%U')).split(',') if v]
for A, Xs, b, c, nm in (('A249457', X, 3, 7, 'A249862'), ('A249458', Xp, 7, 3, 'A249864')):
    d = oeis(A); dx = oeis(nm)
    assert Xs[:len(dx)] == dx
    for n in range(N):
        num, den = 5*(Xs[n] + b**n), c*b**n
        assert gcd(num, den) == 1, (A, n)
        if n < len(d): assert num == d[n], (A, n)
    print(A, ': numerators reproduce the data; gcd(5(X+%d^n), %d*%d^n) = 1 for n < %d' % (b, c, b, N))
# the congruences used in the proof
assert all(X[n] % 3 == 2 for n in range(1, N)) and all((X[n] - 3**n) % 7 == 0 for n in range(N))
assert all(Xp[n] % 3 == 1 for n in range(N)) and all(Xp[n] % 7 == (6*pow(5, n-1, 7)) % 7 for n in range(1, N))
print('X(n) == 2 (mod 3) for n >= 1 and X(n) == 3^n (mod 7); X\'(n) == 1 (mod 3) and X\'(n) == 6*5^(n-1) (mod 7) for n >= 1')
