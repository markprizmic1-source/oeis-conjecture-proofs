# A285972: {10->1}-transform of Thue-Morse; Mathar's conjecture a(n) = A285960(n-1) (A285960 = {01->1}-transform).
# A308187: fixed point of a->aab, b->b; Irvine's conjecture: it is the characteristic function of A055938.
import sys
sys.path.insert(0, '/home/claude/run/scripts')
from kimberling_batch import data
x = ''.join(str(bin(i).count('1') % 2) for i in range(1 << 20))
# 01 and 10 have no border, so the left-to-right replacement replaces every occurrence:
y01 = x.replace('01', '1'); y10 = x.replace('10', '1')
# run description: {01->1} deletes the last 0 of every 0-run (each is followed by 1); {10->1} deletes the first 0
# of every 0-run that is preceded by 1, i.e. every 0-run except the initial one (x starts 0 1 1 ...).
import re
runs = re.findall(r'0+|1+', x)
z01 = ''.join(r if r[0] == '1' else r[:-1] for r in runs[:-1])
z10 = ''.join(r if (r[0] == '1' or i == 0) else r[1:] for i, r in enumerate(runs[:-1]))
assert y01.startswith(z01) and y10.startswith(z10)
assert z10 == '0' + z01, 'shift identity'
assert [int(c) for c in y10[:len(data('A285972'))]] == data('A285972')
assert [int(c) for c in y01[:len(data('A285960'))]] == data('A285960')
print('A285972 = 0 followed by A285960: verified on', len(z01), 'letters')
# A308187
w = 'a'
while len(w) < 1 << 20: w = ''.join({'a': 'aab', 'b': 'b'}[c] for c in w)
assert [0 if c == 'a' else 1 for c in w[:len(data('A308187'))]] == data('A308187')
s2 = lambda m: bin(m).count('1')
A005187 = sorted(2 * m - s2(m) for m in range(1 << 18))
apos = [i for i, c in enumerate(w[:A005187[-1] + 1]) if c == 'a']
assert apos == A005187, 'a-positions (0-indexed) = A005187'
bpos = [i for i, c in enumerate(w) if c == 'b']
assert bpos[:len(data('A055938'))] == data('A055938')
# W_k = W_{k-1} W_{k-1} b and |W_k| = 2^(k+1) - 1
W = ['a']
for k in range(1, 15):
    W.append(W[-1] + W[-1] + 'b'); assert len(W[-1]) == 2 ** (k + 1) - 1 and w.startswith(W[-1])
print('A308187: a(n) = 1 iff n-1 is in A055938 (0-indexed positions of b); verified to', len(apos), 'a-positions')
