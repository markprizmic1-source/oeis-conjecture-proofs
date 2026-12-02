# A292042 — Bala's conjectural g.f. for Re((ix;x)_inf): proved

**Status:** proved, using Euler's identity at z = i.
**Check:** `scripts/top1000/check_batch4.py` (exact through x^79, with Gaussian-integer coefficients).

**Claim (P. Bala).** A(x) = Re((ix;x)_inf) equals (1/2) Sum_{n>=0} (-x)^(n(n-1)/2) / Prod_{k=1..n} (1 - x^k).

**Proof.**

1. The sign (-1)^(n(n-1)/2) takes the values 1, 1, -1, -1 for n ≡ 0, 1, 2, 3 (mod 4). These are exactly Re((1-i) i^n).

2. By Euler's identity Sum_n z^n x^(n(n-1)/2)/(x;x)_n = (-z;x)_inf at z = i, the right-hand side equals

       (1/2) Re( (1-i)(-i;x)_inf ) = (1/2) Re( (1-i)(1+i) Prod_{k>=1} (1 + i x^k) ) = Re( (-ix;x)_inf ).

3. (-ix;x)_inf = Prod_{k>=1} (1 + i x^k) is the coefficient-wise complex conjugate of (ix;x)_inf = Prod_{k>=1} (1 - i x^k). Conjugation does not change the real part, so the right-hand side is Re((ix;x)_inf). QED.
