# A399997 · Independent review of the repeat subsequence test

**I found no unsafe pruning in [23-01-Fast.cs](23-01-Fast.cs) for the 18-mark search at \(K=133,134\) and \(K\le L\le153\).** The reviewed source has SHA-256

~~~text
008CE38210B22BEB0B19FEBBED79904DEE22AAFE2EBE0DEDB66840EE7615593D
~~~

It is compatible with the same numbered partitions of [16-01-Fast.cs](16-01-Fast.cs), SHA-256 `3697ADA96F7CDEF5CEB433520A1F1F90262F1A17555E067BD2FF1AD278D9AE41`. The source comparison leaves both gates, their order relative to early terminal cases, and all endpoint decisions before the gates unchanged. See the [partition audit](04-Ruler.md) and [signed tangent audit](19-Ruler.md). A span-wide conclusion still requires terminal exclusions for all its parts.

## Conditions inherited from the earlier solver

The search fixes \(0,L\) and processes positions \(t,d=L-t\) as a pair. The first asymmetric choice can be on the right by reflection. Skipping both makes any still absent distance \(d\) permanently unavailable. An occupied offset always supplies \(d\) using an endpoint. After the switch to the accelerated loop, an offset with neither viable position and distance \(d\) already covered can therefore be skipped without a charge. The two-position branch is tried under the right-hand proposal, with the opposite point tied at the same offset. In particular a filter for the next mark must permit such ties. The branch incurs at least two extra repeats on adding the second point, at distances \(t\) and \(d\).

The [Fourier budget](../oeis-round4/17-Ruler.md) remains valid at both targets. For \(S=10^5\), \(w_j\le S(1-\cos(\theta j))\) follows from the alternating tail after degree 20 and downward integer rounding. Expanding the squared exponential sum gives

\[
 \sum_{a<b} w_{b-a}+\frac S2\left|\sum_a e^{i\theta(a-L/2)}\right|^2\le SN^2/2.
\]

Subtract one \(w_j\) for each possible distance and add \(2S(L-K)\) to the budget. A repeat now costs \(w_j\), a missing distance costs \(2S-w_j\), and an unused hole allowance costs \(2S\). Charging the cheapest remaining hole prices may use already covered distances, a safe lower bound. Starting credit is at most \(202S\), pair and hole charges are each at most \(2S\), and the sentinel is \(1000S\). These limits keep both packed residuals far inside signed 32-bit range. A low-word borrow sets its sign bit and fails the test. With nonnegative low residual, the high word has no borrow. The outer real projection uses the outward ordering of centered cosines, whose angle magnitudes are below \(\pi\), with rounding allowance for every mark. The parity test bounds the final number of odd pairs \(e(18-e)\) from the unavoidable odd distances and already incurred odd repeats, and from the available odd distances and repeat allowance left after even repeats.

For signed tangent prices the inequality \(|Z-(a+ib)/2|^2\ge0\) is independent of the chosen multipliers. The centered sine and cosine errors are below two scaled units per coordinate, covered for all 18 marks. Taking the maximum of midpoint and represented-distance charges, rounding down, and capping at 255 preserves a lower bound. For each threshold \(k\), the sum of selected positive excesses above \(k\) is at most \(B-qk+\sum_y(k-p_y)_+\) for prices \(p_y\) and budget \(B\). This gives both the individual cap and the cutoff exceeded by at most one selected point. The last \(\min(t,d-t+1,63)\) distances through \(d\) exceed the largest interior gap, so any coverage beyond the cheap columns must come from that single point. The compulsory endpoint-pair test shortens this tail to disjoint alternatives for which only the endpoints can be fixed partners, forgiving up to the remaining hole count.

The conditional packing test reserves the first copy of each previously unrepresented distance per column. Earlier midpoint charges can use other copies. Starting with the first proposed column, extend by a maximal disjoint family of selected discounted columns in the window. Every other selected discounted column repeats a reserved distance and pays at least the minimum window fee, or is impossible at zero slack. The algorithm pays for each such capped discount separately and permits all uncapped remainders, including those of unused columns. Its recursion tries each possible smallest disjoint label and excludes just earlier endpoint offsets, retaining ties. This proves the inherited bound under the changed activation schedule.

## Why the new test is necessary

Write \(U(G)\) for the positive distances of a marked set and \(R(G)=\binom{|G|}2-|U(G)|\) for its repeat count. The extra repeats when inserting \(z\) are

