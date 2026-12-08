#!/usr/bin/env python3
"""Kimberling's polynomial reductions: 32 empirical g.f.s proved symbolically.
Write-up: notes/dec2026b/kimberling_reductions.md.

For a polynomial family p(n, x) with bivariate g.f. G(x, t) and the substitution x^2 -> x + v,
the reduction of p(n, x) is a(n) + b(n) x, where p(n, r) = a(n) + b(n) r at both roots r of
x^2 - x - v. Hence sum b(n) t^n = (G(r1,t) - G(r2,t))/(r1 - r2) and
sum a(n) t^n = (r1 G(r2,t) - r2 G(r1,t))/(r1 - r2), exactly. The script computes these rational
functions, checks them against the listed terms, and checks that they equal Barker's g.f.s."""
import re
import sympy as sp

x, t, y = sp.symbols('x t y')
ROWS = [
    ('A192142', '1-sequence of reduction of (n^2+n+1) by x^2 -> x+1.', 'x^2*(3-2*x+5*x^2+x^4)/(1-x)/(1-x-x^2)^3', 1, [0, 3, 10, 36, 99, 254, 598, 1339, 2872, 5966, 12071, 23908, 46516, 89155]),
    ('A192143', '0-sequence of reduction of hexagonal numbers sequence by x^2 -> x+1.', 'x*(1-3*x+15*x^2-12*x^3+6*x^4)/(1-x)/(1-x-x^2)^3', 1, [1, 1, 16, 44, 134, 332, 787, 1747, 3736, 7726, 15580, 30760, 59685, 114117]),
    ('A192144', '1-sequence of reduction of hexagonal numbers sequence by x^2 -> x+1.', 'x^2*(6-3*x+11*x^2-3*x^3)/(1-x)/(1-x-x^2)^3', 1, [0, 6, 21, 77, 212, 542, 1270, 2830, 6043, 12503, 25208, 49772, 96572, 184646]),
    ('A192145', '0-sequence of reduction of pentagonal numbers sequence by x^2 -> x+1.', 'x*(1-3*x+12*x^2-9*x^3+4*x^4)/(1-x)/(1-x-x^2)^3', 1, [1, 1, 13, 35, 105, 258, 608, 1344, 2865, 5910, 11894, 23444, 45427, 86755]),
    ('A192146', '1-sequence of reduction of pentagonal numbers sequence by x^2 -> x+1.', 'x^2*(5-3*x+8*x^2-2*x^3)/(1-x)/(1-x-x^2)^3', 1, [0, 5, 17, 61, 166, 421, 981, 2177, 4634, 9564, 19244, 37934, 73502, 140373]),
    ('A192235', 'Constant term of the reduction of the n-th 2nd-kind Chebyshev polynomial by x^2 -> x+1.', 'x^2*(3-x)*(1+x)/(1-2*x-2*x^2-2*x^3+x^4)', 1, [0, 3, 8, 21, 64, 183, 528, 1529, 4416, 12763, 36888, 106605, 308096, 890415]),
    ('A192244', '0-sequence of reduction of triangular number sequence by x^2 -> x+1.', 'x*(1-3*x+6*x^2-3*x^3)/(1-x)/(1-x-x^2)^3', 1, [1, 1, 7, 17, 47, 110, 250, 538, 1123, 2278, 4522, 8812, 16911, 32031]),
    ('A192246', '0-sequence of reduction of tetrahedral number sequence by x^2 -> x+1.', 'x*(1-4*x+12*x^2-12*x^3+5*x^4)/(1-x)/(1-x-x^2)^4', 1, [1, 1, 11, 31, 101, 269, 689, 1649, 3794, 8414, 18138, 38158, 78653, 159293]),
    ('A192247', '1-sequence of reduction of tetrahedral number sequence by x^2 -> x+1.', 'x^2*(2-x)*(2-2*x+3*x^2)/(1-x)/(1-x-x^2)^4', 1, [0, 4, 14, 54, 159, 439, 1111, 2671, 6136, 13616, 29346, 61742, 127262, 257742]),
    ('A192254', '0-sequence of reduction of (n^2) by x^2 -> x+1.', 'x*(1-3*x+9*x^2-6*x^3+2*x^4)/(1-x)/(1-x-x^2)^3', 1, [1, 1, 10, 26, 76, 184, 429, 941, 1994, 4094, 8208, 16128, 31169, 59393]),
    ('A192256', '0-sequence of reduction of (n^3) by x^2 -> x+1.', 'x*(1-4*x+29*x^2-36*x^3+43*x^4-16*x^5+2*x^6)/(1-x)/(1-x-x^2)^4', 1, [1, 1, 28, 92, 342, 990, 2705, 6801, 16278, 37278, 82532, 177572, 373105, 768241]),
    ('A192257', '1-sequence of reduction of (n^3) by x^2 -> x+1.', 'x^2*(8-5*x+36*x^2-19*x^3+12*x^4-x^5)/(1-x)/(1-x-x^2)^4', 1, [0, 8, 35, 163, 538, 1618, 4362, 11018, 26327, 60327, 133532, 287324, 603692, 1243044]),
    ('A192299', '0-sequence of reduction of (n^2+n+1) by x^2 -> x+1.', 'x*(1-3*x+7*x^2-3*x^3+3*x^4-x^5)/(1-x)/(1-x-x^2)^3', 1, [1, 1, 8, 21, 63, 156, 371, 827, 1776, 3687, 7461, 14776, 28749, 55101]),
    ('A192309', '0-sequence of reduction of (3n-1) by x^2 -> x+1.', 'x*(2-4*x+6*x^2-x^3)/(1-3*x+x^2+3*x^3-x^4-x^5)', 1, [2, 2, 10, 21, 49, 100, 200, 384, 722, 1331, 2419, 4344, 7726, 13630]),
    ('A192310', '1-sequence of reduction of (3n-1) by x^2 -> x+1.', 'x^2*(5-2*x+x^2)/(1-x)/(1-x-x^2)^2', 1, [0, 5, 13, 35, 77, 162, 322, 621, 1167, 2153, 3913, 7028, 12500, 22053]),
    ('A192311', '0-sequence of reduction of (3n-2) by x^2 -> x+1.', 'x*(1-2*x+6*x^2-2*x^3)/(1-3*x+x^2+3*x^3-x^4-x^5)', 1, [1, 1, 8, 18, 44, 92, 187, 363, 688, 1276, 2330, 4200, 7493, 13253]),
    ('A192312', '1-sequence of reduction of (3n-2) by x^2 -> x+1.', 'x^2*(4-x+2*x^2)/(1-x)/(1-x-x^2)^2', 1, [0, 4, 11, 31, 70, 150, 302, 588, 1113, 2065, 3770, 6796, 12124, 21444]),
    ('A192313', 'Constant term of the reduction of n-th polynomial at A157751 by x^2->x+1.', 'x*(x+1)*(x^2-3*x+1)/(x^4+6*x^3+x^2-4*x+1)', 1, [1, 2, 5, 13, 34, 91, 247, 680, 1893, 5319, 15056, 42867, 122605, 351898]),
    ('A192337', 'Coefficient of x in the reduction of n-th polynomial at A157751 by x^2->x+1.', '-x^2*(x^2+x-1)/(x^4+6*x^3+x^2-4*x+1)', 1, [0, 1, 3, 10, 31, 95, 286, 853, 2525, 7436, 21815, 63821, 186328, 543165]),
    ('A192339', 'Coefficient of x in the reduction of n-th polynomial at A157751 by x^2->x+2.', '-x^2*(x+1)*(2*x-1)/((x^2+2*x-1)*(4*x^2+2*x-1))', 1, [0, 1, 3, 11, 37, 125, 415, 1371, 4501, 14725, 48031, 156355, 508197, 1649933]),
    ('A192352', 'Constant term of the reduction of the polynomial p(n,x)=(1/2)((x+1)^n+(x-1)^n) by x^2->x+1.', '-x*(x^3-x^2-2*x+1)/((x^2-3*x+1)*(x^2-x-1))', 1, [1, 0, 2, 1, 9, 13, 51, 106, 322, 771, 2135, 5401, 14445, 37324]),
    ('A192353', 'Constant term of the reduction of the polynomial p(n,x)=(1/2)((x+2)^n+(x-2)^n) by x^2->x+1.', 'x*(x^3-4*x^2-2*x+1)/((x^2+3*x+1)*(5*x^2-5*x+1))', 1, [1, 0, 5, 1, 42, 43, 429, 820, 4861, 12597, 58598, 177859, 732825, 2417416]),
    ('A192354', 'Coefficients of x in the reduction of the polynomial p(n,x)=(1/2)((x+2)^n+(x-2)^n) by x^2->x+1.', 'x^2*(3*x^2-x+1)/((x^2+3*x+1)*(5*x^2-5*x+1))', 1, [0, 1, 1, 14, 27, 165, 428, 2001, 6069, 25042, 82555, 319793, 1101816, 4131009]),
    ('A192355', 'Constant term of the reduction of the polynomial p(n,x)=(1/2)((x+2)^n+(x-2)^n) by x^2->x+2.', 'x*(2*x^3-5*x^2-2*x+1)/((x-1)*(3*x+1)*(4*x-1))', 1, [1, 0, 6, 2, 70, 90, 926, 2002, 13110, 37130, 194446, 640002, 2973350, 10653370]),
    ('A192356', 'Coefficients of x in the reduction of the polynomial p(n,x) = ((x+2)^n + (x-2)^n)/2 by x^2->x+2.', 'x^2*(1-x+2*x^2)/((x-1)*(3*x+1)*(4*x-1))', 1, [0, 1, 1, 15, 29, 211, 561, 3095, 9829, 46971, 164921, 728575, 2707629, 11450531]),
    ('A192465', 'Constant term of the reduction by x^2->x+2 of the polynomial p(n,x)=1+x^n+x^(2n).', '-x*(3*x-1)*(8*x^2-3)/((x-1)*(x+1)*(2*x-1)*(4*x-1))', 1, [3, 9, 25, 93, 353, 1389, 5505, 21933, 87553, 349869, 1398785, 5593773, 22372353, 89483949]),
    ('A192468', 'Constant term of the reduction by x^2->x+3 of the polynomial p(n,x)=1+x^n+x^(2n).', '-x*(81*x^4-87*x^3-x^2+20*x-4)/((x-1)*(3*x^2+x-1)*(9*x^2-7*x+1))', 1, [4, 16, 61, 304, 1546, 8107, 42748, 226240, 1198645, 6353944, 33688474, 178631251, 947215924, 5022815920]),
    ('A192469', 'Coefficient of x in the reduction by x^2->x+3 of the polynomial p(n,x)=1+x^n+x^(2n).', '-2*x*(x-1)*(3*x-1)/((3*x^2+x-1)*(9*x^2-7*x+1))', 1, [2, 8, 44, 224, 1178, 6200, 32786, 173600, 919988, 4877072, 25858754, 137115440, 727074530, 3855471416]),
    ('A192471', 'Constant term of the reduction by x^2->x+1 of the polynomial p(n,x)=1+x^n+x^(2n+1).', '-x*(2*x-1)*(x^3-3*x^2-x+2)/((x-1)*(x^2-3*x+1)*(x^2+x-1))', 1, [2, 5, 10, 24, 59, 150, 386, 1001, 2606, 6800, 17767, 46458, 121538, 318045]),
    ('A192472', 'Constant term of the reduction by x^2->x+1 of the polynomial p(n,x)=1+x^n+x^(2n+2).', '-x*(3*x^4-8*x^3-x^2+8*x-3)/((x-1)*(x^2-3*x+1)*(x^2+x-1))', 1, [3, 7, 15, 37, 93, 239, 619, 1611, 4203, 10981, 28713, 75115, 196563, 514463]),
    ('A192474', 'Constant term of the reduction by x^2->x+1 of the polynomial p(n,x)=1+x^(n+1)+x^(2n).', '-x*(2*x^4-2*x^3-9*x^2+11*x-3)/((x-1)*(x^2-3*x+1)*(x^2+x-1))', 1, [3, 4, 8, 17, 40, 98, 247, 632, 1632, 4237, 11036, 28802, 75259, 196796]),
    ('A192475', 'Coefficient of x in the reduction by x^2->x+1 of the polynomial p(n,x)=1+x^(n+1)+x^(2n).', '-x*(x^3-3*x^2-3*x+2)/((x^2-3*x+1)*(x^2+x-1))', 1, [2, 5, 11, 26, 63, 157, 398, 1021, 2639, 6854, 17855, 46601, 121770, 318421]),
]


