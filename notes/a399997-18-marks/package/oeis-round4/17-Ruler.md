# A399997 · Testing 134 distances at the largest spans

[17-Ruler.cs](17-Ruler.cs) adapts the [endpoint search](../oeis-round2/Finite.md) and [two-frequency solver](10-Ruler.md). It adds three constraints on the remaining marks and maintains a lower bound on the cost of making a midpoint. The same code partitions each complete span into deterministic jobs. Only a full collection of terminal exclusions establishes a span-wide bound.

## Necessary conditions

Fix endpoints \(0,L\) and process the two positions \(t,L-t\) together. Reflection permits the right position alone on the first asymmetric decision. Let the fixed set be \(F\), the admissible interval \([t,d]\) with \(d=L-t\), its size \(r=d-t+1\), the number of marks still required \(q=N-|F|\), and the distances represented in \(F\) be \(U\). A missing distance \(d\) becomes a permanent hole if we skip the current pair. Write \(h\) for the remaining hole allowance out of \(L-K\) and \(s\) for the remaining excess-copy allowance out of \(\binom N2-K\). Every copy after the first is excess.

For either \(\theta L=4.68\) or \(5.04\), use integer prices

\[
 w_j=\left\lfloor S(1-P_{20}(\theta j))\right\rfloor,\qquad S=10^5,
\]

where \(P_{20}\) is the degree-20 Taylor polynomial for cosine. The alternating tail gives \(w_j\le S(1-\cos(\theta j))\). The code checks \(0\le w_j\le 2S\). For \(Z=\sum_{x\in M}e^{i\theta(x-L/2)}\) on a final set \(M\),

\[
  \sum_{x<y\in M}w_{y-x}+\frac S2 |Z|^2\le SN^2/2.
\]

Start with \(SN^2/2+2S(L-K)-\sum_{j=1}^L w_j\). Each excess copy costs \(w_j\), a hole costs \(2S-w_j\) and each unused hole allowance costs \(2S\). Subtract all incurred costs and the cheapest \(h\) possible further hole charges in \([1,d]\), allowing even represented distances. The residual \(A\) bounds all future excess charges plus \(S|Z|^2/2\), independently for each angle. An additional projection on the real axis uses the smallest and largest possible sums of \(q\) centered cosines. The implementation keeps the two budgets in the same format as [10-Ruler](10-Ruler.md).

### Candidate prices

The filter selects one of the two frequencies and uses a tangent to the squared norm, as in [10-Ruler](10-Ruler.md). For a candidate \(x\), set the price of an excess copy at distance \(j\) to \(e_j=1+\lfloor32w_j/S\rfloor\). The extra unit uses \(s\). First sum \(e_j\) for every pair from \(x\) to \(F\) with \(j\in U\). Separately, whenever \(l,r'\in F\) on opposite sides have \(x=(l+r')/2\), the two pairs at distance \(j=x-l\) include at least one excess copy. Sum the smaller of the two frequencies' \(e_j\) for the midpoint pairs that we record. Such pairs at one \(x\) have distinct distances. Use the **maximum** of the first and second sums to avoid charging a duplicate twice. Call it \(c_x\).

The midpoint table is maintained when each new position is fixed. Put \(c=\lfloor L/2\rfloor+1\). On fixing \(t\), the tracked midpoints on the right are \(c+i\) for \(0\le i<32\). Their opposite partners are \(2c-t+2i\), and the distances are \(c-t+i\). One extraction of alternating bits and an addition of byte prices updates this half. For fixing \(L-t\), reflect these positions. An untracked midpoint can only weaken this bound.

For \(v=(a+ib)/2\), \(z_x=e^{i\theta(x-L/2)}\), \(Z_F=\sum_{x\in F}z_x\), and the final added set \(X\), the inequality \(|Z-v|^2\ge0\) yields

\[
 \sum_{x\in X}(c_x+32\operatorname{Re}(\bar v z_x))
 \le 32A/S+s+16|v|^2-32\operatorname{Re}(\bar v Z_F).
\]

The particular choice of \(a,b\) affects strength only. Centered trigonometric entries are at scale \(S\) with error below two units, since the degree-19 sine and degree-20 cosine remainders at arguments up to \(2.52\) are each below \(1/S\). Add \(16(a+|b|)\) per selected mark to both sides for nonnegative prices. The right side includes \(32N(a+|b|)/S\) for all rounding errors. The candidate prices \(p_x\) are rounded down and capped at 255. The integer budget \(B\) follows by truncating the adjusted right side, with division toward zero on a negative term giving a safe upper bound.

### Only one expensive mark

For an integer threshold \(k\) put \(b_k=B-qk+\sum_x(k-p_x)_+\), where the sum runs over all candidates. For any completion,

