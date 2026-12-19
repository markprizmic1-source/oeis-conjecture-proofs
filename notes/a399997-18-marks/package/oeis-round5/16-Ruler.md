# A399997 · Testing the next endpoint before expanding a packing

[16-01-Fast.cs](16-01-Fast.cs) is an alternative to [01-Fast.cs](01-Fast.cs) for the 18-mark search. The partition gates, endpoint order, pair accounting, two frequencies and outer recursion remain unchanged. The new implementation reduced visits in eight comparison parts. The timing results varied substantially with the sample. No comparison part here counts as a full production partition.

The frozen source has SHA-256 `3697ADA96F7CDEF5CEB433520A1F1F90262F1A17555E067BD2FF1AD278D9AE41`. It keeps the class name *RulerFocus* and the same *Segment* signature. The filename matches the existing [Spans.ps1](Spans.ps1) source selection.

## Signed Fourier tangent

Use the [previous two-frequency inequality](../oeis-round4/17-Ruler.md) and [round-five column accounting](01-Ruler.md). The fast path has fixed set \(F\), \(n=|F|\), \(q=N-n\), interior interval \([t,d]\) with \(d=L-t\), and fixed distances \(U\). The first frequency has \(\theta L=4.68\). Write \(S=10^5\), \(C_x,I_x\) for the scaled centered cosine and sine, and \(C_F,I_F\) for their sums on \(F\). The earlier approximation errors are below two units per coordinate per mark.

For any integers \(a,b\), the tangent inequality follows from \(|Z-(a+ib)/2|^2\ge0\), where \(Z\) is the exponential sum over the completed ruler. Negative \(a\) is useful when the fixed marks have a large negative centered real sum. We allow \(-5\le a\le10\) and \(|b|\le3\). The chosen multipliers only influence the strength of the test.

For each pair of multipliers precompute the smallest nonnegative integer \(c\) such that

\[
   16(aC_x+bI_x)+cS\ge0
   \quad(26\le x\le L-26).
\]

Add \(c\) to the tangent price of each possible future mark and \(qc\) to the budget. The signed linear term is rounded down after this shift. If \(A\) is the remaining integer first-frequency budget after the cheapest remaining hole charges, the candidate budget is

\[
 B=qc+\operatorname{trunc}\!
 \left(\frac{32A+4S(a^2+b^2)-16\big(a C_F+b I_F-2N(|a|+|b|)\big)}{S}\right).
\]

The error term pays for all \(N\) marks. Truncation toward zero on a negative numerator can only loosen the test. The program precomputes the minimum of the shifted, truncated and byte-capped tangent terms on each actual interval. This is a lower bound for each full column price. For the supported parameter range the numerator is safely below signed 32-bit capacity in absolute value. In particular \(A\le(18^2/2+62)S\), both coordinate sums have absolute value at most \(18S\), and \(|a|+|b|\le13\).

The ordinary price uses \(e_j=\lfloor32w_j/S\rfloor\) on represented distances and the earlier midpoint lower bound. If the remaining repeat allowance is zero, every future occurrence of an already represented distance is impossible. The program then uses 255 as the charge for such an occurrence. A feasible selection has no such charge. The same observation permits the window penalty 255 below when no repeats remain.

## Packing conditional on the next choice

Write \(p_x\) for the full price of candidate \(x\). After the initial budget, compulsory-pair and single-expensive-mark filters, let \(V\) contain all possible future marks. Use the same window and capped discounts as in [01-Ruler.md](01-Ruler.md),

\[
 H_x=\{|x-f|:f\in F\}\cap[\max(55,d-63),d]\setminus U,\quad
 T=\{x\in V:p_x<k\},\quad
 g_x=\min(e,k-p_x)\quad(x\in T),
\]

where \(e\) is the minimum window charge, or 255 if no repeat is allowed. Set \(k=\min(255,\lfloor B/q\rfloor+\delta)\) with \(\delta=6\) at \(q=6\) and 12 otherwise. The program tests the packing only at 12 to 14 fixed marks with a positive hole allowance, \(d\ge64\), and at most 22 discounted marks at \(q\ge5\) or 14 otherwise.

Suppose \(x\) is a proposed mark at the next occupied offset. All later choices \(y\) satisfy \(\min(y,L-y)\ge\min(x,L-x)\), allowing a tie. Reserve the column of \(x\), then take a maximal subfamily of the other selected discounted columns whose hit sets are mutually disjoint and disjoint from \(H_x\). Every remaining selected discounted column duplicates at least one reserved hit. Its capped discount is therefore paid for by a separate repeated copy. The first occurrence of every new distance in each column is available for this argument because the previous column and midpoint charges can use other copies.