def series_of_poly(bfun):
    """sum_{k>=0} b(k) y^k for b a polynomial in k."""
    k = sp.symbols('k', integer=True, nonnegative=True)
    res = 0
    for (deg,), c in sp.Poly(sp.expand(bfun(k)), k).terms():
        f = 1 / (1 - y)
        for _ in range(deg):
            f = sp.together(y * sp.diff(f, y))
        res += c * f
    return sp.together(res)


SEQ = {   # b(0), b(1), ... as in A192232: p(n, x) = b(0) + b(1) x + ... + b(n) x^n
    'triangular number sequence': lambda k: (k + 1) * (k + 2) / sp.Integer(2),
    '(n^2)': lambda k: (k + 1) ** 2,
    '(n^3)': lambda k: (k + 1) ** 3,
    'tetrahedral number sequence': lambda k: (k + 1) * (k + 2) * (k + 3) / sp.Integer(6),
    'hexagonal numbers sequence': lambda k: (k + 1) * (2 * k + 1),
    'pentagonal numbers sequence': lambda k: (k + 1) * (3 * k + 2) / sp.Integer(2),
    '(n^2+n+1)': lambda k: k * k + k + 1,
    '(3n-1)': lambda k: 3 * (k + 1) - 1,
    '(3n-2)': lambda k: 3 * (k + 1) - 2,
}


