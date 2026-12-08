#!/usr/bin/env python3
"""Karttunen's carryless-multiplication sets: the conjectured inclusions in A115803, A115805, A115807, A115809,
A115823, A115874, A115876, A391854, A391856 and A115768, proved with finite automata on binary digits.
Write-up: notes/dec2026b/carryless_automata.md. Runs in a few seconds."""

DATA = {
    'A115803': [0, 3, 6, 12, 15, 24, 27, 30, 31, 48, 51, 54, 60, 62, 63, 96, 102, 108, 120, 124, 126, 127, 192, 195,
                204, 207, 216, 219, 240, 243, 248, 252, 254, 255, 384, 387, 390, 403, 408, 411, 414, 415, 432, 435, 438,
                480, 486, 496, 499, 504, 508, 510, 511, 768, 771, 774, 780, 783, 806, 816, 819, 822, 828, 830, 831, 864,
                870],
    'A115805': [0, 3, 6, 12, 24, 48, 96, 192, 195, 384, 387, 390, 768, 771, 774, 780, 1536, 1539, 1542, 1548, 1560,
                3072, 3075, 3078, 3084, 3096, 3120, 6144, 6147, 6150, 6156, 6168, 6192, 6240, 12288, 12291, 12294,
                12300, 12312, 12336, 12384, 12480, 12483, 24576, 24579, 24582, 24588, 24600, 24624, 24672, 24768, 24771,
                24960, 24963],
    'A115807': [0, 3, 6, 12, 24, 48, 51, 96, 102, 192, 195, 204, 384, 387, 390, 408, 768, 771, 774, 780, 816, 819,
                1536, 1539, 1542, 1548, 1560, 1632, 1638, 3072, 3075, 3078, 3084, 3096, 3120, 3123, 3264, 3267, 3276,
                6144, 6147, 6150, 6156, 6168, 6192, 6195, 6240],
    'A115809': [0, 31, 62, 63, 124, 126, 127, 248, 252, 254, 255, 496, 504, 508, 510, 511, 992, 1008, 1016, 1020, 1022,
                1023, 1984, 2016, 2032, 2040, 2044, 2046, 2047, 3968, 4032, 4064, 4080, 4088, 4092, 4094, 4095, 7936,
                8064, 8128, 8160, 8176, 8184, 8188],
    'A115823': [0, 3, 5, 6, 10, 12, 20, 21, 24, 40, 41, 42, 48, 79, 80, 82, 84, 85, 96, 158, 160, 163, 164, 168, 169,
                170, 192, 195, 316, 320, 323, 325, 326, 328, 329, 335, 336, 338, 340, 341, 384, 387, 389, 390, 632, 633,
                640, 643, 645, 646, 650, 652, 656, 658, 670, 672, 675],
    'A115874': [0, 7, 14, 28, 31, 56, 62, 63, 112, 119, 124, 126, 127, 224, 238, 248, 252, 254, 255, 448, 455, 476, 496,
                504, 508, 510, 511, 896, 910, 952, 992, 1008, 1016, 1020, 1022, 1023, 1792, 1799, 1820, 1823, 1904, 1911,
                1984, 1991, 2016, 2032, 2040, 2044],
    'A115876': [0, 7, 14, 28, 56, 112, 224, 448, 896, 1792, 3584, 3591, 7168, 7175, 7182, 14336, 14343, 14350, 14364,
                28672, 28679, 28686, 28700, 28728, 57344, 57351, 57358, 57372, 57400, 57456, 114688, 114695, 114702,
                114716, 114744, 114800, 114912],
    'A115767': [0, 3, 6, 11, 12, 22, 24, 43, 44, 48, 51, 86, 88, 96, 99, 102, 171, 172, 176, 179, 192, 195, 198, 203,
                204, 342, 344, 352, 355, 358, 384, 387, 390, 395, 396, 406, 408, 683, 684, 688, 691, 704, 707, 710, 715,
                716, 768, 771, 774, 779, 780, 790, 792, 811, 812],
    'A115768': [11, 22, 43, 44, 86, 88, 171, 172, 176, 179, 203, 342, 344, 352, 355, 358, 395, 406, 683, 684, 688, 691,
                704, 707, 710, 715, 716, 779, 790, 811, 812, 1366, 1368, 1376, 1379, 1382, 1408, 1411, 1414, 1419, 1420,
                1430, 1432, 1547, 1558, 1579, 1580],
    'A048719': [0, 3, 6, 12, 24, 48, 51, 96, 99, 102, 192, 195, 198, 204, 384, 387, 390, 396, 408, 768, 771, 774, 780,
                792, 816, 819, 1536, 1539, 1542, 1548, 1560, 1584, 1587, 1632, 1635, 1638, 3072, 3075, 3078, 3084, 3096],
}


