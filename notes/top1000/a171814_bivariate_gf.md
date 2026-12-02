# A171814 — Bala's conjectural bivariate g.f.: proved

**Status:** proved. This is a binomial convolution.
**Check:** `scripts/top1000/check_batch2.py` (rows 0..8, symbolic).

**Claim (P. Bala, Nov 10 2013).** With T(n,k) = C(n,k) A001700(n-k), where A001700(m) = C(2m+1, m+1),

    Sum_{n,k} T(n,k) x^k t^n = (1/(2t)) ( sqrt((1 - xt)/(1 - (4+x)t)) - 1 ).

**Proof.** Let C(u) = Sum_m C(2m+1, m) u^m. Since C(2m+1,m) = (1/2) C(2m+2, m+1), we have C(u) = (1/(2u)) ((1-4u)^(-1/2) - 1). For any sequence c_m,

    Sum_n t^n Sum_k C(n,k) x^k c_{n-k} = Sum_m c_m t^m / (1 - xt)^(m+1) = (1/(1-xt)) C(t/(1-xt)).

Substitute u = t/(1 - xt), so that 1 - 4u = (1 - (4+x)t)/(1 - xt). This gives

    (1/(1-xt)) * ((1-xt)/(2t)) * ( sqrt((1-xt)/(1-(4+x)t)) - 1 ),

which is the claimed function. QED.