def family(nm):
    v = int(re.search(r'x\^2 ?-> ?x\+(\d)', nm).group(1))
    which = 'a' if re.match(r'(?i)(0-sequence|constant term)', nm) else 'b'
    m = re.match(r'[01]-sequence of reduction of (.*) by x\^2', nm)
    if m:
        G = series_of_poly(SEQ[m.group(1).strip()]).subs(y, x * t) / (1 - t)
    elif 'Chebyshev' in nm:
        G = 1 / (1 - 2 * x * t + t ** 2)
    elif 'A157751' in nm:                      # Bala: o.g.f. (1 + x z)/(1 - 2 z - x^2 z^2)
        G = (1 + x * t) / (1 - 2 * t - x ** 2 * t ** 2)
    elif re.search(r'\(x\+1\)\^n\+\(x-1\)\^n', nm):
        G = sp.Rational(1, 2) * (1 / (1 - (x + 1) * t) + 1 / (1 - (x - 1) * t))
    elif re.search(r'\(x\+2\)\^n ?\+ ?\(x-2\)\^n', nm):
        G = sp.Rational(1, 2) * (1 / (1 - (x + 2) * t) + 1 / (1 - (x - 2) * t))
    elif re.search(r'1\+x\^n\+x\^\(2n\)\.?$', nm):
        G = 1 / (1 - t) + 1 / (1 - x * t) + 1 / (1 - x ** 2 * t)
    elif '1+x^n+x^(2n+1)' in nm:
        G = 1 / (1 - t) + 1 / (1 - x * t) + x / (1 - x ** 2 * t)
    elif '1+x^n+x^(2n+2)' in nm:
        G = 1 / (1 - t) + 1 / (1 - x * t) + x ** 2 / (1 - x ** 2 * t)
    elif '1+x^(n+1)+x^(2n)' in nm:
        G = 1 / (1 - t) + x / (1 - x * t) + 1 / (1 - x ** 2 * t)
    else:
        raise ValueError(nm)
    return sp.together(G), v, which


