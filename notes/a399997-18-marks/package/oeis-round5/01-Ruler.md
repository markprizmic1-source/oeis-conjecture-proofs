# A399997 · Pricing overlapping columns in the 18-mark search

The [new engine](01-Fast.cs) reduces the work of the [previous endpoint search](../oeis-round4/17-Ruler.cs). In 16 sample partitions for 134 distances it saved 26.7% of visits and 13.8% of elapsed time. All timed parts agreed with the previous solver. These samples do not exclude a whole span.

## Setup

Fix endpoints \(0,L\). The fixed marks form \(F\), and \(q=18-|F|\) more must be chosen from \([t,L-t]\). Put \(d=L-t\) and let \(U\) be distances already in \(F\). Keep the two Fourier budgets, reflection rule, and partition hash from the [earlier proof](../oeis-round4/17-Ruler.md). The first angle satisfies \(\theta L=4.68\), and the second satisfies \(\theta L=5.04\). Both still pay for repeat and missing distances and bound the cheapest remaining holes. For candidate prices we use only the first angle, with no additive bonus. Multipliers for the tangent can be chosen freely, as shown in the earlier proof.

Write \(S=10^5\) and \(e_j=\lfloor 32w_j/S\rfloor\), where \(w_j\) is the earlier integer lower estimate of \(S(1-\cos(\theta j))\). Each candidate mark \(x\) contributes one column of distances \(|x-f|\), \(f\in F\). Its nonnegative price \(p_x\) includes a tangent term and a lower bound on repeats in its own column. The latter is the greater of the charges for previously attained distances and the midpoint estimate. The price is rounded down and capped at 255. The Fourier inequality bounds the sum of selected prices plus charges for additional repeats by an integer \(B\).

For every distance outside \(U\), reserve its first occurrence within each column. This leaves enough other copies to cover all charges just described. Indeed a midpoint with two copies at a new distance uses at most one charge, and both copies at an already attained distance are available without a reservation. Overlap charges below are paid solely by reserved copies.

## A weighted packing bound

The new test runs at 13 or 14 fixed marks with at least one remaining hole allowance and \(d\ge64\). Its input candidate set \(V\) contains all possible new marks of a feasible completion. For \(x\in V\) define

\[
  H_x=\{|x-f|\colon f\in F\}\setminus U
       \quad\text{restricted to }[\max(55,d-63),d].
\]

Let \(e\) be the minimum \(e_j\) on that interval. Choose \(k=\min(255,\lfloor B/q\rfloor+12)\). For \(p_x<k\) the discount is \(D_x=k-p_x\), and its capped part is \(g_x=\min(D_x,e)\). Let \(T\) be the set of these discounted candidates. For \(A\subseteq T\), let \(W(A)\) be the maximum sum of \(g_x\) over a subfamily of \(A\) with pairwise disjoint \(H_x\). Empty hit sets are allowed. Put

\[
  b_0=B-qk+\sum_{x\in T}(D_x-g_x).
\]

Every feasible selection \(X\) satisfies

\[
  \sum_{x\in X}(p_x-k)_+ \ \le\ b_0+W(T).
\]

To see this, start with any maximal disjoint family among the selected discounted columns. Every other selected discounted column shares a distance with that family. Count the family first. For each remaining column charge one of its reserved copies that now duplicates a family distance. These are different copies, even if the same distance is shared by many columns. They pay at least \(e\) each, covering their capped discounts. The family retains at most \(W(T)\), and allowing excess discounts \(D_x-g_x\) even on unselected candidates only weakens the test.

A negative right side excludes the state. Otherwise \(b=b_0+W(T)\) bounds each selected price by \(k+b\), and at most one may exceed \(k+\lfloor b/2\rfloor\). When this sharpens the previous thresholds, the code can repeat the earlier long-distance coverage test with the smaller candidate sets.

### Conditioning on the next occupied offset

Let \(x\) be proposed as a mark at the next occupied offset \(t+z=\min(x,L-x)\), including either mark if both sides are chosen. Then all other future marks have offsets at least \(t+z\). Define

\[
 T_x=\{y\in T\colon \min(y,L-y)\ge t+z,\quad H_y\cap H_x=\varnothing\}.
\]

Start by reserving the entire column of \(x\), then choose a maximal disjoint family among the other selected discounted marks compatible with \(x\). By the same charging proof, a necessary condition is

\[
  b_0 + k-p_x + W(T_x) \ge 0 .
\]

