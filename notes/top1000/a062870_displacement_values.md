# A062870: the total displacement takes exactly the even values 0, 2, …, 2⌊n²/4⌋

**Sequence.** A062870 counts permutations of [n] with the greatest total displacement D(π) = Σ|π(i) − i|. It is rank 922 in the December 2026 ranking.

**Conjecture (comment in the entry).** The number of possible values of D on S_n is 1, 2, 3, 5, 7, 10, 13, 17, 21, …, conjectured to be A033638(n) = ⌊n²/4⌋ + 1. The maximum of D, divided by 2, is 0, 1, 2, 4, 6, 9, 12, 16, 20, …, which "seems to be" A002620(n) = ⌊n²/4⌋.

**Status.** **Proved.** For n ≥ 1, D takes exactly the values 0, 2, 4, …, 2⌊n²/4⌋ on S_n. So both statements hold. The maximum ⌊n²/2⌋ is the classical bound for Spearman's footrule (Diaconis and Graham, 1977). The companion triangle A062869 states the value count without proof; the argument below supplies one.

## Proof

**Parity.** Σ(π(i) − i) = 0, so D(π) ≡ Σ(π(i) − i) ≡ 0 (mod 2).

**Upper bound.** Write D(π) = Σ_i (max(i, π(i)) − min(i, π(i))). Together the 2n numbers i and π(i) form the multiset M = {1, 1, 2, 2, …, n, n}. The n maxima are some n elements of M and the n minima are the others. Hence D(π) is at most the sum of the n largest elements of M minus the sum of the n smallest.
- For n = 2m this difference is 2m².
- For n = 2m + 1 it is 2m(m + 1).

In both cases it equals 2⌊n²/4⌋.

**Every even value occurs.** Let V_n be the set of values of D on S_n. We show V_n ⊇ {0, 2, …, 2⌊n²/4⌋} by induction; V_1 = {0}.
- Fixing n embeds S_{n−1} in S_n, so V_{n−1} ⊆ V_n.
- Let ρ ∈ S_{n−1} be the reversal ρ(i) = n − i, with D(ρ) = 2⌊(n−1)²/4⌋.
- For 1 ≤ j ≤ n − 1, let σ_j ∈ S_n agree with ρ except that σ_j(j) = n and σ_j(n) = n − j.

Position j now contributes n − j and position n contributes j, in place of |n − 2j|. So

  D(σ_j) = D(ρ) + n − |n − 2j| = D(ρ) + 2 min(j, n − j).

As j runs over 1, …, n − 1 this gives D(ρ) + 2t for t = 1, …, ⌊n/2⌋. Since ⌊(n−1)²/4⌋ + ⌊n/2⌋ = ⌊n²/4⌋, together with V_{n−1} this covers every even number up to 2⌊n²/4⌋.

**Conclusion.** With the parity and the upper bound, V_n = {0, 2, …, 2⌊n²/4⌋}. It has ⌊n²/4⌋ + 1 = A033638(n) elements, and max D/2 = ⌊n²/4⌋ = A002620(n). ∎

## Check

`scripts/top1000/check_a062870.py` checks two things:
- By brute force, V_n is exactly the claimed set for n ≤ 9.
- The permutations σ_j give the stated values for 2 ≤ n ≤ 200.

## Suggested OEIS edit

Replace the comment with: "The total distance Sum_i |i - pi(i)| takes exactly the values 0, 2, ..., 2*floor(n^2/4), so the number of possible values is A033638(n) and the maximum distance divided by 2 is A002620(n)." Add a link to the proof note.
