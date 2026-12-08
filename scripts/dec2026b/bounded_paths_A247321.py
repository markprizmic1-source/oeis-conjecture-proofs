#!/usr/bin/env python3
"""Kimberling's bounded lattice paths A247321-A247355: transfer-matrix proofs.
Write-up: notes/dec2026b/bounded_paths_A247321.md."""
import sympy as sp

x = sp.symbols('x')
T = sp.zeros(4, 4)                       # heights 0..3, steps (1,1), (1,2), (1,-1)
for h in range(4):
    for dh in (1, 2, -1):
        if 0 <= h + dh <= 3:
            T[h, h + dh] += 1
q = sp.expand((sp.eye(4) - x * T).det())
assert q == 1 - 3 * x ** 2 - 2 * x ** 3 + x ** 4
assert (T ** 4 - 3 * T ** 2 - 2 * T + sp.eye(4)) == sp.zeros(4, 4)     # Cayley-Hamilton: the recurrence
Inv = (sp.eye(4) - x * T).inv()


def path_gf(h0, h1):
    return sp.cancel(Inv[h0, h1])


def line_gf(h0):
    return sp.cancel(sum(Inv[h0, j] for j in range(4)))


DATA = {  # entry: (g.f., first terms from the OEIS, printed g.f.)
    'A247322': (line_gf(0), [1, 2, 5, 9, 18, 35, 67, 132, 253, 495], '(1 + 2*x + 2*x^2 + x^3)/(1 - 3*x^2 - 2*x^3 + x^4)'),
    'A247323': (path_gf(0, 0), [1, 0, 1, 1, 2, 5, 7, 18, 29, 63, 116, 229], '(1 + 2*x^2 - x^3)/(1 - 3*x^2 - 2*x^3 + x^4)'),
    'A247325': (path_gf(0, 2), None, '(x + x^2 + x^3)/(1 - 3*x^2 - 2*x^3 + x^4)'),
    'A247326': (path_gf(0, 3), [0, 0, 2, 2, 6, 10, 20, 40, 74, 150, 282, 558], '(2*x^2 + x^3)/(1 - 3*x^2 - 2*x^3 + x^4)'),
    'A247353': (line_gf(1), None, '(1 + 3*x + 2*x^2)/(1 - 3*x^2 - 2*x^3 + x^4)'),
    'A247354': (path_gf(1, 0), None, '(x - x^3)/(1 - 3*x^2 - 2*x^3 + x^4)'),
    'A247355': (path_gf(1, 2), [0, 1, 2, 3, 8, 12, 28, 49, 100, 191, 370, 724], '(x + 2*x^3)/(1 - 3*x^2 - 2*x^3 + x^4)'),
}
for name, (G, first, printed) in DATA.items():
    P = sp.sympify(printed.replace('^', '**'))
    ok = sp.cancel(G - P) == 0
    if first:
        ser = sp.series(G, x, 0, len(first)).removeO()
        assert [ser.coeff(x, n) for n in range(len(first))] == first, name
    print(name, 'g.f.', sp.factor(G), '| printed g.f.', 'holds' if ok else 'is a misprint')
assert [k for k, (G, f, p) in DATA.items() if sp.cancel(G - sp.sympify(p.replace('^', '**'))) != 0] == ['A247323', 'A247326', 'A247355']
print('all rows and column sums satisfy r(n) = 3r(n-2) + 2r(n-3) - r(n-4) (Cayley-Hamilton)')
