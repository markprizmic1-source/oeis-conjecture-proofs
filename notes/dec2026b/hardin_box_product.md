# Hardin's product formula for nondecreasing matrices (A140902–A140943)

## Claim

A140901–A140943 count the R × C matrices with entries in 0..n whose rows and columns are nondecreasing, for R ≤ C with 5 ≤ C ≤ 11 (R = 2 occurs only for C = 10, 11). Each entry carries R. H. Hardin's formula (2008), marked "(Empirical)":

> Set p,q,r to n,C,R (in any order) in s=p+q+r-1; a(n) = product {i in 0..r-1} (binomial(s,p+i)*i!/(s-i)^(r-i-1))

That is, H(p, q, r) = Π_{i=0}^{r−1} C(s, p+i)·i!/(s−i)^(r−1−i) with s = p + q + r − 1, and the claim is a(n) = H for all six orders of (n, C, R).

**Prior work.** S. Fried noted in A140901 (2023) that these counts are given by MacMahon's box formula (Stanley, EC2, the section on plane partitions with bounded part size), and that this applies to A140902–A140943 too. open-math-agents has Lean proofs for A140901 and A140934, which include Hardin's formula for those two. We found no proof of the formula for the other 41 entries, nor of the identity below in general.

## Status: PROVED (A140902–A140933, A140935–A140943)

Reversing the order of the entries (x ↦ n − x) turns such a matrix into a plane partition with at most R rows and C columns and parts at most n. So a(n) = B(R, C, n), where MacMahon's formula gives

  B(p, q, r) = Π_{i=1}^{p} Π_{j=1}^{q} Π_{k=1}^{r} (i+j+k−1)/(i+j+k−2) = Π_{i=0}^{r−1} (p+q+i)!·i! / ((p+i)!·(q+i)!).

B is symmetric in p, q, r, by the first form.

**Identity.** For p + q ≥ 1 and r ≥ 1, H(p, q, r) = B(p, q, r).

*Proof.* In H, (s − p − i)! = (q + r − 1 − i)!, so the factorials in the denominators of the binomials give Π_i 1/((p+i)!) and Π_{j=0}^{r−1} 1/(q+j)!. The rest is Π_{i=0}^{r−1} s!/(s−i)^(r−1−i). Now

  Π_{j=0}^{r−1} (s−j)! = (s!)^r / Π_{j=0}^{r−1} s(s−1)⋯(s−j+1) = (s!)^r / Π_{t=0}^{r−2} (s−t)^(r−1−t),

since the factor s − t occurs for the r − 1 − t values j = t+1, …, r−1. This equals Π_{i} s!/(s−i)^(r−1−i), the term i = r − 1 having exponent 0. Finally s − j = p + q + (r − 1 − j), so Π_j (s−j)! = Π_{i=0}^{r−1} (p+q+i)!. Collecting terms, H(p, q, r) = Π_{i=0}^{r−1} (p+q+i)!·i!/((p+i)!·(q+i)!) = B(p, q, r). ∎

Since B is symmetric, H gives a(n) = B(R, C, n) in every order of (n, C, R), as Hardin states.

## Verification

`scripts/dec2026b/hardin_box_product.py` checks the identity and MacMahon's two forms for 1 ≤ p, q, r ≤ 12, and the key step for s < 30. For all 43 entries it checks the data against B(R, C, n), brute-force counts for n ≤ 2, and Hardin's formula in all six orders for n = 1..24.
