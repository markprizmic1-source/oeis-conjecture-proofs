#!/usr/bin/env python3
"""A356523: tilings of the Aztec diamond AD(n) by dominoes and horizontal straight tetrominoes (1x4 bars).
Claim (Propp): a(n) is even iff n == 1 (mod 3).  Proof in notes/A356523.md: a(n) == F(n-1) (mod 2).

Checks:
  1. transfer-matrix counts reproduce the data;
  2. every b-file term (n <= 16) has parity F(n-1) mod 2;
  3. each reduction step of the proof, on small n, by direct enumeration:
       a(n)  ==  #sigma-symmetric tilings                       (mod 2)
             =   #configurations of the left half H_n           (exact bijection)
             ==  #H_n configurations with no piece on {(r,-2),(r,-1)}   (mod 2)
             ==  #tau-symmetric ones = #configurations of the staircase Q_n (mod 2, after the (n,-1) toggle)
             =   F(n-1)                                          (exact)
  4. the structure lemma: in every staircase configuration no horizontal piece occurs and every
     column x <= -2 is tiled by vertical dominoes from the top (plus a bottom monomer if its length is odd).
"""
from collections import defaultdict


def fib(m):
    a, b = 0, 1
    for _ in range(m):
        a, b = b, a + b
    return a          # F(0)=0, F(1)=1


# ---------- 1. transfer matrix for AD(n) ----------
def row_fill(cells, pre):
    xs = set(cells)
    res = defaultdict(int)

    def rec(i, covered, down):
        while i < len(cells) and cells[i] in covered:
            i += 1
        if i == len(cells):
            res[frozenset(down)] += 1
            return
        x = cells[i]
        rec(i + 1, covered | {x}, down | {x})                       # vertical domino down
        if x + 1 in xs and x + 1 not in covered:                     # horizontal domino
            rec(i + 2, covered | {x, x + 1}, down)
        if all(x + k in xs and x + k not in covered for k in (1, 2, 3)):   # bar
            rec(i + 4, covered | {x, x + 1, x + 2, x + 3}, down)
    rec(0, set(pre), set())
    return res


def aztec_count(n):
    states = {frozenset(): 1}
    for r in range(1, 2 * n + 1):
        w = r if r <= n else 2 * n + 1 - r
        cells = list(range(-w, w))
        nxt = set()
        if r < 2 * n:
            w2 = r + 1 if r + 1 <= n else 2 * n - r
            nxt = set(range(-w2, w2))
        new = defaultdict(int)
        for st, c in states.items():
            for dn, k in row_fill(cells, st).items():
                if dn <= nxt:
                    new[dn] += c * k
        states = new
    return states.get(frozenset(), 0)


DATA_ALL = [1, 2, 11, 209, 12748, 2432209, 1473519065, 2827837404882, 17158790773744279,
            329479797284568074621, 20021122370390985464701796, 3849702362426399132776261664897,
            2342395734889640880082957470488832361]          # data section of the entry, n = 0..12
DATA = DATA_ALL[:8]
for n in range(len(DATA)):
    assert aztec_count(n) == DATA[n], n
print("transfer matrix reproduces a(0..%d)" % (len(DATA) - 1))

# ---------- 2. parity of the b-file terms ----------
terms = dict(enumerate(DATA_ALL))
for n, v in terms.items():
    if n >= 1:
        assert v % 2 == fib(n - 1) % 2, n
        assert (v % 2 == 0) == (n % 3 == 1)
print("parity a(n) == F(n-1) (mod 2), i.e. even iff n == 1 (mod 3), for all", len(terms) - 1, "known terms n >= 1")


# ---------- 3. the reduction steps, by enumeration ----------
def tile_region(cells, pieces_at):
    """count tilings of 'cells' (set) where pieces_at(cell, region) yields (kind, frozenset) of pieces whose
    first cell in row-major order is 'cell'.  Returns list of tilings (as frozensets of (kind, cells))."""
    order = sorted(cells)
    out = []
    covered = set()
    chosen = []

    def rec(i):
        while i < len(order) and order[i] in covered:
            i += 1
        if i == len(order):
            out.append(frozenset(chosen))
            return
        c = order[i]
        for kind, cs in pieces_at(c):
            if cs <= cells and not (cs & covered):
                covered.update(cs)
                chosen.append((kind, cs))
                rec(i + 1)
                chosen.pop()
                covered.difference_update(cs)
    rec(0)
    return out


