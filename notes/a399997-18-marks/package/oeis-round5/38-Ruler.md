# A399997 · Combined coverage at 18 marks and target 134

**The computer-assisted maximum through span 152 is 133 distinct positive distances.** The audit covers all 431 required jobs for spans 134–152. Extending the same upper bound to all 154 sites requires all 128 exclusions at span 153. At this checkpoint 15 were verified and 113 remained.

The lower bound has a short certificate. Sort the example in [positive23-RulerFocus.log](positive23-RulerFocus.log) to obtain

~~~
0 3 4 12 17 19 37 48 58 80 86 110 133 136 137 145 150 152
~~~

[38-Coverage.cjs](38-Coverage.cjs) directly forms the 153 pair differences and checks that exactly 133 distinct positive values occur. The 19 missing values in 1–152 are 60, 71, 81, 84, 90, 95, 101, 103, 105, 109, 111, 112, 122, 123, 127, 139, 143, 144 and 151. The checker embeds the marks so it needs no positive-control file.

For the upper bound, translate the minimum to 0 and let the maximum be \(L\). Fewer than 134 positive distances are available if \(L<134\). The remaining search for **at least 134** uses 15 whole spans through 148, 32 parts at 149 and 128 at each of 150–153. This gives 559 required job identities. A completed exclusion covers an entire assigned search. A partially searched job contributes zero.

## Fixed checkpoint

At **2026-12-18 11:32:06.8253220 UTC**, worker 23 recorded completion of part 12 at span 153. The verified parts there were 0–14, leaving 15–127 unverified. The checker reads the current records each time. The table deliberately fixes this earlier checkpoint so the figures can be compared as production continues.

| Span | Credited solver and parts | Jobs | Visits | Progress records |
|---|---|---:|---:|---:|
| 134–148 | 10, whole spans | 15 | 22,808,359,878 | 82 |
| 149 | 17, 0–31 | 32 | 8,349,663,577 | 11 |
| 150 | 17, 0–127 | 128 | 20,910,628,010 | 0 |
| 151 | 17, 0–127 | 128 | 48,899,406,151 | 127 |
| 152 | 17, earlier 0–22, 26, 31–34 | 28 | 24,543,619,486 | 73 |
| 152 | 17, 23–25, 27–30, 35–39 | 12 | 10,441,549,564 | 33 |
| 152 | 01, 40–73 and 78–84 | 41 | 28,168,600,119 | 85 |
| 152 | 16, 74–77 | 4 | 2,113,426,709 | 6 |
| 152 | 23, 85–127 | 43 | 17,802,207,332 | 44 |
| **134–152** | **All required jobs** | **431** | **184,037,460,826** | **461** |
| 153 | 01, 0–1 | 2 | 2,575,065,274 | 9 |
| 153 | 23, 2–14 | 13 | 10,633,897,074 | 34 |
| **134–153** | **Partial** | **446/559** | **197,246,423,174** | **504** |

For the overlapping spans, [SpansCheck.ps1](SpansCheck.ps1) independently reported 128/128 with 83,069,403,210 visits at 152 and 15/128 with 13,208,962,348 visits at 153, with the same source counts and missing parts. The first 331 credits also match [18-Audit.cjs](18-Audit.cjs), including 28 at span 152. These comparisons use the same saved evidence. Only the 100 new exclusions at 152 are added to the earlier 331.

## What the audit checks

* **History.** The Node checker reconstructs the file schedule without invoking either other audit. Only the RulerTangent blocks in the two-engine log earn credit. Five interrupted jobs at 151 were repeated among 81 extended jobs. Four interrupted jobs at 152 were repeated in round five. The sorted list of historical \([L,p,P,\mathrm{visits}]\) must hash to the reference in 18-Audit. A whole span uses \((p,P)=(-1,1)\).
* **Identity.** Each production filename must give a canonical part number 0–127. Every solver row must repeat the exact \(N,K,L,p/P\), beginning with a zero-visit start. Timestamps are ordered in UTC at seven decimal places. A witness, FOUND, extra terminal, duplicate credit or malformed record fails the audit, including in partial mode.
* **Counters.** Each credited transcript with \(v\) visits has exactly \(\lfloor v/2^{28}\rfloor\) progress rows, one at every positive multiple of \(2^{28}\) through \(v\). A stop poll occurs every \(2^{18}\) visits, before writing progress. An INCOMPLETE end must be a poll strictly after the last progress and at or before the next scheduled progress. Only 134 and 135 admit zero-visit exclusions. Recomputing the two initial balances with exact integer Horner evaluation of the degree-20 cosine polynomial gives \((-142318,95583)\) and \((-63873,175690)\). A negative coordinate suffices for rejection before recursion.
* **Production.** The checker verifies SHA-256 over the actual bytes of all five reviewed solver files. The round-five start records must give a permitted source path and its digest. Each credited solver transcript fits between a matching worker start and EXCLUDED end. The worker number in each timing row must match the filename. Each worker can have only one outstanding job. An older attempt with a terminal exclusion precludes a second assignment. Earlier interrupted starts at 152/78–82 and 153/1 contribute no credit. Their six optional pause logs were checked against the earlier starts and the subsequent restarts.
* **Integrity.** Alongside the historical digest, the checker pins the 100 new jobs at 152 and the first 15 jobs at 153 once each group is present. It prints a further SHA-256 of the compact JSON array of all credited \([L,p,P,\mathrm{visits},\mathrm{sourceFilename},\mathrm{worker}]\) tuples in numerical order by \(L,p\), using worker 0 for round four. The 446-credit digest is **1488717d5a56dc9d7abb473d03f82b699981c85b2cdfaf1f2accc9860dbc6d72**. Later credits change this digest.

