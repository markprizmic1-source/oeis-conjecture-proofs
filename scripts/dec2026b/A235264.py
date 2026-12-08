#!/usr/bin/env python3
"""A235264 (tileable numbers): every term is a base-2 palindrome. Write-up: notes/dec2026b/A235264.md."""
import sympy as sp

A235264 = [1, 3, 5, 7, 9, 15, 17, 21, 31, 33, 51, 63, 65, 73, 85, 127, 129, 195, 255, 257, 273, 341, 455, 511, 513,
           585, 771, 819, 1023, 1025, 1057, 1285, 1365, 2047, 2049, 3075, 3591, 3855, 4095, 4097, 4161, 4369, 4681,
           5461]


def tiles_N(n):
    """Does the set A of 1-positions of n tile {0, 1, 2, ...} by translates? The translate covering the least
    uncovered place is forced (it must use 0 in A), so place it there; the coverage of the next max(A)+1 places
    determines the future, so a repeated state means the tiling continues forever."""
    A = [j for j in range(n.bit_length()) if n >> j & 1]
    if A[0] != 0:
        return False
    L, covered, pos, seen = A[-1], set(), 0, set()
    while True:
        state = tuple(pos + i in covered for i in range(L + 1))
        if state in seen:
            return True
        seen.add(state)
        for a in A:
            if pos + a in covered:
                return False
            covered.add(pos + a)
        while pos in covered:
            pos += 1


assert [n for n in range(1, 5462) if tiles_N(n)] == A235264
terms = [n for n in range(1, 1 << 16) if tiles_N(n)]
assert all(bin(n)[2:] == bin(n)[2:][::-1] for n in terms)
x = sp.symbols('x')
for n in terms:     # the proof's intermediate claim: A(x) is a product of cyclotomic polynomials Phi_m, m >= 2
    A = sum(x ** j for j in range(n.bit_length()) if n >> j & 1)
    assert all(sp.Poly(g, x).is_cyclotomic and g.subs(x, 1) != 0 for g, _ in sp.factor_list(A)[1])
print('all checks passed')
