# A338328: a(n) is odd iff n is a power of 2

**Definition.** \[xⁿ](1 + n·x − A(x))^{2n−1} = 0 for n ≥ 1, with A = x + …

**Uniqueness mod 2.** The part of the coefficient that is linear in a(n) is −(2n−1)·a(n), and 2n−1 is odd. Every other term involves only earlier coefficients. So the solution mod 2 is unique.

**Proof.** Work over F₂ with the candidate S = Σ_{k≥0} x^{2^k}, which satisfies S² + S = x. From this:
- (1 + S)·S = x, so 1 + S = x/S;
- 1 + x + S = 1 + S² = (1 + S)² = x²/S².

Let F = 1 + n·x − S, reduced mod 2.
- **n even.** Then F = 1 + S, and F^{2n−1} = (x/S)^{2n−1} = x^{2n−1}·S^{1−2n}.
- **n odd.** Then F = 1 + x + S, and F^{2n−1} = x^{4n−2}·S^{−(4n−2)}.

Here x/S is a power series with constant term 1. In both cases the power of x out front exceeds n when n ≥ 2, so [xⁿ]F^{2n−1} = 0. For n = 1 the condition reads a(1) = 1, which S satisfies. Hence A ≡ S mod 2. ∎ (Checked against 18 terms.)

The mod-4 conjecture (a(n) ≡ 2 mod 4 iff n is twice a sum of two distinct powers of 2) is not addressed.

The sibling A337758 has leading coefficient −(n+1)·a(n), which is even when n is odd. So the same argument does not determine A mod 2 there.
