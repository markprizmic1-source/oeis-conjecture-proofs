# A399997 · Two Fourier bounds and a test for unreachable distances

An 18-mark integer ruler attaining **134 distinct positive distances must have span at least 142**. Smaller spans than 134 are immediate by counting. The [complete log](10-full.log) records exclusions at each span from 134 through 141, using both [RulerParts](../oeis-round2/RulerParts.cs) and its [modified version](10-Ruler.cs). These programs share code. The result is subject to implementation error. **No exclusion at 134 for spans 142 through 153 follows from these runs.**

The new search checks two frequencies in one scan of the repeated distances. It also prices a future mark by its effect on the Fourier sum and tests which long distances are still achievable. For span 153 the speed gain varied widely with the endpoint pattern.

## Two budgets

Use the [second-round endpoint search](../oeis-round2/Finite.md). At level \(t\), the fixed marks \(F\) include \(0,L\) and all \(q=18-|F|\) further marks lie in \([t,L-t]\). Let \(U\) be the distances in \(F\), let \(h\) count remaining holes out of \(L-K\), and put \(d=L-t\). A hole is a missing positive distance in \([1,L]\). The algorithm charges a missing distance as soon as all further pairs are shorter.

Set \(S=10^5\). Use \(\theta L=4.62\) and \(4.92\) separately. For each frequency the integer weights \(w_j=\lfloor S(1-P_{20}(\theta j))\rfloor\), with \(P_{20}\) the degree-20 Taylor polynomial for cosine, are at most \(S(1-\cos(\theta j))\) by the alternating tail. The code checks their range. For the final marks \(M\), write \(Z=\sum_{x\in M}e^{i\theta(x-L/2)}\). The bound
\[
 \sum_{x<y\in M} w_{y-x}+\tfrac S2 |Z|^2\le SN^2/2
\]
gives the initial budget \(SN^2/2+2S(L-K)-\sum_{j=1}^L w_j\). Charge \(w_j\) per repeat after the first copy and \(2S-w_j\) per hole. Each unused hole allowance costs \(2S\). Subtract the sum of the \(h\) cheapest remaining charges among \(1,\ldots,d\), even allowing already attained distances to serve as holes. Denote the two residuals by \(A_1,A_2\). Each bounds the future repeat cost for that frequency plus its squared Fourier term.

In the code, both integer prices occupy one 64-bit word. Each price and budget is in its own 32-bit half, the first frequency in the low half. Table entries for the cheapest holes use independent minima. A subtraction is valid only if **both sign bits are clear**. A borrow from the low half sets its sign bit and rejects the branch. The in-range low half never borrows. For \(N\le18,L\le153,L-K<32\) even the sum of 153 pair charges is at most \(30{,}600{,}000\) per frequency, and the infeasibility sentinel is \(10^8\). Each residual fits in a signed 32-bit half.

For the original price filter, the first-angle allowance after its projection bound can be further capped at
\[
 \left\lfloor A_2 R_d/256\right\rfloor,\qquad
 R_d=\max_{1\le j\le d}\left\lceil 256w^{(1)}_j/w^{(2)}_j\right\rceil .
\]
Every future pair has distance at most \(d\), so the comparison holds term by term. The second weights are strictly positive in the code. No projection is subtracted from this second allowance.

## A joint price for collisions and the Fourier sum

Take the first angle. For a candidate \(x\), let \(c(x)\) sum its first-angle weights for pairs to \(F\) at distances already in \(U\). Every such pair is a repeat. Put \(z(x)=e^{i\theta(x-L/2)}\) and \(Z_F=\sum_{x\in F}z(x)\). For **any** complex \(v\), expanding \(|Z-v|^2\ge0\) shows that the actual completion \(X=M\setminus F\) must satisfy
\[
 \sum_{x\in X}\left(c(x)/S+\operatorname{Re}(\bar v z(x))\right)
 \le A_1/S+\tfrac12|v|^2-\operatorname{Re}(\bar v Z_F).
\]
This couples two costs that may be minimized at very different candidate positions. It uses the full \(A_1\) before any projection charge. The previous filter continues to apply independently.

The code picks \(v=(a+ib)/2\) from a small table. It increases \(a\) when the least possible real sum is positive, and gives \(b\) the sign of the fixed imaginary sum. The choice affects strength only. The following details allow integer verification.

