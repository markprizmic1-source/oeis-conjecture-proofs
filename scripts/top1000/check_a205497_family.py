"""A205497 family (zig-zag Eulerian numbers) -- A205492 (k=2), A205493 (k=3), A205495 (k=5), A205496 (k=6), A205497.
T(n,k) = [x^k] W(Z_n,x): linear extensions of the n-element zig-zag poset by descents (natural labeling).
Stanley (P-partitions): sum_{m>=0} Omega(Z_n,m+1) x^m = W(Z_n,x)/(1-x)^(n+1), hence
    T(n,k) = sum_{j=0..k} (-1)^j C(n+1,j) Omega(Z_n, k+1-j).
Omega(Z_n,m) = #{w in [m]^n : w1 <= w2 >= w3 <= ...} = #{words with adjacent sums <= m+1} = 1^T J_m^(n-1) 1,
J_m[a][b] = [a+b <= m+1].  So sum_n Omega(Z_n,m) x^n = 1 + x 1^T (I - x J_m)^(-1) 1, denominator P_m = det(I - x J_m)."""
import re, sympy as sp
from itertools import permutations, product
from math import comb
x = sp.symbols('x')
# --- brute force W for small n
def W_brute(n):
    rel = [((i, i + 1) if i % 2 == 0 else (i + 1, i)) for i in range(n - 1)]
    order = [i for i in range(n) if i % 2 == 0] + [i for i in range(n) if i % 2 == 1]
    om = {e: k + 1 for k, e in enumerate(order)}
    W = [0] * max(1, n)
    for perm in permutations(range(n)):
        pos = {e: k for k, e in enumerate(perm)}
        if all(pos[a] < pos[b] for a, b in rel):
            labs = [om[e] for e in perm]
            W[sum(labs[k] > labs[k + 1] for k in range(n - 1))] += 1
    return W
def Omega_brute(n, m):
    return sum(all((w[i] <= w[i + 1]) if i % 2 == 0 else (w[i] >= w[i + 1]) for i in range(n - 1))
               for w in product(range(1, m + 1), repeat=n))
def Jm(m): return sp.Matrix(m, m, lambda a, b: 1 if (a + 1) + (b + 1) <= m + 1 else 0)
def Omega(n, m):
    if n == 0: return 1
    one = sp.ones(m, 1)
    return (one.T * Jm(m) ** (n - 1) * one)[0]
def T(n, k): return sum((-1) ** j * comb(n + 1, j) * Omega(n, k + 1 - j) for j in range(k + 1) if k + 1 - j >= 1)
for n in range(1, 9):
    Wb = W_brute(n)
    assert [T(n, k) for k in range(len(Wb))] == Wb, n
    for m in range(1, 5): assert Omega_brute(n, m) == Omega(n, m)
print("Stanley formula + transfer matrix reproduce brute-force W(Z_n) for n <= 8")
# --- rational g.f.s
def G(m):
    I = sp.eye(m); one = sp.ones(m, 1)
    return sp.cancel(1 + x * (one.T * (I - x * Jm(m)).inv() * one)[0])
def P(m): return sp.factor(sp.expand((sp.eye(m) - x * Jm(m)).det()))
def col_gf(k):          # sum_n T(n,k) x^n
    tot = 0
    for j in range(k + 1):
        mm = k + 1 - j
        tot += (-1) ** j * x ** (j - 1) / sp.factorial(j) * sp.diff(x * G(mm), x, j)
    return sp.cancel(sp.together(tot))
def entry_gf(path, name_or_F):
    txt = open(path).read()
    if name_or_F == 'N':
        s = re.search(r'%N \S+ Expansion of (.*)\.\s*$', txt, re.M).group(1)
    else:
        s = re.search(r'%F \S+ G\.f\.: F\(x\) = (.*)\.\s*$', txt, re.M).group(1)
    return sp.sympify(s.replace('^', '**'))
base = '/home/claude/data/oeisdata/seq/A205/'
def parse_gf(s):
    numstr, denstr = s.split(') / (')
    return sp.Poly(sp.sympify(numstr[1:].replace('^', '**')), x), sp.Poly(sp.expand(sp.sympify(denstr[:-1].replace('^', '**'))), x)
def column_gf(k):   # sum_{n>=0} M_{n,k} x^n with M_{n,k} = T(n+k+2,k)
    head = sum(T(n, k) * x ** n for n in range(k + 2))
    return sp.cancel((col_gf(k) - head) / x ** (k + 2))
def same(expr, num, den):
    a, b = sp.fraction(expr)
    return sp.Poly(sp.expand(a) * den.as_expr(), x) == sp.Poly(num.as_expr() * sp.expand(b), x)
# palindromicity (Stanley: graded poset) -- numerical illustration
for N in range(3, 31):
    row = [T(N, k) for k in range(N - 1)]
    assert row == row[::-1] and T(N, N - 1) == 0, N
print("W(Z_N) palindromic of degree N-2 for 3 <= N <= 30")
# A205492 (k=2): definition is the g.f. in %N
txt = open(base + 'A205492.seq').read()
g492 = sp.sympify(re.search(r'%N \S+ Expansion of (.*)\.\s*$', txt, re.M).group(1).replace('^', '**'))
assert sp.cancel(column_gf(2) - g492) == 0
print("A205492: g.f. = sum_n M_{n,2} x^n exactly")
# A205497 %F Conjectures 5.1-5.5 (columns 0..4 of M); 5.4 is A205493's g.f.
txt = open(base + 'A205497.seq').read()
col = {int(c): g for c, g in re.findall(r'Conjecture: 5\.\d\. G\.f\. for column (\d) of M is (.*?) \(A\d+\)\.', txt)}
assert sorted(col) == [0, 1, 2, 3, 4]
for c in (0, 1, 2, 4):
    assert sp.cancel(column_gf(c) - sp.sympify(col[c].replace('^', '**'))) == 0, c
