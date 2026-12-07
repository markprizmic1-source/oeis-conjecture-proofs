#!/usr/bin/env python3
"""A001157: sigma_2(n) = sigma(n^2 rad(n)) / sigma(rad(n)) (Yanev's conjecture).  Proof in notes/dec2026b/A001157.md."""
from sympy import factorint, divisor_sigma

N = 10**5
for n in range(1, N + 1):
    fac = factorint(n)
    s2 = 1
    num = 1
    den = 1
    for p, e in fac.items():
        s2 *= (p**(2 * e + 2) - 1) // (p * p - 1)
        num *= (p**(2 * e + 2) - 1) // (p - 1)        # sigma(p^(2e+1))
        den *= p + 1                                   # sigma(p)
    assert num == s2 * den
    if n <= 2000:
        rad = 1
        for p in fac:
            rad *= p
        assert divisor_sigma(n, 2) == s2 and divisor_sigma(n * n * rad) == num and divisor_sigma(rad) == den
print("sigma_2(n) sigma(rad n) = sigma(n^2 rad n) for n <= %d: OK" % N)
print("OK")
