# Hardin "each element differing from at least one neighbor by …" family: empirical g.f.s proved (15 entries)

Prior art: none of these is in open-math-agents (2 Dec 07:52 UTC); OEIS lists every recurrence and g.f. as "Empirical".

**Entries.**
- Difference ≥ 2: A221510–A221514 (alphabets 0..3 to 0..7, starting with 0) and A221519 (0..3, any start).
- Difference ≠ 1: A221536–A221541 (0..2 to 0..7, starting with 0) and A221567 (0..2, any start).
- Difference ≤ 1: A221677 (0..2, starting with 0); A221678–A221682 are in A221678_A221682_transfer.md.
- Unequal to at least one neighbor, with new values introduced in order: A221454 (0..3).

**Method.** For a relation P(v, w), the condition "every element is P-related to at least one neighbor" is recognized by a finite automaton. The state is (last value v, flag s), where s records whether the last element is already satisfied by its left neighbor.
- Appending w is allowed iff s = 1 or P(v, w), since w is the last element's only remaining chance.
- The new flag is P(v, w).
- Accepting states are those with s = 1.
- For A221454 the state also carries the maximum value used so far, which enforces the restricted-growth condition.

So the true g.f. is G = A/Q with Q = det(I − xM) and deg A, deg Q ≤ S, the number of states.

**Rigorous comparison.** Write the empirical g.f. as E = B/D. Then G = E iff AD = BQ, and deg(AD − BQ) ≤ S + max(deg B, deg D). Since QD has constant term 1, it suffices that the series of G (computed exactly from the automaton) and of E agree up to x^N with N = S + max(deg B, deg D) + 3. All 15 entries pass. The automaton counts also reproduce the full OEIS data. Script: scripts/dec2026/hardin_neighbor_transfer.py. ∎

| entry | relation, alphabet, start | result |
|---|---|---|
| A221510–A221514 | ≥2; 0..3 to 0..7; start 0 | proved |
| A221519 | ≥2; 0..3; any start | proved |
| A221536–A221541 | ≠1; 0..2 to 0..7; start 0 | proved |
| A221567 | ≠1; 0..2; any start | proved |
| A221677 | ≤1; 0..2; start 0 | proved |
| A221454 | ≠ (unequal); 0..3; restricted growth | proved |

## Recurrence-only entries (17 more)
For entries that state only "Empirical: a(n) = Σ c_i·a(n−i) (for n > n₀)", let C(x) = 1 − Σ c_i x^i. The claim says that H = C·G is a polynomial of degree ≤ n₀.

With P the truncation of H at degree n₀, the polynomial R = C·A − P·Q has degree ≤ n₀ + S. Since R/Q = H − P, it suffices to check that the recurrence holds for all n₀ < n ≤ N = d + S + n₀ + 3, where d is the order. This is checked exactly from the automaton counts (scripts/dec2026/hardin_neighbor_recurrences.py), and all OEIS data also match.

| entry | relation, alphabet | order d, n₀ | result |
|---|---|---|---|
| A221455–A221458 | unequal, restricted growth, 0..4 to 0..7 | 6/8/10/12 | proved |
| A221461, A221462 | unequal, 0..6 and 0..7, start 0 | 2 | proved |
| A221520–A221523 | ≥2, 0..4 to 0..7, any start | 6/6/8/8 | proved |
| A221569–A221572 | ≠1, 0..4 to 0..7, any start | 5–8 | proved |
| A221593–A221595 | ≤1, 0..5 to 0..7, any start | 6/8/8 | proved |

## 2-D entries: A180762–A180765 (half the number of n×k binary arrays, k = 2..5, in which each element equals at least one horizontal or vertical neighbor)
**Row-transfer automaton.** The state is (previous row, satisfaction flags of the previous row), giving at most 4^k states.
- A new row r is allowed iff every unsatisfied element of the previous row equals the element directly below it in r.
- The new flags record horizontal equality within r, or vertical equality with the previous row.
- Accepting states are those in which all flags are set.

The same degree-bound argument applies, with S = 4^k. The recurrences (orders 4, 8, 20, 46) are verified for all n₀ < n ≤ N = d + S + n₀ + 3, i.e. up to N = 27, 83, 299, 1119. This proves all four empirical recurrences, and all OEIS data match. Script: scripts/dec2026/A180762_A180765_transfer.py. ∎

## A180752–A180754 (half the number of n×k binary arrays, k = 3, 4, 5, in which each element equals at least two of its neighbors)
This is the same row-transfer scheme, except that each column carries a count of equal neighbors capped at 2, so S = 2^k·3^k. A new row is allowed iff every element of the previous row reaches count 2 once its lower neighbor is added. The recurrences (orders 5, 14, 29) are verified up to N = 229, 1327, 7837 (≥ d + S + n₀ + 3), which proves them. Script: scripts/dec2026/A180752_A180754_transfer.py. ∎
