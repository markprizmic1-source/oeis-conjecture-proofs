# A285669: −1 < n·r − a(n) < 4 with r = (5+√17)/2 (Kimberling's conjecture)

**Bonus item.** Rank 4860, outside the top 1000.

**Status:** Proved, with room to spare: n·r − a(n) always lies in [−0.17981, 3.10098]. Dekking had proved the "weak form" (the limit of a(n)/n) in the entry.

Script: `scripts/top1000/morphic_discrepancy.py`.

## Proof

a(n) is the position of the n-th 0 in A285668, the fixed point of σ: 0 → 11, 1 → 1101 starting with 1.

The incidence matrix [[0,1],[2,3]] has eigenvalues (3 ± √17)/2, so σ is Pisot with λ = (3 − √17)/2 ≈ −0.5616.

**The functional D.** Put D(w) = |w|/r − |w|₀. The vector (1/r − 1, 1/r) is a left λ-eigenvector, so D(σ(w)) = λ·D(w). If P is the prefix of x ending at the n-th 0, then n·r − a(n) = −r·D(P).

**Extrema over prefixes.** The extrema of D over the prefixes of σ^k(c) that end in 0 satisfy an exact finite recursion. Any long prefix splits into a sum of λ^i·D(u_i) over levels i ≥ K, plus a prefix of σ^K(c) for some letter c. So the extrema over all prefixes lie within

[min_c Mn_K(c) − T, max_c Mx_K(c) + T],

where T = 3·max|D(letter)|·|λ|^K/(1 − |λ|). At K = 300, T is about 10⁻⁷⁶.

**Result.** n·r − a(n) ∈ [−0.1798058984, 3.1009705080] for all n ≥ 1, strictly inside (−1, 4). ∎

Direct computation for n ≤ 10⁶ gives the range −0.17711 to 3.09792.
