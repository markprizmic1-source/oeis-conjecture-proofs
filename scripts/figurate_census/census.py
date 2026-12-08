"""Census of common values of solid (cubic) and plane (quadratic) figurate numbers.

For every pair (f, g) of a cubic family f(n) and a quadratic family g(m) below, the equation
f(n) = g(m) is turned into an integral Weierstrass model (see `model`), all integral points are
computed with a proven Mordell-Weil basis, and the integer solutions (n, m) are recovered.

Requirements: passagemath (tested with 10.5.49):
    pip install passagemath-schemes passagemath-eclib passagemath-pari passagemath-flint passagemath-symbolics
Run:  python census.py            (about 4 minutes on one core)
Output: figurate_sweep.jsonl (one JSON record per pair) and figurate_census.csv.
"""
import csv
import json
import time

from sage.all__sagemath_schemes import EllipticCurve, PolynomialRing, QQ, ZZ, lcm
from cysignals.alarm import alarm, cancel_alarm, AlarmInterrupt

R = PolynomialRing(QQ, 'x')
x = R.gen()

# solid families: name -> (polynomial in n, OEIS A-number, smallest index)
CUBIC = {
    'tetrahedral':            (x*(x+1)*(x+2)/6,           'A000292', 0),
    'square pyramidal':       (x*(x+1)*(2*x+1)/6,         'A000330', 0),
    'pentagonal pyramidal':   (x**2*(x+1)/2,              'A002411', 0),
    'hexagonal pyramidal':    (x*(x+1)*(4*x-1)/6,         'A002412', 0),
    'heptagonal pyramidal':   (x*(x+1)*(5*x-2)/6,         'A002413', 0),
    'octagonal pyramidal':    (x*(x+1)*(2*x-1)/2,         'A002414', 0),
    '9-gonal pyramidal':      (x*(x+1)*(7*x-4)/6,         'A007584', 0),
    '10-gonal pyramidal':     (x*(x+1)*(8*x-5)/6,         'A007585', 0),
    '11-gonal pyramidal':     (x*(x+1)*(3*x-2)/2,         'A007586', 0),
    '12-gonal pyramidal':     (x*(x+1)*(10*x-7)/6,        'A007587', 0),
    'octahedral':             (x*(2*x**2+1)/3,            'A005900', 0),
    'icosahedral':            (x*(5*x**2-5*x+2)/2,        'A006564', 0),
    'dodecahedral':           (x*(3*x-1)*(3*x-2)/2,       'A006566', 0),
    'stella octangula':       (x*(2*x**2-1),              'A007588', 0),
    'centered cube':          ((2*x+1)*(x**2+x+1),        'A005898', 0),
    'rhombic dodecahedral':   ((2*x+1)*(2*x**2+2*x+1),    'A005917', 0),
    'cube':                   (x**3,                      'A000578', 0),
    'centered tetrahedral':   ((2*x+1)*(x**2+x+3)/3,      'A005894', 0),
    'centered octahedral':    ((2*x+1)*(2*x**2+2*x+3)/3,  'A001845', 0),
    'centered icosahedral':   ((2*x+1)*(5*x**2+5*x+3)/3,  'A005902', 0),
    'centered dodecahedral':  ((2*x+1)*(5*x**2+5*x+1),    'A005904', 0),
    'truncated tetrahedral':  ((x+1)*(23*x**2+19*x+6)/6,  'A005906', 0),
    'truncated octahedral':   (16*x**3-33*x**2+24*x-6,    'A005910', 1),
}
# plane families
QUAD = {
    'triangular':          (x*(x+1)/2,          'A000217', 0),
    'square':              (x**2,               'A000290', 0),
    'pentagonal':          (x*(3*x-1)/2,        'A000326', 0),
    'hexagonal':           (x*(2*x-1),          'A000384', 0),
    'heptagonal':          (x*(5*x-3)/2,        'A000566', 0),
    'octagonal':           (x*(3*x-2),          'A000567', 0),
    '9-gonal':             (x*(7*x-5)/2,        'A001106', 0),
    '10-gonal':            (x*(4*x-3),          'A001107', 0),
    '11-gonal':            (x*(9*x-7)/2,        'A051682', 0),
    '12-gonal':            (x*(5*x-4),          'A051624', 0),
    'centered triangular': ((3*x**2+3*x+2)/2,   'A005448', 0),
    'centered square':     (2*x**2+2*x+1,       'A001844', 0),
    'centered pentagonal': ((5*x**2+5*x+2)/2,   'A005891', 0),
    'centered hexagonal':  (3*x**2+3*x+1,       'A003215', 0),
    'centered heptagonal': ((7*x**2+7*x+2)/2,   'A069099', 0),
    'centered octagonal':  ((2*x+1)**2,         'A016754', 0),
    'centered 9-gonal':    ((3*x+1)*(3*x+2)/2,  'A060544', 0),
    'centered 10-gonal':   (5*x**2+5*x+1,       'A062786', 0),
    'pronic':              (x*(x+1),            'A002378', 0),
    'star':                (6*x**2+6*x+1,       'A003154', 0),
}


