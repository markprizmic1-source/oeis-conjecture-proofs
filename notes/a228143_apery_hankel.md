# A228143 and its companion: Hankel determinants of the Apéry numbers

Mark V. Prizmic, 1 Dec 2026.

## Notation

- A_n = Σ C(n,k)² C(n+k,k)², the ζ(3) Apéry numbers (A005259).
- B_n = Σ C(n,k)² C(n+k,k), the ζ(2) Apéry numbers (A005258).
- a(n) = det[A_{i+j}] for 0 ≤ i,j ≤ n (this is A228143).
- b(n) = det[B_{i+j}] for 0 ≤ i,j ≤ n.
- φ = (1+√5)/2.

## Status of every claim on A228143

| # | Claim (source) | Status |
|---|---|---|
| 1 | 24ⁿ divides a(n) (Sun 2013) | **Proved earlier.** Zhu–Sun, IJNT 14(5) (2018), Thm 1.3 (arXiv:1609.06810). |
| 2 | a(n) > 0 (Sun) | **Follows from known work.** G. A. Edgar (arXiv:2005.10733) shows A_n = ∫₀^c xⁿφ(x)dx with φ > 0 on (0, c) and c = (1+√2)⁴. Heine's formula then gives a(n) > 0. Zhu–Sun said they could not prove positivity. The deduction is immediate, but we found no source that states it. |
| 3 | 10ⁿ divides b(n) (Sun) | **Proved earlier.** Zhu–Sun 2018, Thm 1.3. |
| 4 | b(n) > 0 (Sun) | **Proved here** (Theorem 1 plus Heine). New as far as we can find. |
| 5 | p divides b((p−1)/2) when ⌊p/10⌋ is odd and p ≢ 31, 39 (mod 40) (Sun) | **Open.** Verified for all p < 400 with no failures (primes.py). The J-fraction of B_n is not explicit: its coefficients have large unstructured primes (jfrac.py). |
| 6 | A(x/3)^{1/8} has integer coefficients (Bala 2018) | **Proved earlier** by AlphaProof Nexus (Tsoukalas et al., arXiv:2605.22763; Lean file oeis_228143_conjecture_1.lean), as R. Stephan's OEIS comment of May 2026 notes. |
| 7 | a(n)^{1/n²} → (1+√2)⁴/4 (Kotesovec) | **Proved here** (Corollary 2). It combines Edgar's density with Erdős–Turán and Stahl–Totik. |
| 8 (new) | b(n)^{1/n²} → 5√5/4 | **Proved here** (Corollary 2). |
| 9 (new) | B_n is a Stieltjes moment sequence (Wang–Zhu, arXiv:1612.04114, Conj. 5.2; suggested also by Sokal) | **False.** det[B_{i+j+1}] for 0 ≤ i,j ≤ 10 is negative (exact computation, ≈ −9.8·10⁵⁴). The measure of Theorem 1 puts mass ≈ 1/12 on [−φ⁻⁵, 0). |

## Theorem 1 (moment representation of B_n)

Let x₋ = −φ⁻⁵ and x₊ = φ⁵. There is a continuous function ρ on (x₋, 0) ∪ (0, x₊) such that:

- ρ(x) > 0 everywhere there;
- ρ is O(log) at 0 and at the two endpoints;
- B_n = ∫_{x₋}^{x₊} xⁿ ρ(x) dx for every n ≥ 0.

Explicitly, write Q for the ideal quadrilateral described below. Then:

- for x ∈ (0, x₊), ρ(x) = 5τ f(τ) / (2πi·x), where τ ∈ C₀ and t(τ) = 1/x;
- for x ∈ (x₋, 0), ρ(x) = −20(τ − 1/2) f(τ) / (2πi·x), where τ ∈ C₁ and t(τ) = 1/x.

Here

- t(τ) = q ∏(1−qⁿ)^{5(n/5)},
- f(τ) = ∏(1−qⁿ)² / ∏_{n ≡ ±1 (5)}(1−qⁿ)⁵ = Σ B_n t(τ)ⁿ,
- C₀ = {|τ − 1/5| = 1/5} and C₁ = {|τ − 9/20| = 1/20}.

