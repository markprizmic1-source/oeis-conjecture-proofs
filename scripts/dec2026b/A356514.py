#!/usr/bin/env python3
"""A356514: tilings of the Aztec diamond AD(n) by horizontal skew, horizontal straight and square tetrominoes.
Claim (Propp): 2^floor(n/2) divides a(n).  Proof in notes/A356514.md:
  a(n) = number of perfect matchings of the planar graph G_n on the dominoes of the all-horizontal tiling;
  G_n has 2*floor(n/2) linearly independent 'channels' (kernel vectors of its adjacency matrix mod 2),
  given explicitly below; by the Kasteleyn/Smith-form argument of Barkley-Liu, 2^(2 floor(n/2)) | a(n)^2.
Checks:
  1. a(n) for n <= 12 from a transfer-matrix count of perfect matchings of G_n, against the data;
  2. the explicit channels are channels and are independent, n <= 60;
  3. the F_2-nullity of the adjacency matrix is exactly 2*floor(n/2) for n <= 24;
  4. 2^floor(n/2) divides every data term.
"""
from collections import defaultdict

DATA = [1, 1, 2, 10, 116, 3212, 209152, 32133552, 11631456480, 9922509270288,
        19946786274879008, 94492874103638971552, 1054865198752147761744448]   # n = 0..12


def build_G(n):
    """vertices ('T'|'B', i, j): row i (1..n) of the top / bottom half, j = 0..i-1 from the left.
    Edges: straight (i,j)-(i,j+1); skew (i,j)-(i+1,j),(i+1,j+1) within a half; square (T,n,j)-(B,n,j)."""
    V = [('T', i, j) for i in range(1, n + 1) for j in range(i)] + \
        [('B', i, j) for i in range(n, 0, -1) for j in range(i)]
    idx = {v: k for k, v in enumerate(V)}
    E = set()

    def add(u, v):
        a, b = idx[u], idx[v]
        E.add((min(a, b), max(a, b)))
    for h in ('T', 'B'):
        for i in range(1, n + 1):
            for j in range(i):
                if j + 1 < i:
                    add((h, i, j), (h, i, j + 1))
                if i < n:
                    add((h, i, j), (h, i + 1, j))
                    add((h, i, j), (h, i + 1, j + 1))
    for j in range(n):
        add(('T', n, j), ('B', n, j))
    return V, idx, E


def count_pm(nv, E):
    """perfect matchings by a profile transfer over the vertex order (all edges go forward)"""
    fwd = defaultdict(list)
    for a, b in E:
        fwd[a].append(b)
    states = {0: 1}
    for t in range(nv):
        new = defaultdict(int)
        for mask, c in states.items():
            if mask & 1:
                new[mask >> 1] += c
            else:
                for u in fwd[t]:
                    bit = u - t
                    if not (mask >> bit) & 1:
                        new[(mask | (1 << bit)) >> 1] += c
        states = new
    return states.get(0, 0)


for n in range(1, len(DATA)):
    V, idx, E = build_G(n)
    assert count_pm(len(V), E) == DATA[n], n
print("perfect matchings of G_n reproduce a(1..%d)" % (len(DATA) - 1))


def adj_rows(nv, E):
    rows = [0] * nv
    for a, b in E:
        rows[a] ^= 1 << b
        rows[b] ^= 1 << a
    return rows


def nullity(rows):
    piv = {}
    rank = 0
    for r in rows:
        x = r
        while x:
            h = x.bit_length() - 1
            if h in piv:
                x ^= piv[h]
            else:
                piv[h] = x
                rank += 1
                break
    return len(rows) - rank


def rows_from_params(n, par):
    """top-half rows X_1..X_n (bit j = vertex j) from the row parameters:
    X_{i+1} = (1+z) X_i + z X_{i-1} + par_{i+1} (1 + z + ... + z^i)"""
    X = {-1: 0, 0: 0}
    for i in range(n):
        t = X[i] ^ (X[i] << 1) ^ (X[i - 1] << 1)
        if par[i]:
            t ^= (1 << (i + 1)) - 1
        X[i + 1] = t
    return [X[i] for i in range(1, n + 1)]


def explicit_channels(n):
    """2*floor(n/2) parameter pairs (alpha, beta); see the note"""
    def vec(ks):
        v = [0] * n
        for k in ks:
            if 1 <= k <= n:
                v[k - 1] ^= 1
        return v
    gens = [([2], [1, 3] if n >= 3 else [1])]
    k = 3
    while k < n + 3 - k:
        gens.append(([k, n + 3 - k], [k - 1, k + 1]))
        k += 1
    out = []
    for r, psi in gens:
        rv, pv = vec(r), vec(psi)
        out.append((rv, rv))
        out.append((pv, [a ^ b for a, b in zip(pv, rv)]))
    return out


for n in range(2, 61):
    V, idx, E = build_G(n)
    rows = adj_rows(len(V), E)
    chans = []
    for alpha, beta in explicit_channels(n):
        X, Y = rows_from_params(n, alpha), rows_from_params(n, beta)
        c = 0
        for i in range(1, n + 1):
            assert X[i - 1] >> i == 0 and Y[i - 1] >> i == 0
            for j in range(i):
                if (X[i - 1] >> j) & 1:
                    c |= 1 << idx[('T', i, j)]
                if (Y[i - 1] >> j) & 1:
                    c |= 1 << idx[('B', i, j)]
        assert all(bin(r & c).count('1') % 2 == 0 for r in rows), n     # c is a channel
        chans.append(c)
    assert len(chans) - nullity(chans) == 2 * (n // 2) == len(chans)    # independent
    if n <= 24:
        assert nullity(rows) == 2 * (n // 2)
print("explicit channels verified (n <= 60); F_2-nullity of the adjacency matrix = 2 floor(n/2) (n <= 24)")

for n, v in enumerate(DATA):
    assert v % 2 ** (n // 2) == 0
print("2^floor(n/2) divides a(n) for all", len(DATA), "data terms")
print("OK")
