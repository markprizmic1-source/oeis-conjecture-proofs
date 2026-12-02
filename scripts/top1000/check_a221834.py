"""A221834 (bonus, rank > 1000): Simay's conjecture that a(n) counts compositions of n in which a
single occurrence of the part 1 is 'frozen' (its position ignored) is FALSE from n = 8 on.
Uses the convention of the entry's worked example (13 representatives for n = 5), which is also the
convention of the open-math-agents formal statement oeis-a221834.lean (a(n+1) = frozenCount n)."""
N = 30
# g.f. coefficients: c(m) = [x^m] Sum_{k>=1} x^k (1 + x + ... + x^(k-1))^(k-1)
def gf_coeffs(N):
    c = [0]*(N+2)
    for k in range(1, N+2):
        p = [1]                                  # (1 + ... + x^(k-1))^(k-1), truncated
        for _ in range(k-1):
            q = [0]*min(len(p)+k-1, N+2)
            for i, a in enumerate(p):
                for j in range(k):
                    if i+j < len(q): q[i+j] += a
            p = q
        for d, a in enumerate(p):
            if k+d <= N+1: c[k+d] += a
    return c
c = gf_coeffs(N)
def comps(n):
    if n == 0: yield (); return
    for f in range(1, n+1):
        for r in comps(n-f): yield (f,) + r
def frozen(n):                                   # representative: the single 1 moved to the end
    return len({(tuple(p for p in q if p != 1) + (1,)) if q.count(1) == 1 else q for q in comps(n)})
t = open('/home/claude/data/oeisdata/seq/A221/A221834.seq').read()
data = [int(v) for v in ''.join(l[11:].strip() for l in t.splitlines() if l[:2] in ('%S','%T','%U')).split(',') if v]
assert [c[n+1] for n in range(N)] == data[:N]          # data a(n) = [x^(n+1)] g.f.
rows = []
for n in range(1, 17):
    fz = frozen(n)
    # closed form: 2^(n-1) - (total number of parts over compositions of n-1 into parts >= 2)
    rows.append((n, c[n+1], fz))
    print(n, 'a(n) =', c[n+1], ' frozen count =', fz, '' if c[n+1] == fz else '  <-- differs')
assert all(a == f for n, a, f in rows if n <= 7) and all(a != f for n, a, f in rows if n >= 8)
print('conjecture holds for n <= 7 and fails for 8 <= n <= 16; first counterexample n = 8 (111 vs 110)')
# closed form of the frozen count: 2^(n-1) - T(n-1), T(m) = total number of parts over
# compositions of m into parts >= 2, with g.f. x^2 (1-x)/(1-x-x^2)^2
def T(m):
    cnt = [1] + [0]*m; tot = [0]*(m+1)
    for i in range(1, m+1):
        for p in range(2, i+1): cnt[i] += cnt[i-p]; tot[i] += tot[i-p] + cnt[i-p]
    return tot[m]
gfT = [0]*30                                     # series of x^2 (1-x)/(1-x-x^2)^2
den = [0]*30; f = [0]*30; f[0] = 1; f[1] = 1
for i in range(2, 30): f[i] = f[i-1] + f[i-2]   # 1/(1-x-x^2) = sum F(i+1) x^i
sq = [sum(f[i]*f[k-i] for i in range(k+1)) for k in range(30)]
for k in range(30):
    gfT[k] = (sq[k-2] if k >= 2 else 0) - (sq[k-3] if k >= 3 else 0)
for n in range(1, 17):
    assert frozen(n) == 2**(n-1) - T(n-1) and T(n-1) == gfT[n-1]
print('frozen(n) = 2^(n-1) - T(n-1) with T(x) = x^2(1-x)/(1-x-x^2)^2 checked for n <= 16')
