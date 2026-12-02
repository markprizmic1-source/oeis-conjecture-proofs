# A224928: T(x) + T(y) = 2^n — conjecture 1 proved, conjecture 2 reduced

**Sequence.** a(n) = #{(x, y) : 0 ≤ x ≤ y, T(x) + T(y) = 2^n}, where T(x) = x(x+1)/2. The terms are 1, 1, 1, 0, 2, 0, 1, 0, 3, 0, 2, 0, 4, 0, 1, 0, 8, … (rank 180 in the December 2026 ranking).

**Conjectures (in the entry).**
1. a(n) = 0 for odd n > 1.
2. a(n) is even for even n > 14.

**Status.**
- **Partial.** Conjecture 1 is proved below.
- Conjecture 2 is shown to be equivalent to 4 | d(4^j + 1) for every j ≥ 9. It therefore implies that no Fermat number F_k with k ≥ 5 is prime, which is open: F_5, …, F_32 are known to be composite and F_33 is undecided. So conjecture 2 cannot be settled by the elementary methods used here.

## Reduction

T(x) + T(y) = 2^n is equivalent to (2x+1)² + (2y+1)² = 2M with M = 2^{n+2} + 1.

Every solution of u² + v² = 2M has u and v odd and nonzero, because 2M ≡ 2 (mod 4). So the solutions (x, y) correspond to positive odd pairs (u, v) with u ≤ v. Their number of ordered pairs is r₂(2M)/4 = r₂(M)/4 = Σ_{d|M} χ₋₄(d). In particular a(n) > 0 iff M is a sum of two squares.

## Conjecture 1: odd n > 1

Let m = n + 2. Then m is odd and m ≥ 5, and we must show N = 2^m + 1 is not a sum of two squares. It suffices to find a prime q ≡ 3 (mod 4) with v_q(N) odd. Let p be the largest prime factor of m.

**Case p ≥ 5.**
- Put W = Φ_{2p}(2) = (2^p + 1)/3 = Σ_{i<p}(−2)^i. Reducing mod 4 gives W ≡ 1 − 2 ≡ 3 (mod 4).
- Let q be a prime factor of W. Then q ≠ 3, because v₃(2^p + 1) = 1 + v₃(p) = 1. Also q ≠ p, because 2^p + 1 ≡ 3 (mod p).
- Hence ord_q(2) = 2p, so q ≡ 1 (mod 2p) and q > p. As p is the largest prime factor of m, q does not divide m.
- By lifting the exponent, v_q(2^{2m} − 1) = v_q(2^{2p} − 1) + v_q(m/p) = v_q(W). Since ord_q(2) = 2p does not divide m, v_q(2^m − 1) = 0, so v_q(N) = v_q(W).
- Since W ≡ 3 (mod 4), some prime q ≡ 3 (mod 4) has v_q(W) odd, and that same q has v_q(N) odd.

**Case p = 3.** Here m = 3^a with a ≥ 2.
- Put W = Φ_{2m}(2) = s² − s + 1 with s = 2^{3^{a−1}} ≥ 8. Then W ≡ 1 (mod 8).
- By lifting the exponent, v₃(W) = (a+1) − a = 1. So R = W/3 ≡ 3 (mod 8).
- Every prime q dividing R has ord_q(2) = 2m. Such a prime divides no other cyclotomic factor of 2^{2m} − 1, so v_q(N) = v_q(R).
- Since R ≡ 3 (mod 4), some prime q ≡ 3 (mod 4) has v_q(R) odd, hence v_q(N) odd.

In both cases N is not a sum of two squares, so a(n) = 0. (For n = 1, M = 9 = 3² + 0² gives the single solution x = y = 1.) ∎

## Conjecture 2: even n

For even n, M = 4^j + 1 = (2^j)² + 1 with j = n/2 + 1.
- Every odd prime factor of M is ≡ 1 (mod 4), so Σ_{d|M} χ₋₄(d) = d(M).
- M is never a perfect square, so u ≠ v in every solution.

Hence

  **a(n) = d(4^{n/2+1} + 1)/2** for even n.

This formula agrees with all 101 listed terms; for example a(16) = d(262145)/2 = d(5·13·37·109)/2 = 8.

So conjecture 2 is equivalent to 4 | d(4^j + 1) for every j ≥ 9. That is, 4^j + 1 is never of the form p^e·s² with p prime, p ∤ s and e ≡ 1 (mod 4). If some Fermat number F_k = 4^{2^{k−1}} + 1 with k ≥ 5 were prime, then a(2^k − 2) = 1 would be odd. Conjecture 2 therefore contains the open statement that there are no Fermat primes beyond F_4. The small cases n = 6 and n = 14 (a = 1) are exactly the Fermat primes 257 and 65537.

## Check

`scripts/top1000/check_a224928.py` checks the following:
- Brute force reproduces a(0..40).
- All 101 OEIS terms satisfy a(odd n > 1) = 0 and a(even n) = d(4^{n/2+1} + 1)/2.
- For odd 5 ≤ m ≤ 101, the witness W from the proof is ≡ 3 (mod 4), and its odd-exponent prime factors ≡ 3 (mod 4) occur to an odd power in 2^m + 1.

## Suggested OEIS edit

Add the formula "a(2k) = A000005(4^(k+1)+1)/2" and the comment: "Conjecture 1 is true: for odd m >= 5, 2^m+1 has a prime factor q == 3 (mod 4) to an odd power. Take q in Phi_{2p}(2) = (2^p+1)/3 == 3 (mod 4), where p is the largest prime factor of m, or in Phi_{2m}(2)/3 if m is a power of 3. Conjecture 2 is equivalent to 4 | d(4^j+1) for j >= 9, so it implies that F_k is composite for all k >= 5."