It follows that there must be a mutually disjoint subfamily \(J\) of the eligible discounted columns disjoint from \(H_x\) for which

\[
 B-qk+\sum_{y\in T}(k-p_y-g_y)+k-p_x+\sum_{y\in J}g_y\ge0.
\]

The first sum generously includes the uncapped remainder even for unselected marks and for \(x\). An empty hit set can admit \(x\) again in \(J\), another safe relaxation. If \(T\) is empty and \(B<qk\), the state fails immediately.

The code delays building the hit sets until a proposed next mark passes the exact repeat and cash tests. Each recursion depth has its own saved price row and packing data. *Prepare* numbers the discounted marks by increasing position. For a proposal at offset \(t+z\), the counts of discounted marks at the first and last \(z\) positions give the lengths of the forbidden prefix and suffix. A vector comparison removes labels overlapping the proposed hit set. *CanMeet* considers each possible smallest remaining label, then restricts the recursive call to later disjoint labels. It can stop as soon as the displayed inequality is satisfied. No unconditional maximum packing value is needed. A rejected proposal is excluded only as the next choice, with no exclusions passed down the tree.

## Implementation checks

* The cheap-column coverage scan processes four fixed marks together. Each stored offset has its side in bit 63. A vector blend selects the appropriate column word and a variable right shift applies the offset. The first two groups cover indices 2 through 9. A group ending at \(n-1\) covers the tail when \(n>10\), and indices 10 through 13 are also covered when \(n>14\). Repeating an index is harmless under bitwise OR. The fast path always has at least ten fixed marks.
* The processor here supports GFNI. A binary affine transform reverses each byte, followed by a byte-order reversal. The existing scalar reversal is the fallback. The checker verifies all 64 single-bit inputs.
* The two sums of candidate discounts can be added in adjacent 16-bit fields. Each total is at most \(128\cdot255=32640\), so there is no carry across fields.
* [16-Check.ps1](16-Check.ps1) adapts the previous witness and synthetic tests. Its [log](16-check.log) records 351 witnesses, 2,466 projection states, 36 partition replays, 50,000 feasible synthetic filter states and 124 exhaustive prefix comparisons covering 3,856,249 completed sets.
* [16-Audit.ps1](16-Audit.ps1) samples every 79th conditional test. It reconstructs the fixed distances, each price and midpoint by direct enumeration, and the proposed and discounted hit sets. It compares each test to a scalar include-or-exclude recursion using the union of the selected hit sets. The [audit log](16-audit.log) records 16,951 tests, 1,208,431 prices and 259,339 discounted columns. The samples include 2,274 zero-repeat states, 14,412 negative real multipliers and a maximum frontier of 22. The audit shares the chosen state and multipliers with the search.

## Paired timing

[16-Cycles.ps1](16-Cycles.ps1) compiles both engines with distinct class names, runs a warm-up, then tests identical parts of denominator 65,536 in randomized order. Both engines returned an exclusion for every sampled part. The host was shared and Windows process CPU time, thread cycles and elapsed time do not always move together.

| Span | Parts | Engine | Visits | CPU seconds | Wall seconds | Thread cycles in billions |
|---|---:|---|---:|---:|---:|---:|
| [153](16-compare153.log) | 5 | 01 | 9,666,181 | 15.72 | 50.46 | 22.55 |
| 153 | 5 | 16 | 8,081,902 | 16.70 | 42.43 | 22.36 |
| [152](16-compare152.log) | 3 | 01 | 4,061,773 | 7.20 | 18.94 | 9.36 |
| 152 | 3 | 16 | 3,430,381 | 7.23 | 20.50 | 9.37 |

Visits fell by about 16% at both spans. The larger comparison showed very similar thread-cycle totals, so the evidence for a substantial production speedup is weak. A [follow-up on the heaviest sampled part](16-Experiments/16-h-study.log), 27183 at span 153, took 8.22 CPU seconds with engine 01 and 8.94 with engine 16. The same part used 11.52 and 12.09 billion thread cycles respectively. The four additional prototypes in that log were development trials.

Run the following from this directory on the Windows host. The two checkers each compile an instrumented version of the same class, so the commands give them separate PowerShell processes. Choose fresh output tags for further replays.

~~~powershell
pwsh -NoProfile -File ./16-Check.ps1
pwsh -NoProfile -File ./16-Audit.ps1 -Tag 16-audit-replay
& ./16-Cycles.ps1 -Out 16-replay153 -Files 01-Fast,16-01-Fast -Parts 60097,27183,21892,32766,54514 -L 153
& ./16-Cycles.ps1 -Out 16-replay152 -Files 01-Fast,16-01-Fast -Parts 21892,27183,60097 -L 152
~~~
