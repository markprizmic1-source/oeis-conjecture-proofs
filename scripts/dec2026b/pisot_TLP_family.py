#!/usr/bin/env python3
"""Pisot sequences T(x,y), L(x,y), P(x,y): the linear recurrences conjectured in ten OEIS entries hold for all n.
Write-up: notes/dec2026b/pisot_TLP_family.md.

Rules (a(0) = x, a(1) = y, y_n = a(n-1)^2 / a(n-2)):
  T: a(n) = floor(y_n)            <=>  delta(n) = a(n) - y_n in (-1, 0]
  L: a(n) = ceiling(y_n)          <=>  delta(n) in [0, 1)
  P: a(n) = ceiling(y_n - 1/2)    <=>  delta(n) in [-1/2, 1/2)

Let b(n) be the sequence given by the conjectured recurrence, with b(0..d-1) taken from the Pisot rule.  Then
delta(n) = R(n) = D(n)/b(n-2) with D(n) = b(n) b(n-2) - b(n-1)^2.  If R(n) lies in the rule's interval for every
n >= 2, then b(n) obeys the Pisot rule at every step, so b is the Pisot sequence.  We check this exactly (integer
arithmetic) for 2 <= n < N0 and with an explicit tail bound for n >= N0:

  b(n) = sum_i c_i t_i^n (t_0 the dominant root),  D(n) = sum_{i<j} c_i c_j (t_i t_j)^(n-2) (t_i - t_j)^2,
  R(n) = (Lstar(n) + eta(n)) / (1 + eps(n)),
  Lstar(n) = sum_{|t_j| = 1} c_j t_j^(n-2) (t_0 - t_j)^2      (periodic: the unit roots are roots of unity),
  |eta(n)| <= sum_{|t_j| < 1} |c_j| |t_j|^(n-2) |t_0 - t_j|^2 + sum_{1 <= i < j} |c_i c_j| |t_i t_j|^(n-2) |t_i - t_j|^2 / (|c_0| t_0^(n-2)),
  |eps(n)| <= sum_{j >= 1} |c_j / c_0| (|t_j| / t_0)^(n-2).
Both bounds decrease in n, so their values at N0 bound the whole tail.
The unit roots are found exactly, as the roots of the cyclotomic factors of the characteristic polynomial (sympy);
every other root is located by mpmath.polyroots at 80 digits with its error bound."""
import mpmath as mp
import sympy as sp

mp.mp.dps = 80
X = sp.symbols('X')
WINDOW = {'T': (-1, 0, False, True), 'L': (0, 1, True, False), 'P': (sp.Rational(-1, 2), sp.Rational(1, 2), True, False)}

ENTRIES = [  # A-number, rule, a(0), a(1), coefficients r_k of a(n) = sum_k r_k a(n-k), the line on the OEIS page
    ('A018914', 'T', 2, 5, [3, -2, 1, 0, 0, -1], 'a(n) = 3*a(n-1) - 2*a(n-2) + a(n-3) - a(n-6)'),
    ('A018920', 'T', 3, 10, [3, 1, 0, -1, -1, -1], 'a(n) = 3*a(n-1) + a(n-2) - a(n-4) - a(n-5) - a(n-6)'),
    ('A020745', 'T', 3, 5, [2, -1, 1, -1], 'a(n) = 2*a(n-1) - a(n-2) + a(n-3) - a(n-4)'),
    ('A020749', 'T', 5, 8, [2, -1, 1, -1], 'a(n) = 2*a(n-1) - a(n-2) + a(n-3) - a(n-4)'),
    ('A020750', 'T', 5, 9, [2, 0, 0, -2, 1], 'a(n) = 2*a(n-1) - 2*a(n-4) + a(n-5)'),
    ('A020736', 'L', 5, 8, [3, -3, 2, -1], 'a(n) = 3*a(n-1) - 3*a(n-2) + 2*a(n-3) - a(n-4)'),
    ('A048580', 'L', 3, 10, [4, -2], 'a(n) = 4*a(n-1) - 2*a(n-2)'),
    ('A048587', 'L', 6, 10, [3, -3, 2, -1], 'a(n) = 3*a(n-1) - 3*a(n-2) + 2*a(n-3) - a(n-4)'),
    ('A048589', 'L', 7, 9, [2, -1, 1, -1], 'a(n) = 2*a(n-1) - a(n-2) + a(n-3) - a(n-4)'),
    ('A021001', 'P', 2, 9, [4, 2], 'a(n) = 4*a(n-1) + 2*a(n-2)'),
]


