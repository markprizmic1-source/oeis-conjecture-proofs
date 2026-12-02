# A397445: permanent of the n × n Krawtchouk matrix vanishes for n ≡ 2, 3 (mod 4)

**Status:** partial, not counted.

- **Proved here:** the "if" half of the conjecture a(n) = 0 ⟺ n ≡ 2, 3 (mod 4).
- **Still open:** the "only if" half, i.e. that a(n) ≠ 0 for n ≡ 0, 1 (mod 4). It holds in the data for n ≤ 12.

Script: `scripts/top1000/check_a397445_partial.py`.

## Statement

The entry defines M(i, j, n) = C(n−1, i−1)·₂F₁(1−i, 1−j; 1−n; 2) for 1 ≤ i, j ≤ n, and a(n) = perm M(n).

## Proof of the "if" half

**Step 1: generating-function form.**

  M(i, j, n) = [t^{i−1}] (1−t)^{j−1} (1+t)^{n−j}.

The script checks this against the hypergeometric definition with exact rationals for all n ≤ 25. It is also the standard generating-function form of the Krawtchouk polynomials.

**Step 2: a symmetry.** Replacing j by n+1−j and then t by −t gives

  M(i, n+1−j, n) = [t^{i−1}] (1−t)^{n−j} (1+t)^{j−1} = (−1)^{i−1} M(i, j, n).

In matrix form, M·J = D·M, where J reverses the columns and D = diag((−1)^{i−1}).

**Step 3: the permanent.** A permanent does not change under a column permutation, and multiplying row i by d_i multiplies it by d_i. So

  perm M = perm(MJ) = perm(DM) = (−1)^{0+1+⋯+(n−1)} perm M = (−1)^{n(n−1)/2} perm M.

When n ≡ 2, 3 (mod 4), n(n−1)/2 is odd, so perm M = −perm M and hence a(n) = 0. ∎

The script also recomputes the permanents for n ≤ 10 with Ryser's formula and matches them against the OEIS data.
