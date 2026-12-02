# A376628 — Bala's conjectural g.f. via the mock theta function nu: proved

**Status:** proved (telescoping plus a first-order q-difference equation).
**Check:** `scripts/top1000/check_batch2.py` (both identities, through q^59).

## Claim (P. Bala, Jan 03 2025)

Let G(q) = Sum_{k>=0} q^(k(k+1)) / Prod_{j=1..k} (1 - q^(2j-1)) be the g.f. of A376628. Let nu(q) = Sum_{n>=0} q^(n(n+1)) / (-q;q^2)_{n+1} be Ramanujan's mock theta function, the g.f. of A053254. The claim is

    G(q) = (1 + q nu(-q))/(1 + q) = 1 + Sum_{k>=0} q^(k+2) Prod_{j=1..k} (1 + q^(2j+1)).

## Proof

Write (a;Q)_k for the q-Pochhammer symbol to base Q. Since k(k+1) is even, nu(-q) = Sum_n q^(n(n+1)) / (q;q^2)_{n+1}.

**First equality.** Put t_k = q^(k(k+1))/(q;q^2)_k, so t_0 = 1, and use 1/(q;q^2)_k = (1 - q^(2k+1))/(q;q^2)_{k+1}. Then

    (1+q) G - 1 - q nu(-q)
      = Sum_k q^(k^2+k) [(1+q)(1 - q^(2k+1)) - q] / (q;q^2)_{k+1} - 1
      = Sum_k [q^(k^2+k)(1 - q^(2k+1)) - q^((k+1)(k+2))] / (q;q^2)_{k+1} - 1
      = Sum_{k>=0} t_k - Sum_{k>=0} t_{k+1} - 1 = t_0 - 1 = 0.

The telescoping is legitimate in Z[[q]] because t_k = O(q^(k(k+1))).

**Second equality.** Multiplying by 1 + q shows that it is equivalent to

    nu(-q) = Sum_{k>=0} q^k (-q;q^2)_k.        (*)

Let S(t) = Sum_{n>=0} (A;Q)_n t^n, with A = -q, Q = q^2. From (A;Q)_{n+1} = (A;Q)_n (1 - A Q^n) we get S(t) - 1 = t S(t) - A t S(tQ), that is,

    S(t) = 1/(1-t) - (A t/(1-t)) S(tQ).

Iterating gives S(t) = Sum_{m>=0} (-A t)^m Q^(m(m-1)/2) / (t;Q)_{m+1}. The iteration converges in Z[[q]] at t = q, because the m-th term is O(q^(m^2)). At t = q:
- (-A t)^m = q^(2m),
- Q^(m(m-1)/2) = q^(m^2 - m),
- (t;Q)_{m+1} = (q;q^2)_{m+1}.

So S(q) = Sum_m q^(m^2+m)/(q;q^2)_{m+1} = nu(-q). This is (*). QED.
