# A399997 · A subsequence bound on the remaining repeats

[23-01-Fast.cs](23-01-Fast.cs) keeps the partition gates, reflection convention and public methods of [16-01-Fast.cs](16-01-Fast.cs). Its SHA-256 is `008CE38210B22BEB0B19FEBBED79904DEE22AAFE2EBE0DEDB66840EE7615593D`. The class is `RulerFocus`. Only completed production jobs can exclude a span. The smaller tests here concern correctness and speed.

The [endpoint and Fourier arguments](18-Ruler.md) and [signed tangent and packing arguments](16-Ruler.md) apply unchanged. The new test uses the ordinary repeat allowance, independently of the Fourier estimates. In timings, the two types of test have overlapping costs. This version applies the old conditional packing at 13 or 14 fixed marks, omitting the case of 13 with at most two repeats and at least four holes remaining. It uses the margin 12 in that packing. The new test runs at 12 or 13 fixed marks when at least four holes and at most seven repeats remain, the current endpoint offset is at most 63 and the target weight below is at least three. Skipping any of these tests preserves completeness.

## Required weight

Let \(F\) be the current set of \(n\) fixed marks, \(U(F)\) its distinct positive distances, \(q=N-n\), \(t\) the first undecided offset and \(s\) the remaining excess-copy allowance. Here \(N=18\), \(K=134\), and the total excess allowance is \(\binom{18}{2}-134=19\). For a new mark \(y\) put
\[
  r_F(y)=|F|-\left|\{|y-f|\mid f\in F\}\setminus U(F)\right|.
\]
This is exactly the number of additional excess copies when adding \(y\). It cannot decrease if more marks are fixed first. Adding one mark before \(y\) increases the first term by one, enlarges the column by at most one distance, and can only enlarge the set excluded from that column.

Call an insertion light if its actual marginal repeat count is zero or one. In **any** order of a feasible completion, the sum of all marginal counts is at most \(s\). If \(J\) is the subsequence of light insertions, its weight satisfies
\[
  \sum_{y\in J} (2-r_{\text{before }y}(y)) \ \ge\ 2q-s .
\]
Indeed the omitted summands are nonpositive. Dropping every other insertion from this order can only lower the repeat counts on \(J\). The initial check therefore adds weight 2 for each candidate with \(r_F(y)=0\), 1 for \(r_F(y)=1\), and 0 otherwise. Its candidate mask comes from the prior price and long-distance filters, which retain all sites of a feasible completion.

Now condition on a proposed next mark \(x\). Reflect the board for this calculation alone if the proposal is on the right, so \(x=t+j\) on the left. The other marks all lie in \((x,L-x]\), including the opposite site at the same offset. Put \(x\) first and take the others in increasing order. The light subsequence among those others must have weight at least
\[
    D=2(q-1)-(s-r_F(x)).
\]
Weights computed against \(F\cup\{x\}\) alone are upper bounds on those in this subsequence. A failed test removes \(x\) only as the next choice.

## Two conflicts that force two repeats

Consider prospective marks \(y<z\), with the already inserted set \(G\) outside \([y,z]\). Either of the following makes the marginal repeat count of \(z\) at least two after inserting \(y\).

* If \(z-y=b-a\) for \(a<b\) in \(G\), then the pair \((z,y)\) duplicates the distance of \((b,a)\). Also \(|z-b|=|y-a|\), so \((z,b)\) duplicates the distance of \((y,a)\).
* If \(y+z=a+b\) for \(a<b\) in \(G\), then \(a<y<z<b\). The pairs \((z,a)\) and \((z,b)\) duplicate the distances of \((y,b)\) and \((y,a)\), respectively.

In each case the two new pairs are distinct, and both distances already have representatives **before** \(z\) is inserted. This also covers equal distances or many marks sharing one distance. Each repeated copy is counted at the insertion of its later mark. The argument never adds the penalties of multiple simultaneous conflicts on one insertion.

Apply this first with \(y=x\) and \(G=F\). For a remaining \(z\) that passed both tests, the old column for \(z\) cannot overlap that of \(x\). An equality \(|z-b|=|x-a|\) would give one of those conflicts. The only possible new repeat in the column for \(z\) is then the pair \((z,x)\) itself. Its distance is outside \(U(F)\), and it duplicates another if and only if \(z=2x-a\) for a left fixed \(a\) or \(2z=x+b\) for a right fixed \(b\). Charge this copy only once even if two tests were to flag it. This gives the initial weights against \(F\cup\{x\}\).

