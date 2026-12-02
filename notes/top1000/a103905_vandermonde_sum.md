# A103905 — Bala's formula as a sum of squared Vandermonde determinants

**Status:** corrected. As printed, the formula fails: with the entry's indexing (k ≥ 0, row 1 = 1, 2, 3, …) the sum is 0 whenever k < n, yet T(2,1) = 6. After the shift k → k + n it is true, and that is proved here.

## Statement

T(n,k) = Π_{j=0..k−1} j!(j+2n)!/(j+n)!² is the number of plane partitions in an n × n × k box, i.e. the number of tilings of the ⟨n,k,n⟩ hexagon. Write Δ(x) = Π_{i<j}(x_j − x_i).

**Theorem.** For n ≥ 1 and k ≥ 0,

  T(n,k) = (1/((1!·2!·⋯·(n−1)!)²·n!)) · Σ_{x ∈ {1,…,k+n}ⁿ} Δ(x)².

## Proof

Let S(n,N) = Σ_{x∈[N]ⁿ} Δ(x)², where [N] = {1, …, N}.

**Heine's identity.** For any measure, ∫Δ(x)² dμⁿ = n!·Π_{j<n} h_j, where h_j is the squared norm of the j-th monic orthogonal polynomial. Take μ to be the counting measure on [N]. Its monic orthogonal polynomials are the discrete Chebyshev (Hahn, α = β = 0) polynomials, with

  h_j(N) = (j!)⁴/((2j)!(2j+1)!) · (N+j)!/(N−j−1)!

(and h_j = 0 for j ≥ N). Hence S(n,N) = n!·Π_{j<n} h_j(N), and

  S(n,N+1)/S(n,N) = Π_{j<n} (N+1+j)/(N−j) = (N+n)!(N−n)!/(N!)².

**Base case N = n.** Only the n! permutations of [n] contribute, and each gives Δ² = (Π_{j<n} j!)². So S(n,n) equals n!(Π j!)², and the normalized sum is 1 = T(n,0).

**Induction on k.** With N = k + n, the normalized sum grows by the ratio (k+2n)!·k!/((k+n)!)². MacMahon's product gives the same ratio:

  T(n,k+1)/T(n,k) = Π_{h,j=1..n} (h+j+k)/(h+j+k−1) = Π_{h=1..n} (h+n+k)/(h+k) = (2n+k)!·k!/((n+k)!)².

The two sides therefore agree for all k ≥ 0. ∎

## Verification

`scripts/top1000/check_a103905.py` checks:

* that the entry's product equals MacMahon's PP(n,n,k);
* that the literal statement fails and the shifted one holds, by brute force over all x for n ≤ 4;
* the discrete Chebyshev norm formula, by Gram–Schmidt for N ≤ 11;
* the product identity for n, k ≤ 25.

## References

* G. Szegő, *Orthogonal Polynomials*, §2.1 (Heine's formula).
* R. Koekoek, P. A. Lesky, R. F. Swarttouw, *Hypergeometric Orthogonal Polynomials*, §9.5 (Hahn polynomials).
* P. A. MacMahon, *Combinatory Analysis*, §429.