## Independent check of partition coverage

For spans 149–153 the checker also reruns the outer decisions through the second partition test in plain JavaScript. The four partitioned solvers have byte-matched mask, assignment and outer branching sections after line-ending normalization. Both gates precede the fast recursion, which needs an offset of at least 26. The replay stores actual marks and recounts the pairs directly at each candidate prefix.

After decisions through offset \(w\), distances \(L-w,\ldots,L\) are settled. Any unset mark is at least \(w+1\) from either endpoint, so it cannot create such a distance. The replay counts missing settled distances, all repeated copies and both weighted charges. It obtains the cheapest remaining hole charges and extremal centered cosine sums by sorting. It also tests parity when the outer solvers do. The [historical derivation](18-Ruler.md) gives the weight and parity inequalities. Candidates beyond the repeat, hole or gross weight allowance are rejected before the child's visit is counted.

Until a single side is taken, reflection identifies the two one-sided choices. The replay retains right only, together with neither and both. Thereafter it tries all four. At width \(w=8,12\), encode the two occupancy words with bit \(w-u\) for offset \(u\), including the endpoints. Hash the left word plus \(2^{16}\) times the right word with the common 32-bit Mix. Use mask 15 at width 8 and \(P-16\) at width 12. The two masks are disjoint and their union is \(P-1\), so every surviving branch has exactly one part. Reaching 17 or 18 marks early assigns the whole terminal calculation with zero padding at undecided offsets.

Each nonterminal visit before the first gate occurs in all parts. Between gates it occurs in all parts with the specified low four bits. A visit reaching the second gate or an earlier terminal belongs to one part. Summing these three contributions gives a separate lower bound on visits for each exclusion. Every credited job passes. The last two rows also match the counts and ranges from [04-review.log](04-review.log).

| Span | Prefixes assigned | Per part | Required visits through assignment, all parts |
|---|---:|---:|---:|
| 149 | 339,833 | 9,723–11,595 | 1,097,085 |
| 150 | 392,218 | 2,724–3,432 | 3,700,042 |
| 151 | 435,604 | 3,078–3,800 | 3,941,308 |
| 152 | 472,966 | 3,315–4,117 | 4,133,438 |
| 153 | 502,561 | 3,524–4,344 | 4,269,177 |

The prefix replay stops at assignment. The exclusion still relies on correct execution of the remaining search and on authentic transcripts. See [18](18-Ruler.md), [01](01-Ruler.md), [04](04-Ruler.md), [16](16-Ruler.md) and [23](23-Ruler.md) for solver arguments and tests. The older logs lack run-time source hashes. Even in round five the worker records report the source, and cannot establish what machine code actually ran. Counts and digests detect many transcription errors but do not prove exhaustive execution.

## Portable use

Use Node.js 18 or later with built-in modules. From oeis-round5 run

~~~sh
node 38-Coverage.cjs --partial
node 38-Coverage.cjs --partial --jobs
node 38-Coverage.cjs
~~~

The last command exits **0** on complete coverage, **2** on a consistent partial set and **1** on an audit error. The partial switch allows exit 0 for a consistent partial set and still prints PARTIAL. The jobs switch prints each credited job, engine, worker, visits and progress count. For a fixed archive, add `--expect SHA256` with its previously recorded credit digest. Read a stable copy when possible. A worker may still be appending to a live file.

The minimal input layout uses sibling directories.

* **oeis-round4** contains exactly the 28 inputs listed by `node 18-Audit.cjs --files`. These are 10-Ruler.cs, 17-Ruler.cs, 10-full.log, r134-142.log through r134-148.log, fill-0.log, shift-0.log through shift-4.log, extended-0.log through extended-3.log and late logs 0–3 and 31–34.
* **oeis-round5** contains 38-Coverage.cjs, 01-Fast.cs, 16-01-Fast.cs, 23-01-Fast.cs, the `r134-152-*.log` and `r134-153-*.log` production files and `spans-*.time` worker records. The checker also inspects `pause1-r134-*.log` and similarly numbered archives if present. Preserve source bytes including line endings.

For a flat archive in the working directory use `node 38-Coverage.cjs --dir . --round5 . --partial`. Neither PowerShell nor 18-Audit is needed to run the combined audit. I tested a flat in-memory archive restricted to those inputs, including a digest comparison, and checked failure cases with altered sources, identities, witnesses, counters, duplicate completions and timing records. Simulated stop and completion records tested the exit paths only. No simulated job enters the figures above.