def clmul(a, b):
    """Carryless (GF(2)[X]) product, A048720."""
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def gen_dfa(ords, cls, cond):
    """DFA reading the binary digits of i from the least significant end.
    ords: ordinary multipliers k (bit t of k*i needs a carry); cls: carryless multipliers m (bit t of m (x) i).
    State: the last D-1 digits of i and the carries. cond(o, c) tests the bits at position t; failure = dead (None)."""
    D = max(x.bit_length() for x in ords + cls)
    ob = [[(k >> j) & 1 for j in range(D)] for k in ords]
    cb = [[(m >> j) & 1 for j in range(D)] for m in cls]
    def step(q, b):
        if q is None:
            return None
        win, carries = q
        bits = (b,) + win                         # bits[j] = digit t - j of i
        o, new = [], []
        for kb, cr in zip(ob, carries):
            s = cr + sum(kb[j] * bits[j] for j in range(D))
            o.append(s % 2)
            new.append(s // 2)
        c = []
        for mb in cb:
            v = 0
            for j in range(D):
                v ^= mb[j] & bits[j]
            c.append(v)
        return (bits[:D - 1], tuple(new)) if cond(o, c) else None
    return ((0,) * (D - 1), (0,) * len(ords)), step


def avoid_dfa(forbidden, L):
    """Digit strings (padded with zeros on both sides) with none of the given factors of length <= L."""
    def step(q, b):
        if q is None:
            return None
        w = (b,) + q
        return None if any(w[:len(f)] == f for f in forbidden) else w[:L - 1]
    return (0,) * (L - 1), step


def accepts(dfa, q):
    """i is accepted iff zero padding brings the state back to the start (all digits checked, carries 0)."""
    start, step = dfa
    seen = set()
    while q is not None and q not in seen:
        if q == start:
            return True
        seen.add(q)
        q = step(q, 0)
    return False


def member(dfa, i):
    q = dfa[0]
    while i:
        q = dfa[1](q, i & 1)
        i >>= 1
    return accepts(dfa, q)


def included(X, Y):
    """True if every i accepted by X is accepted by Y (breadth-first search of the reachable product states);
    otherwise a witness i of least bit length."""
    start = (X[0], Y[0])
    parent = {start: None}
    queue = [start]
    for p in queue:
        if accepts(X, p[0]) and not accepts(Y, p[1]):
            bits = []
            while parent[p] is not None:
                p, b = parent[p]
                bits.append(b)
            return sum(b << j for j, b in enumerate(reversed(bits)))
        for b in (0, 1):
            nx = X[1](p[0], b)
            if nx is not None and (nx, Y[1](p[1], b)) not in parent:
                parent[(nx, Y[1](p[1], b))] = (p, b)
                queue.append((nx, Y[1](p[1], b)))
    return True


S = lambda k, m: gen_dfa([k], [m], lambda o, c: o[0] == c[0])               # {i : k*i = m (x) i}
X = lambda a, b, c: gen_dfa([a, b, c], [], lambda o, _: o[0] ^ o[1] == o[2])  # {i : a*i XOR b*i = c*i}
PAIRS = avoid_dfa([(1, 1, 1), (0, 1, 0), (1, 0, 1)], 3)                     # A048719: runs "11" separated by >= 2 zeros
X767_Y5 = gen_dfa([2, 5, 3, 4, 1, 5], [], lambda o, _: o[0] ^ o[1] == o[2] and o[3] ^ o[4] == o[5])

DFA = {'A115803': S(11, 31), 'A115805': S(13, 29), 'A115807': S(15, 27), 'A115809': S(17, 49), 'A115801': S(9, 25),
       'A115823': X(8, 13, 21), 'A115874': S(19, 55), 'A115876': S(41, 105), 'A115767': X(2, 5, 3),
       'A048719': PAIRS}

# 1. each automaton reproduces the entry's data, and agrees with the definition by brute force
for a, d in DFA.items():
    if a in DATA:
        assert [i for i in range(max(DATA[a]) + 1) if member(d, i)] == DATA[a], a
for (k, m) in [(11, 31), (13, 29), (15, 27), (17, 49), (9, 25), (19, 55), (41, 105), (19, 23), (21, 29), (21, 61)]:
    assert all(member(S(k, m), i) == (k * i == clmul(m, i)) for i in range(1 << 13))
for (a, b, c) in [(8, 13, 21), (2, 5, 3), (4, 1, 5)]:
    assert all(member(X(a, b, c), i) == ((a * i) ^ (b * i) == c * i) for i in range(1 << 13))
runs_ok = lambda n: all(len(r) == 2 for r in bin(n)[2:].split('0') if r) and '101' not in bin(n)
assert all(member(PAIRS, n) == runs_ok(n) for n in range(1 << 13))
assert [i for i in range(max(DATA['A115768']) + 1)
        if (2 * i) ^ (5 * i) == 3 * i and (4 * i) ^ i != 5 * i] == DATA['A115768']

# 2. the conjectured inclusions
assert included(S(13, 29), S(11, 31)) is True      # A115805 in A115803
assert included(S(13, 29), X(8, 13, 21)) is True   # A115805 in A115823
assert included(S(15, 27), PAIRS) is True          # A115807 in A048719
assert included(S(17, 49), S(9, 25)) is True       # A115809 in A115801
assert included(S(41, 105), S(19, 55)) is True     # A115876 in A115874
assert included(S(13, 29), S(19, 23)) is True      # A391854: A115805 with m = 23
assert included(S(15, 23), S(21, 29)) is True      # A391856: A115774 with m = 29
assert included(S(17, 49), S(21, 61)) is True      # A391856: A115809 with m = 61
# A115768 = A115767 minus A048719: A048719 lies in both A115767 and {4i XOR i = 5i},
# and A115767 intersected with {4i XOR i = 5i} lies in A048719
assert included(PAIRS, X(2, 5, 3)) is True and included(PAIRS, X(4, 1, 5)) is True
assert included(X767_Y5, PAIRS) is True
# 3. the search does find counterexamples when there are some (sanity checks)
assert included(S(11, 31), S(13, 29)) == 15 and included(X(8, 13, 21), S(13, 29)) == 5
assert included(PAIRS, S(15, 27)) == 99            # 99 is in A048719 but not in A115807, as the entry notes
# 4. open-math-agents' theorems for A115770 and A115801 (not ours), for comparison
assert included(S(7, 11), S(5, 13)) is True and included(S(5, 13), S(7, 11)) is True
assert included(S(9, 25), S(15, 19)) is True and included(S(15, 19), S(9, 25)) is True
print('all checks passed')