\[
 \sum_{x\in X}(p_x-k)_+\le b_k.
\]

Reject if \(b_k<0\) and omit any candidate with \(p_x>k+b_k\). In addition, **at most one** chosen candidate can exceed \(k+\lfloor b_k/2\rfloor\). We take the smallest cutoff over the tested thresholds, including a lower bound on all prices from the minimum centered cosine.

The last \(\min(r,t,63)\) distances through \(d\) exceed \(r-1\), so none can come from a pair of future marks. Remove distances in \(U\) and all those that any candidate below or at the one-expensive-mark cutoff could cover with \(F\). If more than \(h\) remain, a single more expensive candidate must cover all but at most \(h\) of these. Test its coverage individually and retain only those expensive choices that pass.

### Compulsory pairs from a gap at the ends

Let \(m\) be the smaller of the first occupied positive offset on either side, \(\lfloor r/2\rfloor\) and 63. For \(0\le j<m\), a distance \(d-j\) outside \(U\) can be supplied only by a mark at \(t+j\) or \(d-j\), paired with an endpoint. The two-position options for different \(j\) are disjoint. If \(C\) counts such missing distances then \(C\le q+h\). Write \(v_j=\min(p_{t+j},p_{d-j})\) for each missing distance. A necessary constraint is

\[
  \sum_j(v_j-k)_+ - h\max_j(v_j-k)_+\le b_k.
\]

This pays for mandatory marks after forgiving up to \(h\) holes. The calculation is used when the first occupied offset is at least six.

### Intersections between two candidates

For each remaining candidate define the set

\[
   H_x=\bigl(\{|x-f|:f\in F\}\setminus U\bigr)\cap[d-63,d].
\]

Treat these 64 distances as one word. Consider a group of candidates for which every two such sets meet. **After the first chosen member, each additional chosen member contributes at least one further excess copy**, at price at least \(e=\min_{d-63\le j\le d} e_j\). Indeed, its common distance with the first member is outside \(U\), and one copy from the new member already duplicates the first member's distance. A duplicate inside the new member's own column of distances, such as a midpoint, can still be paid separately. The first occurrences within each candidate supply this new charge. Adding the chosen members group by group therefore justifies all these charges simultaneously.

For a threshold \(k\), partition the surviving candidates with \(p_x<k\) greedily into such groups, allowing singletons. In \(b_k\), the usual discount \(\sum_{x\in G}(k-p_x)\) for a group \(G\) can be replaced by

\[
    \sum_{x\in G}(k-p_x-e)_+ + \max_{x\in G}\min(e,k-p_x).
\]

The first term allows every candidate the discount remaining after paying the extra charge. The second term allows one exception. Thus the reduced \(b_k\) still bounds the sum of positive excesses and again restricts individual prices. The program applies this test at 12 through 14 fixed marks when at most 12 candidates receive discounts.

## Search order and partitioning

The initial recursion processes endpoint offsets in order. Once reflection symmetry has been broken, there are at least nine fixed marks and \(t\ge26\), the faster recursion calls the filter once per newly fixed set. It then loops over the choices for the next occupied offset. At each offset allowed by the candidate mask it tries right, both, and left, and then pays for skipping if necessary. A bit mask can ignore offsets where neither candidate is viable and the distance already occurs. Every remaining distance from a new pair is at most \(153-26=127\), so \(U\) needs only two words. The outer marks on each side are indexed by \(L\) minus their endpoint offset. Those indices all lie in \([64,153]\). The smaller masks discard no relevant bits.

For \(P\) parts, a power of two up to 65536, the first \(\min(4,\log_2 P)\) low bits of the task number hash the decisions through offset 8. The remaining bits hash the decisions through offset 12. The hash inputs are the two endpoint masks through the stated depth, including the endpoints. The implementation uses deterministic unsigned 32-bit arithmetic. The two fields have disjoint masks. Consequently each search path belongs to exactly one task, regardless of hash collisions or uneven task sizes. A terminal node reached before a partition decision pads the remaining prefix with absent marks for that decision.

### Running a queue

Use PowerShell 7 on x64 with AVX2 and BMI2. Run from this directory. The queue creates separate logs for each span and part and a timing log for its process. For example,

~~~powershell
pwsh -NoProfile -File ./17-Queue.ps1 -FirstSpan 150 -LastSpan 153 -Parts 1024 -Until 2026-12-16T10:23:00Z
pwsh -NoProfile -File ./17-Queue.ps1 -FirstSpan 150 -LastSpan 153 -Parts 1024 -Audit
~~~