For later members of \(J\), the recursion enforces both conflicts against the set \(G\) consisting of \(F\), the proposal, and the light sites already chosen before \(y\). These are necessary restrictions by monotonicity. It keeps the initial weights and omits any further arithmetic-progression charges. Thus a positive answer may be optimistic. Failure to reach \(D\) excludes the proposal.

## Implementation details

**Current prices.** In `Hits`, a fixed left site \(a<t\) contributes the word \(U\) shifted down by \(t-a\). Bit \(i\) means \(t+i-a\) is represented. The right side is reversed by `Mirror`. Each shift lies between 1 and 63. The union and the union of all double hits suffice. In addition, equal distances within a column arise only at the midpoint of a left-right pair. The first midpoint at a distance outside \(U\) contributes one repeat. If that distance is in \(U\), the two hits already suffice to put the candidate above the cutoff. Thus for distinguishing 0, 1 and at least 2 repeats one may add all midpoint counts and all hits even when the two overlap.

**Cross sums.** The rows `single` and `multiple` hold sums of a left site \(a\) and right site \(b\) at bit \(64+a+b-L\), for multiplicity at least one and at least two respectively. At the relevant depths the bits range from 2 to 126. The endpoints initially give bit 64. When inserting a left site of offset \(v\), each older right offset \(u\) contributes bit \(64+v-u\). A simultaneous right addition has offset \(v\) and contributes bit 64. For a right addition the earlier left sites contribute bit \(64-v+u\) with \(u<v\). This is the reversal of the 64-bit offset row shifted down one. Combining a row with the previous one by OR, and adding their intersection to the previous multiplicity-two row, updates both counts. The earlier Fourier midpoint update uses the same offsets shifted by \(2(\lfloor L/2\rfloor+1)-L\) for \(v\le63\) and retains the original extraction for larger offsets. Earlier rows used by the new test never involve a larger offset.

For \(w_0=L-2t+1\), a site at index \(i\) is a midpoint at cross-sum index \(65-w_0+2i\). Extracting alternate bits and shifting by \(\lfloor w_0/2\rfloor-32\) gives these midpoint masks. Reflection takes sum index \(k\) to \(128-k\). For a proposed \(x\), shifting by \(L-2x-64\) then represents each sum \(a+b\) at bit \(a+b-2x\). Consequently the conflict tests on the other marks, indexed by \(z-x\), are a single union of the distance mask and this shifted sum mask. Bit zero excludes \(x\) itself. `Accept` uses the left distances from \(x\) and alternate bits of the right distances for the arithmetic-progression charge.

**Searching the subsequence.** At origin \(p\), the allowed and weight-2 masks are indexed by \(z-p\). The stored left and right masks represent \(p-a\) and \(b-p\). The difference mask records distances within the already inserted set, plus bit zero. The sum mask represents \(a+b-2p\). Trying \(y=p+i\) shifts remaining positions down by \(i\) and sums down by \(2i\). This aligns the two conflict tests at bit \(z-y\). On recursion, the difference mask gains the former left distances shifted up by \(i\). The shifted sum mask gains the former right distances shifted down by \(i\). The new left mask includes \(y\) at zero. Differences from \(y\) to the fixed right sites exceed any subsequent gap and need no storage.

The words retain only offsets 0 through 127. Any lost high sum or distance can only omit a conflict. Dropped negative sums cannot become nonnegative as the origin increases. When the remaining positions fit in 64 sites, `Narrow` retains only the first 64 bits of differences and left offsets. Larger ones cannot help block a later gap. If the upper word of the allowed positions is nonempty but the support fits into 64 sites after reindexing, `Reach` shifts all position-dependent quantities to the new origin first. The two-word shift helpers separate counts at least 64 and at least 128, and the complementary shifts implement a zero cross-word contribution for a shift of zero.

Each possible smallest label is tried, excluding it from later alternatives. The sum of the two popcounts bounds the remaining weight. When the demand is twice the number of remaining slots, every selected label must have weight two. Returning success when one available label can suffice only relaxes the test. These rules leave every feasible light subsequence represented. In particular neither this recursion nor the earlier packing changes the outer hash gates.

## Checks