\[
 r_G(z)=R(G\cup\{z\})-R(G)
       =|G|-|\{|z-g|:g\in G\}\setminus U(G)|.
\]

This marginal count is monotone under enlargement of \(G\). Adding one mark increases the first term by one, can contribute at most one new distance to the second term and never removes a distance from \(U(G)\).

Let \(F\) be the fixed set, \(q=18-|F|\), and \(s=153-K-R(F)\). If a completion works, inserting its \(q\) marks in any order uses at most \(s\) more repeats. Keep just the insertions whose marginal counts in this order are 0 or 1. The sum of \(2-r\) on these insertions is at least \(2q-s\) because every omitted summand is nonpositive. Each summand can only increase when preceding insertions are omitted. Thus the weight sum over all candidates, using \(\max(0,2-r_F)\), must reach \(2q-s\). This justifies the initial test.

For a proposal \(x\) at the next occupied offset, reflect if necessary so \(x\) is on the left. Insert \(x\) first and all other new points in increasing order, including the possible tie at \(L-x\). The same reasoning gives a subsequence of at most \(q-1\) remaining points of weight at least

\[
 D=2(q-1)-s+r_F(x).
\]

The implementation can use the larger initial weights computed just after \(x\). Even a proposal with \(r_F(x)>1\) is handled by this formula. The proposal need not itself have positive weight.

### Conflicts and progressions

For \(y<z\), let \(G\) consist of the points inserted before \(y\), excluding any insertions we chose to drop. Here \(G\) is outside \([y,z]\).

* If \(z-y=b-a\) with \(a<b\) in \(G\), then the new pairs \((z,y),(z,b)\) repeat the old distances of \((b,a),(y,a)\).
* If \(z+y=a+b\) with \(a<b\) in \(G\), then the new pairs \((z,a),(z,b)\) repeat the distances of \((y,b),(y,a)\). Such a sum must be from opposite sides. A double use of the same \(a=b\) is impossible since its midpoint would be between \(y\) and \(z\).

Each case gives **two distinct new pairs** with old representatives. Their distances need not be distinct. Hence \(r_{G\cup\{y\}}(z)\ge2\) and \(z\) cannot belong to the retained subsequence. This reasoning applies separately to each forbidden pair. It does not add charges for simultaneous conflicts.

Apply this with \(y=x,\ G=F\). When neither conflict occurs, the columns of distances from \(x,z\) to \(F\) are disjoint. An equality between entries would give exactly one of the two conflict types. The new distance \(z-x\) is outside \(U(F)\). Its only remaining opportunity to repeat comes from a progression with a fixed \(a<x\) or \(b>z\), i.e. \(z-x=x-a\) or \(2(z-x)=b-x\). Subtracting one weight unit on the union of these tests counts this pair once. Subsequent recursion enforces conflicts while omitting later progression losses, so it may overestimate attainable weight. Failure excludes the proposal.

## Implementation audit

