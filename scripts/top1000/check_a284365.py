# A284365: positions of 0 in the fixed point x of s: 0 -> 1, 1 -> 101010 (A284364).
# Kimberling's conjecture: -2 < n*r - a(n) < 2 with r = (9+sqrt(21))/6.  The upper bound is FALSE:
# the exact prefix-extremum recursion finds prefixes with n*r - a(n) > 2; we extract an explicit witness
# (n, a(n)) and certify n*r - a(n) > 2 by exact integer arithmetic.
import mpmath as mp
mp.mp.dps = 60
s = {'0': '1', '1': '101010'}; t = '0'; start = '1'
r = (9 + mp.sqrt(21)) / 6
D = lambda w: len(w) / r - w.count(t)
E = {c: D(c) for c in s}
lam = sum(E[x] for x in s['1']) / E['1']
def solve(K):
    # Mn[k][c] = min over prefixes of s^k(c) ending in t of D; keep argmin choices
    Mn = [{c: (E[c] if c == t else mp.inf) for c in s}]
    ch = [None]
    for k in range(1, K + 1):
        sc = lam ** (k - 1); nm = {}; cc = {}
        for c in s:
            acc = mp.mpf(0); best = mp.inf; bj = None
            for j, x in enumerate(s[c]):
                v = acc + Mn[k - 1][x]
                if v < best: best = v; bj = j
                acc += sc * E[x]
            nm[c] = best; cc[c] = bj
        Mn.append(nm); ch.append(cc)
    return Mn, ch
K = 16
Mn, ch = solve(K)
# lengths and t-counts of s^k(c)
ln = [{c: 1 for c in s}]; zc = [{c: (1 if c == t else 0) for c in s}]
for k in range(1, K + 1):
    ln.append({c: sum(ln[k - 1][x] for x in s[c]) for c in s}); zc.append({c: sum(zc[k - 1][x] for x in s[c]) for c in s})
best = None
for k in range(1, K + 1):
    v = -r * Mn[k][start]
    if v > 2:
        # reconstruct the prefix of s^k(start) attaining the minimum
        L = 0; Z = 0; c = start
        for lev in range(k, 0, -1):
            j = ch[lev][c]
            for x in s[c][:j]:
                L += ln[lev - 1][x]; Z += zc[lev - 1][x]
            c = s[c][j]
        assert c == t
        L += 1; Z += 1
        best = (k, Z, L); break
k, n, a_n = best
print('first level with sup > 2:', k, ';  witness n =', n, ', a(n) =', a_n)
# exact certification: n*(9+sqrt(21))/6 - a_n > 2  <=>  n*sqrt(21) > 6*a_n + 12 - 9n
rhs = 6 * a_n + 12 - 9 * n
assert rhs > 0 and 21 * n * n > rhs * rhs
print('n*r - a(n) =', mp.nstr(n * r - a_n, 20), '> 2  (certified: 21 n^2 > (6 a(n) + 12 - 9 n)^2)')
# independent check: the letter at position a_n is 0 and there are exactly n zeros up to it,
# by generating the relevant prefix of x through the morphism (lengths are exact)
def letter_and_count(pos, k):
    # return (letter at position pos (1-based) of s^k(start), number of t's in positions 1..pos)
    c = start; cnt = 0
    for lev in range(k, 0, -1):
        for x in s[c]:
            if pos > ln[lev - 1][x]:
                pos -= ln[lev - 1][x]; cnt += zc[lev - 1][x]
            else:
                c = x; break
    return c, cnt + (1 if c == t else 0)
c, cnt = letter_and_count(a_n, k)
assert c == t and cnt == n
print('independent position check: x[a(n)] = 0 and #zeros in x[1..a(n)] =', cnt)
print('sup over all n (exact recursion, level 120):', mp.nstr(-r * solve(120)[0][120][start], 20))
