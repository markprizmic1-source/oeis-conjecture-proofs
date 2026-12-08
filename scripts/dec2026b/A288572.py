#!/usr/bin/env python3
"""A288572: order of n^3 mod (n+1)^3; closed form, Israel's mod-16 claim, recurrence and g.f.
Write-up: notes/dec2026b/A288572.md."""
import sympy as sp
from sympy.ntheory import n_order


def closed(n):
    m = n + 1
    g = 3 if m % 3 == 0 else 1
    if m % 2:
        return 2 * m * m // g
    if m % 4 == 0:
        return m * m // g
    return (m * m // 2) // g


assert [n_order(n ** 3, (n + 1) ** 3) for n in range(2, 12)] == [6, 16, 50, 6, 98, 64, 54, 50, 242, 48]
assert all(n_order(n ** 3, (n + 1) ** 3) == closed(n) for n in range(2, 2000))
assert all((closed(n) % 16 == 0) if n % 4 == 3 else (closed(n) % 16 in (2, 6)) for n in range(2, 100000))
assert all(closed(n) == 2 * (n + 1) ** 2 for n in range(2, 10000) if n % 6 in (0, 4))
assert closed(4) == 50 != 2 * 4 ** 2                                  # the comment's 2*n^2 is a misprint
assert all(closed(n + 36) - 3 * closed(n + 24) + 3 * closed(n + 12) - closed(n) == 0 for n in range(2, 10000))
x = sp.symbols('x')
num = ('x*(x^36 + 2*x^35 + 2*x^33 + 2*x^32 + 6*x^31 + 16*x^30 + 50*x^29 + 6*x^28 + 98*x^27 + 64*x^26 + 54*x^25 + 47*x^24'
       ' + 236*x^23 + 48*x^22 + 332*x^21 + 92*x^20 + 132*x^19 + 208*x^18 + 428*x^17 + 36*x^16 + 428*x^15 + 208*x^14'
       ' + 132*x^13 + 95*x^12 + 338*x^11 + 48*x^10 + 242*x^9 + 50*x^8 + 54*x^7 + 64*x^6 + 98*x^5 + 6*x^4 + 50*x^3'
       ' + 16*x^2 + 6*x + 1)')
G = sp.sympify(num.replace('^', '**')) / (1 - x ** 12) ** 3
ser = sp.series(G, x, 0, 120).removeO()
assert ser.coeff(x, 0) == 0 and ser.coeff(x, 1) == 1
assert all(ser.coeff(x, n) == closed(n) for n in range(2, 120))
print('A288572: closed form for n < 2000; mod-16 claim, 2(n+1)^2, recurrence and g.f. confirmed')
