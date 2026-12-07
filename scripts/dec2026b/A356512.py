#!/usr/bin/env python3
"""A356512: tilings M(n) of the Aztec diamond AD(n) by dominoes and square tetrominoes.
Propp's conjecture: for every k, M(n) mod 2^k is periodic in n with period dividing 2^k.
notes/A356512.md proves it for k <= 3 via
    M(n) = sum over domino tilings D of 2^{hot(D)}             (Propp's hot squares)
         = sum over antichains A of the poset P_n of 2^{|A|}    (Birkhoff, hot squares = lower covers)
Symmetry/orbit counting (reflections sigma, tau; the quarter turn gives an anti-automorphism phi of P_n) gives
c_1 == m0 (mod 4), c_1 + 2 c_2 == m0 (mod 8), c_3 even, where m0 = ceil(n/2) = number of flips at the central block.
Hence M(n) == 2 ceil(n/2) + 1 (mod 16), so Propp's conjecture holds for k <= 4.
Checks (small n by enumeration and by the explicit poset, the congruence on all 13 data terms):"""
from collections import Counter, defaultdict, deque

DATA = [1, 3, 19, 293, 10917, 996599, 222222039, 121552500713, 162860556763865,
        535527565429290907, 4318205059450240425083, 85475498697714319842817853,
        4151186175463797888945512144221]          # data section of the entry, n = 0..12


def cells_of(n):
    c = set()
    for r in range(1, 2 * n + 1):
        w = r if r <= n else 2 * n + 1 - r
        for x in range(-w, w):
            c.add((r, x))
    return c


def domino_tilings(n):
    cells = cells_of(n)
    order = sorted(cells)
    covered = set()
    H, V, out = [], [], []

    def rec(i):
        while i < len(order) and order[i] in covered:
            i += 1
        if i == len(order):
            out.append((frozenset(H), frozenset(V)))
            return
        r, x = order[i]
        if (r, x + 1) in cells and (r, x + 1) not in covered:
            covered.update({(r, x), (r, x + 1)}); H.append((r, x)); rec(i + 1)
            H.pop(); covered.difference_update({(r, x), (r, x + 1)})
        if (r + 1, x) in cells and (r + 1, x) not in covered:
            covered.update({(r, x), (r + 1, x)}); V.append((r, x)); rec(i + 1)
            V.pop(); covered.difference_update({(r, x), (r + 1, x)})
    rec(0)
    return out, cells


def blocks_of(cells):
    return [(r, x) for (r, x) in cells if {(r, x + 1), (r + 1, x), (r + 1, x + 1)} <= cells]


def hot(D, blocks):
    """Propp's hot squares: even block (r+x even) tiled VV, or odd block tiled HH"""
    H, V = D
    out = []
    for (r, x) in blocks:
        if (r + x) % 2 == 0 and (r, x) in V and (r, x + 1) in V:
            out.append((r, x))
        if (r + x) % 2 == 1 and (r, x) in H and (r + 1, x) in H:
            out.append((r, x))
    return out


def flip(D, b):
    H, V = D
    r, x = b
    if (r, x) in H and (r + 1, x) in H:
        return (H - {(r, x), (r + 1, x)}, V | {(r, x), (r, x + 1)})
    return (H | {(r, x), (r + 1, x)}, V - {(r, x), (r, x + 1)})


def mixed_count(n):
    """direct count of tilings by dominoes and 2x2 squares"""
    cells = cells_of(n)
    order = sorted(cells)
    covered = set()
    cnt = [0]

    def rec(i):
        while i < len(order) and order[i] in covered:
            i += 1
        if i == len(order):
            cnt[0] += 1
            return
        r, x = order[i]
        for cs in ({(r, x), (r, x + 1)}, {(r, x), (r + 1, x)}, {(r, x), (r, x + 1), (r + 1, x), (r + 1, x + 1)}):
            if cs <= cells and not (cs & covered):
                covered.update(cs); rec(i + 1); covered.difference_update(cs)
    rec(0)
    return cnt[0]


