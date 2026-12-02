"""A333603: directed Hamiltonian walks from NW to SW corner of a 7 x (2n+1) grid.
Exact plug (broken-profile) DP over columns; the column-boundary states give a finite transfer matrix,
so the sequence satisfies a linear recurrence of order <= #states; Berlekamp-Massey on enough terms gives
the minimal recurrence exactly, which is compared with Mathar's conjectured order-18 recurrence."""
from fractions import Fraction
import sys
R = 7
def match(st, pos):
    """index of the bracket matching st[pos] (1 = '(', 2 = ')'), frontier order = st list order"""
    depth = 0
    if st[pos] == 1:
        for i in range(pos, len(st)):
            if st[i] == 1: depth += 1
            elif st[i] == 2:
                depth -= 1
                if depth == 0: return i
    else:
        for i in range(pos, -1, -1):
            if st[i] == 2: depth += 1
            elif st[i] == 1:
                depth -= 1
                if depth == 0: return i
    raise ValueError
def process_column(states, c, final):
    """states: dict frontier tuple(len R) -> count, at the start of column c (no down plug).
    Returns dict of states at the end of the column (or completion count if final)."""
    done = 0
    cur = {}
    for s, v in states.items():
        cur[(s, 0)] = cur.get((s, 0), 0) + v
    for r in range(R):
        nxt = {}
        last_cell = final and r == R - 1
        endpoint = (c == 0 and (r == 0 or r == R - 1))
        for (s, down), v in cur.items():
            # frontier order: s[0..r-1], down, s[r..R-1]
            order = list(s[:r]) + [down] + list(s[r:])
            iu, il = r, r + 1           # indices of U (down) and L (s[r]) in order
            U, L = order[iu], order[il]
            outs = []                   # list of (new_order_without_U_L, Rlabel, Dlabel)
            def emit(o, Rl, Dl):
                if r == R - 1 and Dl: return
                if final and Rl: return
                outs.append((o, Rl, Dl))
            base = order[:iu] + order[il + 1:]      # remove U and L; new R_, D_ inserted at index r
            if U == 0 and L == 0:
                if endpoint:
                    emit(base, 3, 0); emit(base, 0, 3)
                else:
                    emit(base, 1, 2)
            elif U == 0 or L == 0:
                x, ix = (L, il) if U == 0 else (U, iu)
                if endpoint:
                    if x == 3:
                        if last_cell and all(t == 0 for t in base): done += v
                        continue
                    j = match(order, ix); o = order[:]; o[j] = 3
                    o2 = o[:iu] + o[il + 1:]
                    emit(o2, 0, 0)
                else:
                    emit(base, x, 0); emit(base, 0, x)
            else:
                if endpoint: continue
                o = order[:]
                if U == 1 and L == 1:
                    j = match(order, il); o[j] = 1
                elif U == 2 and L == 2:
                    j = match(order, iu); o[j] = 2
                elif U == 1 and L == 2:
                    continue                                # would close a loop
                elif U == 2 and L == 1:
                    pass
                elif U == 3 and L == 3:
                    if last_cell and all(t == 0 for t in base): done += v
                    continue
                else:                                       # one is 3, other is bracket
                    ib = il if U == 3 else iu
                    j = match(order, ib); o[j] = 3
                o2 = o[:iu] + o[il + 1:]
                emit(o2, 0, 0)
            for o2, Rl, Dl in outs:
                new = o2[:r] + [Rl, Dl] + o2[r:]
                s2 = tuple(new[:r + 1] + new[r + 2:]); d2 = new[r + 1]
                key = (s2, d2)
                nxt[key] = nxt.get(key, 0) + v
        cur = nxt
    if final: return done
    out = {}
    for (s, d), v in cur.items():
        assert d == 0
        out[s] = out.get(s, 0) + v
    return out
def berlekamp_massey(seq):
    seq = [Fraction(x) for x in seq]
    C, B = [Fraction(1)], [Fraction(1)]; L, m, b = 0, 1, Fraction(1)
    for n in range(len(seq)):
        d = seq[n] + sum(C[i] * seq[n - i] for i in range(1, L + 1))
        if d == 0: m += 1; continue
        T = C[:]; coef = d / b
        C = C + [Fraction(0)] * (len(B) + m - len(C))
        for i in range(len(B)): C[i + m] -= coef * B[i]
        if 2 * L <= n: L, B, b, m = n + 1 - L, T, d, 1
        else: m += 1
    return L, C[:L + 1]
NCOL = int(sys.argv[1]) if len(sys.argv) > 1 else 401
states = {tuple([0] * R): 1}
a = []; seen = set()
for c in range(NCOL):
    if c % 2 == 0:                                  # 2n+1 = c+1 columns
        seen |= set(states)                         # states at even column boundaries (transfer-matrix basis)
        a.append(process_column(states, c, True))
    states = process_column(states, c, False)
print("a(0..9) =", a[:10])
data = [1, 32, 1584, 88418, 4999752, 283163450, 16039767268, 908585449166]
assert a[:len(data)] == data
S = len(seen)
print("column-boundary states reached (at even column boundaries):", S, "; terms computed:", len(a))
L, C = berlekamp_massey(a)
assert len(a) >= 2 * S + 10, "need more terms"
print("minimal recurrence order: %d (exact: a(n) = u^T M^n v with M of size %d, and %d >= 2*%d terms were used)" % (L, S, len(a), S))
# Mathar's conjecture: a(n) = 85a(n-1) - 1932a(n-2) + ... + 144a(n-18)
coef = [85, -1932, 20403, -116734, 386724, -815141, 1251439, -1690670, 2681994, -4008954, 3390877,
        -1036420, -178842, 92790, 17732, -5972, 1728, 144]
bad = [n for n in range(18, len(a)) if a[n] != sum(coef[i] * a[n - 1 - i] for i in range(18))]
print("Mathar's recurrence fails at n =", bad[:10], "(of", len(a) - 18, "checks)")
mathar_poly = [1] + [-x for x in coef]
assert L == 18 and [int(x) for x in C] == mathar_poly
print("BM minimal polynomial = Mathar's polynomial: the conjectured recurrence holds for all n >= 18")
