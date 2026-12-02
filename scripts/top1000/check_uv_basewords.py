# Kimberling's u/v conjectures stated in the base-word entries A284386 and A284368 (fixed points of 0->1, 1->1101 and
# 0->1, 1->1011): u(n), v(n) = positions of the n-th 0 and n-th 1 (the entries' wording "# 0's <= n" must be read
# this way; literally n*r - #{0's in the first n letters} grows linearly).  Exact ranges via kimberling_batch/sharp.
import sys
import mpmath as mp, sympy as sp
sys.path.insert(0, '/home/claude/run/scripts')
from kimberling_batch import word, data, analyse
from kimberling_limits import perron_freq
from kimberling_sharp import prove_case
mp.mp.dps = 60
CASES = {'A284386': ({'0': '1', '1': '1101'}, [('0', 'r', 0, 2), ('1', 's', -1, 1)]),
         'A284368': ({'0': '1', '1': '1011'}, [('0', 'r', 1, 3), ('1', 's', -1, 1)])}
for a, (s, parts) in CASES.items():
    deco = {'0': '0', '1': '1'}
    w = word(s, '1', deco, 1 << 20)
    assert [int(c) for c in w[:len(data(a))]] == data(a)
    for t, nm, L, U in parts:
        prim, f, _ = perron_freq(s, deco, t); r = sp.radsimp(1 / f); rv = mp.mpf(str(sp.N(r, 70)))
        A = analyse(s, '1', deco, t, rv); lo, hi = A['enc']
        msg = ''
        if not (lo > L + mp.mpf(10) ** -20 and hi < U - mp.mpf(10) ** -20):
            R, msg = prove_case(s, '1', deco, t, r)
        pos = [i + 1 for i, c in enumerate(w) if c == t]
        obs = [n * float(rv) - p for n, p in enumerate(pos, 1)]
        print(a, f'{nm} = 1/f_{t} =', r, float(r), 'claimed', (L, U), 'enclosure', (mp.nstr(lo, 10), mp.nstr(hi, 10)),
              'observed', (round(min(obs), 6), round(max(obs), 6)), msg, 'primitive', prim)
