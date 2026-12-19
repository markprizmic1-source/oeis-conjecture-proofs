# A399997 · Excluding 134 distances through span 151

**Computer-assisted result.** Eighteen distinct integers of span at most 151 determine at most **133 distinct positive distances**. In the 154 available sites, any set with 134 or more must therefore span 152 or 153. The earlier calculation also excludes 28 of 128 parts at span 152. This document proves the search rules and accounts for those earlier runs. It makes no exclusion claim for either whole span 152 or 153.

The computation depends on the correctness of the two C# programs, their execution and the saved transcripts. The [audit](18-Audit.cjs) checks the source digests, search identities, terminal records and visit counts. Historical logs do not authenticate the source used at execution time. The [replay driver](18-Replay.ps1) permits a fresh calculation with just the two solver files.

| Span \(L\) | Program | Completed exclusions | Credited visits |
|---|---|---:|---:|
| 134–141 | [RulerTangent](../oeis-round4/10-Ruler.cs) | 8 whole spans | 5,242,971 |
| 142–148 | RulerTangent | 7 whole spans | 22,803,116,907 |
| 149 | [RulerShift](../oeis-round4/17-Ruler.cs) | 32/32 | 8,349,663,577 |
| 150 | RulerShift | 128/128 | 20,910,628,010 |
| 151 | RulerShift | 128/128 | 48,899,406,151 |
| **134–151** | **Both** | **303 jobs** | **100,968,057,616** |
| 152 | RulerShift | 28/128 | 24,543,619,486 |

Visits count recursion entries, including some prefixes repeated across partitions. A visit can process several decisions. Coverage follows from the job identities.

## What is searched

Translate to marks \(0,L\) and 16 distinct integers between them. There are at most \(L\) positive distances, so \(L<134\) is immediate. Write \(N=18,\ K=134\). For any completed ruler \(M\), let \(D\) be its number of distinct positive distances. The 153 unordered pairs contain \(153-D\) repeats, counting every copy beyond the first. There are \(L-D\) holes, meaning missing distances in \(1,\ldots,L\). Thus \(D\ge K\) allows at most 19 repeats and \(L-K\) holes.

At offset \(t\), the fixed marks \(F\) lie outside the remaining interval \([t,d]\), with \(d=L-t\), width \(r=d-t+1\), and \(q=N-|F|\) more marks required. Start at \(t=1\) with the endpoints fixed. Keep their expanding set of attained distances \(U\), the remaining repeat allowance \(s\) and the remaining hole allowance \(h\) after accounting for distances above \(d\).

* If \(q=0\), test the score. If \(r<q\), completion is impossible. For \(q=1\), every remaining site can be scanned directly.
* Otherwise the sites \(t,d\) are distinct. Try neither, right only, left only and both. Reflection lets us omit left only until a single site is taken. Empty and double choices preserve symmetry when it still holds. Each occupied choice realizes \(d\) with an endpoint. Skipping both incurs a hole exactly when \(d\notin U\), since every subsequent new pair is shorter.
* For one insertion \(x\), let \(a,b\) be the distances to the fixed left and right marks. Each side gives distinct distances. The repeated copies are precisely the two lists \(a\cap U\) and \(b\cap(U\cup a)\), with a shared entry charged twice. Replace \(U\) by \(U\cup a\cup b\). For both sites insert the right first. The left must then repeat at least \(t\) and \(d\), so their two charges may be tested in advance. Reject a negative allowance. At completion \(s\ge0\) alone implies \(D\ge134\).

There is an occasional parity check. Let \(g_o,g_e\) count the holes already charged by parity, and \(u_o,u_e\) the repeats. If the final count of even marks is \(E\), the number of odd pairs must satisfy

\[
 K-\bigl(\lfloor L/2\rfloor-g_e\bigr)+u_o
 \le E(N-E)\le
 \lceil L/2\rceil-g_o+19-u_e .
\]

The left side requires enough distinct odd distances after allowing every possible even one. The right side allows every possible odd distance and all repeat capacity uncommitted to even repeats. Both programs test every \(E\) between the current count and that count plus \(q\).

## Two bounds on future repeats

Let \(S=100000\). For the two angles \(\theta=f/(50L)\) use \(f=231,246\) in RulerTangent and \(f=234,252\) in RulerShift. With \(P_{20}\) the degree-20 cosine polynomial at zero, define

\[
 w_j=\left\lfloor S(1-P_{20}(\theta j))\right\rfloor,\quad
 z_x=\exp(i\theta(x-L/2)),\quad Z=\sum_{x\in M}z_x .
\]