Use a fresh future deadline for a replay. A different value of `-Tag` creates a separate set of logs. Workers on this machine can use the same queue. Each claimed task has an exclusive temporary lease. Alternatively assign four workers `-Start 0 -Step 4`, `-Start 1 -Step 4`, `-Start 2 -Step 4` and `-Start 3 -Step 4`, respectively. The queue skips completed tasks and restarts an interrupted part from its beginning. The stop files `17-STOP`, `parts.stop` and `STOP` interrupt queued searches. An audit without partition restrictions must show zero outstanding for each claimed span. A timing sample or an incomplete part never supplies an exclusion.

For a single process without a queue, load the C# file using `Add-Type -Path ./17-Ruler.cs -CompilerOptions '/optimize+'` and call `[RulerShift]::Search(18,134,$span,4000000000000,$deadline,$fullLogPath)`. The corresponding partition call is `[RulerShift]::Segment(18,134,$span,$part,$parts,4000000000000,$deadline,$fullLogPath)`, with zero-based indices.

## Checks

The [witness and brute-force checker](17-Check.ps1) replayed 351 rulers at their independently counted scores. It checked 2,514 filter states for preservation of the required future marks and verified the midpoint entries by enumeration. It also independently encoded 36 paths to test their designated partition and two wrong partitions. For 124 fixed outer sets it compared both the best score and the next score against exhaustive enumeration of 3,856,249 interior choices. It also tested the compressed shifts and all three new constraints against 20,000 randomly generated feasible filter states. See the [check log](17-check2.log). These checks exercise the implementation and do not amount to independent verification of every large search.

As a separate [partition test](17-Split.ps1), span 143 was searched once without partitioning and then in 32 parts. A bit table recorded every endpoint prefix at depth 13 or a prior terminal decision. The separate parts had to consume each table entry exactly once. [All 63,698 prefixes matched](17-split.log), and both runs excluded the target, as did the [earlier search](r134-143.log).

## Measured work at \(K=134\)

[17-Bench.ps1](17-Bench.ps1) keeps deterministic subsets of endpoint choices at depths 7, 10, 13, 16, 19, 22 and 25. Each stage tests two bits of a seeded hash, giving a nominal fraction of \(2^{-14}\) after all stages. The implementations visit different numbers of intermediate prefixes because the earlier filters differ. The hash rule for full paths is the same. The word EXCLUDED inside a benchmark log applies only to the sampled search.

Across four seeds at span 153, the [comparison log](17-est-153.log) records **58.25 CPU seconds** for RulerTangent and **19.08** for RulerShift, a **3.05-fold** gain. The visit counts were 295,589,826 and 56,152,187. One new visit handles a series of skipped positions. Summed elapsed times gave a 2.72-fold gain on a shared machine.

The [production pilot](17-queue-worker-29376.log) ran part 11 of 1024 at each span, using up to 185.6 MiB of peak process working set. The last two columns extrapolate the mean sampled CPU time by 16,384 and the individual pilot by 1,024. They are rough scheduling estimates. The first multiplies startup and early search overhead as well. The second is sensitive to the distribution of work among parts.

| Span | Samples | Mean CPU seconds per sample | CPU seconds for part 11 | Sample estimate in CPU hours | Pilot estimate in CPU hours |
|---:|---:|---:|---:|---:|---:|
| [150](17-est-150.log) | 6 | 0.72 | [8.31](17-queue-K134-L150-P1024-00011.log) | 3.28 | 2.36 |
| [151](17-est-151.log) | 6 | 1.36 | [14.75](17-queue-K134-L151-P1024-00011.log) | 6.21 | 4.20 |
| [152](17-est-152.log) | 6 | 2.47 | [33.11](17-queue-K134-L152-P1024-00011.log) | 11.22 | 9.42 |
| [153](17-est-153.log) | 4 | 4.77 | [71.63](17-queue-K134-L153-P1024-00011.log) | 21.71 | 20.37 |
| All | | | | 42.42 | 36.35 |

To repeat the checks, use a fresh PowerShell process for each code block because the scripts instrument the same C# class differently.

~~~powershell
& ./17-Check.ps1
~~~

~~~powershell
& ./17-Split.ps1 -Out 17-split-replay.log
~~~

~~~powershell
foreach($span in 150,151,152){
    & ./17-Bench.ps1 -L $span -Bits 14 -Seeds 13,113,39,71,149,197 -Out "17-replay-$span.log" -OnlyNew
}
& ./17-Bench.ps1 -L 153 -Bits 14 -Seeds 13,113,39,71 -Out 17-replay-153.log
~~~

The production source [17-Ruler.cs](17-Ruler.cs) had SHA-256 `5973AD6237E4CB4B434B5745257FB13DE9C9EBB7466E468A436147E00EC2F09F` in this workspace.

