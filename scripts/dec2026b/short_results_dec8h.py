#!/usr/bin/env python3
"""A296205 (with A296204, A307370) and A115772 (with A178891, A115774): two disproofs and an
automaton proof. Write-up: notes/dec2026b/short_results_dec8h.md. Runs in a few seconds."""
from itertools import combinations
from math import gcd, prod

from sympy import divisors, factorint, isprime, primerange

# ---------------- A296205 ----------------
A296205 = [1, 6, 10, 12, 14, 15, 18, 20, 21, 22, 26, 28, 33, 34, 35, 36, 38, 39, 44, 45, 46, 50, 51, 52, 55, 57,
           58, 62, 63, 65, 68, 69, 74, 75, 76, 77, 82, 85, 86, 87, 91, 92, 93, 94, 95, 98, 99, 100, 106, 111, 115,
           116, 117, 118, 119, 122, 123, 124, 129, 133, 134, 141, 142, 143, 145, 146, 147, 148, 153, 155, 158, 159,
           161]
A296204 = [1, 36, 100, 144, 196, 225, 324, 400, 441, 484, 676, 784, 1089, 1156, 1225, 1296, 1444, 1521, 1936, 2025,
           2116, 2500, 2601, 2704, 3025, 3249, 3364, 3844, 3969, 4225, 4624, 4761, 5476, 5625, 5776, 5929, 6724, 7225,
           7396, 7569, 8281, 8464, 8649, 8836, 9025, 9604, 9801, 10000, 11236, 12321, 13225, 13456, 13689, 13924,
           14161]