def reduced(G, v, which):
    r1, r2 = (1 + sp.sqrt(1 + 4 * v)) / 2, (1 - sp.sqrt(1 + 4 * v)) / 2
    g1, g2 = G.subs(x, r1), G.subs(x, r2)
    R = (g1 - g2) / (r1 - r2) if which == 'b' else (r1 * g2 - r2 * g1) / (r1 - r2)
    return sp.cancel(sp.radsimp(sp.together(sp.expand(R))))


for a, nm, gf, off, data in ROWS:
    G, v, which = family(nm)
    R = reduced(G, v, which)
    claimed = sp.sympify(gf.replace('^', '**'), locals={'x': t})
    best = None
    for shift in (0, 1):                        # OEIS a(n) = (n - shift)-th reduced polynomial
        S = sp.cancel(R * t ** shift)
        ser = sp.series(S, t, 0, off + len(data)).removeO()
        if [ser.coeff(t, n) for n in range(off, off + len(data))] == data:
            low = sum(ser.coeff(t, n) * t ** n for n in range(off))
            assert sp.cancel(S - low - claimed) == 0, a
            best = shift
            break
    assert best is not None, a
    print(a, 'g.f. proved')
# A192345: the polynomials of A162516 (the entry says A161516), coefficient of x (the entry says constant term)
G = (1 - x * t) / (1 - 2 * x * t + (x ** 2 - x - 4) * t ** 2)
R = reduced(sp.together(G), 1, 'b')
ser = sp.series(R * t, t, 0, 15).removeO()
assert [ser.coeff(t, n) for n in range(1, 15)] == [0, 1, 2, 17, 48, 245, 850, 3709, 14016, 57817, 225890, 912473, 3610800, 14470637]
assert sp.cancel(R * t - sp.sympify('t**2*(3*t**2+1)/(9*t**4+6*t**3-10*t**2-2*t+1)')) == 0
Ra = reduced(sp.together(G), 1, 'a')
ser = sp.series(Ra, t, 0, 8).removeO()
assert [ser.coeff(t, n) for n in range(8)] == [1, 0, 5, 4, 49, 108, 637, 2024]   # A192344, same polynomials
print('A192345 g.f. proved (with the corrected definition)')
print(len(ROWS) + 1, 'empirical g.f.s proved')
