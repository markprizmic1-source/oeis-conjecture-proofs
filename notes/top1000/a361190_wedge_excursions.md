# A361190: the excursion exponent is 1 + π/arctan(√2)

**Bonus item.** Rank 2421, outside the top 1000.

**Status:** Kotesovec's conjecture is proved. The proof applies Denisov and Wachtel's local limit theorem for random walks in cones. As a corollary, the generating function is not D-finite.

Script: `scripts/top1000/check_a361190.py`.

## Statement

a(n) counts walks of 4n steps from (0,0) back to (0,0) that stay in the wedge W = {0 ≤ y ≤ x}, using the steps (1,1), (1,−1) and (−1,0). V. Kotesovec (Feb 2026) found numerically that

a(n) ~ c·2^{6n}/n^α, with α = 4.28853554307…,

and conjectured that α = 1 + π/arctan(√2).

## Proof

**1. Exact tilt.** Put weights x^i y^j on a step (i, j). The inventory xy + x/y + 1/x has its critical point at (x₀, y₀) = (1/√2, 1), where its value is ρ = 2√2. Every excursion has zero net displacement, so its total weight is x₀^0 y₀^0 = 1. Hence

a(n) = ρ^{4n} · P(τ > 4n, S_{4n} = 0) = 64^n · P(τ > 4n, S_{4n} = 0).

Here S is the random walk whose steps (1,1), (1,−1), (−1,0) have probabilities ¼, ¼, ½, and τ is its exit time from W. The script checks this identity exactly for n ≤ 8.

**2. Moments.** The tilted step has mean 0 and covariance diag(1, ½). It is bounded, so it has all moments.

**3. The wedge after decorrelation.** The map (x, y) ↦ (x, √2·y) gives the walk identity covariance. It sends W to the wedge {0 ≤ y′ ≤ √2·x′}, whose opening angle is θ = arctan(√2).

Equivalently, take quarter-plane coordinates (u, v) = (x−y, y). The steps become (0,1), (2,−1), (−1,0), and the tilted correlation coefficient is c = −1/√3. Then θ = arccos(−c) = arccos(1/√3) = arctan(√2), which is the Bostan–Raschel–Salvy formula.

**4. Local limit in the cone.** The lattice points of W are exactly those of the open translated cone {y > −½, y < x + ½}, and (0,0) lies inside it. Denisov and Wachtel, *Random walks in cones*, Ann. Probab. 43 (2015), Theorem 6, gives, for a centred walk with identity covariance in a two-dimensional cone of angle θ,

P(τ > m, S_m = 0) ~ κ·m^{−p−1}, with p = π/θ.

The walk has period 4, so the statement is taken along m = 4n. Bostan, Raschel and Salvy treat periodic small-step models (Gessel, Kreweras) the same way in *Non-D-finite excursions in the quarter plane*, JCTA 121 (2014), Section 2.

Combining this with step 1:

a(n) ~ c·64^n·n^{−(1+π/θ)}, so α = 1 + π/arctan(√2) = 1 + π/A195696. ∎

## Corollary: not D-finite

cos 2θ = −1/3. By Niven's theorem, θ/π is therefore irrational, and so is α. A D-finite generating function with integer coefficients is a G-function, and its coefficient asymptotics have rational exponents. This is the argument of Bostan, Raschel and Salvy (2014). So Σ a(n) t^n is not D-finite.

On the entry's question "Is this the same sequence as A217823?": A217823 lists only 7 terms (n ≤ 6), so the data cannot decide it. If A217823 were proved D-finite, the corollary would separate the two sequences.

## Numerical check

A floating-point dynamic program up to n = 300 gives local slopes of −log a(n)/64^n rising to 4.2753 at n = 300. A Richardson step on the O(1/n) correction gives 4.2883. The predicted value is 4.28853554…
