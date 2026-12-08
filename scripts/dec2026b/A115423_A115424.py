#!/usr/bin/env python3
"""A115423 and A115424: the XOR identities listed in their formula sections hold (as set equalities),
by the finite-automaton method of carryless_automata.py. Write-up: notes/dec2026b/A115423_A115424.md."""

A115423 = [1, 2, 4, 8, 16, 32, 33, 64, 65, 66, 128, 129, 130, 132, 256, 257, 258, 260, 264, 512]
A115424 = [1, 2, 4, 8, 16, 32, 64, 65, 128, 129, 130, 256, 257, 258, 260, 512, 513, 514, 516, 520]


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


X = lambda a, b, c: gen_dfa([a, b, c], [], lambda o, _: o[0] ^ o[1] == o[2])  # {i : a*i XOR b*i = c*i}

B23, B24 = X(1, 30, 31), X(1, 62, 63)
assert [i for i in range(1, 513) if member(B23, i)] == A115423
assert [i for i in range(1, 521) if member(B24, i)] == A115424
for t in [(3, 21, 22), (5, 19, 22), (6, 19, 21)]:
    assert all(member(X(*t), i) == ((t[0] * i) ^ (t[1] * i) == t[2] * i) for i in range(1 << 12))
    assert included(B23, X(*t)) is True and included(X(*t), B23) is True
for t in [(3, 41, 42), (5, 35, 38), (6, 35, 37), (7, 35, 36)]:
    assert all(member(X(*t), i) == ((t[0] * i) ^ (t[1] * i) == t[2] * i) for i in range(1 << 12))
    assert included(B24, X(*t)) is True and included(X(*t), B24) is True
print('all checks passed')
