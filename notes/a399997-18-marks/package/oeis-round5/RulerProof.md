# A399997 at 18 marks

For a set \(M\) of 18 integers, put \(D(M)=|\{y-x:x,y\in M,\ x<y\}|\). The problem for [A399997](https://oeis.org/A399997) is to maximize \(D\) over marks in \([0,\binom{18}{2}]=[0,153]\). Translation does not change the distances.

## A construction worth 133

Take the following 18 marks.

~~~text
0 2 7 15 16 19 42 66 72 94 104 115 133 135 140 148 149 152
~~~

The first twelve form a set \(S\). Its 132 nonzero ordered differences give each nonzero residue modulo 133 exactly once. One quick verification is to list \(\min(d,133-d)\) for each positive difference \(d\), grouped by left endpoint in increasing order. The entries below use each integer from 1 to 66 exactly once.

~~~text
 2  7 15 16 19 42 66 61 39 29 18
 5 13 14 17 40 64 63 41 31 20
 8  9 12 35 59 65 46 36 25
 1  4 27 51 57 54 44 33
 3 26 50 56 55 45 34
23 47 53 58 48 37
24 30 52 62 60
 6 28 38 49
22 32 43
10 21
11
~~~

Duplicate the first six residues at offset 133. Two distinct unordered residue pairs cannot produce the same positive distance because their circular distances differ. Two duplicated residues with initial separation \(d\) contribute \(d,133-d,133+d\). A duplicated residue and a single one contribute two different distances because 133 is odd. Two single residues contribute one. The only distance internal to a residue is 133. Hence

\[
 D(M)=1+3\binom62+2\cdot6\cdot6+\binom62=133.
\]

Equivalently, 15 distances occur twice and distance 133 occurs six times. The number of extra copies is \(15+5=20\) among the 153 pairs. The [construction checker](13-Certificate.cjs) and [direct count](Witness.cjs) test these facts separately. No large computation is needed for this lower bound.

## How to exclude a higher score

For the upper bound it suffices to search for **at least 134** at every possible span \(L\). The endpoints can be set to 0 and \(L\), so there are only \(L\) possible positive distances. This disposes of \(L<134\). For \(134\le L\le153\), any qualifying set has at most 19 extra copies and at most \(L-134\) missing distances.

The search fixes marks in pairs of positions from the outside in. At offset \(t\) one can occupy either end, both, or neither. Reflection removes one of the two first asymmetric choices. Once both positions have been decided, the distance \(L-t\) can no longer be added by a later decision. This makes it possible to charge missing distances as well as extra copies during the search.

The most useful additional bound follows by expanding a square. For any real \(\theta\), write \(Z=\sum_{x\in M} e^{i\theta(x-L/2)}\). Then

\[
\sum_{x<y\in M}\big(1-\cos(\theta(y-x))\big)+\tfrac12|Z|^2=162 .
\]

An extra copy of distance \(d\) costs \(1-\cos(\theta d)\). A missing distance costs \(1+\cos(\theta d)\) after allowing two units for each of the \(L-134\) possible omissions. Both costs are nonnegative. At two frequencies the solver uses integer lower bounds on these costs. The admissible completions must fit both budgets.

The detailed correctness argument is split into four steps. These documents describe the mathematical tests, integer rounding and implementation limits.

1. [Endpoint search, Fourier bounds, reflection and the partition gates](18-Ruler.md) cover the two original engines. The partition index depends on the outer choices. Its two gates determine disjoint groups of bits. The early terminal convention assigns all continuations examined together to the same job.
2. [Packing the remaining choices](01-Ruler.md) bounds how many low-cost marks can be selected together, accounting for shared distances.
3. [Signed tangents and conditional packing](16-Ruler.md) allow a negative real multiplier and test a proposed next mark.
4. [A bound on insertions introducing at most one repeat](23-Ruler.md) adds a necessary compatibility test. [Independent checks](26-Ruler.md) cover that test and the packed price calculation.

The later solvers agree about the two partition gates. Thus different solvers may handle different jobs at the same span without creating gaps. In fact a qualifying ruler must reach both gates before a terminal scan. If 17 marks were already fixed in the first and last 13 sites, their distances would lie in 1 through 12 or in the 25 consecutive values ending at the span. The last mark would add at most 17 values, giving at most 54 in total. The [final review](49-Ruler.md) also checks the integer arithmetic. Visit counts describe the work, while coverage of the assigned jobs gives the exclusion.

| Span | Jobs required | Role |
|---|---:|---|
| 134–148 | 15 | One job per span |
| 149 | 32 | First split span |
| 150–151 | 256 | 128 parts each |
| 152 | 128 | 28 historical and 100 additional parts |
| 153 | 128 | Final span |

The first 431 jobs through span 152 exclude a score of at least 134 in 184,037,460,826 visits. The 128 jobs at span 153 exclude the same score in 107,267,709,186 more visits. The [combined checker output](ruler-coverage.log) verifies **559 completed exclusions in 559 jobs**, with 291,305,170,012 visits in total. All spans on 154 consecutive sites are covered. In conjunction with the construction, this gives the computer-assisted result **A399997(18) = 133**.

## What the evidence verifies

The [combined audit](38-Coverage.cjs) checks the solver hashes, assignment rules, timestamps, visit counters, completed jobs and absence of gaps or duplicates. The [audit notes](38-Ruler.md) describe a snapshot during the calculation. The [historical audit](18-Audit.cjs) and [two-span audit](SpansCheck.ps1) provide a second accounting of the same search evidence. The 28 historical jobs at span 152 appear in both and are counted once.

A transcript check cannot establish that every instruction was executed correctly. The upper bound relies on the proofs of the pruning rules, the implementations and the integrity of the recorded runs. The replay driver can recompute the search independently of all saved logs with a single solver. A [fresh run](fresh-through149.log) repeats spans 134 through 149 using the Graph engine in 47 jobs and 8,743,472,986 visits. This changes the engine relative to the historical runs and shares mathematical pruning rules with them.

Run these quick checks with Node.js from the oeis-round5 directory. The unsuffixed combined audit requires all 559 jobs and exits with code 2 on incomplete coverage.

~~~text
node 13-Certificate.cjs
node Witness.cjs
node 18-Audit.cjs
node FreshCheck.cjs --range 134 141 fresh-small.log
node FreshCheck.cjs --range 134 149 fresh-through149.log
node 38-Coverage.cjs
~~~

The tested environment is Windows x64, PowerShell 7.7.0, .NET 11.0.0 and Node.js 24.24.0. A new full computation requires AVX2 and x64 BMI2. Engines 16 and 23 also need a runtime exposing the Gfni API even when the processor takes the fallback path. Choose an unused name for the output in a fresh PowerShell process. The commands below can require many CPU hours. To split the work, select a span by setting both First and Last to it and divide its zero-based part range using PartFrom and PartTo, inclusive. Pass all fresh output filenames to the second command.

~~~powershell
pwsh -NoProfile -File ./FreshSearch.ps1 -Engine Graph -OutFile ./independent.log
node FreshCheck.cjs independent.log
~~~
