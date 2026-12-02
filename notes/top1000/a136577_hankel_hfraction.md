# A136577 (and A136576, A086616) — the conjectured Hankel transform

**Status:** proved, but the main identity is prior art. The A136576/A136577 Hankel identity also has a formal Lean proof in open-math-agents (`proofs/oeis-a136576.lean`, statement credited to @connoranderson). This note gives an independent proof via H-fractions, which also covers Barry's A086616 comment. Three claims are settled:

* A136577 is the Hankel transform of A136576(n+1). This is the "conjecture" in the names and comments of A136577 and A136576.
* P. Barry's comment in A136577 that a(n+1) is the Hankel transform of A086616.
* Barry's matching comment in A086616.

Neither sequence has a J-fraction, because every fourth Hankel determinant vanishes. The proof uses Han's Hankel continued fractions (H-fractions), which allow such zeros. Both H-fractions are periodic.

## Statement

Let c(n) be the period-8 sequence 1, 1, 0, −1, −1, −1, 0, 1, …. It is the trigonometric factor (½ − √2/2)cos(3πn/4) + (½ + √2/2)cos(πn/4) in the A136577 formula, and it satisfies c(n+4) = −c(n). Let A(n) = 4^{⌊n²/4⌋} c(n), the A136577 formula. Write H_n(F) = det(f_{i+j})_{0≤i,j≤n−1}, with H_0 = 1.

**Theorem.**
1. With S(x) = Σ A136576(n+1)xⁿ = (√(1+4x−4x²) + 4x² − 2x − 1)/(8x³), H_{n+1}(S) = A(n) for all n ≥ 0.
2. With P(x) = (1 − x − √(1−6x+x²))/(2x(1−x)), the g.f. of A086616, H_n(P) = A(n) for all n ≥ 0.

## Han's theorem

Every power series F has a unique H-fraction

  F = v₀x^{k₀}/(1 + u₁(x)x − v₁x^{k₀+k₁+2}/(1 + u₂(x)x − v₂x^{k₁+k₂+2}/(1 + ⋯))),

with v_j ≠ 0 and deg u_{j+1} ≤ k_j. Put s_j = k₀ + ⋯ + k_{j−1} + j and ε_j = Σ_{i<j} k_i(k_i+1)/2. Then H_n(F) = 0 unless n is some s_j, and

  H_{s_j}(F) = (−1)^{ε_j} Π_{i<j} v_i^{s_j − s_i}

(G.-N. Han, Adv. Math. 303 (2016), Theorem 2.1). Equivalently, F_0 = F and F_{j+1} = (1 + u_{j+1}x − v_j x^{k_j}/F_j)/x^{k_j+2}, where F_j = v_j x^{k_j}(1 + O(x)).

## Proof

**H-fraction of S.** Let Δ = 1 + 4x − 4x². Exact computation in ℚ(x)(√Δ) gives:

* F₀ = S, with (k, v, u) = (0, 1, 3);
* F₁ = (√Δ + 2x² − 2x − 1)/(2x²(x−1)) = 1 − 3x + 9x² − ⋯, with (0, 1, 3);
* F₂ = (√Δ + 4x² − 2x − 1)/(2x²(x−1)) = −4x + ⋯, with (1, −4, 2 − 4x);
* F₃ = −(√Δ + 4x² − 2x − 1)/(2x³) = −4S = −4 + ⋯, with (0, −4, 3).

Since F₃ = −4F₀ and the step only uses v x^k/F, we get F₄ = F₁. Hence the data repeats with period 3 from j = 1: (0,1), (1,−4), (0,−4), ….

So s_{3m+1} = 4m+1, s_{3m+2} = 4m+2 and s_{3m+3} = 4m+4, and H_n(S) = 0 for n ≡ 3 (mod 4). In any window j, j+1, j+2 with j ≥ 1, exactly one k_i equals 1. So ε rises by 1 and

  H_{s_{j+3}}/H_{s_j} = −Π_{i<j} v_i⁴ · Π_{i=j}^{j+2} v_i^{s_{j+3} − s_i}.

The cases j ≡ 1, 2, 0 (mod 3) give −4^{8m}·4⁴, −4^{8m}·4⁶ and −4^{8m+4}·4⁶ respectively. In every case this is −4^{2s_j+2}. Hence H_{n+4}(S) = −4^{2n+2}H_n(S) for all n ≥ 1. The initial values are H₁ = 1, H₂ = 1, H₃ = 0 and H₄ = (−1)¹·1·1·4² = −16.

The closed form satisfies the same relation. Indeed ⌊(m+4)²/4⌋ − ⌊m²/4⌋ = 2m+4 and c(m+4) = −c(m), so A(n+4) = −4^{2n+4}A(n). With m = n − 1 this is the relation above. Since H_{n+1}(S) and A(n) agree for n = 0, 1, 2, 3, part 1 follows.

**H-fraction of P.** Here Δ′ = 1 − 6x + x², and in the same way:

* F₀ = P, with (0, 1, −3);
* F₁ = (−(x²+4x−1) + (x−1)√Δ′)/(2x²), with (1, 4, −x−4);
* F₂ = F₁/x, with (0, 4, −4);
* F₃ = ((x²−4x+1) + (x−1)√Δ′)/(2x²), with (0, 1, −4);
* F₄ = F₁.

The resulting s_j are 1, 3, 4, 5, 7, 8, …, so H_n(P) = 0 for n ≡ 2 (mod 4). The same window count gives H_{n+4}(P) = −4^{2n+4}H_n(P), with H₀ = 1, H₁ = 1, H₂ = 0 and H₃ = −16. That is part 2. ∎

## Verification

`scripts/top1000/check_a136577.py` checks:

* each H-fraction step symbolically, including the leading terms and F₄ = F₁, for both series;
* Han's product formula against the closed form for n < 400;
* direct Hankel determinants for n ≤ 18;
* the listed data of A136576, A086616 and A136577.

## Reference

G.-N. Han, Hankel continued fraction and its applications, Adv. Math. 303 (2016) 295–321.