The omitted cosine series starts negative and alternates with decreasing magnitudes for arguments up to \(5.04\). Hence \(w_j\le S(1-\cos(\theta j))\). Both programs compute the polynomial by integer fractions and test \(0\le w_j\le2S\). Expanding \(|Z|^2\) now gives

\[
 \sum_{x<y\in M}w_{y-x}+\tfrac S2|Z|^2\le SN^2/2 .
\]

Start with one copy of each distance and add \(2S(L-K)\) to the budget. Equivalently, from
\[
 A_0=SN^2/2+2S(L-K)-\sum_{j=1}^L w_j
\]
deduct \(w_j\) per repeat, \(2S-w_j\) per hole and \(2S\) per unused hole allowance. The last two charges together equal \(2S(L-K)\) minus the sum of the missing weights. The balance must cover \(S|Z|^2/2\). The first-frequency values of \(A_0\) at spans 134 and 135 are \(-142318,-63873\), explaining both zero-visit exclusions.

After deducting committed costs, reserve the \(h\) cheapest distinct hole charges in \(1,\ldots,d\), even allowing distances already in \(U\). This is safe because \(d\ge h\), so unused allowances can be replaced by distinct charges at most \(2S\). The same holds for the advance check with \(d-1\). The table `need` computes the minimum by including or omitting the largest distance, independently for each frequency. The residuals \(A_1,A_2\) each bound all future repeat costs for that frequency plus the corresponding squared term.

