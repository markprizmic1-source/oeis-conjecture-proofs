# Bala's half-integer factorial-ratio integrality conjectures: 18 entries proved

**The conjectures.** For many integral factorial ratios a(n), Peter Bala conjectured that a(n/2) is also an integer. Half-integer factorials are defined by the Gamma function, x! = Γ(x+1); for example (1/2)! = √π/2. Some entries state such ratios directly as "only conjecturally integral".

**Proved here** (for every n ≥ 0). Entries marked "(n/2)" also have an n/3 or n/4 conjecture, which is not covered here.

| Entry | Ratio proved integral |
|---|---|
| A295433 / A347856 | (6n)!(n/2)!/((4n)!(3n/2)!n!) |
| A061164 | (10n)!(n/2)!/((5n)!(7n/2)!(2n)!) |
| A295437 (n/2) | (9n)!(n/2)!/((9n/2)!(3n)!(2n)!) |
| A295456 (n/2) | (15n)!(5n/2)!(2n)!/((15n/2)!(6n)!(5n)!n!) |
| A295458 (n/2) | (15n)!(5n/2)!(2n)!/((15n/2)!(5n)!(4n)!(3n)!) |
| A295460 (n/2) | (15n)!(3n/2)!n!/((15n/2)!(5n)!(3n)!(2n)!) |
| A295470 | (10n)!(3n)!(n/2)!/((6n)!(5n)!(3n/2)!n!) |
| A295471 | (10n)!(n/2)!/((5n)!(4n)!(3n/2)!) |
| A295475 | (10n)!(3n/2)!/((5n)!(9n/2)!(2n)!) |
| A295477 (n/2) | (12n)!(n/2)!/((6n)!(4n)!(5n/2)!) |
| A295479 | (12n)!(2n)!(n/2)!/((6n)!(4n)!(7n/2)!n!) |
| A295481 | (12n)!(2n)!(3n/2)!/((6n)!(9n/2)!(4n)!n!) |
| A295454 | (15n)!(9n/2)!(5n/2)!/((9n)!(15n/2)!(5n)!(n/2)!) |
| A295464 | (15n)!(5n/2)!(3n/2)!/((15n/2)!(5n)!(7n/2)!(3n)!) |
| A295465 | (15n)!(5n/2)!(3n/2)!/((15n/2)!(6n)!(5n)!(n/2)!) |
| A295468 | (15n)!(5n/2)!(3n/2)!n!/((15n/2)!(5n)!(4n)!(3n)!(n/2)!) |
| A276100 | (15n)!(n/2)!/((15n/2)!(5n)!(3n)!), which the entry calls "only conjecturally" integral |
| A364173 | (9n)!(2n)!(3n/2)!/((9n/2)!(4n)!(3n)!n!), which the entry calls "only conjecturally" integral |

## Proof method
The scripts are in `scripts/dec2026`: `halfint_factorial.py`, `halfint_uniform_prover.py` and `run_halfint.py`.

**1. Reduce to ordinary factorials.** Split by parity, n = 2k or n = 2k+1. Every half-integer factorial satisfies

  (N/2)! = N!·√π/(2^N·((N−1)/2)!)  for odd N.

So each case becomes a ratio Π((a·k + b)!)^{±1}·2^{e·k+f} with integer a, b. The √π factors cancel; the script checks that the counts match. The conversion was validated against the OEIS data of A347856, A364173 and A276100.

**2. Legendre via a finite automaton.** We have ⌊(ak+b)/p^i⌋ = a⌊k/p^i⌋ + q_i, where q_i = ⌊(a·(k mod p^i) + b)/p^i⌋ and q_{i+1} = ⌊(q_i + a·d_i)/p⌋. Here d_i are the base-p digits of k. The ratio is balanced, so the a⌊k/p^i⌋ parts cancel. Then v_p equals the total weight of a path in a finite automaton whose states are the vectors (q_i). The exact minimum over all k comes from min-plus relaxation. For p = 2 the extra term e·k + f has e ≥ 0, and the finitely many small k are checked directly.

**3. Digit classes.** The transition only changes at the thresholds ⌈(jp − q)/a⌉. So each prime p is processed in time independent of p.

**4. All large primes.** Let M = lcm of the coefficients a, and P₁ = 4A²(A + B + 2), where A and B bound the a's and b's. For p > P₁ the order of the thresholds is fixed. Thresholds with different leading ratios j/a differ by at least p/(aa′), which exceeds the O(A) offsets. Thresholds with equal ratios have fractional parts determined by p mod M. So the automaton, and hence the minimum, depends only on p mod M. Every prime p ≤ P₁ is checked individually. For p > P₁, one prime in each reduced residue class mod M is checked.

**5. Results.** Every minimum is ≥ 0; see `run_halfint_output.txt`. Each line lists, for n even and n odd, (P₁, M, number of residue classes, failures), and every failure list is empty.

**Checks.**
- Negative control: the non-integral ratio (2n)!(n/2)!/((3n/2)!n!) is correctly rejected, because the automaton detects a negative cycle.
- All 18 ratios are integers for n < 150 by exact rational arithmetic.

**Not covered.** The n/3, n/4 and n/5 conjectures (A295437 n/3, A295445, A295456/A295458 n/3, A295460 n/4, A295477 n/4, A276101, A276102, A364172). Denominators other than 2 need a separate Gauss-multiplication reduction.

## Addendum: the A3641xx "only conjecturally integral" entries
Each of these entries says it is "only conjecturally an integer sequence". All are now proved. The table pairs each entry with the identical ratio proved above; A364174 is new and was run separately.

| Entry | Same ratio as |
|---|---|
| A364174 | (9n)!(5n/2)!(3n/2)!/((5n)!(9n/2)!(3n)!(n/2)!). New; run separately: PROVED, with (P₁, M, classes) = (25920, 90, 24) for n even and (37584, 90, 24) for n odd, no failures. |
| A364175 | A295445, the thirds case (see bala_fractional_factorial_ratios_q3.md) |
| A364176 | A295456 n/2 |
| A364177 | A295458 n/2 |
| A364178 | A295470 |
| A364179 | A295471 |
| A364180 | A061164 |
| A364181 | A295475 |
| A364182 | A295477 n/2 |
| A364183 | A295479 |
| A364184 | A295481 |

For every entry, the defining ratio (with Γ constants cancelled) matches the listed OEIS terms exactly.
