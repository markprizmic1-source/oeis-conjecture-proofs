# A138155 — Bala's conjectural g.f.: proved

**Status:** proved, by a direct decomposition of paths with nondecreasing peaks.
**Check:** `scripts/top1000/check_a138155.py` (brute force over all Dyck paths up to semilength 12, against the g.f. term by term).

## Claim (P. Bala, Mar 31 2017)

    Sum_{n,k} T(n,k) t^k x^n = Sum_{h>=1} (t x(1-x))^h / Prod_{i=2..h+1} (1 - 2x + x^i).

Here T(n,k) counts Dyck paths of semilength n with nondecreasing peak heights whose last peak has height k.

## Proof

Let the peak heights be h_1 <= h_2 <= ... <= h_m = h, and the valleys between them be v_1, ..., v_{m-1}. Then the path is

    U^(h_1) D^(h_1 - v_1) U^(h_2 - v_1) D^(h_2 - v_2) ... U^(h_m - v_{m-1}) D^(h_m),

with 0 <= v_j <= h_j - 1. Every such choice gives a valid path whose peaks are exactly h_1, ..., h_m, and conversely each path arises once.

Put d_j = h_j - v_j ∈ [1, h_j]. The semilength is

    h_1 + Sum_j (h_{j+1} - v_j) = h + Sum_{j<m} d_j.

The first m - 1 peak heights form an arbitrary multiset of values in {1, ..., h}, and each peak of height k contributes Sum_{d=1..k} x^d = x(1 - x^k)/(1 - x). So the g.f. of paths whose last peak has height h is

    x^h Prod_{k=1..h} 1/(1 - x(1 - x^k)/(1 - x)) = x^h (1-x)^h / Prod_{k=1..h} (1 - 2x + x^(k+1)).

This is the h-th term of Bala's sum. Summing over h with weight t^h proves the claim. QED.

## Remark

Setting t = 1 gives the row sums A048285 as Sum_h (x(1-x))^h / Prod_{i=2..h+1} (1 - 2x + x^i). This is consistent with the alternating-sum g.f. already in the entry.
