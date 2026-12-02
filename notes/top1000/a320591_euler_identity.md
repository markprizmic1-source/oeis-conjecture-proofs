# A320591 — Bala's conjectural o.g.f. for Prod (1 + x^k/(1+x)^k): proved

**Status:** proved. It is Euler's identity, after the substitution y = x/(1+x).
**Check:** `scripts/top1000/check_batch2.py` (exact series through x^29, both forms).

**Claim (P. Bala).**

    Prod_{k>=1} (1 + x^k/(1+x)^k) = (1/2) Sum_{n>=0} x^(n(n-1)/2) (1+x)^n / Prod_{k=1..n} ((1+x)^k - x^k).

**Proof.** Put y = x/(1+x) = x - x^2 + ..., a valid substitution in Z[[x]]. Since (1+x)^k - x^k = (1+x)^k (1 - y^k), the n-th summand on the right is

    x^(n(n-1)/2) (1+x)^n / ((1+x)^(n(n+1)/2) (y;y)_n) = y^(n(n-1)/2) / (y;y)_n,

because x^(n(n-1)/2) = y^(n(n-1)/2) (1+x)^(n(n-1)/2) and n(n-1)/2 + n - n(n+1)/2 = 0. Euler's identity Sum_n y^(n(n-1)/2) z^n / (y;y)_n = Prod_{k>=0} (1 + z y^k) at z = 1 gives

    Sum_n y^(n(n-1)/2)/(y;y)_n = 2 Prod_{k>=1} (1 + y^k).

The left side of the claim is Prod (1 + y^k). QED.
