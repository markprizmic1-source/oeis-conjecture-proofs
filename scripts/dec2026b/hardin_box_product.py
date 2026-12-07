#!/usr/bin/env python3
"""Hardin's empirical product formula for nondecreasing R X C matrices over 0..n (A140901-A140943).
Write-up: notes/dec2026b/hardin_box_product.md.

H(p,q,r) = prod_{i=0}^{r-1} binomial(s,p+i) i! / (s-i)^(r-i-1), s = p+q+r-1, equals MacMahon's box count
B(p,q,r) = prod_{i=0}^{r-1} (p+q+i)! i! / ((p+i)! (q+i)!) for all p, q, r >= 1, hence is symmetric in p, q, r."""
from fractions import Fraction
from itertools import permutations
from math import comb, factorial

ENTRIES = {  # A-number: (rows R, columns C, first terms from n = 0)
    'A140901': (3, 5, [1, 56, 1176, 14112, 116424, 731808]),
    'A140902': (4, 5, [1, 126, 5292, 116424, 1646568, 16818516]),
    'A140903': (3, 6, [1, 84, 2520, 41580, 457380, 3737448]),
    'A140904': (4, 6, [1, 210, 13860, 457380, 9343620, 133613766]),
    'A140905': (5, 6, [1, 462, 60984, 3737448, 133613766, 3184461423]),
    'A140906': (6, 6, [1, 924, 226512, 24293412, 1447482465, 55197331332]),
    'A140907': (3, 7, [1, 120, 4950, 108900, 1557270, 16195608]),
    'A140908': (4, 7, [1, 330, 32670, 1557270, 44537922, 868489479]),
    'A140909': (5, 7, [1, 792, 169884, 16195608, 868489479, 30107635272]),
    'A140910': (6, 7, [1, 1716, 736164, 131589315, 12544848030, 739309710568]),
    'A140911': (7, 7, [1, 3432, 2760615, 877262100, 142174944340, 13710834632352]),
    'A140912': (3, 8, [1, 165, 9075, 259545, 4723719, 61408347]),
    'A140913': (4, 8, [1, 495, 70785, 4723719, 184225041, 4789851066]),
    'A140914': (5, 8, [1, 1287, 429429, 61408347, 4789851066, 235234907908]),
    'A140915': (6, 8, [1, 3003, 2147145, 614083470, 90474964580, 7997986868872]),
    'A140916': (7, 8, [1, 6435, 9202050, 4971151900, 1318349483880, 201299981193168]),
    'A140917': (8, 8, [1, 12870, 34763300, 33803832920, 15484613937936, 3940599631842016]),
    'A140918': (3, 9, [1, 220, 15730, 572572, 13026013, 208416208]),
    'A140919': (4, 9, [1, 715, 143143, 13026013, 677352676, 23029990984]),
    'A140920': (5, 9, [1, 2002, 1002001, 208416208, 23029990984, 1566039386912]),
    'A140921': (6, 9, [1, 5005, 5725720, 2530768240, 559299781040, 72261531710368]),
    'A140922': (7, 9, [1, 11440, 27810640, 24584605760, 10323075958624, 2424984388825856]),
    'A140923': (8, 9, [1, 24310, 118195220, 198520691512, 151561524301616, 62305564808355232]),
    'A140924': (9, 9, [1, 48620, 449141836, 1371597504992, 1832516612010448, 1274867710694037824]),
    'A140925': (2, 10, [1, 66, 1716, 26026, 273273, 2186184]),
    'A140926': (3, 10, [1, 286, 26026, 1184183, 33157124, 644195552]),
    'A140927': (4, 10, [1, 1001, 273273, 33157124, 2254684432, 98561919456]),
    'A140928': (5, 10, [1, 3003, 2186184, 644195552, 98561919456, 9095857138368]),
    'A140929': (6, 10, [1, 8008, 14158144, 9386849472, 3031952379456, 559611782036736]),
    'A140930': (7, 10, [1, 19448, 77364144, 108284013552, 69951472754592, 24648355308799872]),
    'A140931': (8, 10, [1, 43758, 367479684, 1028698128744, 1268665346776464, 819557814017595744]),
    'A140932': (9, 10, [1, 92378, 1551580888, 8291930371088, 18748054569029968, 21427584214357481888]),
    'A140933': (10, 10, [1, 184756, 5924217936, 58043512597616, 232187445047217296, 454924095627897307776]),
    'A140934': (2, 11, [1, 78, 2366, 41405, 496860, 4504864]),
    'A140935': (3, 11, [1, 364, 41405, 2318680, 78835120, 1837984512]),
    'A140936': (4, 11, [1, 1365, 496860, 78835120, 6892441920, 381644355456]),
    'A140937': (5, 11, [1, 4368, 4504864, 1837984512, 381644355456, 46960429261824]),
    'A140938': (6, 11, [1, 12376, 32821152, 31803696288, 14675134144320, 3792054662892288]),
    'A140939': (7, 11, [1, 31824, 200443464, 431621592480, 418241323113120, 216147115784860416]),
    'A140940': (8, 11, [1, 75582, 1057896060, 4783805983320, 9271015995674160, 9183250377581777952]),
    'A140941': (9, 11, [1, 167960, 4936848280, 44648855844320, 165848175033726640, 303282730418598205184]),
    'A140942': (10, 11, [1, 352716, 20734762776, 359423289546776, 2464759032039691296, 8048657076493567752960]),
    'A140943': (11, 11, [1, 705432, 79483257308, 2543610972177184, 31148053701600494400]),
}


