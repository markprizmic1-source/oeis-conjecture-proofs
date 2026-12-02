"""A232820 (bonus, rank 1223): Im of S(n) = Sum_{1<=a,b<=n} (a+bi)^n.  Conjecture a(4n)=0.
The square is invariant under z -> i*conj(z), so S(n) = i^n * conj(S(n)); this gives
Im S(n)=0 for 4|n, Re S(n)=0 for n==2 (mod 4) (A232819), Im = Re for n==1 and Im = -Re for n==3 (mod 4)."""
def S(n):
    re = im = 0
    for a in range(1, n+1):
        for b in range(1, n+1):
            z = complex(0)
            # exact Gaussian-integer power
            x, y = 1, 0
            for _ in range(n): x, y = x*a - y*b, x*b + y*a
            re += x; im += y
    return re, im
def oeis(a):
    t = open(f'/home/claude/data/oeisdata/seq/{a[:4]}/{a}.seq').read()
    return [int(v) for v in ''.join(l[11:].strip() for l in t.splitlines() if l[:2] in ('%S','%T','%U')).split(',') if v]
RE, IM = oeis('A232819'), oeis('A232820')
for n in range(1, 61):
    re, im = S(n)
    if n <= len(RE): assert re == RE[n-1]
    if n <= len(IM): assert im == IM[n-1]
    r = n % 4
    assert (r == 0 and im == 0) or (r == 2 and re == 0) or (r == 1 and im == re) or (r == 3 and im == -re)
print('A232819/A232820 data reproduced; symmetry relations hold for n <= 60')
