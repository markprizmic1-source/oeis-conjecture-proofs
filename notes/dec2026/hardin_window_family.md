# Hardin window-condition families: A248428–A248432 and A250134–A250139 (empirical recurrences proved)

Prior art: none of these is in open-math-agents (2 Dec 07:52 UTC); OEIS lists all the recurrences as "Empirical".

**Entries.**
- A248428–A248432: length n+2 arrays over 0..k (k = 3..7) in which every three consecutive terms contain two whose sum is twice the third. This is a window of length 3.
- A250134–A250139: length n+2 arrays over 0..k (k = 2..7) in which the medians of every three consecutive terms are nondecreasing. This is a condition on every window of length 4.

**Method.** A window condition of length w is recognized by the automaton whose states are the last w − 1 values, so S = (k+1)^{w−1}. Therefore Σ a(n)xⁿ = A/Q with deg Q ≤ S and deg A ≤ S + 1.

As in hardin_neighbor_family_transfer.md, an empirical recurrence of order d valid for n > n₀ holds for all n iff it holds for all n₀ < n ≤ N = d + S + n₀ + 4. The exact automaton counts verify this, and they also reproduce all OEIS data. Script: scripts/dec2026/hardin_window_transfer.py.

| entry | k | window | order d | checked to N |
|---|---|---|---|---|
| A248428 | 3 | 3 | 4 | 28 |
| A248429 | 4 | 3 | 4 | 37 |
| A248430 | 5 | 3 | 7 | 54 |
| A248431 | 6 | 3 | 9 | 71 |
| A248432 | 7 | 3 | 13 | 94 |
| A250134 | 2 | 4 | 13 | 57 |
| A250135 | 3 | 4 | 20 | 108 |
| A250136 | 4 | 4 | 27 | 183 |
| A250137 | 5 | 4 | 34 | 288 |
| A250138 | 6 | 4 | 41 | 429 |
| A250139 | 7 | 4 | 48 | 612 |

All 11 recurrences are proved. ∎

## 2-D: A250497, A250820, A251187 ((n+2)×3 binary arrays with a nondecreasing statistic of every three consecutive values in every row and column)
The statistic is the median, max − min, and sum respectively. A row-transfer automaton whose state is the last three rows (S = 8³ = 512) checks the column windows of length 4; for width 3 the row condition is vacuous. The empirical recurrences (orders 40, 10, 26) are verified up to N = 596, 536, 568 (≥ d + S + n₀ + 4), which proves them. All OEIS data match. Script: scripts/dec2026/hardin_2d_window_transfer.py. ∎
