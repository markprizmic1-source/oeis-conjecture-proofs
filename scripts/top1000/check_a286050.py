# A286050 / A286051: positions of 0 / 1 in y = {110->1}-transform of the Thue-Morse word x = A010060.
# Claim (Kimberling's conjecture): 2n - a(n) is in {0,1}, i.e. y is a concatenation of the 2-blocks 01, 10.
# Proof (see note): x = sigma(x) is a concatenation of aligned blocks 01, 10; an occurrence of 110 cannot start
# at a block boundary (11 is not a block), so it is 0[1 10]: the second letter of a block 01 followed by a block 10.
# Replacing 110 by 1 turns the block pair (01)(10) into the single block (01); all other blocks are unchanged.
# Hence y is again a concatenation of aligned blocks 01, 10, so its n-th 0 and n-th 1 both lie in positions 2n-1, 2n.
import sys
sys.path.insert(0, '/home/claude/run/scripts')
from kimberling_batch import data
x = ''.join(str(bin(i).count('1') % 2) for i in range(1 << 21))
y = x.replace('110', '1')
assert [int(c) for c in y[:len(data('A286049'))]] == data('A286049')
blocks = [x[i:i + 2] for i in range(0, len(x), 2)]
assert set(blocks) <= {'01', '10'}
# block-level construction: (01)(10) -> (01)
out = []; i = 0
while i < len(blocks):
    if blocks[i] == '01' and i + 1 < len(blocks) and blocks[i + 1] == '10': out.append('01'); i += 2
    else: out.append(blocks[i]); i += 1
yb = ''.join(out)
assert yb[:len(y) - 4] == y[:len(y) - 4], 'block description differs'
for t, a in (('0', 'A286050'), ('1', 'A286051')):
    pos = [i + 1 for i, c in enumerate(y) if c == t]
    assert pos[:len(data(a))] == data(a)
    assert all(2 * n - p in (0, 1) for n, p in enumerate(pos, 1))
    print(a, 'ok: data match; 2n - a(n) in {0,1} for n <=', len(pos))