* Centered sines and cosines are computed at scale \(S\) using the degree-19 and degree-20 Taylor polynomials on arguments of absolute value at most 2.31. Each error including rounding is below two scaled units, since both next-term bounds times \(S\) are below one.
* Multiply the inequality by 32 and add \(16(a+|b|)\) per selected mark on both sides so that vector prices are nonnegative. To cover all rounding errors, increase the right side by \(32N(a+|b|)/S\). For candidate price entries round down and saturate at 255. The old vector prices include four extra units per repeat, which are subtracted using the raw counts. Any earlier saturation can only lower the resulting price.
* If these prices are \(p_x\) and the integer upper budget is \(B\), each threshold \(k\) gives \(b_k=B-qk+\sum_x(k-p_x)_+\ge0\), and any selected \(x\) has \(p_x\le k+b_k\). Indeed, the total positive excess above \(k\) on the chosen positions cannot exceed \(b_k\). Two such thresholds give another mask of eligible positions.

## Reachability of the long distances

Let \(W=L-2t\), \(p=\min(t,W+1,63)\), and \(D=L-t-p+1\). All \(p\) distances from \(D\) to \(L-t\) are greater than \(W\), so no pair of future marks can achieve them. For a candidate mask \(G\) containing every possible future mark, put bit \(i\) of \(r\) equal to \(1_{D+i\in G}\) and bit \(i\) of \(l\) equal to \(1_{L-D-i\in G}\), for \(0\le i<p\). The latter uses one bit reversal.

Start with the \(p\) bits for distances outside \(U\), indexed by distance minus \(D\). For every fixed left mark \(j<p\) clear the bits in \(r\) shifted right by \(j\). For every fixed right mark \(L-j\) with \(j<p\) clear the bits in \(l\) shifted right by \(j\). These are exactly all ways a fixed and an eligible mark can supply one of the tested distances. Larger offsets cannot contribute. Reject if more than \(h\) bits remain. This catches gaps between reachable distances even when both extreme candidates pass the price filter.

## Checks and timing

The [witness check](10-Check.ps1) forces the search to follow independently counted mark sets, running the price filter at every eligible depth. It passed **39** span-153 cases, including a [130-distance example](07-Ruler.md), and **180** smaller cases over **3,460** filter calls. It also matched direct counting on **5,000** random tail masks.

At \(K=134,L=153\), [three partial runs](10-dual.log) and [one balanced example](10-balanced.log) used the same stopping frontier for each pair of solvers. The marker is the base-four code of the endpoint decisions at depths 1 through 22, or 1 through 30 for the balanced run. The first search records the next marker after a visit threshold, and the second stops upon reaching or passing it. These INCOMPLETE logs test speed only. Times are process CPU seconds measured in short, single-threaded searches on a shared machine.

| Region | Original visits | New visits | Original CPU s | New CPU s |
|---|---:|---:|---:|---:|
| Part 0, early | 2,500,014 | 514,117 | 1.750 | 0.500 |
| Part 6, early | 2,546,895 | 505,221 | 1.750 | 0.469 |
| Part 15, early | 2,500,275 | 1,158,840 | 1.500 | 1.047 |
| Part 6, balanced | 1,500,503 | 1,029,894 | 0.828 | 0.813 |
| Entire span 141 | 4,365,671 | 4,052,207 | 2.719 | 3.188 |

Early depth-first regions favor long gaps at the ends. The extra angle penalizes missing long distances particularly strongly there. The balanced pattern fixes four marks on each side through depth 17. For short spans the extra work per node can outweigh the savings. These runs do not predict the total cost at 153.

Run each command in this directory with PowerShell 7 on an AVX2 machine. Use fresh log paths. The first command checks both full solvers at spans 134 through 141. The last two reproduce the timing regions.

~~~powershell
pwsh -NoProfile -File ./10-Bench.ps1 -Max 141 -Cap 8000000 -Out 10-full-replay.log
pwsh -NoProfile -File ./10-Check.ps1
pwsh -NoProfile -File ./10-Prefix.ps1 -Out 10-dual-replay.log
pwsh -NoProfile -File ./10-Prefix.ps1 -Threshold 1500000 -Pattern 12030000002000100 -Parts 6 -Out 10-balanced-replay.log
~~~

For a production call load [10-Ruler.cs](10-Ruler.cs) via Add-Type with /optimize+ and use RulerTangent.Search with the same arguments as RulerParts.Search. RulerTangent.Piece uses \(N=18,K=134,L=153\) and the [second-round part codes](../oeis-round2/Finite.md).