### Proof

**1. Modular input.** This is Beukers 1987 (Zagier's sporadic case D).

- f has weight 1 on Γ₁(5): f(γτ) = (cτ+d) f(τ). Checked to 30 digits for τ ↦ τ+1, γ₀ = [[1,0],[5,1]] and δ = [[−9,5],[−20,11]] (checkmod2.py).
- t is a Hauptmodul with t(∞) = 0, t(0) = z₀ := φ⁻⁵, t(1/2) = z₁ := −φ⁵ and t(2/5) = ∞.
- f and t are absolutely convergent products of nonzero factors on H, so **f has no zeros on H**.
- u(z) = Σ B_n zⁿ solves the ODE [θ² − z(11θ²+11θ+3) − z²(θ+1)²]u = 0, where θ = z d/dz.
  - The exponents are 0, 0 at z₀ and at z₁, and 1, 1 at z = ∞.

**2. Fundamental domain.**

- Let Q be the ideal quadrilateral with vertices ∞, 0, 2/5, 1/2. Its sides are iℝ₊, C₀, C₁ and 1/2 + iℝ₊. Let Q′ = −Q̄.
- Q ∪ Q′ is a fundamental domain for Γ₁(5). The side pairings are τ+1, γ₀ (which carries C₀′ to C₀) and δ∘(τ+1) (which carries C₁′ to C₁).
- On C₀ we have γ₀(−τ̄) = τ, since that equation is equivalent to |τ − 1/5| = 1/5. On C₁ we have δ(1 − τ̄) = τ, equivalent to |τ − 9/20| = 1/20.
- Since t(−τ̄) is the complex conjugate of t(τ), t is real on all four sides.
- t maps Q conformally onto the upper half-plane. The sides map to (0, z₀), (z₀, ∞), (−∞, z₁) and (z₁, 0) respectively (numerics in tmap.py).

**3. The principal branch.**

- Define U(z) = f(τ(z)), with τ(z) taken in Q̄ ∪ Q̄′ (the edges ±1/2 + iℝ are glued, and f is 1-periodic).
- U is analytic on D = ℂ ∖ ((−∞, z₁] ∪ [z₀, ∞)), because Γ₁(5) has no elliptic points.
- U equals u near 0, so U is the analytic continuation of u to D.

**4. The jumps.** Take z ∈ (z₀, ∞) and τ ∈ C₀ with t(τ) = z.

- U(z+i0) = f(τ), and U(z−i0) = f(−τ̄).
- Since γ₀(−τ̄) = τ, we get f(−τ̄) = f(τ)/(1 − 5τ̄) = (1 − 5τ) f(τ), because |1 − 5τ| = 1 on C₀.
- Hence U(z+i0) − U(z−i0) = 5τ f(τ). This equals 2i·Im U(z+i0), so it is purely imaginary.
- It is nonzero, since τ ≠ 0 and f ≠ 0, and continuous on the connected arc C₀. So 5τf(τ)/i has constant sign: it is positive (for example 1.2352 at τ = 1/5 + e^{i}/5).

Now take z < z₁ and τ ∈ C₁.

- U(z−i0) = f(−τ̄) = f(1 − τ̄).
- Since δ(1 − τ̄) = τ, we get f(1 − τ̄) = (20τ − 9) f(τ), using |20τ − 9| = 1 on C₁.
- The jump is therefore −20(τ − 1/2) f(τ). The same argument shows (τ − 1/2) f(τ)/i is positive.

**5. Stieltjes inversion.**

- Put F(w) = U(1/w)/w. Then F is analytic on ℂ ∖ [x₋, x₊], equals Σ B_n w^{−n−1} for |w| > x₊, and is O(1/w) at ∞.
- By the exponents in step 1, F = O(log) near x₋, near x₊ and near 0 (z = ∞ corresponds to w = 0).
- Cauchy's formula on a contour shrinking to the cut gives F(w) = ∫ρ(x)dx/(w − x), where ρ = (F(x−i0) − F(x+i0))/(2πi). Since 1/(x+i0) = z − i0, this is the formula stated in the theorem.
- On (0, x₊), ρ = (5τf/i)/(2πx) > 0. On (x₋, 0), ρ = −20((τ−1/2)f/i)/(2πx) > 0, since x < 0.
- Expanding at w = ∞ gives the moment formula. ∎

**Numerical check** (density.py). Integrating xⁿρ along both arcs reproduces B₀, …, B₅ = 1, 3, 19, 147, 1251, 11253 to 8 digits. The negative piece contributes 0.0833333…, apparently exactly 1/12, to B₀.

## Corollary 1

b(n) > 0 for every n. By Heine's formula,

  b(n) = (1/(n+1)!) ∫ ∏ρ(x_k) ∏_{i<j}(x_i − x_j)² dx > 0.

Combined with Zhu–Sun, **b(n)/10ⁿ is a positive integer**, which completes Sun's conjecture. The same Heine argument applied to Edgar's density gives a(n) > 0; with Zhu–Sun this makes **a(n)/24ⁿ a positive integer**.

## Corollary 2 (asymptotics)

Let μ be a measure on a compact interval [α, β] with μ′ > 0 almost everywhere.

- By the Erdős–Turán criterion, μ is regular (Stahl–Totik, *General Orthogonal Polynomials*, Thm 4.1.1). Then γ_n^{1/n} → 1/cap = 4/(β − α) (Stahl–Totik, Thm 3.1.1).
- Since det_{0..n} = ∏_{k≤n} γ_k^{−2}, it follows that det^{1/n²} → (β − α)/4.

Applying this:

- With Edgar's measure on [0, (1+√2)⁴]: a(n)^{1/n²} → (1+√2)⁴/4. This is Kotesovec's conjecture.
- With Theorem 1, on [−φ⁻⁵, φ⁵]: b(n)^{1/n²} → (φ⁵ + φ⁻⁵)/4 = 5√5/4.
- Numerically, the recurrence coefficients α_k = D_k D_{k−2}/D_{k−1}² → 125/16 and ((1+√2)⁴/4)², as expected (asym.py).

## Not done

- Claim 5 (the prime-divisibility conjecture). The p-adic structure of B_n mod p would be needed. One candidate route is point counts on the elliptic fibration of the Laurent polynomial whose constant terms give B_n. We did not get a proof.
- An independent modular proof of Edgar's theorem (the Γ₀(6)+6 case). Here z₀ and c are elliptic points rather than cusps, and the simple jump argument does not apply directly (apery3.py is exploratory).

## Value

About 3–4/10.

- The new result is the positivity half of Sun's b(n) conjecture.
- The two asymptotic results follow via a short, clean modular-form argument.
- The disproof of the B-part of the Wang–Zhu/Sokal conjecture is a small but citable addition.

## Scripts

| Script | What it does |
|---|---|
| hank.py | exact Hankel determinants and shifted dets |
| primes.py | claim 5, mod p |
| modular.py | product form of f |
| tmap.py | where t is real |
| checkmod.py / checkmod2.py | modularity checks |
| density.py | moment check |
| asym.py | α_k limits |
| jfrac.py | J-fraction |
| apery3.py | Γ₀(6) exploration |

## Rigor note (added at review)
- The modularity of f and t on Γ₁(5), their product formulas and the ODE are standard: Beukers, *Irrationality proofs using modular forms*, Astérisque 147–148 (1987). Cite that rather than the 30-digit checks.
- The conformal-mapping picture of the Hauptmodul t on Q is standard for a genus-0 group without elliptic points. tmap.py only confirms which side maps to which interval.
- The positivity of each jump uses Schwarz reflection: U has real Taylor coefficients, so the jump is purely imaginary. It is nonzero, continuous on a connected arc, and has the sign checked at one point.
- Claim 2 (a(n) > 0) rests on Edgar's arXiv preprint, which has not been peer-reviewed.
