#!/usr/bin/env python3
"""A072547: the central coefficients l(2n, n) of Bacher's triangle are A072547(n+1).
Write-up: notes/dec2026b/A072547_Bacher.md."""
A072547 = [1, 0, 2, 6, 22, 80, 296, 1106, 4166, 15792, 60172, 230252, 884236, 3406104]   # offset 1

N = 60
# Bacher (arXiv:1509.09054, Sect. 4.3): l(i,0) = (-1)^i, l(i,i) = 1, l(i,j) = l(i-1,j-1) + l(i-1,j)
l = [[0] * (i + 1) for i in range(2 * N + 1)]
for i in range(2 * N + 1):
    for j in range(i + 1):
        if j == 0:
            l[i][j] = (-1) ** i
        elif j == i:
            l[i][j] = 1
        else:
            l[i][j] = l[i - 1][j - 1] + l[i - 1][j]
assert [l[2 * n][n] for n in range(8)] == [1, 0, 2, 6, 22, 80, 296, 1106]       # the values listed by Bacher
# A072547's array: T(a,0) = T(0,a) = [a even], T(a,b) = T(a-1,b) + T(a,b-1)
T = [[0] * (N + 1) for _ in range(N + 1)]
for a in range(N + 1):
    for b in range(N + 1):
        T[a][b] = (1 - a % 2) if b == 0 else (1 - b % 2) if a == 0 else T[a - 1][b] + T[a][b - 1]
assert [T[n][n] for n in range(len(A072547))] == A072547
# S(a,b) = l(a+b, b) satisfies the same recurrence; D = S - T is antisymmetric, so D(n,n) = 0
S = lambda a, b: l[a + b][b]
assert all(S(a, b) - T[a][b] == -(S(b, a) - T[b][a]) for a in range(N + 1) for b in range(N + 1))
assert all(S(n, n) == T[n][n] for n in range(N + 1))
print('all checks passed')
