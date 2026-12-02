# A397445 (permanent of the n X n Krawtchouk matrix): the 'if' half of the conjecture a(n) = 0 <=> n = 2,3 (mod 4).
# M(i,j,n) = C(n-1,i-1) * 2F1(1-i, 1-j; 1-n; 2), 1 <= i,j <= n (definition in the entry).
# Checks (exact rationals): (1) M(i,j) = [t^(i-1)] (1-t)^(j-1) (1+t)^(n-j)   (generating-function form, n <= 25);
# (2) the symmetry M(i, n+1-j) = (-1)^(i-1) M(i, j)  (n <= 25);  (3) permanents against the OEIS data (n <= 10).
from fractions import Fraction as Fr
from math import comb
from itertools import combinations
import sys
sys.path.insert(0, '/home/claude/run/scripts')
from kimberling_batch import data
def M_hyp(i, j, n):
    a, b, c = 1 - i, 1 - j, 1 - n
    s = Fr(0); term = Fr(1)
    for k in range(0, i):            # terminates: (1-i)_k = 0 for k >= i
        s += term
        if k + 1 < i:
            term = term * (a + k) * (b + k) * 2 / ((c + k) * (k + 1))
    return comb(n - 1, i - 1) * s
def M_gf(i, j, n):
    # coefficient of t^(i-1) in (1-t)^(j-1) (1+t)^(n-j)
    return sum(comb(j - 1, r) * (-1) ** r * comb(n - j, i - 1 - r) for r in range(0, i))
for n in range(1, 26):
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            assert M_hyp(i, j, n) == M_gf(i, j, n), (n, i, j)
            assert M_gf(i, n + 1 - j, n) == (-1) ** (i - 1) * M_gf(i, j, n)
print('M(i,j) = [t^(i-1)](1-t)^(j-1)(1+t)^(n-j) and M(i,n+1-j) = (-1)^(i-1) M(i,j): checked for n <= 25')
def perm(A):
    n = len(A); tot = 0
    for r in range(1, n + 1):          # Ryser
        for S in combinations(range(n), r):
            p = 1
            for row in A: p *= sum(row[c] for c in S)
            tot += (-1) ** r * p
    return (-1) ** n * tot
d = data('A397445')
for n in range(1, 11):
    A = [[M_gf(i, j, n) for j in range(1, n + 1)] for i in range(1, n + 1)]
    assert perm(A) == d[n], n
print('permanents match the OEIS data for n = 1..10')