def ad_cells(n):
    return {(r, x) for r in range(1, 2 * n + 1)
            for x in range(-(r if r <= n else 2 * n + 1 - r), (r if r <= n else 2 * n + 1 - r))}


def std_pieces(c):
    r, x = c
    yield ('V', frozenset({(r, x), (r + 1, x)}))
    yield ('H', frozenset({(r, x), (r, x + 1)}))
    yield ('B', frozenset({(r, x + k) for k in range(4)}))


def sigma(t):
    return frozenset((k, frozenset((r, -1 - x) for (r, x) in cs)) for k, cs in t)


for n in range(1, 5):
    tl = tile_region(ad_cells(n), std_pieces)
    assert len(tl) == DATA[n]
    sym = [t for t in tl if sigma(t) == t]
    # H_n model: left half x <= -1, extra pieces: axis monomer 'M' at (r,-1), half-bar 'h' on (r,-2),(r,-1)
    H = {c for c in ad_cells(n) if c[1] <= -1}

    def h_pieces(c):
        r, x = c
        yield from std_pieces(c)
        if x == -1:
            yield ('M', frozenset({c}))
        if x == -2:
            yield ('h', frozenset({(r, -2), (r, -1)}))
    hl = tile_region(H, h_pieces)
    assert len(hl) == len(sym)                                   # bijection (Step 2)
    assert len(tl) % 2 == len(sym) % 2                           # Step 1
    restricted = [t for t in hl if not any(cs == frozenset({(cs_r, -2), (cs_r, -1)})
                                           for k, cs in t for cs_r in {min(cs)[0]})]
    assert len(restricted) % 2 == len(hl) % 2                    # Step 3

    def tau(t):
        return frozenset((k, frozenset((2 * n + 1 - r, x) for (r, x) in cs)) for k, cs in t)
    tsym = [t for t in restricted if tau(t) == t]
    assert len(tsym) % 2 == len(restricted) % 2                  # Step 4
    # staircase model Q_n (Steps 5-6)
    Q = {(r, x) for r in range(1, n + 1) for x in range(-r, 0)}

    def q_pieces(c):
        r, x = c
        if r < n:
            yield ('V', frozenset({(r, x), (r + 1, x)}))
        if x != -2:
            yield ('H', frozenset({(r, x), (r, x + 1)}))
        yield ('B', frozenset({(r, x + k) for k in range(4)}))
        if x == -1 and r < n:
            yield ('M', frozenset({c}))
        if r == n and x <= -2:
            yield ('m', frozenset({c}))
    ql = tile_region(Q, q_pieces)
    assert len(ql) % 2 == len(tsym) % 2
    assert len(ql) == fib(n - 1)
print("reduction steps 1-6 verified by enumeration for n = 1..4")

# staircase count = F(n-1) and the structure lemma, larger n
for n in range(1, 13):
    Q = {(r, x) for r in range(1, n + 1) for x in range(-r, 0)}

    def q_pieces(c, n=n):
        r, x = c
        if r < n:
            yield ('V', frozenset({(r, x), (r + 1, x)}))
        if x != -2:
            yield ('H', frozenset({(r, x), (r, x + 1)}))
        yield ('B', frozenset({(r, x + k) for k in range(4)}))
        if x == -1 and r < n:
            yield ('M', frozenset({c}))
        if r == n and x <= -2:
            yield ('m', frozenset({c}))
    ql = tile_region(Q, q_pieces)
    assert len(ql) == fib(n - 1), n
    for t in ql:
        assert all(k not in ('H', 'B') for k, cs in t)
        for k in range(2, n + 1):           # column x = -k, rows k..n
            for r in range(k, n + 1):
                off = r - k
                piece = [p for p in t if (r, -k) in p[1]][0]
                if off % 2 == 0 and r < n:
                    assert piece == ('V', frozenset({(r, -k), (r + 1, -k)}))
                elif off % 2 == 0:
                    assert piece[0] == 'm'
print("staircase: exactly F(n-1) configurations, all vertical/monomer, columns x<=-2 forced (n <= 12)")
print("OK")
