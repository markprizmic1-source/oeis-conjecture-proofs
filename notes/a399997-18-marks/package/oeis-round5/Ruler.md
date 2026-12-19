# A399997(18) = 133

**Computer-assisted theorem.** Among all subsets of 18 integers in \(\{0,1,\ldots,153\}\), the maximum number of distinct positive differences is 133. Equivalently, the maximum cardinality of the signed difference set including zero is 267.

This determines the 18-mark term of [A399997](https://oeis.org/A399997). It makes no claim about later terms, priority or external review. See the [illustrated note](output/pdf/A399997-18-marks.pdf) for the short argument and [technical proof](RulerProof.md) for the search details.

## Lower bound

Use the following marks.

~~~text
0 2 7 15 16 19 42 66 72 94 104 115 133 135 140 148 149 152
~~~

Of the 153 unordered pairs, 117 distances occur once, 15 occur twice and 133 occurs six times. In particular \(117+15+1=133\) different distances occur. This short Python check uses only the definition.

~~~python
from itertools import combinations
M = [0,2,7,15,16,19,42,66,72,94,104,115,133,135,140,148,149,152]
assert len(set(M)) == 18 and min(M) >= 0 and max(M) <= 153
assert len({abs(y-x) for x,y in combinations(M,2)}) == 133
~~~

## Upper bound

Translate the ruler to have minimum 0 and maximum \(L\). A score of 134 or more would force \(134\le L\le153\). It allows at most 19 repeated copies among the 153 pair differences, and at most \(L-134\) missing distances. The search enumerates endpoint choices up to reflection and prunes by necessary conditions, including two weighted bounds derived from the squared modulus of an exponential sum. The [proof](RulerProof.md) links the pruning arguments and [implementation review](49-Ruler.md).

| Span | Completed exclusions | Recursion visits |
|---|---:|---:|
| 134 through 148 | 15 of 15 | 22,808,359,878 |
| 149 | 32 of 32 | 8,349,663,577 |
| 150 | 128 of 128 | 20,910,628,010 |
| 151 | 128 of 128 | 48,899,406,151 |
| 152 | 128 of 128 | 83,069,403,210 |
| 153 | 128 of 128 | 107,267,709,186 |
| **Total** | **559 of 559** | **291,305,170,012** |

All jobs excluded a score of at least 134. The count includes 331 earlier exclusions and 228 new ones. Interrupted attempts receive no credit. Visits include repeated prefixes and are a measure of work. The proof of coverage uses job identities and partition rules.

## Checking the archive

Preserve the two sibling folders and work in oeis-round5. For a quick check with Node.js, run the following.

~~~text
node 13-Certificate.cjs
node Witness.cjs
node 18-Audit.cjs
node 38-Coverage.cjs
~~~

Expect the final line to begin with `COMPLETE exclusions=559/559 pending=0`. The [combined audit](ruler-coverage.log) and [two-span audit](ruler-spans-check.log) agree. The [positive and negative controls](49-Check.log) tested forced paths across five engines.

These checks establish agreement of the records. They cannot by themselves verify every rejection made during the underlying computation. The upper bound assumes correct execution and faithful logs, including the earlier logs that lack runtime source hashes. A reviewer can run the full [fresh calculation](FreshSearch.ps1) described in the [technical proof](RulerProof.md), or implement a separate search. The hand-checkable construction requires neither assumption.
