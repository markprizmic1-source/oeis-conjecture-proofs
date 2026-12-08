# Four bitwise observations: A222423, A048735, A286098, A286099

Each entry records an observation ("appears to be", "seems to be") with no proof on the page, and we found none elsewhere. All four are true. `scripts/dec2026b/short_results_dec8i.py` checks them.

## A222423: Σ_{k≤n} (n AND k)

**Claim (Mathar, 2013).** The incomplete sum Σ_{k=0}^{n−1} (n AND k) = a(n) − n equals 3·A213673(n). Here A213673(n) = (n² − A000695(n))/4, and A000695(n) moves bit i of n to bit 2i.

**Proof.** Let B be the set of positions of the 1's of n.

1. Only bits i ∈ B of n AND k can be 1.
2. For i ∈ B, the number of k ∈ [0, n) whose bit i is 1 is ⌊n/2^(i+1)⌋·2^i + (n mod 2^i). These are the complete blocks of length 2^(i+1), plus the k ≥ ⌊n/2^(i+1)⌋·2^(i+1) + 2^i below n.
3. Here ⌊n/2^(i+1)⌋·2^i = Σ_{j∈B, j>i} 2^(j−1) and n mod 2^i = Σ_{j∈B, j<i} 2^j.
4. Hence

   Σ_{k<n} (n AND k) = Σ_{i∈B} 2^i·(Σ_{j>i} 2^(j−1) + Σ_{j<i} 2^j) = (1/2 + 1)·Σ_{i<j in B} 2^(i+j).
5. On the other side, n² = Σ_{i∈B} 4^i + 2·Σ_{i<j} 2^(i+j) and A000695(n) = Σ_{i∈B} 4^i. So 3(n² − A000695(n))/4 = (3/2)·Σ_{i<j} 2^(i+j).

The two sides agree. ∎

## A048735: n AND ⌊n/2⌋

**Claim (Burns, 2017).** "The number of 1's through 4·2^n" is F(n+1). That is, #{k ∈ [0, 4·2ⁿ] : a(k) = 1} = F(n + 1).

**Proof.**

1. Bit j of k AND ⌊k/2⌋ is k_j·k_(j+1). So a(k) = 1 iff k₀ = k₁ = 1 and no other two adjacent digits of k are both 1. In particular k₂ = 0.
2. The endpoint 4·2ⁿ = 2^(n+2) has a = 0, so the count runs over k < 2^(n+2).
3. Such k are given by any string of the digits k₃, …, k_(n+1) with no two adjacent 1's. There are n − 1 such digits; for n = 0 the only k is 3.
4. Strings of length L with no two adjacent 1's number F(L + 2), which gives F(n + 1).

## A286098 and A286099: rows 1

Both arrays use T(n, k) = (n + k)(n + k + 1)/2 + n. This is A001477 read as a table by descending antidiagonals, the reading that reproduces both entries' data.

- **A286098, A(n, k) = T(n AND k, n OR k).** The claim is that A084263 "seems to be row 1 & column 1". For even k, A(1, k) = T(0, k + 1) = (k + 1)(k + 2)/2. For odd k, A(1, k) = T(1, k) = (k + 1)(k + 2)/2 + 1. That is A084263(k + 1) = ((−1)^(k+1) + (k+1)² + (k+1) + 1)/2, so row 1 is A084263 from its second term on. Column 1 is the same because AND and OR are symmetric.
- **A286099, A(n, k) = T(n OR k, n AND k).** The claim is that A162761 "seems to be row 1 & column 1". For even k, A(1, k) = T(k + 1, 0) = (k + 1)(k + 4)/2. For odd k, A(1, k) = T(k, 1) = (k² + 5k + 2)/2. These are Hasler's closed form ((k+2)² + (k+2) + (−1)^k − 3)/2 for A162761(k + 2). So row 1 is A162761 from its second term on, and column 1 is the same.

## Verification

The script checks the following:

- **A222423:** its data, the identity for n < 3000, and the counting step for every bit of every n < 600.
- **A048735:** the count for n ≤ 17.
- **A286098 and A286099:** the data of both arrays, and the row-1 identities for k < 2000.
