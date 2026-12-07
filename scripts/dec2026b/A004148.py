"""A004148 (Callan 2014 conjecture): #perms of [n] avoiding consecutive 123, 132, vincular 24-13, with no unit ascents
pi(i+1)=pi(i)+1  equals a(n).  Proof: bijection with noncrossing partitions of [n] into blocks of size <= 2 with no
block {i,i+1} (ascent pairs = 2-blocks, units arranged by decreasing minima), which are peakless Motzkin paths."""
from itertools import permutations
def iso(seq, pat):
    s = sorted(seq); return tuple(s.index(v) + 1 for v in seq) == pat
def good(p):
    n = len(p)
    if any(p[i + 1] == p[i] + 1 for i in range(n - 1)): return False
    for i in range(n - 2):
        t = p[i:i + 3]
        if iso(t, (1, 2, 3)) or iso(t, (1, 3, 2)): return False
    for i in range(n - 1):
        for j in range(i + 2, n - 1):
            if iso((p[i], p[i + 1], p[j], p[j + 1]), (2, 4, 1, 3)): return False
    return True
def to_partition(p):
    blocks = []; i = 0; n = len(p)
    while i < n:
        if i + 1 < n and p[i] < p[i + 1]:
            blocks.append((p[i], p[i + 1])); i += 2
        else:
            blocks.append((p[i],)); i += 1
    return frozenset(blocks)
def from_partition(B):
    units = sorted(B, key=lambda b: -min(b))
    return tuple(v for b in units for v in sorted(b))
def ok_partition(B, n):
    pairs = [b for b in B if len(b) == 2]
    if any(b[1] == b[0] + 1 for b in pairs): return False
    for (a, b) in pairs:
        for (c, d) in pairs:
            if a < c < b < d: return False
    return sorted(v for b in B for v in b) == list(range(1, n + 1))
def all_partitions(n):
    def rec(rest):
        if not rest: yield []; return
        f = rest[0]
        for q in rec(rest[1:]): yield [(f,)] + q
        for k in range(1, len(rest)):
            for q in rec(rest[1:k] + rest[k + 1:]): yield [(f, rest[k])] + q
    for P in rec(list(range(1, n + 1))):
        yield frozenset(P)
a = [1, 1]
for n in range(1, 12): a.append(a[n] + sum(a[k] * a[n - 1 - k] for k in range(1, n)))
for n in range(0, 10):
    G = [p for p in permutations(range(1, n + 1)) if good(p)]
    parts = {to_partition(p) for p in G}
    assert len(parts) == len(G)                                    # injective
    assert all(ok_partition(B, n) for B in parts)                  # lands in the target class
    target = {B for B in all_partitions(n) if ok_partition(B, n)}
    assert parts == target                                         # surjective
    assert all(from_partition(to_partition(p)) == p for p in G)    # explicit inverse
    assert len(G) == a[n], (n, len(G), a[n])
print("A004148: bijection and counts verified for n <= 9:", a[:10])
