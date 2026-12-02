# A267482 — the general Gaussian-polynomial conjecture

**Status:** proved. The general-m conjecture stated in the entry is a direct consequence of the q-binomial theorem. Baruchel's conjecture was already proved there by W. Lang.

## Statement

For m, n ≥ 0 let N = n + ⌊m/2⌋. Then 2N + 1 = 2n + m + 1 − (m mod 2). Let g = g(m;n), which is mn for odd m and (2n+1)m/2 for even m; it equals m(2N+1−m)/2. Put

  G(m;n,x) = [t^m] (1+t) Π_{k=1..N} (1 + t² + 2t T_k(x/2)),

with T_k the Chebyshev polynomials of the first kind, and a(m;n,k) = [x^k] G(m;n,x).

**Conjecture (entry).** [2N+1, m]_q = Σ_{k=0..g} a(m;n,k)(1+q²)^k q^{g−k}.

## Proof

Put x = q + q^{−1}. Then 2T_k(x/2) = q^k + q^{−k}, so 1 + t² + 2tT_k(x/2) = (1 + tq^k)(1 + tq^{−k}). Hence

  (1+t) Π_{k=1..N} (1 + t² + 2tT_k(x/2)) = Π_{j=−N..N} (1 + tq^j) = Σ_m t^m q^{−Nm + m(m−1)/2} [2N+1, m]_q,

by the q-binomial theorem. Since −Nm + m(m−1)/2 = −g, we get G(m;n, q+q^{−1}) = q^{−g}[2N+1, m]_q. The left side has degree ≤ g in x, and q^g x^k = (1+q²)^k q^{g−k}. Multiplying by q^g gives the conjectured expansion. ∎

The entry itself is the case m = 1 ([2n+1, 1]_q, g = n).

## Verification

`scripts/top1000/check_a267482.py` checks the identity symbolically for 0 ≤ m ≤ 5 and 0 ≤ n ≤ 4.
