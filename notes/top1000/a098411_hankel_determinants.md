# A098411: Hankel determinants of 1/√(1 − 16x + 48x²)

**Bonus item.** Rank 1373 in the December 2026 ranking, so outside the top 1000.

**Sequence.** a(n) = Σ_k 3^k·C(2k,k)·C(2n−2k,n−k), with g.f. 1/√((1−4x)(1−12x)).

**Conjecture (comment in the entry, citing Nguyen–Taggart).** det[a(i+j)]_{i,j=0..n} = b(n)·b(n+1)/2 with b(n) = A139685(n).

**Status.** As written, the comment is **false for every n ≥ 9**. The correct evaluation is

  det[a(i+j)]_{i,j=0..n} = 2^{n(n+2)} = 2^{(n+1)²−1}.

Equivalently, the comment's formula holds with b(n) = 2^{n(n+1)/2} (A006125(n+1)) in place of A139685(n).

**Prior art.** Nguyen and Taggart already call this match a *false match* in their paper ("Mining the Online Encyclopedia of Integer Sequences", 2013, Conjecture 7). Their stated conjecture uses A002416 (2^{n²}). What is added here is a short proof of the true value and the exact range where the comment's version holds.

## Proof of the evaluation

Let s = √(1 − 16x + 48x²) and G = (1 − 8x − s)/(8x²).

- G is the power-series root of 4x²G² − (1 − 8x)G + 1 = 0, so G = 1/(1 − 8x − 4x²G).
- 1 − 8x − 8x²G = s.

Hence the g.f. has the J-fraction

  Σ a(n)xⁿ = 1/s = 1/(1 − 8x − 8x²/(1 − 8x − 4x²/(1 − 8x − 4x²/⋯))),

that is, b_k = 8 for all k, λ_1 = 8 and λ_k = 4 for k ≥ 2.

By the Hankel–J-fraction theorem (Krattenthaler, *Advanced determinant calculus: a complement*, Thm 29),

  det[a(i+j)]_{0..n} = Π_{k=1}^{n} λ_k^{n+1−k} = 8^n·4^{n(n−1)/2} = 2^{n²+2n}. ∎

## Why the A139685 version fails

A139685(n) counts n×n symmetric 0/1 matrices with every row sum ≤ 9.
- For n ≤ 9 every symmetric 0/1 matrix qualifies, so A139685(n) = 2^{n(n+1)/2}.
- For n ≥ 10 the all-ones matrix is excluded, so A139685(n) < 2^{n(n+1)/2}.

Hence b(n)b(n+1)/2 = 2^{(n+1)²−1} exactly when n + 1 ≤ 9, that is, for n ≤ 8. For every n ≥ 9 the right side is strictly smaller than the determinant.

## Check

`scripts/top1000/check_a098411.py` checks the following:
- The determinants equal 2^{n(n+2)} for n ≤ 15.
- The J-fraction reproduces a(0..29).
- With the 16 listed terms of A139685, the comment's formula holds exactly for n = 0..8 and fails for n = 9..14.

## Suggested OEIS edit

Replace the comment with: "det[a(i+j)]_{i,j=0..n} = 2^(n*(n+2)) = A002416(n+1)/2, from the J-fraction with b_k = 8, λ_1 = 8, λ_k = 4 (k ≥ 2). Nguyen and Taggart's match with A139685 is a false match: A139685(n) = 2^(n(n+1)/2) only for n ≤ 9, so b(n)b(n+1)/2 with b = A139685 agrees only for n ≤ 8."
