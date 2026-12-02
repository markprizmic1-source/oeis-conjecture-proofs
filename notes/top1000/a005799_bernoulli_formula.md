# A005799 — Bala's Bernoulli-number formula for the generalized Euler numbers of type 2ⁿ

**Status:** proved. Peter Bala's "Conjectures" block (Dec 21 2019) contains two statements. The continued fraction for the e.g.f. was later proved by Fu et al., as the entry notes. The second statement is proved here:

  a(n) = (−2)^{n+1} Σ_{k=0..⌊(n−1)/2⌋} C(n, 2k+1)·(2^{2n−2k} − 1)·B_{2n−2k}/(2n−2k),  n ≥ 1.

The argument also proves P. Luschny's formula a(n) = 2ⁿ Σ_k (−1)^k C(n,k) E_{n+k}(1) from the defining formula a(n) = 2^{−n} Σ_i C(n,i) A000364(i).

## Proof

Let μ be the probability measure ½ sech(πt/2) dt on ℝ. Since ∫ e^{iωt} dμ(t) = sech ω, its even moments are the secant numbers, ∫ t^{2i} dμ = A000364(i), and its odd moments vanish. Hence

  a(n) = 2^{−n} Σ_i C(n,i) ∫ t^{2i} dμ = 2^{−n} ∫ (1 + t²)ⁿ dμ(t).

The Euler polynomials have e.g.f. Σ E_m(x) z^m/m! = 2e^{xz}/(e^z+1) = e^{(x−½)z} sech(z/2) = ∫ e^{(x−½+it/2)z} dμ(t). So E_m(1) = 2^{−m} ∫ (1 + it)^m dμ, and

  2ⁿ Σ_k (−1)^k C(n,k) E_{n+k}(1) = 2ⁿ ∫ 2^{−n}(1+it)ⁿ (1 − (1+it)/2)ⁿ dμ = 2^{−n} ∫ (1+t²)ⁿ dμ = a(n).

This is Luschny's formula.

Now use the classical values E_m(1) = −E_m(0) = 2(2^{m+1} − 1)B_{m+1}/(m+1) for m ≥ 1; they vanish for even m ≥ 2. For n ≥ 1 only the terms with n + k odd survive. Write n + k + 1 = 2(n − j), so k = n − 2j − 1, (−1)^k = (−1)^{n+1} and C(n,k) = C(n, 2j+1). Then

  a(n) = 2ⁿ(−1)^{n+1} Σ_j C(n,2j+1) · 2(4^{n−j} − 1)B_{2n−2j}/(2n−2j),

which is Bala's formula. ∎

## Verification

`scripts/top1000/check_a005799.py` checks, for n < 30 (exact arithmetic):

* the defining formula against the data;
* Luschny's formula;
* the values E_m(1);
* Bala's formula.
