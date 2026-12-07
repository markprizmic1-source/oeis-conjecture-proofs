"""A204804 (free tree-like convex polyominoes): proof of Zabolotskii's formula via Burnside.
 f   : fixed shapes, row automaton (transfer.py)            f = x(1-4x+8x^2-6x^3+4x^4)/((1-2x)(1-x)^4)
 r90 : plus signs                                            x/(1-x^4)
 ax  : vertical-axis symmetric: column (+ one centred odd bar) or a single even row
 dg  : transpose symmetric <-> shapes containing the bottom-right corner of their bounding box (g, size k+1)
 r180: half automaton + middle junction
Checks: row model == brute force (n<=9); symmetric counts by brute force (n<=14); final rational identity."""
import os, sys, importlib.util
import sympy as sp
here = os.path.dirname(os.path.abspath(__file__))
def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(here, name + ".py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
pe = load("polyenum"); tm = load("transfer")
x = sp.symbols('x'); z = sp.symbols('z')
# (1) characterisation check
for n in range(1, 10):
    F = pe.fixed_shapes(n)
    B = {P for P in pe.all_polyominoes(n) if pe.is_tlc(P)}
    assert F == B, n
# (2) transfer matrices
G = tm.build(x)
f = sp.factor(sum(p + q for p, q, _ in G.values()))
assert sp.simplify(f - x*(1-4*x+8*x**2-6*x**3+4*x**4)/((1-2*x)*(1-x)**4)) == 0
Gc = tm.build(x, forbid_ds_neg=True)
g = sp.factor(sum(p + q for p, q, _ in Gc.values()))
assert sp.simplify(g - x*(1-2*x+2*x**2)/((1-x)**2*(1-2*x))) == 0
H = tm.build(z**2)
S2 = z**2/(1-z); S3m2 = z**3/(1-z)**2
ev = 0; od = z/(1-z)
for (a, b), (P, Q, W) in H.items():
    ev += (0 if (a and b) else 1)*P + ((0 if b else 1) + (0 if a else 1))*Q
    if not (a and b): od += P*z + P*((0 if b else 1) + (0 if a else 1))*S2
    if (a, b) == (0, 0): od += P*S3m2
    if not a: od += Q*z + Q*S2
    if not b: od += Q*z + Q*S2
r180 = sp.factor(sp.simplify(ev + od)).subs(z, x)
r90 = x/(1-x**4)
ax = x/(1-x) + x**3/((1-x**2)*(1-x)**2) + x**2/(1-x**2)
dg = g.subs(x, x**2)/x
# (3) brute-force symmetric counts
def tf(cells, fn): return pe.norm([fn(a, b) for a, b in cells])
syms = {'r90': (lambda a, b: (-b, a), r90), 'r180': (lambda a, b: (-a, -b), r180),
        'ax': (lambda a, b: (-a, b), ax), 'dg': (lambda a, b: (b, a), dg)}
NB = 14
ser = {k: sp.series(v[1], x, 0, NB + 1).removeO() for k, v in syms.items()}
fser = sp.series(f, x, 0, NB + 1).removeO()
for n in range(1, NB + 1):
    F = pe.fixed_shapes(n)
    assert len(F) == fser.coeff(x, n)
    for k, (fn, _) in syms.items():
        assert sum(1 for P in F if tf(P, fn) == P) == ser[k].coeff(x, n), (k, n)
# (4) Burnside and Zabolotskii's formula
A = (f + 2*r90 + r180 + 2*ax + 2*dg)/8
conj = x/(1-2*x) + x*(1+x)/(1-2*x**2) - x*(1+x**5+x**6)/((1-x)**4*(1+x)**2*(1+x**2))
assert sp.simplify(A - conj) == 0
s = sp.series(A, x, 0, 25).removeO()
data = [1,1,2,4,10,21,49,104,227,468,976,1978,4030,8095,16313,32656,65503,130986,262252,524330,1049054,2097549,4195633,8389840]
assert [s.coeff(x, n) for n in range(1, 25)] == data
print("A204804: characterisation (n<=9), symmetric classes (n<=%d), Burnside identity == conjectured g.f.; data a(1..24) reproduced" % NB)
