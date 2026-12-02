# A188288: lunar (base 2) divisors of 2ⁿ − 3, Sloane's generating function

**Sequence.** a(n) is the number of base-2 lunar divisors of 11…1101 (n binary digits), i.e. of 2ⁿ − 3. By convention a(1) = 1.
Data: 0, 1, 0, 2, 2, 2, 4, 6, 10, 16, 31, 55, …

**Conjecture (N. J. A. Sloane, 2011).** The g.f. is

  x + x³/(1−x) + Σ_{l≥3} x^l·(1−x)²/(1 − 2x + x^{l−1} − x^l + x^{l+2}).

The entry says this "is only a conjecture". OMA has a statement (oeis-a188288.lean) but no proof.

**Status.** Proved below for all n ≥ 3. The cases n = 1, 2 are conventions and match the series.

## Proof

**Reduction to sets.** In base 2, lunar multiplication of d and e takes the support of the product to be the Minkowski sum supp(d) + supp(e). So d is a lunar divisor of N exactly when D + E = S for some E, where D = supp(d) and S = supp(2ⁿ − 3) = {0} ∪ [2, n−1].

Comparing minima gives 0 ∈ D ∩ E. Since 0 ∈ E, we also get D ⊂ S; in particular 1 ∉ D.

Let M = max D and L = n − 1 − M. Any valid E lies in E_max = {0} ∪ [2, L], and max E = L. So D is a divisor iff D + E_max = S.
- **L = 0:** then D = S. This gives one divisor.
- **L = 1:** then E = {0} and max(D + E) = n − 2 < n − 1, so there are no divisors.
- **D = {0}:** this gives one more divisor, with E = S.
- **L ≥ 2 and D ≠ {0}:** write D's binary string as 1 0^{g₀} 1 0^{g₁} ⋯ 1 0^{g_{r−1}} 1 (r ≥ 1, g₀ ≥ 1), followed by one virtual 0 at position M + 1.

  The condition D + E_max = S says every 0 at a position x ≥ 2 has a 1 at distance between 2 and L before it. Going through the zeros run by run, this becomes:
  - g_i ≤ L for every i;
  - if g_i ≥ 1 (i ≥ 1), then g_{i−1} ≤ L − 2, because the first zero of a run is covered only by the 1 before the previous run;
  - g_{r−1} ≤ L − 2, for the virtual zero.

**Transfer matrix.** Call a gap *small* if g ≤ L − 2 and *big* if g ∈ {L−1, L}. Weight a gap by x^{g+1}. A big gap must be followed by a gap of length 0, and the word must end in a small gap. Let F_S be the g.f. of valid words ending in a small gap, and F_B of those ending in a big gap. With

- s = (x − x^L)/(1−x) for small gaps,
- s₊ = s − x for small gaps of length ≥ 1,
- b = x^L(1+x) for big gaps,

we have F_S = s₊ + s·F_S + x·F_B and F_B = b(1 + F_S). Solving,

  F_S = (x² − x^L + x^{L+1} − x^{L+3}) / (1 − 2x + x^L − x^{L+1} + x^{L+3}),

and these D contribute x^{L+1}F_S to Σ a(n) xⁿ, since n = M + L + 1.

**Matching the conjecture.** Put l = L + 1. The denominator becomes 1 − 2x + x^{l−1} − x^l + x^{l+2}, exactly as in the conjecture. Moreover,

  (1−x)² − (x² − x^{l−1} + x^l − x^{l+2}) = 1 − 2x + x^{l−1} − x^l + x^{l+2},

so Sloane's l-th term equals x^l + x^{L+1}·F_S. The extra x^l (one term for each n ≥ 3) counts D = {0}. The separate x³/(1−x) counts D = S. ∎

## Verification

`scripts/top1000/check_a188288.py` checks:
- the brute-force lunar divisor count of 2ⁿ − 3 for n ≤ 10;
- the set model for n ≤ 18;
- the g.f. to x⁶⁰;
- the transfer-matrix expression for n < 40.
