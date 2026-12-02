# A256037 (proved) and A256038 (data corrected) — idempotents in R-classes of the Brauer monoid

## A256037: Alcover's conjecture

**Claim (Alcover, Feb 2019):** T(n,k) = (n+k−1)!!/(2k−1)!! for n+k even.

Dolinka, East et al. (JCTA 131, 2015; arXiv:1408.2021) prove in Theorem 30(i) that the number of idempotents in any R-class of rank r in B_n is a_{nr}, where a_{nn} = 1, a_{n0} = (n−1)!!, and a_{nr} = a_{n−1,r−1} + (n−r)a_{n−2,r}. They give no closed form. The conjectured closed form satisfies the same recursion:

  (n+r−3)!!/(2r−3)!! + (n−r)(n+r−3)!!/(2r−1)!! = (n+r−3)!!·(n+r−1)/(2r−1)!! = (n+r−1)!!/(2r−1)!!,

and it also satisfies both boundary conditions. ∎

**A direct count, independent of the recursion.** Fix the R-class whose top consists of free points 1..k and m = (n−k)/2 cups. An element with bottom pattern β (k free points and m caps) lies in a group H-class exactly when every component of cups ∪ caps that contains a free point is a path from a top-free point to a bottom-free point. Each such H-class contains exactly one idempotent.

Each of the k paths runs through an ordered list of cups, each entered at one of its two ends. The cups not used by any path are closed into cycles by an arbitrary perfect matching. So

  T(n,k) = Σ_j C(m,j) · j! C(j+k−1, k−1) 2^j · (2(m−j)−1)!!.

In e.g.f. form this is (1−2x)^{−k}·(1−2x)^{−1/2} = (1−2x)^{−(k+1/2)}. Hence T(n,k) = 2^m (k+1/2)_m = (2k+2m−1)!!/(2k−1)!!, the same closed form.

## A256038: correction

"Idempotent basis elements" of the Brauer algebra are diagrams with α∘α = α and no floating loops. In the path picture these are exactly the cases in which no cup is left over (j = m). So, for k ≥ 1,

  T(n,k) = m!·C(m+k−1, k−1)·2^m,  m = (n−k)/2,

and T(n,0) = 0 for n > 0.

This formula reproduces rows 0–9 of A256038. Row 10, however, should be

  **0, 0, 1920, 0, 960, 0, 168, 0, 16, 0, 1**.

The entry lists 168 in place of 960 at k = 4, and 195 in place of 168 at k = 6. The value 195 is A256037's T(10,6).

## Verification

- `scripts/top1000/check_a256037.py` checks the closed form against the data, the Dolinka–East recursion and the path sum. It also brute-forces idempotents in an R-class of B_n for n ≤ 6.
- `scripts/top1000/check_a256038.py` brute-forces loop-free idempotents and compares them with the formula for n ≤ 7. It also brute-forces the corrected entries T(10,4) = 960, T(10,6) = 168 and T(10,8) = 16 directly.
