# Unit distances among 25 points

**Conditional result for [OEIS A186705](https://oeis.org/A186705).** Under the graph enumeration hypotheses below, the maximum number of unit-distance pairs among 25 distinct points in the Euclidean plane is **72**. We give an explicit lower construction. For the upper bound we reconstruct all of three small intermediate lists by counting, rule out the necessary extensions, and use a geometric argument to force one of those extensions.

This is a computational research draft. The crucial external inputs are intermediate counts and coverage from two distributed searches. We did not repeat those searches. Their reported final answers for 23 and 24 points alone would be insufficient. The checker here verifies the additional finite steps of this argument. The result has not been independently refereed.

## Construction

Let \(\omega=(1+i\sqrt3)/2\), \(v=(5+i\sqrt{11})/6\), and
\[
 X=\{0,1,2,\omega,1+\omega\},\qquad P=X+vX .
\]
Since \(v\notin\mathbb Q(\sqrt{-3})\), the 25 sums are distinct. The seven unit pairs of \(X\) give \(2\cdot5\cdot7=70\) by fixing one summand. For each of the two pairs \(p,q\) in \(X\) with distance \(\sqrt3\), the points \(p+vq,q+vp\) are one unit apart because \(|1-v|=1/\sqrt3\). This gives 72. The checker verifies all 300 pair distances by integer arithmetic. This is a product construction in the familiar Moser lattice. The [lower bound has long been known](https://leapsinbounds.org/constants/unit-distance-25/).

## Exact external hypotheses

Write \(u(n)\) for the planar maximum. Always use the **full graph**, with an edge for every pair at distance one. The induced graph of any subset is again full. Assume the following inputs.

1. The maxima through order 21 and the five extremal 21-point graphs in [Alexeev, Mixon and Parshall, Theorem 1 and Table 3](https://arxiv.org/pdf/2412.11914). In particular \(u(21)=57\).
2. The soundness of the [398 forbidden graphs](https://artwaste.land/strata/every-edge-but-one/). None occurs as an ordinary subgraph in a planar unit-distance realization. We use the [machine-readable list](https://github.com/artwasteland/Maths/blob/main/unit-distance-24/research/unit-distance-22/data/forbidden-398.json). Minimality and completeness as a list of obstructions are unnecessary. For the six further patterns with a distinguished nonedge, the checker verifies directly that the missing unit length is forced by rhombus equalities.
3. The following upper counts on distinct isomorphism classes **surviving the specified filters**. The 21-point row comes from [the 23-point aggregate](https://github.com/artwasteland/Maths/blob/main/unit-distance-23/research/unit-distance-23/results/u23/result-inputs/aggregate.json#L2080-L2137). The next two rows come from [the 24-point report, section 4](https://github.com/artwasteland/Maths/blob/main/unit-distance-24/research/unit-distance-24/RESULT-u24.md#4-what-the-run-produced).

| Search target | Order | Edges | Required minimum degree | Retained upper count |
|---|---:|---:|---:|---:|
| 23 points, 65 edges | 21 | 56 | 3 | 159 |
| 24 points, 69 edges | 22 | 59 or 60 | 4 for 59, 3 for 60 | 892 combined |
| 24 points, 69 edges | 23 | 64 | 4 | 31 |

The precise requirement for item 3 is that each count includes every class at that level whose canonical ancestors meet the reach bounds and pass the specified filters. This includes graphs without an actual embedding whenever the filters cannot detect the obstruction. More narrowly, it suffices that the displayed counts bound the number of classes satisfying the stronger membership tests below. This is a claim about **intermediate coverage**. It relies on the external seed generation, parent rule, filters, slice coverage and accounting. It does not follow merely from correctness of the final maxima. See the [enumeration rules](https://github.com/artwasteland/Maths/blob/main/unit-distance-24/research/unit-distance-22/enum/PRUNING.md), [linear certificates](https://github.com/artwasteland/Maths/blob/main/unit-distance-24/research/unit-distance-23/RHOMBUS-SPEC.md) and [run report](https://github.com/artwasteland/Maths/blob/main/unit-distance-24/research/unit-distance-24/RESULT-u24.md). The latter describes sampled replay of augmentation. We did not compare the local graph files to individual worker records.

## Filling the three lists

The following are the local inputs and results. The order-22 list combines the [initial 877](26-Pool.g6) and the [last 15](39-L22.g6). All graph data are in graph6 format.

| Graphs | Number | Minimum-degree distribution | Induced masks checked, summed over inputs |
|---|---:|---|---:|
| [Order 21, 56 edges](39-Core.g6) | 159 | 127 of degree 3, 32 of degree 4 | 67,799 |
| Order 22, 59 or 60 edges | 892 | At 59, 778 of degree 4 and 1 of degree 5. At 60, 84 of degree 3, 28 of degree 4 and 1 of degree 5 | 921,593 |
| [Order 23, 64 edges](39-Full23.g6) | 31 | All of degree 4 | 24,337 |

Here is why the lists suffice.

* Mark a vertex and perform four rounds of color refinement, starting with degree and the mark. At each round give equal colors to identical old colors and multisets of neighbor colors, using a common dictionary. Collect the resulting sorted color multisets over every possible marked vertex. Different results certify nonisomorphism. They distinguish all listed classes within each order.
* At a level \((n,m,k)\) for order, edge count and minimum-degree threshold, deleting a minimum-degree vertex of actual degree \(d\) gives \((n-1,m-d,\max(0,d-1))\). Consider \(k\le d\le\lfloor 2m/n\rfloor\) within the edge caps, taking the smallest inherited threshold at each cell. Start at \((23,65,5)\) or \((24,69,5)\). The checker follows **every** minimum-degree deletion path to order ten on every input, including ties, and verifies all those cells. A full geometric graph at a displayed cell meets the same tests using the caps strictly below that cell. Those caps are used in increasing order of point count in the proof below.
* The checker tests the pattern digests, then tries injective mappings of the forbidden patterns with required edges and, where applicable, a distinguished nonedge. All inputs avoid all patterns. This is inherited by every induced ancestor.
* A unit four-cycle is a rhombus, so opposite vertices have equal diagonal sums. For a triangle \(i,j,k\), coordinates satisfy \(p_i-p_j=\omega^{\pm1}(p_k-p_j)\). Each listed graph has a checked assignment in the Eisenstein integers with distinct positions satisfying these linear relations for one orientation of each triangle. No nonedge vector is a sixth-root-of-unity multiple of an edge vector. The assignment restricts to each ancestor. Along the agreeing orientation branch a certificate deducing a forced collision or such a forced unit nonedge would contradict the assignment. This explains why even nonrealizable inputs consume places. We do **not** require their formal edge lengths to be one at this stage.

A genuine full graph in one of these cells also passes. Its geometric coordinates satisfy all the linear requirements. For a fixed orientation the finitely many forbidden equalities are proper subspaces of the linear solution space if one valid point exists. Over the infinite field \(\mathbb Q(\omega)\) a finite union of such subspaces cannot cover that space. Clearing denominators then gives formal Eisenstein coordinates. Under the count assumptions there is no room for an additional class.

## Extension tests

The [main checker](39-Proof.cjs) constructs every allowed neighbor set of a prescribed size, rejecting only necessary obstructions. Two vertices have at most two common neighbors, and four planar points cannot be mutually equidistant. For a fixed edge \(ij\), two unit four-cycles \(i,j,y,x\) and \(i,j,y',x'\) imply \(p_x-p_{x'}=p_y-p_{y'}\). Adjacency must agree on those two pairs. We apply these local tests to induced partial graphs.

For the final graphs impose the rhombus equations, branch on both triangle orientations, and reject a forced collision or a nonedge vector forced to equal a rotated edge vector. The code eliminates one variable per independent equation over \(\mathbb Q(\omega)\). Coefficients of basis columns are reduced by integer content and asserted to have absolute values at most \(10^6\). Each intermediate integer uses at most six products bounded by \(6\cdot10^{12}\) each, below \(2^{53}\) in total. Substitution of successive powers of \(10^8\) into the basis tests the vector identities with arbitrary precision integers. The digits of any tested difference have absolute value at most \(6\cdot10^6\), so a zero entails a zero in every column by successive reductions modulo the radix.

Where needed, a further exact test imposes unit lengths. For complex parameters \(z_i\), let \(D_i=|z_i|^2\), \(U_{ij}=2\Re(z_i\bar z_j)\), \(V_{ij}=2\sqrt3\Im(z_i\bar z_j)\). Each edge \(\frac12\sum_i(a_i+\mathrm{i}\sqrt3 b_i)z_i\), where \(\mathrm{i}^2=-1\), requires
\[
 \sum_i(a_i^2+3b_i^2)D_i+
 \sum_{i<j}\left[(a_i a_j+3 b_i b_j)U_{ij}+
 (a_i b_j-a_j b_i)V_{ij}\right]=4 .
\]
Integer elimination detects inconsistency. A fixed negative diagonal is impossible, as is a forced violation of \(3U_{ij}^2+V_{ij}^2=12D_iD_j\) when all four entries are determined. Inconclusive cases would survive.

### Establish the caps in order

Averaging one-point deletions gives \((n-2)u(n)\le n u(n-1)\). We can derive the next three upper bounds directly from the lists.

1. Order 22 has at most 62 edges. A graph with 62 must have minimum degree five and deletion leaves 57 edges. For 61 edges the minimum degree is four or five, leaving 57 or 56 respectively. Try every attachment to the five extremal 21-point classes or to the listed 56-edge classes as applicable. Keep only attachments respecting the chosen minimum degree. None survives, so \(u(22)\le60\).
2. Order 23 now has at most 65 edges. At 65 the minimum degree must be five, leaving 60 edges and minimum degree at least four. The combined 892-class list has 29 such classes. No five-neighbor attachment works, so \(u(23)\le64\).
3. Order 24 now has at most 69 edges. At 69 the minimum degree must be five, leaving 64 edges and minimum degree at least four. None of the 31 classes admits the required attachment, so \(u(24)\le68\).

These checks are in [Unit25.cjs](Unit25.cjs). Thus the external final exclusions at 22, 23 and 24 are dispensable under the intermediate assumptions.

### Exclude 73

Order 25 now has at most 73 edges. Suppose it has 73. Every vertex has degree at least five by the order-24 bound. Call degree-five vertices low.

**Two adjacent lows.** Deleting them leaves 23 points and 64 edges of minimum degree at least four, by \(u(22)\le60\). Each low needs four old neighbors and the two sets must jointly cover all old degree-four vertices. Try unordered pairs of distinct masks, since equal masks would violate the common-neighbor bound. From the 31 classes, 16,919 mask pairs give 591 graphs passing the local checks, 23 passing the linear checks and **zero** passing the length checks. Thus the lows are independent.

**A necessary triple.** Apply the [short reduction](Reduction.md), using [the rim argument](Rim.md) at the wheel step. A diamond without a wheel would leave a graph with 21 vertices, 56 edges and minimum degree five, whereas none of the 159 classes has minimum degree five. The rim argument excludes the wheel using the same list. The counting and three-color argument therefore forces a triple whose deletion leaves 22 points, 59 edges and minimum degree at least four. It is a path \(x,y,z\) with degrees \(5,6,5\) or a triangle \(x,y,z\) with degrees \(5,6,6\).

**Restoring the triple.** In that order of names let \(a,b,c\) be the old neighbor sets of \(y,z,x\), respectively. Their sizes are \(4,4,4\) on the path and \(4,4,3\) on the triangle. Every old degree-four vertex must meet \(y\) or \(z\), since meeting only \(x\) would give adjacent lows. On a path, such a vertex missing \(y\) must meet both \(x,z\), so at most one can miss \(y\) as the endpoints already share \(y\). Apply the common-neighbor bounds, also counting common neighbors inside the triple. Order the two interchangeable endpoints on the path or the two degree-six vertices in the triangle. After adding \(y,z\), current degree-five vertices missed by \(x\) must be independent.

Over the 779 classes of size 59 there are 209,448 candidate pairs \(a,b\), 6,308 passing the joint local test, 3,022 completed triples reaching the final local test and 21 passing it. **None passes the linear test.** This contradicts the required triple, completing the conditional proof.

## Reproduction

With recent Node.js, run `node Unit25.cjs` in the directory containing these files. No downloaded dependencies are needed. The [recorded output](Unit25.log) includes class sizes, masks and survivor counts. The [rim check](Rim.cjs) is included in the command. The checker contains data transcribed from AMP and uses the [external pattern data](23-Patterns.cjs). It checks the finite implications of the hypotheses above. A verification of the original distributed runs, including the exact intermediate coverage statement, would address the main remaining external dependency.