[23-Check.ps1](23-Check.ps1) adapts the [earlier checker](16-Check.ps1). Its [log](23-check.log) records 351 forced witnesses, 36 partition replays, 2,466 projection states, 2,440 direct cross-sum checks, 50,000 synthetic filter states, and 124 comparisons with brute force on 3,856,249 completed sets. The synthetic filter loop here concerns the earlier filters.

[23-Audit.ps1](23-Audit.ps1) instruments the frozen solver, sampling every 131st new filter and every 131st proposal across four runs at spans 152 and 153. It constructs distance multiplicities independently by enumerating pairs. For the proposal checks it searches increasing sequences by installing each trial site, computing its actual marginal cost against all current sites and undoing the insertion on return. A positive answer for this exact light subsequence test requires acceptance by the relaxed implementation. Both tests share the incoming fixed sites, candidate mask and repeat allowance.

The [audit](23-Audit.log) checked 165,940 initial and 668,564 conditional candidate prices. Among 10,070 sampled proposals, both tests accepted 607 and both rejected 9,365. The optimized test accepted 98 additional cases. No exact positive sequence was lost. The samples included 5,573 reflections and 6,240 intervals wider than 64 before candidate restriction.

[Another audit](26-audit.log) checks the implementation of the relaxed recursion itself.

## Paired timing for span 153 and target 134

The [first comparison](23-comp-test.log) uses the five previously timed parts of denominator 65,536. The name `23-candidate` in that log has the exact source digest given above. Its alternative `23-candidate2` enables the earlier packing at 12 marks too. The [additional comparison](23-bench153.log) includes the heavier parts 16309, 5435 and 25282. Each comparison uses a separate warm-up and randomizes engine order per part. All measured parts returned exclusions.

| Sample | Engine | Visits | Process CPU seconds | Wall seconds | Thread cycles in billions |
|---|---|---:|---:|---:|---:|
| First 5 | 01 | 9,666,181 | 5.77 | 10.71 | 9.74 |
| First 5 | 16 | 8,081,902 | 5.41 | 8.93 | 9.85 |
| First 5 | 23 | 4,326,346 | 4.22 | 7.41 | 7.10 |
| Additional 8 | 01 | 32,894,812 | 16.36 | 62.15 | 27.22 |
| Additional 8 | 23 | 23,364,328 | 16.31 | 56.23 | 26.31 |

Across these 13 sampled parts the new solver used 34.9% fewer visits and 9.6% fewer thread cycles than engine 01. The first sample alone suggested a 1.37-fold speedup by cycles, the second only 1.03-fold. The largest two parts by visit count each took slightly more cycles with engine 23. CPU and elapsed times varied with machine load. These measurements do not support a 2-fold overall speedup.

The [development sample](23-Heavy.log) examines a further subset of selected prefixes at offset 22. [Its counters](23-Heavy.csv) show why the gain depends on the prefix. In mode 1 at part 54514, 12-mark states had about 2.75 repeats left on average, so the subsequence often had to contain four or five more sites. At part 25282 the average allowance was about 9.66. Much of the cost there remains in the 13-mark projection and long-distance tests. These counts are descriptive and earn no production credit. The other experiments with prefix 23 are also test files only, including the interrupted development runs `23-Pack` and `23-Jump`.

For a replay on the Windows AVX2/BMI2 host use a fresh output tag for each log. The two checks compile instrumented variants, so the example gives them separate processes.

~~~powershell
pwsh -NoProfile -File ./23-Check.ps1
pwsh -NoProfile -File ./23-Audit.ps1 -Out 23-again-audit
& ./16-Cycles.ps1 -Out 23-again-first -Files 01-Fast,16-01-Fast,23-01-Fast,23-candidate2 -Parts 54514,32766,21892,60097,27183 -L 153
& ./16-Cycles.ps1 -Out 23-again-more -Files 01-Fast,23-01-Fast -Parts 16309,5435,39997,709,8900,17091,25282,33473 -L 153
~~~

The production driver [Spans.ps1](Spans.ps1) accepts `-Source ./23-01-Fast.cs`. Its `Segment` call and stop-file behavior are unchanged. The two gates precede the fast routine, and no graph restriction is propagated to another partition.

The [development notes](23-Experiments/23-README.md) identify the exploratory variants, including follow-up trials on the large parts. No source in that folder replaces the frozen engine.