* **When the test runs.** The new state is private to each fixed-set size. Its activation flag is cleared before projection. The test runs at 12 or 13 fixed marks, at least four remaining holes, at most seven permitted repeats, \(26\le t\le63\), and \(2q-s\ge3\). The input candidate filter retains every point of any completion. The older packing cut is conditional on the first choice and is separate. It now runs only at 13 or 14 fixed marks and is skipped for a further subset of 13-mark states. This removes some cuts. The margin 12 is unchanged wherever packing still runs. Neither filter removes a possible later point from descendants.
* **Cross sums.** A pair \((a,b)\) with \(a<t,\ b>L-t\) is stored at bit \(64+a+b-L\), between 2 and 126 for this test. The endpoints initialize bit 64. Adding \(L-v\) with earlier left \(u<v\) puts a bit at \(64-v+u\) by reversing the row after a one-bit shift. Adding \(v\) with earlier right \(L-u\) puts a bit at \(64+v-u\). For simultaneous additions the second call has the old opposite row, and the previous chosen point detects the tie, adding bit 64. Each step has distinct indices, so the intersection with the prior union gives all newly multiple sums. The old Fourier midpoint extraction at \(c=\lfloor L/2\rfloor+1\) can reuse this row shifted by \(2c-L\) when \(v\le63\). No relevant bit is above \(v\). For larger \(v\) the original window extraction is retained.
* **Labels.** For width \(w=L-2t+1\), candidate index \(i\) is a midpoint at bit \(65-w+2i\). Extracting the matching parity and shifting by \(\lfloor w/2\rfloor-32\) places these bits at \(i\). Hits on \(U(F)\) use shifts \(t-a\) or their reflected counterparts, all in 1 through 63. A repeated distance within a column has exactly two copies and comes from a midpoint. If already represented, both hits are counted and already suffice for the cutoff of two. Otherwise the midpoint contributes one. This proves the three labels 0, 1 and at least 2, including midpoint and hit overlaps.
* **Conditioning.** Reflection sends sum bit \(k\) to \(128-k\) and swaps the fixed-side distance masks. Shifting by \(L-2x-64\) puts each cross sum at \(a+b-2x\), aligned with candidate \(z-x\) for the first sum test. The interval is clipped to \(L-2x+1\) bits. Distance bit zero removes just the proposal, leaving the opposite tied point available. Even right distances are extracted into half-indices for the second progression, and the union with the left distances implements the first.
* **Recursive search.** At origin \(p\), trying \(y=p+i\) moves candidate indices down by \(i\) and sum indices down by \(2i\). The resulting two conflict masks are indexed by \(z-y\). The next difference row gains \(y-a\) for older left points, the sum row gains \(b-y\) for right points, and the updated left row includes zero. A right distance \(b-y\) exceeds every later gap because all remaining candidates lie strictly below \(b\). Its omission from the difference row is safe. The zero bit persists in that row, so the single-word loop removes \(y\) from its own suffix. Both loops try each possible smallest remaining point. Population counts upper-bound the weight and requiring only weight-2 labels at demand twice the slots is necessary. A one-label success shortcut has a sufficient remaining label.
* **Word boundaries.** All tested widths are at most 102. Live distances are at most 127. A two-word set with first occupied low index \(i\) and highest upper-word index \(k\) fits after translation if \(64+k-i<64\), exactly \(i>k\). A missing lower word uses translation 64. Position, sum, left and right words are translated consistently. On entry to the one-word routine, differences and left distances of 64 or more cannot equal a later gap. Sums retain two words. The complementary shifts use two operations to supply a zero cross-word contribution at shift zero. C# masks 64-bit shift counts modulo 64, so the explicit tests at 64 and 128 and the high-word case at \(2i\ge64\) matter. Negative sum indices cannot become positive as the origin increases.

## Independent checks

[26-Check.ps1](26-Check.ps1) checks the source hash and adds [a partial class](26-Audit.cs) in memory. It changes only class declarations for access to the private routines. The [first run](26-audit.log) and [replay](26-replay.log) agreed on every count.

| Check | Observations | Result |
|---|---:|---|
| Single-bit shifts, reflection, clipping and midpoint extraction | 104,960 | Exact bit positions |
| Cross-sum indices | 2,801,664 | Both multiplicity masks matched direct enumeration |
| Midpoint prices using artificial per-distance prices | 1,212,432 | Matched, including later offsets beyond 63 |
| Initial test on 21,876 constructed states | 1,170,948 live positions | All labels matched, 5,692 states rejected |
| Forced choices | 30,115 | Exact agreement with the scalar relaxation, including 15,032 reflected proposals and 5,881 post-proposal widths above 64 |
| Synthetic recursive inputs | 60,000 | Exact agreement, including 8,576 with no low word |

The scalar recursion uses integer arrays, absolute positions and a running count of obstructions per later point. It retains the solver's relaxation while avoiding its shift, extraction and reflection logic. The [separate live audit](23-Audit.log) compares to actual marginal costs.

The [completion test](26-completions.log) instead enumerates every \(q\)-subset of each of 16 finite pools. It counts every new pair directly, supplies only the selected marks as candidates, and uses exactly the realized repeat count as slack. For at most seven new repeats it requires acceptance at the initial test and for each possible first side. All 199,859 eligible cases among 1,283,870 visits passed, giving 213,937 first-choice checks including 14,078 ties. Pools overlap. These counts include reflected and nested cases.

The 18-mark pools supplied 198 eligible cases. Four were the [known 133-distance ruler](19-Ruler.md) at span 152 with two nested prefixes and their reflections. Another 194 used a deliberately clustered 12-mark prefix. The remaining tests use 2, 3 or 6 fixed marks to exercise the implication outside the production gate. They give many positive cases at low incremental cost. None of these tests excludes a production partition.

Run each command from this directory in a fresh x64 PowerShell 7 process with AVX2 and BMI2. Choose unused output tags.

~~~powershell
pwsh -NoProfile -File ./26-Check.ps1 -Tag 26-local
pwsh -NoProfile -File ./26-Check.ps1 -Completions -Tag 26-local-pools
~~~