def H(p, q, r):
    s = p + q + r - 1
    v = Fraction(1)
    for i in range(r):
        v *= Fraction(comb(s, p + i) * factorial(i), (s - i) ** (r - i - 1))
    return v


def B(p, q, r):                                   # MacMahon, in the product-over-one-side form
    v = Fraction(1)
    for i in range(r):
        v *= Fraction(factorial(p + q + i) * factorial(i), factorial(p + i) * factorial(q + i))
    return v


def B3(p, q, r):                                  # MacMahon's triple product, independently
    v = Fraction(1)
    for i in range(1, p + 1):
        for j in range(1, q + 1):
            for k in range(1, r + 1):
                v *= Fraction(i + j + k - 1, i + j + k - 2)
    return v


def count(R, C, n):                               # nondecreasing R X C matrices over 0..n, row by row
    from itertools import combinations_with_replacement as cwr
    rows = list(cwr(range(n + 1), C))
    v = {r: 1 for r in rows}
    for _ in range(R - 1):
        v = {s: sum(c for r, c in v.items() if all(r[j] <= s[j] for j in range(C))) for s in rows}
    return sum(v.values())


# 1. the identity H = B, and B = MacMahon's triple product, for all p, q, r <= 12; symmetry
for p in range(1, 13):
    for q in range(1, 13):
        for r in range(1, 13):
            assert H(p, q, r) == B(p, q, r) == B3(p, q, r), (p, q, r)
print('1. H(p,q,r) = B(p,q,r) = MacMahon triple product for 1 <= p,q,r <= 12 (so H is symmetric)')

# 2. the step of the proof: prod_{i<r} s!/(s-i)^(r-1-i) = prod_{j<r} (s-j)!
for s in range(1, 30):
    for r in range(1, s + 1):
        lhs = Fraction(1)
        rhs = 1
        for i in range(r):
            lhs *= Fraction(factorial(s), (s - i) ** (r - 1 - i))
            rhs *= factorial(s - i)
        assert lhs == rhs
print('2. prod_{i<r} s!/(s-i)^(r-1-i) = prod_{j<r} (s-j)! for s < 30')

# 3. the entries: the count of matrices equals B(R,C,n), and every permutation of (n,C,R) in H gives it
for a, (R, C, data) in ENTRIES.items():
    assert all(B(R, C, n) == t for n, t in enumerate(data)), a
    for n in range(0, 3):
        assert count(R, C, n) == B(R, C, n), (a, n)
    for n in range(1, 25):
        vals = {H(*perm) for perm in permutations((n, C, R))}
        assert vals == {B(R, C, n)}, (a, n)
print('3. all 43 entries: data = B(R,C,n); matrix counts = B(R,C,n) for n <= 2 (brute force); and Hardin\'s formula holds for every '
      'order of (n, C, R), n = 1..24')
print('OK')
