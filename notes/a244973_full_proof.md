# Sun's (pn)³ conjecture for A244973: proof for all n and all p ≥ 7

Mark Vladimir Prizmic (with Claude), December 2026

**Theorem.** Let a(n) = Σ_{k=0}^{n} (−1)^k C(n,k)² C(2k,k) (OEIS A244973). For every prime p ≥ 7 and every n ≥ 1,

  (a(pn) − a(n))/(pn)³ ∈ Z_p.

This is Z.-W. Sun's conjecture (arXiv:1610.03384, Conj. 5.6, stated for p > 5). Sun proved the case p ∤ n.

## Structure of the proof

1. **Reduction** (final.md, Proposition R; elementary). Let H(n) = Σ_{k≤n} (−1)^k C(2k,k)/k² and Φ(N) = p²H(pN) − H(N). If Φ(N) ∈ p^{t+3}Z_p whenever p^t | N, for all t ("KL"), then the theorem holds.

2. **One constant** (kl2.md, Theorem Λ; elementary). There is Λ = Λ_p ∈ Z_p with Φ(N) ≡ Λ·M₀(N) (mod p³N) for all N, where M₀(N) = Σ_{j<N} (−1)^j C(2j,j). So KL ⟺ Λ = 0.
   - KL₀ and KL₁ are proved independently in final.md (§3–5). This gives the theorem for p² ∤ n by elementary means only.

3. **Λ = 0** (lambda.md).
   - **Steps 1–2 (elementary).** p²G(x) − G(x^p) = y(x^p)·B̃(x), where G = Σ (−1)^k C(2k,k) x^k/k², y = (1+4x)^{−1/2} and B̃ is rigid analytic on {|x| ≤ 1, |1+4x| = 1}. Moreover Λ = B̃(1) = (5/p)√5·D(c₁), with c₁ = −φ^{−2} the point over x = 1 on the c-line x = −c/(1+c)².
   - **Steps 3–4 (Coleman integration).** D(c₁) = p²𝔊(c₁) − 𝔊(σc₁), where 𝔊 = −2Li₂(−c) − 2log²(1+c). Here 𝔊(c₁) = −2(Li₂,p(φ^{−2}) + log_p²φ) = 0, by the p-adic dilogarithm functional equations together with ζ_p(2) = 0. Also 𝔊(c₂) = 0.

## Verification
- Every elementary step is checked numerically (final.md §6; kl2.md §4).
- The analytic identification in lambda.md is tested on the weight-1 analogue, where the predicted constant −2(5/p)(p − (5/p))√5·log_pφ is nonzero. It matches exactly mod p⁴ for p = 13, 17, 19, 23, 29, 31 and to available precision for p = 7, 11.
- The Coleman identity Li₂,p(φ^{−2}) = −log_p²φ is confirmed mod p⁸ for p = 11, 19, 29 by an independent Frobenius computation.
- Sun's conjecture itself is checked directly:
  - p ≤ 19 for small n;
  - p = 7 at n = 49, 98, 147, 196 (mod 7⁹);
  - all n with v_p(n) ≤ T, via exact computation of Φ(p^T) (kl2.md §4).

## Caveats
- The final step relies on standard results of Coleman integration (functoriality under rigid Frobenius lifts, the identity principle, Li₂ functional equations with Li₂(1) = 0). These are cited, not reproved.
- The work has not been refereed.
- The part p² ∤ n (final.md) does not depend on Coleman theory.

Files:
- final.md (reduction, KL₀, KL₁)
- kl2.md (Theorem Λ)
- lambda.md (Λ = 0)
- lam/calib.py, lam/calib2.py, lam/coleman_li2.py
- kl2/*.py
- r4/*.py
