"""A260481 (bonus, rank > 1000).  a(n) = discriminant of K_n = Q(z_n), where z_0 = 1 and
z_n = f(z_{n-1}), f(x) = [x; x, x, ...] = (x + sqrt(x^2 + 4))/2.
Checks: P_n (monic, deg 2^n, P_n(x) = x^(2^(n-1)) P_{n-1}(x - 1/x)) has z_n as a root, is
irreducible mod 2 (so irreducible over Q), is totally real; nfdisc(P_n) reproduces the OEIS
data for n <= 4, and a(n-1)^2 | a(n) for all listed terms (including the OEIS a(5))."""
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)

def tower(N):
    Ps = [pari('x - 1')]                                   # P_0, root z_0 = 1
    for k in range(1, N+1):
        Ps.append(pari(f'subst({Ps[-1]}, x, x - 1/x) * x^{2**(k-1)}'))
    return Ps

Ps = tower(12)
assert Ps[1] == pari('x^2 - x - 1') and Ps[2] == pari('x^4 - x^3 - 3*x^2 + x + 1')
for n in range(1, 13):
    p = Ps[n]
    assert pari(f'type({p})') == pari('"t_POL"') and pari.poldegree(p) == 2**n and pari.pollead(p) == 1
    assert pari(f'polisirreducible(Mod(1,2)*({p}))') == 1, n           # irreducible over F_2
    if n <= 9: assert pari.polsturm(p) == 2**n                         # all roots real
print('n<=12: P_n monic of degree 2^n and irreducible mod 2; n<=9: totally real')

# z_n is a root of P_n: check numerically for n <= 8
import mpmath as mp
mp.mp.dps = 250
pari.set_real_precision(300)
z = mp.mpf(1)
for n in range(1, 9):
    z = (z + mp.sqrt(z*z + 4))/2
    val = pari(f'subst({Ps[n]}, x, {mp.nstr(z, 240)})')
    assert abs(float(val)) < 1e-60, (n, val)
print('z_n is a root of P_n (n<=8)')

t = open('/home/claude/data/oeisdata/seq/A260/A260481.seq').read()
s = ''.join(l[11:].strip() for l in t.splitlines() if l[:2] in ('%S','%T','%U'))
oe = [int(v) for v in s.split(',') if v]            # offset 0: a(0)=1, a(1)=5, ...
for n in range(1, 5):
    D = int(pari.nfdisc(Ps[n])); assert D == oe[n], (n, D, oe[n])
    print('a(%d) = %d = %s' % (n, D, pari.factor(D)))
for n in range(1, len(oe)):
    q, r = divmod(oe[n], oe[n-1]**2); assert r == 0
    print('a(%d)/a(%d)^2 = %d' % (n, n-1, q))
print('all checks passed')
