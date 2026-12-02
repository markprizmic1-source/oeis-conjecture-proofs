# A295738: residues mod 24 and Legendre symbols

**Sequence.** a(1) = 2 and a(2) = 3. For n > 2, a(n) is the smallest prime greater than a(n−1) of the form a(n−2)·2^k − a(n−1).
Data: 2, 3, 5, 7, 13, 43, 61, 283, 1669, 2316667, …

**Conjectures (M. Lagneau, Nov 2017).**
1. For n > 1: a(2n) ≡ 7 (mod 12) and a(2n+1) ≡ 1 (mod 12). For n > 2: a(2n) ≡ 19 (mod 24) and a(2n−1) ≡ 13 (mod 24).
2. For n > 1: L(a(2n)/a(2n+1)) = −1 and L(a(2n+1)/a(2n+2)) = 1.

**Status.** Both are proved below, for every term that exists. Whether the sequence is infinite is a separate question that the conjectures don't address.

## Proof

Write a(n) = a(n−2)·2^{k_n} − a(n−1).

**Step 1: k_n ≥ 2.** k_n ≥ 0, because a(n−2) is odd for n ≥ 4 and a(n) is an integer. Then a(n) > a(n−1) > a(n−2) gives a(n−2)·2^{k_n} > 2a(n−1) > 2a(n−2), so k_n ≥ 2.

**Step 2: mod 3.** a(4) = 7 and a(5) = 13 are both ≡ 1 (mod 3). Suppose a(n−2) ≡ a(n−1) ≡ 1 (mod 3) for some n ≥ 6. Then a(n) ≡ 2^{k_n} − 1 (mod 3). Since a(n) is a prime greater than 3, this is nonzero, so k_n is odd and a(n) ≡ 1 (mod 3).
By induction, for all n ≥ 6, k_n is odd (hence k_n ≥ 3), and a(n) ≡ 1 (mod 3) for all n ≥ 4.

**Step 3: mod 8.** For n ≥ 6, 8 divides 2^{k_n}, so a(n) ≡ −a(n−1) (mod 8). Starting from a(5) = 13 ≡ 5, the residues alternate:
- a(2n+1) ≡ 5 (mod 8) for n ≥ 2;
- a(2n) ≡ 3 (mod 8) for n ≥ 3.

Combining with Step 2:
- a(2n) ≡ 19 (mod 24) for n ≥ 3;
- a(2n+1) ≡ 13 (mod 24) for n ≥ 2.

Reducing mod 12 and adding a(4) = 7 gives the mod-12 statements. This proves Conjecture 1.

**Step 4: Legendre symbols.** Let s_n = (a(n)/a(n+1)), and let n ≥ 5. Since k_{n+1} is odd and a(n+1) ≡ 3 or 5 (mod 8), we have (2/a(n+1)) = −1, so

  s_n = (a(n−1)·2^{k_{n+1}} / a(n+1)) = −(a(n−1)/a(n+1)).

Note that a(n−1) and a(n+1) have the same index parity. Odd-indexed terms are ≡ 1 (mod 4) and even-indexed terms are ≡ 3 (mod 4) (from index 4 on). Also a(n+1) ≡ −a(n) (mod a(n−1)).
- **a(n−1) ≡ 1 (mod 4).** By reciprocity, (a(n−1)/a(n+1)) = (a(n+1)/a(n−1)) = (−a(n)/a(n−1)) = (a(n)/a(n−1)) = (a(n−1)/a(n)) = s_{n−1}.
- **a(n−1) ≡ 3 (mod 4).** Then a(n) ≡ 1 (mod 4), and (a(n−1)/a(n+1)) = −(a(n+1)/a(n−1)) = −(−1/a(n−1))·(a(n)/a(n−1)) = (a(n)/a(n−1)) = (a(n−1)/a(n)) = s_{n−1}, the last step because a(n) ≡ 1 (mod 4).

So s_n = −s_{n−1} for n ≥ 5. The base case is s₄ = (7/13) = (13/7) = (6/7) = (2/7)(3/7) = 1·(−1) = −1. Hence s_{2n} = −1 and s_{2n+1} = +1 for n ≥ 2. This proves Conjecture 2. ∎

## Verification

`scripts/top1000/check_a295738.py` recomputes a(1..15) (a(15) has 276 digits) and checks:
- the exponents k (2, 2, 2, 3, 3, 3, 5, 13, 41, 73, 77, 85, 785);
- the residues mod 3, 12 and 24;
- both Legendre-symbol patterns.
