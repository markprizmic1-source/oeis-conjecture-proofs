# A245621: the closed form follows from "7k³ − 9k² + 5k − 1 is never a cube"

**Status:** partial, not counted.

- **Proved here:** the conjecture a(2n+1) = n³, a(2n) = 7n³ − 9n² + 5n − 1 is *equivalent* to the statement that 7k³ − 9k² + 5k − 1 is not a perfect cube for any k ≥ 1.
- **Checked:** that statement holds for all k ≤ 10⁸.
- **Consequences:** Barker's recurrence and empirical g.f. follow from the closed form.

Script: `scripts/top1000/check_a245621_partial.py`. It simulates the greedy rule to n = 4000 and runs a cubic-residue sieve to k = 10⁸ with exact cube-root checks on the survivors.

## Reduction

Let S(m) be the sum of the first m terms. The closed form is equivalent to S(2n) = 2n⁴ and S(2n+1) = (2n+1)n³; in particular every prefix average is n³. Assume this holds up to step m − 1. The greedy rule picks the least unused x ≥ 0 with x = m·c³ − S(m−1) for some integer c.

**Even step m = 2n.** Here S(2n−1) = (2n−1)(n−1)³.

- The smallest admissible c is n − 1. It gives x = (n−1)³, which is already a(2n−1).
- The next value, c = n, gives x = 7n³ − 9n² + 5n − 1.

That value is unused: the earlier even-indexed terms are smaller, because the expression increases in n. It also exceeds every earlier cube k³ (k ≤ n−1), since it minus (n−1)³ equals 2n(3n² − 3n + 1) > 0. So a(2n) = 7n³ − 9n² + 5n − 1.

**Odd step m = 2n+1.** Here S(2n) = 2n⁴, and the smallest admissible c is n, because (n−1)³ < 2n⁴/(2n+1) ≤ n³. That gives x = n³.

This value is unused unless n³ = 7k³ − 9k² + 5k − 1 for some k ≤ n. If no such coincidence ever happens, the induction goes through. If one does happen, a(2n+1) ≠ n³ and the pattern breaks.

So the conjecture holds **iff** 7k³ − 9k² + 5k − 1 is never a cube for k ≥ 1. Note that k = 0 gives −1 = (−1)³.

## Why this is not finished

Setting u = 7k − 3 turns the equation into 49n³ = u³ + 8u + 2. That is a genus-1 curve with the rational point (k, n) = (0, −1), so it has finitely many integral points (Siegel). Determining them needs an elliptic-curve integral-point computation (Magma or Sage), which was not available here.
