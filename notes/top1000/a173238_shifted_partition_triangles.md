# A173238: Adamson's conjectures on the shifted partition triangles

**Bonus item.** Rank 2811, outside the top 1000.

**Sequence.** A173238 is the lower triangular array T(2) whose column j is A000041 shifted down 2j places. More generally, let T(k) have entries p(i − kj). In other words, T(k) is the Riordan array (P(x), x^k), where P(x) = Π_m 1/(1 − x^m).

**Conjectures (G. W. Adamson, in the entry).**
1. The row sums of T(k) count the parts equal to k in all partitions; for k = 2 this is A024786.
2. lim_{N→∞} T(k)^N, i.e. its first column, is the Euler transform of the k-th ruler function n ↦ v_k(n) + 1. For k = 2 this is A092119, the Euler transform of A001511. (Our local copy truncates the second statement; this is its evident completion, matching the entry's own k = 2 example.)

**Status.** **Proved** (both).

## Proof

**Conjecture 1.** Row n of T(k) sums to Σ_{j≥0} p(n − kj). The partitions of m = n + k with at least j parts equal to k correspond bijectively to the partitions of m − jk: remove j copies of k. So

(number of parts equal to k over all partitions of m) = Σ_{j≥1} #{partitions with ≥ j parts k} = Σ_{j≥1} p(m − jk),

which is the row sum with m = n + k.

**Conjecture 2.** Riordan arrays multiply by (g, f)·(h, ℓ) = (g·h(f), ℓ(f)). Hence

T(k)^N = (Π_{i<N} P(x^{k^i}), x^{k^N}).

As N → ∞, the first column converges x-adically to

Π_{i≥0} P(x^{k^i}) = Π_m Π_{i≥0} (1 − x^{m·k^i})^{−1} = Π_n (1 − x^n)^{−(v_k(n)+1)},

because n = m·k^i has exactly v_k(n) + 1 such representations. This is the Euler transform of the k-th ruler function. ∎

## Check

`scripts/top1000/check_a173238.py` checks the following:
- the entry's data;
- Conjecture 1 for k = 2, 3, 4 and n < 30, by brute-force partition counts;
- Conjecture 2 for k = 2, 3, 4, comparing powers of T(k) with the Euler transform to 60 terms.

## Suggested OEIS edit

Replace "Conjectures:" by statements. T(k) is the Riordan array (P(x), x^k); row sums are Sum_j p(n-kj); lim T(k)^N has first column Prod_i P(x^(k^i)), the Euler transform of v_k(n)+1.
