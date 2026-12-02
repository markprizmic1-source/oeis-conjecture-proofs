# A285678, A285681, A285682: gap conjectures for {u→2}-transforms of the Fibonacci word

**Bonus item.** These are unranked companion entries.

**Status:** all three proved.

Script: `scripts/top1000/fib_transform_gaps.py`. Results are in `fib_gaps.json`.

## Setting

Let F = A003849 be the Fibonacci word, the fixed point of 0→01, 1→0. Replace the occurrences of u by the letter 2 greedily from left to right, as the warning in A285677 specifies:

- u = 0010 gives A285677;
- u = 1010 gives A285680.

The script regenerates both words and the positions from this definition, and matches them against the OEIS data.

## Results

| A-number | letter | conjectured gap set | exact gap set | verdict |
|---|---|---|---|---|
| A285678 | 0 in A285677 | {2,3,4,5} | {2,3,5} | proved; the gap 4 never occurs |
| A285681 | 0 in A285680 | {1,2} | {1,2} | proved |
| A285682 | 1 in A285680 | {5,7} | {5,7} | proved |

## Finite certificate

**Synchronizing positions.** Call q a synchronizing position of a factor v of F if no occurrence of u in v straddles q, i.e. none starts in [q−|u|+1, q−1]. A greedy left-to-right parse started anywhere before q must arrive exactly at q. So between the first and last synchronizing positions of v, the parse of v equals the true parse of F.

**The factor sets are exact.** The factors of F of a given length W are computed by closing under the W-block substitution. There are exactly W + 1 of them, the Sturmian complexity, which the script checks.

**Step 1: a priori bound.** For W₁ = 80, every trusted stretch of every factor of length W₁ contains the letter t. So consecutive t's in y are less than W₁ letters of F apart.

**Step 2: exact gap set.** Synchronizing positions are at most 10 apart, and at most 10 from either end. So every gap lies inside the trusted stretch of some factor of length W ≥ W₁ + 2·10 + 2|u|. The script uses W = 112 or 118. Gaps near the start of y are read off the true parse directly. The union of the two sources is the exact gap set. ∎

The exact sets agree with the gaps seen in the first 10⁶ letters, excluding the truncated end.

**Related prior work.** Dekking proved the companion gap conjecture for A285679 in 2018.
