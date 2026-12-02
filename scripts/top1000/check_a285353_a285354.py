# A285353 / A285354: positions of 0 / 1 in A285351, where A285351(n) = 2n + 1 - A285346(n).
# Structure: w = A285345 is the fixed point (start 1) of s: 0->10, 1->1100. Each image is balanced and has even
# length, so blocks s(w_i) start at odd positions and the prefix before block i has exactly half 0's. Reading off
# where the 0's of each block sit gives A285351 = tau(w) with tau: 0 -> 1, 1 -> 01 (block 10 gives b = 1; block 1100
# gives b = 0, 1).  So A285351 is a decorated fixed point and the Kimberling bounds reduce to the discrepancy
# machinery (here the second eigenvalue is 0, so the analysis is exact).
import sys
import mpmath as mp
sys.path.insert(0, '/home/claude/run/scripts')
from kimberling_batch import data, word, analyse
s = {'0': '10', '1': '1100'}; deco = {'0': '1', '1': '01'}
w = word(s, '1', {'0': '0', '1': '1'}, 1 << 20)
assert [int(c) for c in w[:len(data('A285345'))]] == data('A285345')
y = word(s, '1', deco, 1 << 20)
assert [int(c) for c in y[:len(data('A285351'))]] == data('A285351')
# A285351 from its definition, as an independent check
p0 = [i + 1 for i, c in enumerate(w) if c == '0']
b = [2 * n + 1 - p0[n - 1] for n in range(1, 200001)]
assert ''.join(map(str, b)) == y[:200000]
for t, a, r, L, U in (('0', 'A285353', mp.mpf(3), 2, 3), ('1', 'A285354', mp.mpf(3) / 2, mp.mpf(-1) / 2, mp.mpf(1) / 2)):
    pos = [i + 1 for i, c in enumerate(y) if c == t]
    assert pos[:len(data(a))] == data(a)
    A = analyse(s, '1', deco, t, r)
    lo, hi = A['enc']
    vals = sorted({n * r - p for n, p in enumerate(pos, 1)})
    print(a, 'lambda', A['lam'], 'range of n*r - a(n):', (mp.nstr(lo, 12), mp.nstr(hi, 12)), 'claimed', (L, U), 'observed values', [mp.nstr(v, 4) for v in vals][:6])
