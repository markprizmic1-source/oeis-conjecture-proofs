# A163945 — Bala's conjectural g.f. sqrt(1+t)/(1+(1-4x)t)^(3/2): proved

**Status:** proved. This is a signed binomial transform.
**Check:** `scripts/top1000/check_batch2.py` (rows 0..8, symbolic).

**Claim (P. Bala, Nov 10 2013).** With T(n,k) = (-1)^(n-k) C(n,k) (2k+1)$, where (2k+1)$ = (2k+1)!/k!^2 is the swinging factorial,

    Sum_{n,k} T(n,k) x^k t^n = sqrt(1+t) / (1 + (1-4x)t)^(3/2).

**Proof.** Let s_k = (2k+1)!/k!^2 = (2k+1) C(2k,k). Then

    Sum_k s_k u^k = (1 + 2u d/du)(1-4u)^(-1/2) = (1-4u)^(-1/2) + 4u(1-4u)^(-3/2) = (1-4u)^(-3/2).

For any sequence s_k,

    Sum_n t^n Sum_k C(n,k)(-1)^(n-k) s_k x^k = Sum_k s_k (xt)^k / (1+t)^(k+1).

With u = xt/(1+t), this equals

    (1/(1+t)) (1 - 4xt/(1+t))^(-3/2) = (1+t)^(1/2) / (1 + t - 4xt)^(3/2).

QED.
