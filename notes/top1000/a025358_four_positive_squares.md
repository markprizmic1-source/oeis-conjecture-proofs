# A025358: even numbers that are a sum of 4 positive squares in exactly 2 ways

**Sequence.** Numbers N with p₄(N) = 2, where p₄(N) is the number of multisets {a,b,c,d} of positive integers with a² + b² + c² + d² = N.

**Conjecture (R. Israel, Nov 2017).** The even members are exactly:
- k·4^m with k ∈ {9, 17, 29} and m ≥ 1;
- k·4^m with k ∈ {34, 50, 54, 74, 86, 94} and m ≥ 0.

**Status.** Proved below (computer-assisted). When this note was written (2 Dec, about 13:00 UTC), Open Math Agents had only the Lean statement. A complete OMA Lean proof (`proofs/oeis-a025358.lean`, credited to @OscarNavaJ) has since appeared; it was not in OMA's 11:04 UTC proof index and was present by 19:07 UTC. Which came first is unclear, so this is flagged as a concurrent overlap. The two arguments are different: this note uses a computer-assisted bound, while OMA uses three-squares plus an explicit construction.

## Proof

**Lemma A.** If 8 | N, then p₄(N) = p₄(N/4).

Squares are ≡ 0 or 1 (mod 4), so the number t of odd entries satisfies t ≡ N ≡ 0 (mod 4), i.e. t ∈ {0, 4}. Four odd squares sum to 4 (mod 8), so t = 0. Halving every entry is then a bijection onto the representations of N/4.

If 8 | N, then N/4 is even. Iterating Lemma A shows that every even N is 4^j·N₀ with N₀ even, 8 ∤ N₀, and p₄(N) = p₄(N₀). It therefore suffices to show:

> **Claim.** The even N with 8 ∤ N and p₄(N) = 2 are exactly 34, 36, 50, 54, 68, 74, 86, 94, 116.

Writing 36 = 9·4, 68 = 17·4 and 116 = 29·4, this is precisely the conjectured list.

**Lemma B (large N).** Let N be even with 8 ∤ N, and write u for its odd part, so u ≥ N/4. Let r_k(N) count signed, ordered representations as a sum of k squares.
- **Jacobi.** r₄(N) = 24σ(u) ≥ 24(u+1) ≥ 6N + 24.
- **Inclusion–exclusion.** The number of signed ordered representations with all four entries nonzero is at least r₄ − 4r₃ − 6r₂ − 8. Each multiset accounts for at most 2⁴·4! = 384 of these, so p₄(N) ≥ (r₄ − 4r₃ − 6r₂ − 8)/384.
- **Divisor bound.** d(m) ≤ c·m^{1/4}, where c = Π_{p≤13} max_k (k+1)/p^{k/4} = 8.4470… (for p ≥ 17 every factor is ≤ 1).
- Hence r₂(m) = 4(d₁(m) − d₃(m)) ≤ 4c·N^{1/4} for m ≤ N, and r₃(N) = Σ_{|z|≤√N} r₂(N − z²) ≤ (2√N + 1)·4c·N^{1/4}.

Therefore r₄ − 4r₃ − 6r₂ − 8 ≥ f(N) + 768, where

  f(N) = 6N + 16 − 16c(2√N + 1)N^{1/4} − 24c·N^{1/4} − 768.

f is increasing on [4.3·10⁶, ∞) and f(4.3·10⁶) > 0. So p₄(N) ≥ 3 for every N > 4.3·10⁶ in this class.

**Finite range.** For N ≤ X = 4.3·10⁶, p₄(N) is computed exactly by Burnside's lemma over S₄:

  p₄ = (O₄ + 6·T₂₁₁ + 3·T₂₂ + 8·T₃₁ + 6·T₄)/24,

where:
- O₄ counts ordered positive 4-tuples. It is computed as O₂ * O₂ by FFT; the rounding error is 3·10⁻⁹, and the exact total Σ_N O₄(N) is checked independently by prefix sums.
- T₂₁₁, T₂₂, T₃₁, T₄ count the tuples fixed by a transposition, a double transposition, a 3-cycle and a 4-cycle respectively. They are computed exactly.

The computed p₄ is checked against brute force for N < 1500, and Lemma A is checked on the whole range. The even N ≤ X with 8 ∤ N and p₄(N) = 2 are exactly the nine numbers in the Claim. ∎

## Verification

`scripts/top1000/check_a025358.py` runs everything above in about a minute. It also re-derives the DATA shown in the entry, up to 94.
