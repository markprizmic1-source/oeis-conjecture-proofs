# A398189 — the conjectured 2-adic valuations of generalized Schenker sums

**Status:** proved. This covers all four listed cases. The case n odd, k ≡ 14 (mod 16) is excluded in the entry itself.

## Setting

Let m = n − k and

  S = A398187(n,k) = Σ_{j=0..m} (m!/j!) n^j = Σ_{i=0..m} m^{(i)} n^{m−i},

where m^{(i)} = m(m−1)⋯(m−i+1) is the falling factorial. T(n,k) = v2(S).

## n even: T = v2((n−k)!)

S = m!·Σ_{j=0..m} n^j/j!. For j ≥ 1 we have v2(n^j/j!) ≥ j − v2(j!) ≥ 1, because v2(j!) ≤ j−1. So the sum is 1 plus terms in 2ℤ₂. It is therefore a 2-adic unit, and v2(S) = v2(m!).

## n odd, k odd: T = 0

Here m is even. In Σ_i m^{(i)} n^{m−i}, the i = 0 term n^m is odd. Every term with i ≥ 1 contains the factor m, which is even. So S is odd.

## n odd, k even: T = v2(k+2) when k ≢ 14 (mod 16); this includes k = 0, where T = 1

Here m is odd.

1. **Truncation.** m^{(i)} = i!·C(m,i) has v2 ≥ v2(i!) ≥ 4 for i ≥ 6, so

   S ≡ n^m · Σ_{i=0..5} m^{(i)} n^{−i}  (mod 16),

   which is valid because n is odd.

2. **Reduction to residues.** The right-hand factor depends only on m mod 16 and n mod 16. The condition k ≢ 14 (mod 16) says v2(k+2) ≤ 3, and k ≡ n − m (mod 16).

3. **Finite check.** It suffices to check the 64 residue pairs with m and n odd and n − m + 2 ≢ 0 (mod 16). For each, the truncated sum is non-zero mod 16 and has 2-adic valuation v2(n − m + 2). This check is exhaustive and done exactly. It also covers k = 0 (Schenker sums: v2 = 1 for odd n). ∎

## Verification

`scripts/top1000/check_a398189.py` checks the following:

- the listed data;
- all four formulas against exact sums for n < 260;
- the 64-case residue table mod 16 that completes the proof.
