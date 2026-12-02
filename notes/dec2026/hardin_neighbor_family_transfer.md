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
