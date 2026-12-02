# A098384 (and A098348) — Bala's conjectural formulas

**Status:** all four formulas Bala lists as conjectural in A098384 (Apr 20 2012) hold. So does his conjectural formula in A098348.

**Prior art.** Open Math Agents has a Lean proof of the A098348 formula (`proofs/oeis-a098348.lean`). Under the reading of A098384 below, that formula is equivalent to formula (1) of A098384. So this note is not counted as a new result. It gives a one-page generating-function proof of all five formulas.

## Setting

H(a, r) is the number of ordered factorizations (factors > 1) of p^a q_1⋯q_r, with distinct primes p, q_i. A098348(n, k) = H(n−k+1, k−1).

A098384 row n holds the coefficients that generate column n+1 of A098348 by applying the binomial transform twice; see the %e line of A098384 and the %C line of A098385. Writing m = n−k for the column index:

  A098348(m+n+1, n+1) = H(m+1, n) = Σ_{j=0..n} C(m, j) 2^{m−j} T(n, j)   for all m ≥ 0.   (★)

H(m+1, n) is 2^m times a polynomial of degree ≤ n in m, and the functions C(m, j)2^{m−j} for j = 0..n are a basis of such sequences. So (★) determines row n uniquely.

## Lemma (e.g.f. of the counts)

Σ_{a≥0, r≥0} H(a, r) y^a x^r/r! = (1−y)/(2(1−y) − e^x).

A factorization into j factors places a multiset of the p's in each factor (factor 1/(1−y)) and a set of the q's (factor e^x), and every factor must be nonempty. So the series is Σ_j (e^x/(1−y) − 1)^j = 1/(2 − e^x/(1−y)). Extracting [y^a] for a ≥ 1 gives

  E_m(x) := Σ_r H(m+1, r) x^r/r! = 2^m e^x/(2 − e^x)^{m+2}.

## Theorem

Write E_m = F·(2 + G)^m with F = e^x/(2−e^x)² and 2 + G = 2/(2−e^x), so G = 2(e^x − 1)/(2 − e^x). Expanding by the binomial theorem gives (★) with

  Σ_n T(n, j) x^n/n! = F·G^j = 2^j e^x (e^x − 1)^j/(2 − e^x)^{j+2}.   (4)

This series has x-adic order j, so T(n, j) = 0 for j > n, as (★) requires. By uniqueness, these are the rows of A098384. This is Bala's column g.f. (4); note 2^j e^x(1−e^x)^j/(e^x−2)^{j+2} is the same function.

Consequences:

- **(3) E.g.f.** Σ_{n,k} T(n,k) t^k x^n/n! = F/(1 − tG) = e^x/((2 − e^x)(2t + 2 − (2t+1)e^x)).
- **(1) Closed form.** The column-k e.g.f. of A194649 is 2^k((e^x−1)/(2−e^x))^{k+1}. Its x-derivative is (k+1)·F·G^k, so A194649(n+1, k) = (k+1)T(n, k). Expanding (u/(1−u))^{k+1} with u = e^x − 1 and using i·C(i−1, k) = (k+1)C(i, k+1) gives T(n,k) = 2^k Σ_{i=k+1..n+1} C(i, k+1)(i−1)! S2(n+1, i).
- **(2) Recurrence** T(n,k) = 2kT(n−1,k−1) + 3(k+1)T(n−1,k) + (k+2)T(n−1,k+1). This is equivalent to the PDE ∂_x Γ = (2t+3)(Γ + tΓ_t) + (Γ + tΓ_t − Γ|_{t=0})/t for the e.g.f. Γ in (3). The PDE holds identically (checked symbolically).
- **A098348 (Bala).** Substituting T(k−1, j) = a(k, j) into (★) gives T(n,k) = Σ_{j=0..n−k} 2^{n−k−j} C(n−k, j) a(k, j), with a(k,j) = 2^j Σ_{i=j+1..k} C(i, j+1)(i−1)! S2(k, i). ∎

## Verification

`scripts/top1000/check_a098384.py` brute-forces H for m ≤ 6 and r ≤ 6. It inverts the double binomial transform and compares with (1), the listed rows, the e.g.f. (3), the column g.f. (4), the recurrence (2), and the PDE.
