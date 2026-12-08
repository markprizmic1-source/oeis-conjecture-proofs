# Karttunen's carryless-multiplication sets: the conjectured inclusions

A. Karttunen's entries A115767–A115877 and A391848–A391857 describe sets of the following two kinds:

- **S(k, m) = {i ≥ 0 : k·i = m ⊗ i}**, where m ⊗ i = A048720(m, i) is the carryless (GF(2)[X]) product. Examples are A115772 = S(13, 21) and A115801 = S(9, 25).
- **X(a, b, c) = {i ≥ 0 : a·i XOR b·i = c·i}**. Examples are A115767 = X(2, 5, 3) and A115823 = X(8, 13, 21).

Many of these entries record inclusions between such sets that were checked only numerically. They appear as questions ("Subset of A115801 ?") or as conjectures ("by conjecture also of A115803"). All such sets are regular languages in base 2, so every inclusion between them is decidable. We decide all of them, and every one is true. The same method settles A115772 and A115774 ([short_results_dec8h.md](short_results_dec8h.md)), where Detlefs's characterization turned out to be false.

`scripts/dec2026b/carryless_automata.py` builds the automata. It checks them against the entries' data and against brute force, then runs the inclusion searches.

## The automata

Read the binary digits of i from the least significant end.

- **Ordinary products.** Bit t of k·i is (c_t + Σ_j k_j·i_(t−j)) mod 2. The carry c_(t+1) = ⌊(c_t + Σ_j k_j·i_(t−j))/2⌋ never exceeds the number of 1's of k.
- **Carryless products.** Bit t of m ⊗ i is the XOR of m_j·i_(t−j) over j.
- **The state.** Let D be the largest bit length involved. The state is the last D − 1 digits of i together with the carries. A transition reads one digit and checks the condition at position t (k·i and m ⊗ i agree, or a·i XOR b·i agrees with c·i). If the check fails, the automaton moves to a dead state.
- **Acceptance.** After the last digit of i, keep reading zeros. Then the window empties and each carry halves at every step. So the automaton either dies or returns to the start state (window 0, carries 0), and from there every further bit agrees. Hence i is in the set iff zero padding returns the automaton to the start state.
- **A048719.** Its binary expansion consists of runs "11" separated by at least two 0's. With zero padding on both sides, this means the digits avoid the factors 111, 010 and 101, which is a two-digit window automaton.

An inclusion L(P) ⊆ L(Q) holds iff no reachable state (p, q) of the product automaton has p accepting and q not accepting. A breadth-first search over the reachable product states decides this, and when the inclusion fails it returns a shortest witness. As a check that the search can fail, it finds the witnesses 15 (A115803 ⊄ A115805), 5 (A115823 ⊄ A115805) and 99 (A048719 ⊄ A115807; the entry itself notes 99).

## Results

| Entry (where the statement is recorded) | Statement | Reachable product states |
|---|---|---|
| A115805, A115803 | A115805 = S(13, 29) ⊆ A115803 = S(11, 31) | 27 |
| A115805, A115823 | A115805 ⊆ A115823 = X(8, 13, 21) | 27 |
| A115807 ("Subset of A048719 ?") | S(15, 27) ⊆ A048719 | 14 |
| A115809 ("Subset of A115801 ?"; also the cross-reference in A115801) | S(17, 49) ⊆ S(9, 25) | 76 |
| A115876 ("Subset of A115874 ?"), A115874 ("Superset of A115876?") | S(41, 105) ⊆ S(19, 55) | 84 |
| A391854 ("A115805 (m=23, conjectured)") | S(13, 29) ⊆ S(19, 23) | 22 |
| A391856 ("A115774 (m=29, conjectured), A115809 (m=61, conjectured)") | S(15, 23) ⊆ S(21, 29) and S(17, 49) ⊆ S(21, 61) | 14 and 68 |
| A115768 ("Setwise difference of A115767 and A048719 ?") | A115768 = A115767 ∖ A048719 | 4, 4 and 7 |

**A115768 in detail.** Its terms are the i ∈ A115767 with 4i XOR i ≠ 5i. Let Y = {i : 4i XOR i = 5i}. The claim A115768 = A115767 ∖ A048719 is equivalent to A115767 ∩ Y = A115767 ∩ A048719. This follows from three inclusions, each settled by a product search:

- A048719 ⊆ A115767 (4 states);
- A048719 ⊆ Y (4 states);
- A115767 ∩ Y ⊆ A048719 (7 states).

Together they give A115767 ∩ Y = A048719 = A115767 ∩ A048719.

**Status: PROVED** for A115803, A115805, A115807, A115809, A115823, A115874, A115876, A391854, A391856 and A115768.

## Prior art

The method is standard: these sets are 2-automatic, and in A115422 J. Shallit (Dec 2025) notes that Walnut can check such assertions.

open-math-agents has Lean proofs, by a carry-state bisimulation of the same kind, of Karttunen's two equalities A115770: S(7, 11) = S(5, 13) and A115801: S(9, 25) = S(15, 19). The script re-checks both, but they are not counted here. The two equalities also settle two other cross-reference conjectures: A115770 ⊆ A391740 (since 5i = 13 ⊗ i on A115770) and A115801 ⊆ A391850 (since 15i = 19 ⊗ i on A115801, the "m = 19, conjectured" subsequence). We found no earlier proof of the inclusions in the table.