assert sp.cancel(column_gf(3) - sp.sympify(col[3].replace('^', '**'))) != 0
fixed3 = col[3].replace('- x^13 - x^14)', '- x^13 + x^14)')
assert fixed3 != col[3] and sp.cancel(column_gf(3) - sp.sympify(fixed3.replace('^', '**'))) == 0
print("A205497 %F 5.1, 5.2, 5.3, 5.5 exact; 5.4 (column 3 = A205493) exact after '- x^14' -> '+ x^14'")
txt3 = open(base + 'A205493.seq').read()
d3 = [int(t) for line in re.findall(r'%[STU] A205493 (.*)', txt3) for t in line.strip().strip(',').split(',') if t]
assert [T(n + 5, 3) for n in range(len(d3))] == d3
bad = sp.series(sp.sympify(col[3].replace('^', '**')), x, 0, 15).removeO().coeff(x, 14)
print("A205493: all %d data terms = M_{n,3}; the printed 5.4 g.f. gives a(14) = %s instead of %d" % (len(d3), bad, d3[14]))
# A205495 (k=5): %F g.f. exact
txt = open(base + 'A205495.seq').read()
n5, d5 = parse_gf(re.search(r'%F \S+ G\.f\.: F\(x\) = (.*)\.\s*$', txt, re.M).group(1))
assert same(column_gf(5), n5, d5)
print("A205495: %F g.f. = sum_n M_{n,5} x^n exactly")
# A205496 (k=6): %F g.f. has two wrong numerator coefficients
txt = open(base + 'A205496.seq').read()
s6 = re.search(r'%F \S+ G\.f\.: F\(x\) = (.*)\.\s*$', txt, re.M).group(1)
n6, d6 = parse_gf(s6)
assert not same(column_gf(6), n6, d6)
a6, b6 = sp.fraction(column_gf(6))
q, r = sp.div(sp.Poly(sp.expand(a6) * d6.as_expr(), x), sp.Poly(sp.expand(b6), x))
assert r.is_zero
ct = n6.all_coeffs()[::-1]; cq = q.all_coeffs()[::-1]
diff = [(i, ct[i], cq[i]) for i in range(len(cq)) if ct[i] != cq[i]]
assert diff == [(16, -283356562, -2833562562), (32, -242841325861, -2427841325861)], diff
s6c = s6.replace('- 283356562*x^16', '- 2833562562*x^16').replace('- 242841325861*x^32', '- 2427841325861*x^32')
assert same(column_gf(6), *parse_gf(s6c))
data6 = [int(t) for line in re.findall(r'%[STU] A205496 (.*)', txt) for t in line.strip().strip(',').split(',') if t]
assert [T(n + 8, 6) for n in range(len(data6))] == data6
print("A205496: data = M_{n,6}; %F g.f. wrong only in x^16 and x^32 numerator coefficients:", diff)
# A205497 Conjecture 4: denominators prod_{m=1}^{n+1} P_m^(n+2-m) (degree A000292(n+1)), numerator degree
Pm = {m: sp.Poly(sp.expand((sp.eye(m) - x * Jm(m)).det()), x) for m in range(1, 8)}
for n in range(0, 7):
    D = sp.Integer(1)
    for m in range(1, n + 2): D *= Pm[m].as_expr() ** (n + 2 - m)
    D = sp.Poly(sp.expand(D), x)
    a_, b_ = sp.fraction(column_gf(n))
    q_, r_ = sp.div(sp.Poly(sp.expand(a_) * D.as_expr(), x), sp.Poly(sp.expand(b_), x))
    assert r_.is_zero and D.degree() == (n + 1) * (n + 2) * (n + 3) // 6
    assert q_.degree() == (n - 1) * (n + 3) * (n + 4) // 6 if n >= 1 else q_.degree() == 0, (n, q_.degree())
print("Conj. 4: column n g.f. = G_n / prod P_m^(n+2-m), deg denominator = A000292(n+1), deg G_n = A005586(n-1) (n <= 6)")
# spectral radius of the unit-primitive matrix J_m and the ratio limits
for m in range(1, 10):
    J = Jm(m); Jinv = J.inv()
    L = sp.Matrix(m, m, lambda a, b: (1 if a == 0 else 2) if a == b else (-1 if abs(a - b) == 1 else 0))
    assert Jinv ** 2 == L
    rho = max(abs(complex(e)) for e in sp.Matrix(J).evalf().eigenvals())
    assert abs(rho - 1 / (2 * sp.sin(sp.pi / (4 * m + 2))).evalf(30)) < 1e-12
print("(J_m^-1)^2 = tridiag(-1; 1,2,..,2; -1) and rho(J_m) = 1/(2 sin(pi/(4m+2))) for m <= 9")
w = lambda q: 2 * sp.cos(sp.pi / q)
claims = {2: w(7) ** 2 - 1, 3: w(9) ** 3 - 2 * w(9), 5: w(13) ** 5 - 4 * w(13) ** 3 + 3 * w(13),
          6: w(15) ** 6 - 5 * w(15) ** 4 + 6 * w(15) ** 2 - 1}
for k, c in claims.items():
    target = (1 / (2 * sp.sin(sp.pi / (4 * k + 6)))).evalf(40)
    assert abs(c.evalf(40) - target) < 1e-30
    a1, a2 = T(400 + k + 2, k), T(401 + k + 2, k)
    print("k=%d: claimed limit %.12f = rho(J_%d); a(401)/a(400) = %.12f" % (k, float(c.evalf(20)), k + 1, a2 / a1))
