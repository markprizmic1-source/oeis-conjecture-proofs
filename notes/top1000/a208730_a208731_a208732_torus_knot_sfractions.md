# A208730, A208731, A208732 — Bala's S-fractions for Hikami's sequences b_n(5), b_n(7), b_n(9)

**Status:** proved (all three conjectured S-fractions, Peter Bala, Mar 01 2012). The case p = 3 is A079144, which Bala proved; the argument below covers every odd p ≥ 3. **Data error found:** A208731 lists a(7) = 11842303; the correct value is 1184112303 (two digits dropped).

## Statement

For odd p ≥ 3 let

* K_p(n) = (2n−1)! · [x^{2n−1}] ½ sin(2x)/cos(px), n ≥ 1 (Kashaev's invariant of the (p,2) torus knot: A002439, A208679, A208680, A208681 for p = 3, 5, 7, 9);
* b_p(n) = Σ_{k=0..n} C(n,k) c^{n−k} d^k K_p(k+1), with c = (p−2)²/(8p) and d = 1/(8p).

For p = 5, 7, 9 this is the formula given in A208730, A208731, A208732 (e.g. a(n) = (9/40)^n Σ C(n,k) A208679(k+1)/9^k), and it reproduces the listed data, apart from the misprint noted above. For p = 3 it is A079144.

**Theorem.** Σ_{n≥0} b_p(n) xⁿ = 1/(1 − α₁x/(1 − α₂x/(1 − α₃x/(1 − ⋯)))), with

  α_{2n−1} = n(pn−1)/2,  α_{2n} = n(pn+1)/2.

For p = 5, 7, 9 these are the conjectured coefficients 2, 3, 9, 11, …; 3, 4, 13, 15, …; 4, 5, 17, 19, ….

## Proof

**Step 1 (a parametric J-fraction).** For a parameter θ define M_k(θ) by

  sin(θz)/(θ cos z) = Σ_{k≥0} M_k(θ) z^{2k+1}/(2k+1)!.

*Claim:* Σ_k M_k(θ) y^k = 1/(1 − β₀y − γ₁y²/(1 − β₁y − γ₂y²/(1 − ⋯))), where

  β_n = 8n² + 8n + 3 − θ²,  γ_n = 4n²(4n² − θ²).

Take 0 < θ < 1 first. Let f(x) = sinh(πx)/(cosh 2πx + cos πθ) and w(x) = x f(x) on x > 0.

* *Fourier integral.* f is odd, decays like e^{−π|x|}, and f(x+i) = −f(x). In the strip 0 < Im x < 1 it has simple poles at i(1∓θ)/2. There the residues of e^{2ixz}f(x) are ±e^{−(1∓θ)z}/(4π sin(πθ/2)). Shifting the line of integration by i gives (1 + e^{−2z}) ∫_ℝ e^{2ixz} f(x) dx = 2πi Σ Res. Hence, for real z,

  ∫_0^∞ sin(2xz) f(x) dx = sinh(θz)/(4 sin(πθ/2) cosh z).

* *Moments.* Expand both sides in z. With m₀ = ∫_0^∞ w = θ/(8 sin(πθ/2)), this gives (1/m₀) ∫_0^∞ (4x²)^k w(x) dx = M_k(θ) for all k. (The right-hand side above equals Σ_k (−1)^k M_k z^{2k+1}/(2k+1)! times θ/(4 sin(πθ/2)).)
* *Identification.* Use |Γ(½+ix)|² = π/cosh πx, |Γ(2ix)|² = π/(2x sinh 2πx) and |Γ(b+ix)Γ(1−b+ix)|² = 2π²/(cosh 2πx − cos 2πb). Then w is a constant multiple of the continuous dual Hahn weight |Γ(a+ix)Γ(b+ix)Γ(c+ix)/Γ(2ix)|² with a = ½, b = (1−θ)/2, c = (1+θ)/2, all positive.
* *Recurrence.* By Koekoek–Lesky–Swarttouw §9.3, the monic orthogonal polynomials in y′ = x² satisfy y′pₙ = p_{n+1} + (Aₙ + Cₙ − a²)pₙ + A_{n−1}Cₙ p_{n−1}, with Aₙ = (n+a+b)(n+a+c) and Cₙ = n(n+b+c−1). Here Aₙ + Cₙ − a² = 2n² + 2n + ¾ − θ²/4 and A_{n−1}Cₙ = n²(n² − θ²/4). In the variable y = 4x² the recurrence coefficients become β_n and γ_n above.
* *J-fraction.* The moments of a positive measure have the J-fraction built from the recurrence coefficients of its monic orthogonal polynomials (Stieltjes; Flajolet 1980). This proves the claim for 0 < θ < 1. For each fixed order, both sides are polynomials in θ², so the claim holds for all θ.

**Step 2 (scaling).** Put θ = 2/p and x = z/p. Then ½ sin(2x)/cos(px) = (1/p)·sin(θz)/(θ cos z), so K_p(k+1) = p^{2k} M_k(2/p). The series Σ_k K_p(k+1) y^k therefore has the J-fraction with coefficients p²β_n and p⁴γ_n.

**Step 3 (binomial transform).** If L is the linear functional with L(t^k) = K_p(k+1), then b_p(n) = L((c + d t)ⁿ). An affine change of variable t ↦ c + dt maps orthogonal polynomials to orthogonal polynomials. So b_p has J-fraction coefficients

  β′_n = c + d p² β_n = (2pn² + 2pn + p − 1)/2,  γ′_n = d² p⁴ γ_n = n²(p²n² − 1)/4.

**Step 4 (contraction).** The even contraction of the S-fraction with coefficients α_k is the J-fraction with b₀ = α₁, b_n = α_{2n} + α_{2n+1} and λ_n = α_{2n−1}α_{2n}. For the α_k of the theorem these are α₁ = (p−1)/2 = β′₀, α_{2n} + α_{2n+1} = (2pn² + 2pn + p − 1)/2 = β′_n and α_{2n−1}α_{2n} = n²(p²n² − 1)/4 = γ′_n. Two power series with the same J-fraction are equal. ∎

## Data correction for A208731

The entry's binomial-sum formula gives a(7) = 1184112303, and so does the S-fraction. The listed a(8) = 113649275901 and all later terms agree with the formula; only a(7) is misprinted (11842303).

## Verification

`scripts/top1000/check_a208730_2.py` (exact arithmetic, uses `sfrac.py`) checks:

* the J-fraction of Step 1 for eight values of θ (11 levels each);
* that K_p matches the OEIS data of A002439, A208679, A208680 and A208681;
* that b_p(n) is an integer and matches the data of A079144, A208730, A208731 (corrected a(7)) and A208732;
* that the S-fraction coefficients are n(pn∓1)/2 for 22 levels, for p = 3, 5, 7, 9;
* numerically (mpmath quadrature) that the moments of 4x² under w are M₀, …, M₅.

## References

* K. Hikami, Volume conjecture and asymptotic expansion of q-series, Experimental Math. 12 (2003), no. 3 (Table 2: b_n(m)).
* R. Koekoek, P. A. Lesky, R. F. Swarttouw, *Hypergeometric Orthogonal Polynomials and Their q-Analogues*, Springer 2010, §9.3 (continuous dual Hahn).
* P. Flajolet, Combinatorial aspects of continued fractions, Discrete Math. 32 (1980) 125–161.
