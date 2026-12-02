# A284366: positions of 1 in the fixed point x of 0 -> 1, 1 -> 101010.  Kimberling: -1 < n*s - a(n) < 2, s = (-1+sqrt(21))/2.
# The upper bound fails: certified witness extracted from the exact prefix-extremum recursion.
import mpmath as mp
mp.mp.dps = 60
s_ = {'0': '1', '1': '101010'}; t = '1'; start = '1'
sv = (-1 + mp.sqrt(21)) / 2
D = lambda w: len(w) / sv - w.count(t)
E = {c: D(c) for c in s_}
lam = sum(E[x] for x in s_['1']) / E['1']
K = 20
Mn = [{c: (E[c] if c == t else mp.inf) for c in s_}]; ch = [None]
for k in range(1, K + 1):
    sc = lam ** (k - 1); nm = {}; cc = {}
    for c in s_:
        acc = mp.mpf(0); best = mp.inf; bj = None
        for j, x in enumerate(s_[c]):
            v = acc + Mn[k - 1][x]
            if v < best: best = v; bj = j
            acc += sc * E[x]
        nm[c] = best; cc[c] = bj
    Mn.append(nm); ch.append(cc)
ln = [{c: 1 for c in s_}]; tc = [{c: (1 if c == t else 0) for c in s_}]
for k in range(1, K + 1):
    ln.append({c: sum(ln[k - 1][x] for x in s_[c]) for c in s_}); tc.append({c: sum(tc[k - 1][x] for x in s_[c]) for c in s_})
for k in range(1, K + 1):
    if -sv * Mn[k][start] > 2:
        L = 0; Z = 0; c = start
        for lev in range(k, 0, -1):
            j = ch[lev][c]
            for x in s_[c][:j]:
                L += ln[lev - 1][x]; Z += tc[lev - 1][x]
            c = s_[c][j]
        assert c == t
        n, a_n = Z + 1, L + 1
        break
print('first level', k, ': witness n =', n, ', a(n) =', a_n, ', n*s - a(n) =', mp.nstr(n * sv - a_n, 20))
# exact: n*(-1+sqrt21)/2 - a_n > 2  <=>  n*sqrt21 > 2*a_n + 4 + n  <=> 21 n^2 > (2 a_n + 4 + n)^2
assert 21 * n * n > (2 * a_n + 4 + n) ** 2
def letter_and_count(pos, k):
    c = start; cnt = 0
    for lev in range(k, 0, -1):
        for x in s_[c]:
            if pos > ln[lev - 1][x]: pos -= ln[lev - 1][x]; cnt += tc[lev - 1][x]
            else: c = x; break
    return c, cnt + (1 if c == t else 0)
c, cnt = letter_and_count(a_n, k)
assert c == t and cnt == n
print('certified: 21 n^2 > (2 a(n) + 4 + n)^2, and x[a(n)] = 1 is the n-th 1')
