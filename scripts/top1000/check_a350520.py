"""A350520 (bonus, rank 1908): number of distinct f(f(x)) over monic degree-m f in F_2[x].
Proved: a(m) = 2^m for odd m >= 3 (f o f determines f), and a(2n) <= 4^n - 2^(n-1) for n >= 1
(the 2^n polynomials with f(x+1) = f(x) + 1 collide in pairs {f, f+1}).
Checked here: for m <= 12 these pairs are the only collisions, so a(2n) = 4^n - 2^(n-1) for 2n <= 12."""
def pmul(a, b):                    # F_2[x] as Python ints (bit i = coefficient of x^i)
    r = 0
    while b:
        if b & 1: r ^= a
        a <<= 1; b >>= 1
    return r
def comp(f, g):                    # f(g(x)) by Horner
    r = 0
    for i in range(f.bit_length() - 1, -1, -1):
        r = pmul(r, g)
        if (f >> i) & 1: r ^= 1
    return r
def recover_odd(P, m):             # reconstruct f from P = f o f for odd m >= 3 (proof's algorithm)
    a = {m: 1}
    def f_of(a): return sum(1 << i for i, c in a.items() if c)
    for j in range(1, m + 1):      # determine a_{m-j}: try both values, keep the one matching coeff m^2 - j
        for c in (0, 1):
            trial = dict(a); trial[m - j] = c
            for i in range(m - j): trial.setdefault(i, 0)
            fpow = 1; Fx = f_of(trial)
            for _ in range(m): fpow = pmul(fpow, Fx)
            val = (fpow >> (m*m - j)) & 1
            if j == m: val ^= trial[m-1]          # extra term a_{m-1} f^{m-1} at degree m^2 - m
            if val == (P >> (m*m - j)) & 1: a[m - j] = c; break
    return f_of(a)
t = open('/home/claude/data/oeisdata/seq/A350/A350520.seq').read()
data = [int(v) for v in ''.join(l[11:].strip() for l in t.splitlines() if l[:2] in ('%S','%T','%U')).split(',') if v]
from collections import defaultdict
for m in range(1, 13):
    img = defaultdict(list)
    for low in range(1 << m):
        f = (1 << m) | low
        img[comp(f, f)].append(f)
    assert len(img) == data[m]
    S = [f for f in range((1 << m), 1 << (m+1)) if comp(f, 0b11) ^ f == 1]     # f(x+1) + f(x) = 1
    coll = [v for v in img.values() if len(v) > 1]
    if m % 2 == 1 and m >= 3:
        assert not coll and not S and len(img) == 2**m
        for f in list(img.values())[:64]: assert recover_odd(comp(f[0], f[0]), m) == f[0]
    if m % 2 == 0:
        n = m // 2
        assert len(S) == 2**n and sorted(sorted(v) for v in coll) == sorted([f, f ^ 1] for f in S if f & 1 == 0)
        assert len(img) == 4**n - 2**(n-1)
    print(m, 'a(m) =', len(img), 'OEIS', data[m], ' collisions = pairs {f,f+1} with f(x+1)=f(x)+1:', len(coll))
print('all checks passed')