For the first frequency, bound the real part of \(SZ\) using the fixed centered cosine sum and the \(q\) smallest and largest available cosine entries. Take sites from the ends inward for the minimum and from the center outward for the maximum. The entries are \(S-\lfloor S(1-P_{20})\rfloor\) at the centered angles. The sine entries use degree 19 and truncation toward zero. At absolute arguments through \(2.52\), both first omitted terms times \(S\) are below one, giving error below two units per entry. Monotonicity toward the center also holds for the rounded cosine table. Indeed \(P_{20}'\) is minus the degree-19 sine polynomial. For positive \(x\le2.52\) the latter lies between \(x(1-y/6+y^2/120-y^3/5040)>0\), \(y=x^2\), and \(\sin x\) by the alternating tails. Thus the sine entries have magnitude at most \(S\). Expand the real interval by \(2N\) units on each side. If its distance to zero is \(G\), at least \(J=\lfloor G^2/(2S)\rfloor\) of \(A_1\) is required.

## Candidate prices

For a candidate \(x\in[t,d]\), its column consists of all pairs joining it to \(F\). Let \(r_x\) count column entries already represented in \(U\). These are all repeats. RulerTangent checks both \(\sum_{x\in X}r_x\le s\) for the actual future set \(X\) and a weighted version. For the latter put

\[
 R_d=\max_{1\le j\le d}\left\lceil256w^{(1)}_j/w^{(2)}_j\right\rceil,\qquad
 A'=\min(A_1-J,\lfloor A_2R_d/256\rfloor).
\]

The second weights are positive. Each future distance is at most \(d\), so \(A'\) bounds the first-frequency cost of repeats. Pricing each of those \(r_x\) pairs by \(4+\lfloor32w^{(1)}_j/S\rfloor\) gives the budget \(4s+\lfloor32A'/S\rfloor\).

Both programs also couple prices to the squared term. Use the first frequency in RulerTangent and either frequency in RulerShift. Let \(A\) be the selected full residual before subtracting any projection. Price a repeat by
\[
 e_j=\beta+\lfloor32w_j/S\rfloor,
 \qquad \beta=0\text{ in RulerTangent},\quad \beta=1\text{ in RulerShift}.
\]
Initially \(c_x\) sums these prices over the \(r_x\) pairs. RulerShift can raise \(c_x\) to the larger of this sum and a midpoint estimate. Whenever fixed marks \(x-j,x+j\) occur, one copy of \(j\) in this column is a repeat. The estimate sums the smaller frequency price over tracked such \(j\). Different midpoint pairs at \(x\) have different \(j\). Taking a maximum permits the same repeat to justify either estimate. For every distance outside \(U\) we may still reserve its first copy in each column, since the midpoint deduction can use the second.

For \(v=(a+ib)/2\) take any integers \(0\le a\le10,\ |b|\le3\). Combining \(\sum c_x\le 32A/S+\beta s-16|Z|^2\) over the chosen sites with \(|Z-v|^2\ge0\) gives
\[
 \sum_{x\in X}\bigl(c_x+32\operatorname{Re}(\bar v z_x)\bigr)
 \le 32A/S+\beta s+16|v|^2-32\operatorname{Re}\Bigl(\bar v\sum_{x\in F}z_x\Bigr).
\]
Write \(C_x,I_x\) for the chosen scaled cosine and sine entries, \(C,I\) for their sums over \(F\), and \(T=a+|b|\). Add \(16T\) per chosen site to keep the trigonometric price nonnegative. Before any intermediate saturation the prices and budget are
\[
\begin{aligned}
 p_x&=\min\left(255,c_x+\left\lfloor16(a C_x+b I_x+ST)/S\right\rfloor\right),\\
 B&=\operatorname{trunc}_0
 \left(\frac{32A+4S(a^2+b^2)-16(aC+bI-2NT)}{S}\right)+16qT+\beta s .
\end{aligned}
\]
Then \(\sum_{x\in X}p_x\le B\). The error allowance \(32NT/S\) covers all fixed and future entries together. Truncation toward zero of a negative numerator weakens the test. Capping any nonnegative partial price only decreases it. RulerTangent removes \(4r_x\) from the previously capped weighted price, which can only lower its estimate, since \(4r_x\le64\).

### Price thresholds and missing long distances

For any of these nonnegative price lists and budgets, and any integer \(k\), put \(b_k=B-qk+\sum_x(k-p_x)_+\), where \(u_+=\max(u,0)\). Subtracting \(qk\) from the chosen sum shows
\[
  \sum_{x\in X}(p_x-k)_+\le b_k .
\]
Reject if \(b_k<0\), and discard any candidate above \(k+b_k\). At most one selected price can exceed \(k+\lfloor b_k/2\rfloor\). The smallest such cutoff over several tests still has this property. RulerShift includes the threshold \(\min(255,\lfloor16a(S+C_t)/S\rfloor)\), a lower bound on every price by cosine monotonicity and \(|I_x|\le S\). At this threshold there are no discounts. Fewer than \(q\) candidates cannot suffice.

The last \(p=\min(t,r,63)\) distances ending at \(d\) exceed \(r-1\). They can only come from \(U\) or a pair with a fixed mark. For any proposed candidate set \(V\), take \(D_0=d-p+1\). Make two bit strings recording membership in \(V\) of \(D_0+i\) and \(L-D_0-i\) for \(0\le i<p\). A fixed left or right mark of offset \(u<p\) covers the corresponding string shifted right by \(u\), since bit \(i+u\) gives distance \(D_0+i\). Larger offsets cannot help. More than \(h\) remaining gaps proves failure if \(V\) includes all feasible choices. RulerShift first tries the candidates at or below the cutoff that at most one chosen price can exceed. If those leave too many gaps, each possible sole expensive addition must by itself bring that gap count down to at most \(h\). Eliminate any that cannot, and reject if none works.

### Two further tests in RulerShift

**Compulsory choices.** Let \(m\) be the minimum of the first positive occupied endpoint offset, 63 and \(\lfloor r/2\rfloor\). For \(0\le j<m\), any missing \(d-j\) must come from \(t+j\) or \(d-j\) with an endpoint, or be a hole. Indeed \(m\le t\), and every fixed nonendpoint has offset at least \(m\). The candidate pairs for different \(j\) are disjoint. There can therefore be at most \(q+h\) such missing distances. For each, let \(v_j\) be the cheaper of its two prices. The further necessary inequality
\[
 \sum_j(v_j-k)_+ - h\max_j(v_j-k)_+\le b_k
\]
forgives even the largest surcharge for each allowed hole.

**Intersecting columns.** For candidates below a threshold \(k\), take their column distances outside \(U\) in \([d-63,d]\). Group candidates so the sets in each group intersect pairwise. Order the selected members of one group starting with any of them. Each later member has a reserved copy duplicating a distance of the first. These copies are distinct and available simultaneously over all groups. Hence each such member costs at least another \(e=\min_{d-63\le j\le d}e_j\), in addition to the earlier prices. For \(D_x=k-p_x>0\), replace the group's discount in \(b_k\) by
\[
 \sum_{x\text{ in group}}(D_x-e)_+
 +\max_{x\text{ in group}}\min(D_x,e).
\]
This allows all residual discounts and one exception to paying the extra fee. Singletons retain their full discount. The reduced bound still permits the threshold test and a further long-distance test. The greedy grouping checks intersection against every existing member before accepting a new one.

## Implementation and exhaustive branching

All tests above are necessary conditions. Omitting one at a particular depth, changing its threshold or changing the tangent multiplier does not compromise completeness. The following details connect them to the two sources.

* A side mask stores fixed offset \(u\) at bit \(L-u\). Shifting the left mask by \(L-x\) and the right mask by \(x\) gives exactly the two distance lists for \(x\). The initial masks have bit \(L\) set. In RulerShift the fast recursion starts after symmetry has broken, at \(t\ge26\) and at least nine fixed marks. It keeps side bits 64–191 and distance bits 0–127. All side indices are at least \(\lceil L/2\rceil\) and every new distance is at most \(153-26=127\). The shifts handle word boundaries using the C# convention of taking 64-bit shift counts modulo 64.
* In the fast recursion, \(q\ge2\) and \(j\) skipped offsets require \(2j\le r-q\) before the next occupied offset. This gives at most 51 possible offsets. A bit is an event if either candidate survives or \(d-j\) is absent from \(U\). Process events in increasing \(j\), trying right, both and left as allowed before charging a skip. A nonevent can only be skipped for free. Earlier candidate restrictions remain necessary throughout this sequence of skips. Descendants recompute their own restrictions.
* The RulerShift midpoint rows are indexed by the number of fixed marks. For \(c=\lfloor L/2\rfloor+1\), adding \(t\) finds the partners \(2c-t+2i\) of the tracked midpoints \(c+i\), \(0\le i<32\), by extracting alternating bits of the opposite mask. Their distances are \(c-t+i\). Adding \(L-t\) gives the reflected update. The two ranges are disjoint. Each pair is added at most once when its later endpoint is fixed. Untracked midpoints, including the center of the two simultaneous additions, only weaken the estimate.
* AVX2 expands successive 32-bit words of \(U\) into byte prices, least significant bit first, and writes their mirror by swapping halves and reversing within each half. Byte \(192+x-f\) gives the price for \(|x-f|\) if represented and zero otherwise. The written ranges 33–351 and 65–319 cover all live loads in the two programs respectively. Padded loads fit the 384-byte buffers. Padding is priced at 255 for discounts. A ceiling of 255 can include padding in a count, which only relaxes the test. All distance windows and event indices are limited to actual sites, and the grouping test requires a price strictly below 255. In its 64-distance window a proposed site \(x=t+i\) gives distances \(d-i-u\) to a right mark of offset \(u\), and \(d-(r-1-i)-u\) to a left mark of offset \(u\). These are exactly the two window shifts used for the intersections.
* The two budgets occupy separate 32-bit halves. Each initial budget is at most 20,000,000, all 153 pair charges sum to at most 30,600,000 per angle, all hole charges to at most 3,800,000, and the impossible table entry is 100,000,000. A negative low half sets its sign bit, causing rejection even when it borrows from the high half. Otherwise the high half is exact. The tangent numerator has magnitude below \(1.06\cdot10^9\) using \(|C|,|I|\le18S\). The projection square and ratio product use 64 bits. Raw repeat counts are at most 16. Byte discounts sum in groups of eight to at most 2040 before wider addition. Even 160 byte discounts fit in a signed 32-bit integer.

Consequently, any successful completion has a reflected representative surviving each applicable test. Induction on the choices remaining, including the explicit last-site scan, shows that an exhaustive run would report a witness in its assigned job.

## Partition proof and check

RulerTangent uses its whole-span entry point. RulerShift assigns each path to one of \(P=32\) or \(128\) jobs. A side word through offset \(w\) has bit \(w-u\) set at each occupied offset \(0\le u\le w\). Combine the left word and \(2^{16}\) times the right and apply the deterministic 32-bit `Mix` function. Use the low four hash bits at \(w=8\) and the other bits of \(P-1\) at \(w=12\). The masks are disjoint and their union is \(P-1\). Every path therefore has exactly one owner even if several paths hash to the same part.

Both gates precede the fast recursion. If 17 or 18 fixed marks terminate a path before the second gate, undecided bits are set to zero for assignment. In particular every completion of a last-site scan belongs to that scan's owner. Recomputing the hash from the completed ruler could give a different number.

The [gate test](18-Gates.ps1) calls the source's actual assignment method after adding a test method to the class in memory. It independently encodes normalized strings by ordering the two binary side words, and compares the hashes using 64-bit multiplication and explicit modular reduction. It tests every part at the first gate and every possible remaining part at the second, including early stops. Before numerical pruning there are \(256\cdot257/2=32896\) first prefixes. For a terminal crossing of 15 interior marks at offset \(i+1\le11\), the number is
\[
 \frac{\binom{2i}{13}+3\binom{2i}{14}+\binom i7}{2}\quad(7\le i\le10).
\]
The preceding count must be 13 followed by both marks or 14 followed by any nonempty choice. Reflection fixes the case of seven preceding double choices followed by both. Summing gives 106,325 early stops. At offset 12, at most 14 marks were previously inside the endpoints. All four last choices are allowed, two of them symmetric. This gives
\[
 2\sum_{j=0}^{14}\binom{22}j+\sum_{j=0}^{7}\binom{11}j=7,829,224
\]
further prefixes. The [run](18-gates.log) matched all 7,935,549 assignments at each span 149–152, with 236,369–255,544 prefixes per part at 149 and 58,791–64,172 per part at 150–152.

## Portable evidence and reproduction

Keep the sibling directories **oeis-round4** and **oeis-round5**. The complete older input list consists of these **28 files**, all in oeis-round4. Ranges in filenames are inclusive.

| Inputs | Files | Use |
|---|---:|---|
| `10-Ruler.cs` and `17-Ruler.cs` | 2 | Pinned solvers |
| `10-full.log` | 1 | Only the RulerTangent blocks earn credit |
| `r134-142.log` through `r134-148.log` | 7 | Whole spans 142–148 |
| `fill-0.log` | 1 | All 32 jobs at 149 |
| `shift-0.log` through `shift-4.log` | 5 | All 128 jobs at 150 and 47 at 151 |
| `extended-0.log` through `extended-3.log` | 4 | Other 81 jobs at 151 |
| `late-0.log` through `late-3.log` and `late-31.log` through `late-34.log` | 8 | Earlier 28 jobs at 152 |

The audit needs no files from rounds one through three, timing files, old drivers or separate baseline solver. The interrupted whole-span attempt at 149 contributes nothing. In the shift logs, jobs 95, 91, 37, 18 and 4 at 151 stopped early. The extended jobs restarted these from zero along with the other 76 missing assignments. At 152 the unfinished earlier jobs 24, 25, 30 and 23 earn no credit. The completed parts are **0–22, 26, 31–34**, precisely the prior entries used by [04-Coverage.ps1](04-Coverage.ps1). When combining totals, count these 28 only once.

For this section the new files are this note, [18-Audit.cjs](18-Audit.cjs), [18-Replay.ps1](18-Replay.ps1), [18-Gates.ps1](18-Gates.ps1) and the three small records [18-audit.log](18-audit.log), [18-small.log](18-small.log) and [18-gates.log](18-gates.log). Only the Node script and 28 older inputs are needed for the read-only transcript audit. From oeis-round5 run

~~~powershell
node ./18-Audit.cjs --files
node ./18-Audit.cjs
node ./18-Audit.cjs --replay 134 141 ./18-small.log
pwsh -NoProfile -File ./18-Gates.ps1
~~~

The audit recomputes the initial budgets using exact common denominators. It checks all solver records for \(N=18,K=134\), span and part including the denominator, timestamps, zero-node starts, progress every \(2^{28}\) visits and the designated terminal status. A witness, malformed line or extra record fails the audit. It checks the sorted credit list against the required jobs and a SHA-256 digest of all 331 tuples \([L,p,P,\mathrm{visits}]\), using \((-1,1)\) for a whole span. The [short replay](18-small.log) repeated spans 134–141 and matched each visit count, 5,242,971 in total. The larger searches were audited from saved records.

To repeat the full earlier calculation, use a fresh output name and a fresh x64 PowerShell 7 process on an AVX2 and BMI2 machine. The replay is sequential and can take many CPU hours. It runs only the historical subset at 152. Use identical bounds in both commands to repeat a smaller span range. A stop request, deadline or witness interrupts the replay and requires inspection.

~~~powershell
pwsh -NoProfile -File ./18-Replay.ps1 -First 134 -Last 152 -OutFile ./redo-early.log
node ./18-Audit.cjs --replay 134 152 ./redo-early.log
~~~

For a flat collection, pass `--dir .` before the other Node options and `-SourceDir .` to the PowerShell scripts. Preserve the solver bytes, including line endings, for the digest checks. The final comparison requires each individual visit count and exclusion to agree.
