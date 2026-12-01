# Congruences for cube-root powers of the series Σ (2n+1) cⁿ x^{n(n+1)/2}

Mark Vladimir Prizmic, 1 December 2026

## The conjectures

Peter Bala (OEIS, 2021) conjectured the following congruences. Each was checked by him up to n = 200.

| Sequence | Generating function | Conjecture |
|---|---|---|
| A193236 | (Σ (−3)ⁿ(2n+1) x^{T_n})^{−1/3} | a(5n+4) ≡ 0 (mod 5), a(7n+5) ≡ 0 (mod 7) |
| A193237 | (Σ (2n+1) 3ⁿ (−x)^{T_n})^{−1/3} | a(5n+4) ≡ 0 (mod 5), a(7n+5) ≡ 0 (mod 7) |
| A202210 | (Σ 3ⁿ(2n+1) x^{T_n})^{1/3} | a(5n+4) ≡ 0 (mod 5) |
| A111984 | (Σ (2n+1) 8ⁿ x^{T_n})^{1/3} | a(5n+4) ≡ 0 (mod 5) |
| A202438 | (Σ 9ⁿ(2n+1)(−x)^{T_n})^{−1/3} | a(7n+5) ≡ 0 (mod 7); also a(25n+24) ≡ 0 (mod 25) |

Here T_n = n(n+1)/2. We prove all the mod 5 and mod 7 statements, in a stronger form: they hold for every integer c and either sign. The mod 25 statement for A202438 is left open.

## Theorem

Let c be an integer and ε = ±1. Put

  F(x) = Σ_{n≥0} (2n+1) cⁿ ε^{T_n} x^{T_n} ∈ 1 + xZ[[x]].

Let a(N) be the coefficients of F^{α}. Then:

- **(i)** If α = 1/3 or α = −1/3, then a(5n+4) ≡ 0 (mod 5) for all n ≥ 0.
- **(ii)** If α = −1/3, then a(7n+5) ≡ 0 (mod 7) for all n ≥ 0.

(When the a(N) are integers, as they are for the five sequences above, these are ordinary congruences. In general they hold in Z₍ₚ₎, the rationals whose denominators are prime to p.)

## Proof

**Step 1 (p-integrality).** Let p ∈ {5, 7} and β ∈ Z₍ₚ₎. Then each binomial coefficient C(β, j) lies in Z₍ₚ₎. Since F − 1 has integer coefficients, F^β = Σ_j C(β, j)(F − 1)^j lies in Z₍ₚ₎[[x]]. Rational powers of power series with constant term 1 satisfy the usual exponent laws, so F^{β+γ} = F^β F^γ.

**Step 2 (Frobenius).** For any G ∈ Z₍ₚ₎[[x]], G^p ≡ G(x^p) (mod p). This holds coefficientwise because reduction mod p is a ring map to F_p[[x]], where the p-th power map is additive and fixes F_p.

**Step 3 (splitting off a p-th power).** Write α = k − p·γ with k a nonnegative integer and γ ∈ Z₍ₚ₎:

| Case | Decomposition | k |
|---|---|---|
| α = 1/3, p = 5 | 1/3 = 2 − 5·(1/3) | 2 |
| α = −1/3, p = 5 | −1/3 = 3 − 5·(2/3) | 3 |
| α = −1/3, p = 7 | −1/3 = 2 − 7·(1/3) | 2 |

Then F^α = F^k · (F^{−γ})^p. By Step 2, (F^{−γ})^p ≡ B(x^p) (mod p) for some B = Σ b_j x^j in Z₍ₚ₎[[x]]. Hence

  a(pn + r) ≡ Σ_j b_j · [x^{p(n−j)+r}] F^k (mod p).

So it is enough to show that **[x^M] F^k ≡ 0 (mod p) for every M ≡ r (mod p)**, where r = 4 for p = 5 and r = 5 for p = 7.

**Step 4 (sums of squares).** Expanding the k-th power,

  [x^M] F^k = c^{(·)} ε^M · Σ (2n₁+1)⋯(2n_k+1) c^{n₁+⋯+n_k},

where the sum runs over all tuples (n₁, …, n_k) of nonnegative integers with T_{n₁} + ⋯ + T_{n_k} = M. Put y_i = 2n_i + 1. Since 8T_n + 1 = (2n+1)², the constraint becomes

  y₁² + ⋯ + y_k² = 8M + k.

Each summand contains the factor y₁⋯y_k. So it is enough to show that **some y_i is divisible by p**. The squares mod 5 are {0, 1, 4} and the squares mod 7 are {0, 1, 2, 4}.

- **p = 5, k = 2, M ≡ 4.** We need y₁² + y₂² ≡ 34 ≡ 4 (mod 5). The only ways to write 4 as a sum of two elements of {0, 1, 4} are 0 + 4 and 4 + 0. So 5 divides y₁ or y₂.
- **p = 5, k = 3, M ≡ 4.** We need y₁² + y₂² + y₃² ≡ 35 ≡ 0 (mod 5). The only multisets of three elements of {0, 1, 4} summing to 0 mod 5 are {0, 0, 0} and {0, 1, 4}. Each contains 0.
- **p = 7, k = 2, M ≡ 5.** We need y₁² + y₂² ≡ 42 ≡ 0 (mod 7). Since −1 is not a square mod 7 (7 ≡ 3 mod 4), y₁² ≡ −y₂² forces y₁ ≡ y₂ ≡ 0 (mod 7).

So every summand is ≡ 0 (mod p), and therefore [x^M] F^k ≡ 0. By Step 3 this proves the theorem. ∎

## Corollary

These conjectures are true:

- A193236 and A193237: both the mod 5 and the mod 7 statements (α = −1/3).
- A202210 and A111984: the mod 5 statement (α = 1/3).
- A202438: the mod 7 statement (α = −1/3).

## Remarks

1. **Why α = 1/3 gives nothing mod 7.** Here 1/3 ≡ 5 (mod 7), so k = 5. Five squares summing to 8M + 5 do not force a zero mod 7. This matches the numerics: a(7n+5) mod 7 is not identically zero for A202210 or A111984.
2. **The value of c plays no role.** The proof applies to any integer c and either sign. More generally, the same argument works for any exponent α ∈ Z₍ₚ₎, prime p and residue r for which the "k squares ≡ 8r + k (mod p)" condition forces some coordinate to be ≡ 0 (mod p).
3. **Mod 25 (A202438) is still open.** The same reduction mod 25 would need [x^{5m+4}] F⁸ ≡ 0 (mod 25), which is false. A finer argument is needed, for example one using the specific base 9 = 3², modular forms, or Radu's algorithm.

## Verification

check.py computes 500 coefficients of each series in exact rational arithmetic. It confirms that:
- all coefficients are integers;
- each proved congruence holds;
- the key lemma [x^M] F^k ≡ 0 (mod p) holds;
- the mod 25 shortcut fails, as stated in Remark 3.