The excess-discount sum in \(b_0\) may include the contribution of \(x\) again. This is safe because that term is nonnegative. If \(H_x\) is empty, admitting \(x\) again in \(T_x\) also only enlarges the bound. The final returned mask describes **possible next choices**. A mark removed in this last test could still be usable later. The recursion recomputes candidates after every choice and passes no such exclusions to descendants.

### Implementation

Candidate offsets in \(T\) are numbered in increasing order. Each \(H_x\) fits in a 64-bit word. The offset \(i=x-t\) shifts the right fixed masks down by \(i\) and the left masks by \(L-t-x\) in the distance window ending at \(d\). Offsets of 64 or more cannot contribute to that window on the corresponding side. Intersect with unavailable bits cleared. AVX2 equality tests identify which previous words are disjoint from each new word.

In *PackBest*, branching on the highest remaining candidate either includes it and retains its earlier disjoint neighbors, or drops it. The maximum on every shorter prefix is already known and upper-bounds the optimum on any subset of that prefix. Consequently the recursive upper-bound cuts cannot discard an improvement. For a forced \(x\), a call with starting value \(b_0+k-p_x\) and incumbent \(-1\) tests whether zero is reachable. The code uses the test only on a subset of positions near the endpoints, skipping a test whenever its cost is not justified. It also skips the packing calculation for more than 22 discounted candidates at \(q=5\) or more than 14 at \(q=4\). Only an actual failed necessary condition prunes.

Other changes include moving SIMD price-table expansion before scalar tangent evaluation, skipping the fourth block of candidate sums when the width is at most 96, and computing reachable long distances by scanning the two endpoint masks. The fast path starts at \(t\ge26,\ |F|\ge10\) after reflection symmetry breaks. It omits the real projection test. The earlier path still uses that test.

For an added position, let \(a,b\) be its distances to the two fixed sides. Each side has distinct distances. The number of repeats is \(|F|-|(a\cup b)\setminus U|\). One copy is charged on each distance in \(((a\cup b)\cap U)\cup(a\cap b)\), with a second charge exactly on \(a\cap b\cap U\). This justifies *Cost* and *LossCount*, including their use after adding the first of two opposite marks.

## Checks and timing

* [Witness and prefix checks](01-check.log) adapt the [earlier tests](../oeis-round4/17-Check.ps1) to the next-choice mask. They checked 351 forced witnesses, 36 partition replays, 2,466 projected states, 50,000 synthetic filter states and 124 comparisons against brute force on 3,856,249 completed sets.
* [The packing audit](01-oracle.log) sampled every 127th computed packing during four runs at spans 152 and 153. It checked 7,562 packings, 489,030 unordered candidate pairs and 8,124 forced-neighbor tests by direct scalar construction and a separate include-or-exclude recursion without prefix bounds. It also compared 1,137,727 repeat calculations against the original two-side expression. The audit shares the surrounding search code.
* [The 134 comparison](01-compare.log) and [the 133 comparison](01-compare133.log) use the two uninstrumented solvers on matching parts of denominator 65,536, alternating their order. Both report exclusions for every sampled part. A warm-up part is omitted from totals. Windows process CPU accounting is noisy, particularly for short samples. These numbers are scheduling evidence, and the 133 sample is especially small.

| Target | Sample parts across both spans | Earlier visits | New visits | Earlier CPU s | New CPU s | Earlier wall s | New wall s |
|---|---:|---:|---:|---:|---:|---:|---:|
| 134 | 16 | 58,427,859 | 42,798,613 | 17.77 | 14.69 | 16.96 | 14.61 |
| 133 | 4 | 56,374,858 | 36,216,118 | 14.56 | 12.69 | 15.25 | 12.53 |

Run the following from this directory, using PowerShell 7 on an AVX2 and BMI2 machine. Each comparison or audit needs a fresh output name.

~~~powershell
pwsh -NoProfile -File ./01-Check.ps1
pwsh -NoProfile -File ./01-Oracle.ps1 -Transcript 01-oracle-replay.log
pwsh -NoProfile -File ./01-Compare.ps1 -K 134 -Runs 8 -Tag 01-replay134
pwsh -NoProfile -File ./01-Compare.ps1 -K 133 -Runs 2 -Tag 01-replay133
~~~

For production the class is *RulerFocus*. Its *Segment* entry point takes the same arguments as *RulerShift* with identical partition gates. Engine SHA-256 is 0F07955586F4B3007E8747189702DC0E655D2C3FF61F7F20C78DCCAC0E0C12D1. Only completed production jobs count toward an upper bound. No sample above fills a 128-part production job.