def pisot_next(rule, p, q):          # next term from a(n-1)^2 = p and a(n-2) = q
    if rule == 'T':
        return p // q
    if rule == 'L':
        return -(-p // q)
    if rule == 'P':                  # ceiling(p/q - 1/2) = ceiling((2p - q)/(2q))
        return -(-(2 * p - q) // (2 * q))


def in_window(rule, lo, hi):
    a, b, a_closed, b_closed = WINDOW[rule]
    ok_lo = lo >= a if a_closed else lo > a
    ok_hi = hi <= b if b_closed else hi < b
    return ok_lo and ok_hi


def prove(name, rule, a0, a1, rec, N0=2000):
    d = len(rec)
    # Pisot sequence itself, and the recurrence sequence started from its first d terms
    pis = [a0, a1]
    while len(pis) < N0:
        pis.append(pisot_next(rule, pis[-1] ** 2, pis[-2]))
    b = pis[:d]
    while len(b) < N0:
        b.append(sum(rec[k] * b[-1 - k] for k in range(d)))
    exact_ok = b == pis                                   # rule holds for 2 <= n < N0
    # characteristic polynomial, its cyclotomic part, and the remaining roots
    chi = sp.Poly(X ** d - sum(rec[k] * X ** (d - 1 - k) for k in range(d)), X)
    assert sp.gcd(chi, chi.diff(X)).degree() == 0, 'repeated roots'
    cyclo, rest = sp.Integer(1), sp.Integer(1)
    for f, e in sp.factor_list(chi.as_expr())[1]:
        if sp.Poly(f, X).is_cyclotomic:
            cyclo *= f ** e
        else:
            rest *= f ** e
    unit = [mp.mpc(sp.N(sp.re(r), 90), sp.N(sp.im(r), 90)) for r in sp.Poly(cyclo, X).all_roots()] if cyclo != 1 else []
    rc = [int(c) for c in sp.Poly(rest, X).all_coeffs()]
    other, err = mp.polyroots(rc, maxsteps=2000, extraprec=400, error=True)
    other = sorted(other, key=lambda z: -abs(z))
    t0 = mp.re(other[0])
    assert abs(mp.im(other[0])) < mp.mpf(10) ** -60 and t0 > 1
    rest_c = sp.Poly(rest, X).all_coeffs()
    # roots of modulus 1 that are not roots of unity can only come from a reciprocal (Salem) factor; there they come
    # in a conjugate pair z, 1/z = conj(z), so |z| = 1 exactly (a non-real root off the circle would bring 4 roots).
    salem = [z for z in other[1:] if abs(abs(z) - 1) < mp.mpf(10) ** -50]
    if salem:
        assert rest_c == rest_c[::-1] or rest_c == [-v for v in rest_c[::-1]], 'unit-modulus roots in a non-reciprocal factor'
        assert len(salem) == 2 and abs(mp.im(salem[0])) > mp.mpf(10) ** -10
    inside = [z for z in other[1:] if z not in salem]
    assert all(abs(z) < 1 - mp.mpf(10) ** -6 for z in inside), [mp.nstr(abs(z), 8) for z in inside]
    assert err < mp.mpf(10) ** -60
    unit = unit + salem
    roots = [t0] + unit + inside
    V = mp.matrix([[r ** k for r in roots] for k in range(d)])
    c = mp.lu_solve(V, mp.matrix([mp.mpf(v) for v in b[:d]]))
    c0 = c[0]
    iu = range(1, 1 + len(unit))
    isml = range(1 + len(unit), d)
    # period of Lstar(n): order of the unit roots
    per = 1
    for f, e in sp.factor_list(cyclo)[1] if cyclo != 1 else []:
        m = next(k for k in range(1, 200) if sp.cyclotomic_poly(k, X) == sp.expand(f) or sp.cyclotomic_poly(k, X) == sp.expand(-f))
        per = sp.ilcm(per, m)
    per = int(per)

    nroot = len(unit) - len(salem)                   # roots of unity come first in `unit`
    isal = range(1 + nroot, 1 + len(unit))

    def Lstar(n):                                    # the periodic part, and the half-width of the Salem part
        v = sum(c[j] * roots[j] ** (n - 2) * (t0 - roots[j]) ** 2 for j in range(1, 1 + nroot)) if nroot else mp.mpf(0)
        assert abs(mp.im(v)) < mp.mpf(10) ** -50
        w = sum(abs(c[j]) * abs(t0 - roots[j]) ** 2 for j in isal)   # |sum over the pair| <= this, for every n
        return mp.re(v), w

    def bounds(n):
        d1 = sum(abs(c[j]) * abs(roots[j]) ** (n - 2) * abs(t0 - roots[j]) ** 2 for j in isml)
        d1 += sum(abs(c[i] * c[j]) * (abs(roots[i]) * abs(roots[j])) ** (n - 2) * abs(roots[i] - roots[j]) ** 2
                  for i in range(1, d) for j in range(i + 1, d)) / (abs(c0) * t0 ** (n - 2))
        d2 = sum(abs(c[j] / c0) * (abs(roots[j]) / t0) ** (n - 2) for j in range(1, d))
        return d1, d2

    d1, d2 = bounds(N0)
    assert d2 < 1
    if d == 2:
        # second order: D(n+1) = q D(n) exactly, with b(n) = r1 b(n-1) - q b(n-2); so R(n) = q^(n-2) D(2) / b(n-2)
        q = -rec[1]
        D2 = b[2] * b[0] - b[1] ** 2
        assert all(b[n] * b[n - 2] - b[n - 1] ** 2 == q ** (n - 2) * D2 for n in range(2, 60))
        assert abs(q) < t0
        tail = abs(D2) * (abs(q) / t0) ** (N0 - 2) / (abs(c0) * (1 - d2))     # |R(n)| <= tail for n >= N0
        signs = {mp.sign(D2) * (1 if q > 0 else s) for s in (1, -1)}             # possible signs of R(n)
        if rule == 'T':
            tail_ok = tail < 1 and all(sg <= 0 for sg in signs)
        elif rule == 'L':
            tail_ok = tail < 1 and all(sg >= 0 for sg in signs)
        else:
            tail_ok = tail < mp.mpf(1) / 2
        print('%s %s(%d,%d): %s;  exact check 2 <= n < %d: %s;  theta0 = %s;  q = %d, D(2) = %d, so D(n) = q^(n-2) D(2);  '
              '|R(n)| <= %s for n >= %d;  sign of R(n): %s'
              % (name, rule, a0, a1, ENTRIES_BY[name][5], N0, 'OK' if exact_ok else 'FAIL', mp.nstr(t0, 12), q, D2,
                 mp.nstr(tail, 3), N0, sorted(int(sg) for sg in signs)))
        return exact_ok and tail_ok
    tail_ok, rows = True, []
    for res in range(per):
        n = N0 + ((res - N0) % per)
        L, w = Lstar(n)
        lo = (L - w - d1) / (1 + d2) if L - w - d1 >= 0 else (L - w - d1) / (1 - d2)
        hi = (L + w + d1) / (1 - d2) if L + w + d1 >= 0 else (L + w + d1) / (1 + d2)
        ok = in_window(rule, lo, hi)
        tail_ok &= ok
        rows.append((res, L, w, lo, hi, ok))
    # the closed form reproduces b(n) near N0 (guards against a wrong c_i)
    for n in (N0 - 3, N0 - 2, N0 - 1):
        val = sum(c[i] * roots[i] ** n for i in range(d))
        assert abs(mp.re(val) - b[n]) / b[n] < mp.mpf(10) ** -40
    print('%s %s(%d,%d): %s;  exact check 2 <= n < %d: %s;  theta0 = %s;  unit roots: %d (period %d);  max |other root| = %s;  '
          'tail bounds at n >= %d: eta <= %s, eps <= %s'
          % (name, rule, a0, a1, ENTRIES_BY[name][5], N0, 'OK' if exact_ok else 'FAIL', mp.nstr(t0, 12), len(unit), per,
             mp.nstr(max(abs(z) for z in inside), 6) if inside else '-', N0, mp.nstr(d1, 3), mp.nstr(d2, 3)))
    for res, L, w, lo, hi, ok in rows:
        print('    n = %d mod %d: Lstar = %s%s, R(n) in [%s, %s] %s' % (res, per, mp.nstr(L, 10), (' +- %s (Salem pair)' % mp.nstr(w, 10)) if salem else '',
              mp.nstr(lo, 10), mp.nstr(hi, 10), 'inside' if ok else 'NOT inside'))
    return exact_ok and tail_ok


ENTRIES_BY = {e[0]: e for e in ENTRIES}
GF = {  # Colin Barker's empirical g.f.s on two of the pages: numerator, denominator (coefficient lists in x)
    'A020745': ([3, -1, 1, -2], [1, -2, 1, -1, 1]),     # (3-x+x^2-2x^3)/((1-x)(1-x-x^3))
    'A048580': ([3, -2], [1, -4, 2]),                   # (3-2x)/(1-4x+2x^2)
}


def check_gf(name, num, den, terms=60):
    rule, a0, a1 = ENTRIES_BY[name][1:4]
    seq = [a0, a1]
    while len(seq) < terms:
        seq.append(pisot_next(rule, seq[-1] ** 2, seq[-2]))
    ser = []
    for n in range(terms):                               # series division, den[0] = 1
        v = (num[n] if n < len(num) else 0) - sum(den[k] * ser[n - k] for k in range(1, min(n, len(den) - 1) + 1))
        ser.append(v)
    assert ser == seq, name
    print('%s: the empirical g.f. has the proved recurrence as its denominator and matches the first %d terms, so it holds' % (name, terms))


if __name__ == '__main__':
    for a, (num, den) in GF.items():
        check_gf(a, num, den)
    results = {e[0]: prove(*e[:5]) for e in ENTRIES}
    for a, ok in results.items():
        print(a, 'PROVED' if ok else 'NOT PROVED')
    assert all(results.values())
    print('OK')