def model(f, g):
    """Integral model y^2 = x^3 + A2 x^2 + A1 A3 x + A0 A3^2 for f(n) = g(m).

    With g = (a1 m^2 + b1 m + c1)/Dg and f = F/Df (a1, b1, c1, F integral), W = Df (2 a1 m + b1)
    satisfies W^2 = P(n) = 4 a1 Dg Df F(n) + Df^2 (b1^2 - 4 a1 c1) = A3 n^3 + A2 n^2 + A1 n + A0,
    and X = A3 n, Y = A3 W is an integral point on the model.
    """
    c, b, a = g[0], g[1], g[2]
    Dg = lcm([QQ(t).denominator() for t in (a, b, c)])
    a1, b1, c1 = ZZ(a*Dg), ZZ(b*Dg), ZZ(c*Dg)
    Df = lcm([QQ(t).denominator() for t in f.list()])
    F = (f*Df).change_ring(ZZ)
    P = Df*4*a1*Dg*F + (b1**2 - 4*a1*c1)*Df**2
    A3, A2, A1, A0 = [ZZ(P[i]) for i in (3, 2, 1, 0)]
    return [0, A2, 0, A1*A3, A0*A3**2], (A3, Df, a1, b1)


def solve(cname, qname, tmax=300):
    f, fa, n0 = CUBIC[cname]
    g, ga, m0 = QUAD[qname]
    ainv, (A3, Df, a1, b1) = model(f, g)
    rec = dict(cubic=cname, quad=qname, cubic_A=fa, quad_A=ga, ainvs=[str(t) for t in ainv])
    try:
        E = EllipticCurve(ainv)
    except ArithmeticError:
        rec['status'] = 'singular'
        return rec
    t = time.time()
    try:
        alarm(tmax)
        rec['conductor'] = str(E.conductor())
        rec['min_ainvs'] = [str(a) for a in E.minimal_model().ainvs()]
        r = E.rank(only_use_mwrank=True, proof=True)
        G = E.gens(proof=True)                      # proven, saturated Mordell-Weil basis
        pts = E.integral_points(mw_base=G, both_signs=True)
        cancel_alarm()
    except AlarmInterrupt:
        rec['status'] = 'timeout'
        return rec
    rec['rank'] = int(r)
    rec['gens'] = [str(P.xy()) for P in G]
    rec['n_intpts'] = len(pts)
    rec['secs'] = float(time.time() - t)
    sols = set()
    for P in pts:
        X, Y = P.xy()
        if X % A3 == 0 and Y % (A3*Df) == 0:
            n, w = ZZ(X/A3), ZZ(Y/(A3*Df))
            if (w - b1) % (2*a1) == 0:
                m = ZZ((w - b1)/(2*a1))
                assert f(n) == g(m)
                sols.add((int(n), int(m)))
    rec['solutions'] = sorted(sols)
    rec['values'] = sorted({int(f(n)) for (n, m) in sols if n >= n0 and m >= m0})
    rec['status'] = 'ok'
    return rec


if __name__ == '__main__':
    recs = []
    with open('figurate_sweep.jsonl', 'w') as fh:
        for c in CUBIC:
            for q in QUAD:
                rec = solve(c, q)
                recs.append(rec)
                fh.write(json.dumps(rec) + '\n')
                print(c, '|', q, '|', rec['status'], rec.get('rank'), rec.get('values'))
    with open('figurate_census.csv', 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['solid_family', 'solid_oeis', 'plane_family', 'plane_oeis', 'status', 'conductor', 'rank',
                    'minimal_model', 'mw_generators_on_model', 'model_ainvs', 'solutions_n_m_nonneg',
                    'common_values'])
        for r in recs:
            n0 = CUBIC[r['cubic']][2]
            sols = sorted((n, m) for (n, m) in r.get('solutions', []) if n >= n0 and m >= 0)
            w.writerow([r['cubic'], r['cubic_A'], r['quad'], r['quad_A'], r['status'], r.get('conductor', ''),
                        r.get('rank', ''), ' '.join(r.get('min_ainvs', [])), ' '.join(r.get('gens', [])),
                        ' '.join(r['ainvs']), ' '.join(f'({a},{b})' for a, b in sols),
                        ' '.join(str(v) for v in r.get('values', []))])