def A295666(n):
    """Product of gcd(d, n/d) over the divisors d of n for which that gcd is prime."""
    out = 1
    for d in divisors(n):
        g = gcd(d, n // d)
        if isprime(g):
            out *= g
    return out

def A295666_formula(n):
    """The same product from the exponents: p contributes p^(c(e) * 2^(w-1)),
    with c(1) = 0, c(2) = 1, c(e) = 2 for e >= 3 (number of f with min(f, e-f) = 1)."""
    f = factorint(n)
    w = len(f)
    c = lambda e: 0 if e == 1 else (1 if e == 2 else 2)
    return prod(p ** (c(e) * 2 ** (w - 1)) for p, e in f.items()) if w else 1

def is_term(k):            # the characterization proved in the note
    f = factorint(k)
    w = len(f)
    if w == 0:
        return True
    if w == 2:
        return max(f.values()) <= 2
    return w >= 3 and all(e == 2 ** (w - 1) for e in f.values())

wiseman = lambda k: k == 1 or (len(factorint(k)) == 2 and max(factorint(k).values()) <= 2)

assert [k for k in range(1, 162) if A295666(k * k) == k * k] == A296205
assert [n for n in range(1, 14162) if A295666(n) == n] == A296204
assert all(A295666(n) == A295666_formula(n) for n in range(1, 20001))
assert all((A295666(k * k) == k * k) == is_term(k) == wiseman(k) for k in range(1, 20001))
# the fixed points of A295666 are exactly the squares of the terms of A296205
assert all((A295666_formula(n) == n) == (int(n ** 0.5) ** 2 == n and is_term(int(n ** 0.5))) for n in range(1, 200001))
# the counterexamples: (p q r)^4, and (p q r s)^8
for k in (30 ** 4, 42 ** 4, 66 ** 4, 70 ** 4, 210 ** 8):
    assert A295666(k * k) == k * k and not wiseman(k)
assert min(prod(c) ** 4 for c in combinations(primerange(2, 50), 3)) == 810000
# 810000 = 2^4 3^4 5^4: its Heinz partition 1^4 2^4 3^4 has three distinct parts (A307370's comment fails)
assert factorint(810000) == {2: 4, 3: 4, 5: 4}

# ---------------- A115772 ----------------
A115772 = [0, 5, 10, 15, 20, 21, 30, 31, 40, 42, 45, 47, 60, 61, 62, 63, 80, 84, 85, 90, 94, 95, 120, 122, 124, 125,
           126, 127, 160, 165, 168, 170, 173, 175, 180, 181, 188, 189, 190, 191, 240, 244, 245, 248, 250, 252, 253,
           254, 255, 320, 330, 336, 340, 341, 346, 350, 351]

def clmul(a, b):
    """Carryless (GF(2)[X]) product, A048720."""
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r

term = lambda i: 13 * i == clmul(21, i)
assert [i for i in range(352) if term(i)] == A115772
# Detlefs: "the set of all n that can be expressed as x OR 4x"
or4 = {x | (4 * x) for x in range(1 << 16)}
first_bad = min(n for n in or4 if not term(n))
assert first_bad == 325 and 65 | 260 == 325 and 13 * 325 == 4225 and clmul(21, 325) == 4097
# A178891(n) = n OR 4n is not a rearrangement of A115772: it takes the value 325 at n = 65,
# and it repeats values, e.g. A178891(17) = A178891(21) = 85
assert (65 | 260) == 325 and (17 | 68) == (21 | 84) == 85
assert all(i in or4 for i in range(1 << 16) if term(i))

# ---- automata on binary digits, read from the least significant end ----
def carry_dfa(k, m):
    """DFA for {i : k*i == clmul(m, i)}. State: the last D-1 digits of i and the carry of k*i.
    A digit is rejected as soon as bit t of k*i and of clmul(m, i) differ."""
    D = max(k.bit_length(), m.bit_length())
    kb = [(k >> j) & 1 for j in range(D)]
    mb = [(m >> j) & 1 for j in range(D)]
    def step(q, b):
        if q is None:
            return None
        win, carry = q
        bits = (b,) + win                        # bits[j] = digit t - j
        s = carry + sum(kb[j] * bits[j] for j in range(D))
        c = 0
        for j in range(D):
            c ^= mb[j] & bits[j]
        if s % 2 != c:
            return None
        return (bits[:D - 1], s // 2)
    return ((0,) * (D - 1), 0), step

def or4_dfa():
    """DFA for {x OR 4x}: n is of this form iff every 1 of n at position b has a 1 at b - 2 or b + 2
    (take x = the 1's of n whose position + 2 is also a 1). State: the last four digits."""
    def step(q, b):
        if q is None or (q[1] == 1 and q[3] == 0 and b == 0):
            return None
        return (b, q[0], q[1], q[2])
    return (0, 0, 0, 0), step

def accepts(dfa, q):
    """Accept iff appending zeros leads back to the start state (all digits checked, carry 0)."""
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
    """True if every i accepted by X is accepted by Y; otherwise the least-length witness."""
    start = (X[0], Y[0])
    parent = {start: None}
    queue = [start]
    for p in queue:
        qx, qy = p
        if accepts(X, qx) and not accepts(Y, qy):
            bits = []
            while parent[p] is not None:
                p, b = parent[p]
                bits.append(b)
            return sum(b << j for j, b in enumerate(reversed(bits)))
        for b in (0, 1):
            nx = X[1](qx, b)
            if nx is not None and (nx, Y[1](qy, b)) not in parent:
                parent[(nx, Y[1](qy, b))] = (p, b)
                queue.append((nx, Y[1](qy, b)))
    return True

T13, T15, OR4 = carry_dfa(13, 21), carry_dfa(15, 23), or4_dfa()
assert all(member(T13, i) == term(i) for i in range(1 << 14))
assert all(member(T15, i) == (15 * i == clmul(23, i)) for i in range(1 << 14))
assert all(member(OR4, i) == (i in or4) for i in range(1 << 14))
assert included(T13, OR4) is True       # every term of A115772 is x OR 4x
assert included(T15, T13) is True       # A115774 is a subset of A115772
assert included(OR4, T13) == 325        # Detlefs's converse fails, first at 325
print('all checks passed')