for n in range(1, 6):
    Ds, cells = domino_tilings(n)
    B = blocks_of(cells)
    assert len(Ds) == 2 ** (n * (n + 1) // 2)
    dist = Counter()
    for D in Ds:
        hs = hot(D, B)
        cov = [c for (r, x) in hs for c in ((r, x), (r, x + 1), (r + 1, x), (r + 1, x + 1))]
        assert len(cov) == len(set(cov))                     # hot squares are disjoint
        dist[len(hs)] += 1
    assert sum(c * 2 ** k for k, c in dist.items()) == DATA[n]   # M(n) = sum 2^hot
    if n <= 4:
        assert mixed_count(n) == DATA[n]
    # lattice: BFS from the unique tiling without hot squares, by up-flips (inverse of hot flips)
    T0 = [D for D in Ds if not hot(D, B)]
    assert len(T0) == 1
    T0 = T0[0]
    f = {T0: {}}
    dq = deque([T0])
    while dq:
        D = dq.popleft()
        for b in B:
            r, x = b
            twoH = (r, x) in D[0] and (r + 1, x) in D[0]
            twoV = (r, x) in D[1] and (r, x + 1) in D[1]
            if not (twoH or twoV):
                continue                                   # block b is not flippable in D
            E = flip(D, b)
            E = (frozenset(E[0]), frozenset(E[1]))
            if b not in hot(E, B):
                continue                                   # flipping b would go down, not up
            g = dict(f[D]); g[b] = g.get(b, 0) + 1
            if E in f:
                assert f[E] == g                           # flip counts are path independent
            else:
                f[E] = g
                dq.append(E)
    assert len(f) == len(Ds)
    # hot squares are exactly the lower covers: flipping a hot square lowers the rank by one
    for D in Ds:
        for b in hot(D, B):
            E = flip(D, b)
            E = (frozenset(E[0]), frozenset(E[1]))
            assert sum(f[E].values()) == sum(f[D].values()) - 1
    # c_1 = |P_n| = rank = sum k^2 ; rank generating function = EKLP product
    rk = Counter(sum(g.values()) for g in f.values())
    eklp = Counter({0: 1})
    for k in range(n):
        for _ in range(n - k):
            new = Counter()
            for e, c in eklp.items():
                new[e] += c
                new[e + 2 * k + 1] += c
            eklp = new
    assert rk == eklp
    assert dist[1] == n * (n + 1) * (2 * n + 1) // 6 == max(rk)
    assert dist[2] % 2 == 0
    # flip-count multiplicities m(v) are invariant under the dihedral group (checked: sigma, tau, rotation)
    mx = defaultdict(int)
    for g in f.values():
        for b, c in g.items():
            mx[b] = max(mx[b], c)
    cen = {b: (b[1] + 1, b[0] - n) for b in mx}            # block centre (U, V), centre of AD(n) at (0,0)
    m = {cen[b]: mx[b] for b in mx}
    for (U, V), val in m.items():
        assert m.get((-U, V)) == val and m.get((U, -V)) == val and m.get((-V, U)) == val
    axis = sum(val for (U, V), val in m.items() if (U == 0) != (V == 0))
    assert axis % 4 == 0                                   # so #(size-2 orbits) = axis/2 is even
    print(f"n={n}: hot-square distribution {dict(sorted(dist.items()))}; lattice, EKLP rank g.f., c1 = {dist[1]}, c2 even: ok")

for n, v in enumerate(DATA):
    s = n * (n + 1) * (2 * n + 1) // 6
    assert v % 8 == (1 + 2 * s) % 8
    assert v % 4 == (1 + 2 * (s % 2)) % 4
print("M(n) == 1 + 2*n(n+1)(2n+1)/6 (mod 8) for all", len(DATA), "data terms; hence Propp's mod-8 formula")
# periods: sum_{k<=n} k^2 mod 2 has period 4, mod 4 has period 8
s = [n * (n + 1) * (2 * n + 1) // 6 for n in range(64)]
assert all((s[n + 4] - s[n]) % 2 == 0 for n in range(60)) and all((s[n + 8] - s[n]) % 4 == 0 for n in range(56))
print("periods: mod 4 divides 4, mod 8 divides 8")
# ---- mod 16 ----
for n, v in enumerate(DATA):
    assert v % 16 == (2 * ((n + 1) // 2) + 1) % 16
print("M(n) == 2*ceil(n/2) + 1 (mod 16) for all", len(DATA), "data terms")


def poset(n):
    """join-irreducibles (block, t) of the domino-tiling lattice, with their order (bitset test)"""
    Ds, cells = domino_tilings(n)
    B = blocks_of(cells)
    T0 = [D for D in Ds if not hot(D, B)][0]
    f = {T0: {}}
    dq = deque([T0])
    while dq:
        D = dq.popleft()
        for b in B:
            r, x = b
            if not (((r, x) in D[0] and (r + 1, x) in D[0]) or ((r, x) in D[1] and (r, x + 1) in D[1])):
                continue
            E = flip(D, b)
            E = (frozenset(E[0]), frozenset(E[1]))
            if b in hot(E, B) and E not in f:
                g = dict(f[D]); g[b] = g.get(b, 0) + 1
                f[E] = g
                dq.append(E)
    F = list(f.values())
    mx = defaultdict(int)
    for g in F:
        for b, c in g.items():
            mx[b] = max(mx[b], c)
    P = [(b, t) for b in sorted(mx) for t in range(1, mx[b] + 1)]
    pres = [0] * len(P)
    for k, g in enumerate(F):
        for i, (b, t) in enumerate(P):
            if g.get(b, 0) >= t:
                pres[i] |= 1 << k
    comp = [[(pres[j] & ~pres[i]) == 0 or (pres[i] & ~pres[j]) == 0 for j in range(len(P))] for i in range(len(P))]
    cen = [(b[1] + 1, b[0] - n) for (b, t) in P]
    return P, comp, cen


for n in range(1, 6):
    P, comp, cen = poset(n)
    N = len(P)
    m0 = sum(1 for c in cen if c == (0, 0))
    assert m0 == (n + 1) // 2                                       # flips at the central block
    c2 = sum(1 for i in range(N) for j in range(i + 1, N) if not comp[i][j])
    c3 = sum(1 for i in range(N) for j in range(i + 1, N) if not comp[i][j]
             for k in range(j + 1, N) if not comp[i][k] and not comp[j][k])
    assert N % 4 == m0 % 4 and (N + 2 * c2) % 8 == m0 % 8 and c3 % 2 == 0
print("explicit posets n<=5: m0 = ceil(n/2), c1 == m0 (mod 4), c1 + 2c2 == m0 (mod 8), c3 even")
print("OK")
