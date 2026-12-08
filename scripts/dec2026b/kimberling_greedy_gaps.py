#!/usr/bin/env python3
"""Kimberling's greedy sets for two affine maps (guide in A325417): ten gap conjectures.
Write-up: notes/dec2026b/kimberling_greedy_gaps.md."""

MAPS = {'2x': (2, 0, 1), '3x': (3, 0, 1), '2x+1': (2, 1, 1), '3x+1': (3, 1, 1), '3x+2': (3, 2, 1),
        '2x-1': (2, -1, 1), '3x-1': (3, -1, 1), '3x-2': (3, -2, 1), '[3x/2]': (3, 0, 2)}


def apply(mp, s):
    m, c, dn = MAPS[mp]
    return (m * s + c) // dn


def has_parent(mp, n):
    m, c, dn = MAPS[mp]
    if dn == 1:
        return (n - c) % m == 0 and (n - c) // m >= 1
    return n % 3 != 2 and n >= 1          # floor(3s/2) takes exactly the values = 0, 1 (mod 3)


def greedy(f, g, N):
    excl, inS = set(), [False] * (N + 1)
    for n in range(1, N + 1):
        if n not in excl:
            inS[n] = True
            excl.add(apply(f, n))
            excl.add(apply(g, n))
    return inS


def gaps(seq):
    return max(b - a for a, b in zip(seq, seq[1:]))


N = 200000
FIRST = {  # (f, g): first terms of the set and of its complement, from the OEIS
    ('2x', '3x+1'): ([1, 3, 5, 7, 8, 9, 11, 12, 13, 15], [2, 4, 6, 10, 14, 16, 18, 22, 24, 25]),
    ('2x+1', '3x+1'): None, ('[3x/2]', '2x'): ([1, 3, 5, 8, 9, 11, 14, 15, 17, 19], None),
    ('[3x/2]', '2x+1'): None, ('[3x/2]', '3x'): None, ('2x', '3x-1'): ([1, 3, 4, 5, 7, 9, 12, 13, 15, 16], None),
    ('2x', '3x-2'): None, ('2x-1', '3x-1'): ([1, 3, 4, 6, 9, 10, 12, 13, 14, 15], None),
    ('2x+1', '3x+2'): ([1, 2, 4, 6, 7, 10, 11, 12, 16, 17], None),
}
CLAIMS = {'A325444': ('2x', '3x+1', 4), 'A325496': ('2x+1', '3x+1', 4), 'A325518': ('[3x/2]', '2x', 6),
          'A325520': ('[3x/2]', '2x+1', 6), 'A325522': ('[3x/2]', '3x', 3), 'A325526': ('2x', '3x-1', 4),
          'A325528': ('2x', '3x-2', 4), 'A325530': ('2x-1', '3x-1', 4), 'A325541': ('2x+1', '3x+2', 4)}
for a, (f, g, D) in CLAIMS.items():
    inS = greedy(f, g, N)
    S = [n for n in range(1, N + 1) if inS[n]]
    first = FIRST.get((f, g))
    if first and first[0]:
        assert S[:10] == first[0], a
    if first and first[1]:
        assert [n for n in range(1, N + 1) if not inS[n]][:10] == first[1], a
    parentless = [r for r in range(36) if not has_parent(f, 36000 + r) and not has_parent(g, 36000 + r)]
    pl = sorted(parentless)
    maxgap = max(((pl[(i + 1) % len(pl)] - pl[i]) % 36 or 36) for i in range(len(pl)))
    assert maxgap == D, (a, maxgap)
    assert all(inS[n] for n in range(1, N + 1) if not has_parent(f, n) and not has_parent(g, n))
    assert gaps(S) == D, a
    print(a, f, g, 'parentless residues mod 36:', pl, '-> gaps <=', D, '(attained)')

# A325542: complement of the (2x+1, 3x+2) set
inS = greedy('2x+1', '3x+2', N)
C = [n for n in range(1, N + 1) if not inS[n]]
assert C[:10] == [3, 5, 8, 9, 13, 14, 15, 20, 21, 23]
res = sorted({(2 * s + 1) % 36 for s in range(4, 400) if s % 6 in (0, 4)} |
             {(3 * s + 2) % 36 for s in range(4, 400) if s % 6 in (0, 4)})
assert res == [1, 2, 9, 13, 14, 20, 21, 25, 32, 33]
assert max(((res[(i + 1) % len(res)] - res[i]) % 36 or 36) for i in range(len(res))) == 7
assert gaps(C) == 7
print('A325542: forced complement residues mod 36', res, '-> gaps <= 7 (attained)')
