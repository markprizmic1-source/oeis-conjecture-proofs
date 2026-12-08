# Hanna's prime-power and iteration series: A393868, A395842, with A381353/A381355, A393866/A393867, A177775

Two conjectures here are new: A393868 and A395842. The others were proved before us in the [open-math-agents](https://github.com/lefttosolve2/open-math-agents) repository (OMA):

- A381355, which is also the claim in A381353's comment;
- A393866 formula (2) and A393867;
- A177775.

We give short proofs of those too, because the new results rest on the same structure. All coefficients below are of ordinary power series. For a series A, A_{<n} denotes its truncation before x^n.

## 1. The series A(x)^prime(n): A381353/A381355 and A393866/A393867 (independent)

**A381353.** A(0) = A'(0) = 1 and [x^n] A^p = 0 for n ≥ 1, where p = prime(n). Its comment says: "It appears that [x^(n-1)] A'(x)/A(x) is divisible by prime(n) for n > 1." A381355 lists these coefficients and states the same conjecture.

**A393866.** A(0) = 1 and [x^n] A^p·(1 − px) = 0 for n ≥ 1, where p = prime(n). A393867 is its logarithmic derivative, with A393867(n) = [x^(n−1)] A'/A. It conjectures that A393867(n) is divisible by prime(n) for n > 1, and that all its terms are odd. Formula (2) of A393866 states the divisibility with [x^n] in place of [x^(n−1)]. Read literally, formula (2) fails at n = 2: the coefficient there is 25 and prime(2) = 3. OMA's statement file for A393866 already points out this index slip.

**Integrality.** In both cases p = prime(n) > n. For a polynomial H with integer coefficients, H^p ≡ H(x^p) (mod p), so [x^j] H^p ≡ 0 (mod p) for 1 ≤ j < p. Apply this to H = A_{<n}.

- For A381353 the defining relation reads p·a(n) + [x^n] A_{<n}^p = 0.
- For A393866 it reads p·a(n) + [x^n] A_{<n}^p − p·[x^(n−1)] A_{<n}^p = 0.

So a(n) is an integer, by induction.

**Divisibility.** Let c_k = [x^k] A'/A, which is an integer, and B = A^p, so that B' = p·B·A'/A. Taking [x^(n−1)] gives

n·[x^n]B = p·Σ_{j=0..n−1} [x^j]B · c_{n−1−j}.

- For A381353, the left side is 0. So c_{n−1} = −Σ_{j=1..n−1} [x^j]B·c_{n−1−j} ≡ 0 (mod p), since [x^j]B ≡ 0 for 1 ≤ j ≤ n − 1 < p.
- For A393866, [x^n]B = p·[x^(n−1)]B. So n·[x^(n−1)]B = c_{n−1} + Σ_{j=1..n−1} [x^j]B·c_{n−1−j}, and again every [x^j]B with 1 ≤ j ≤ n − 1 is ≡ 0 (mod p).

In both cases prime(n) | c_{n−1} for n ≥ 2. The oddness of A393867 follows in §2.

## 2. A393868 (new): the parity runs of A393866 all have even length

**Claim.** A393868 lists the lengths of the runs of consecutive odd or even terms in A393866. "It appears that all terms are even."

**Status: PROVED.** We prove that a(2k+1) ≡ a(2k) (mod 2) for every k ≥ 0. Then every maximal run of equal parity is a union of whole pairs {2k, 2k+1}, so it has even length.

*Parity recursion.* Let n ≥ 2, so p = prime(n) is odd. From the defining relation,

a(n) = [x^(n−1)] A_{<n}^p − [x^n] A_{<n}^p / p.

Since p is odd and the quotient is an integer, it is congruent to [x^n] A_{<n}^p mod 2. Hence a(n) ≡ [x^n] (1 + x)·A_{<n}^p (mod 2).

*Induction.* We have a(0) = a(1) = 1. Let n = 2k + 1 ≥ 3, and assume a(2i+1) ≡ a(2i) for all i < k. Then

A_{<n} ≡ H + ε·x^(2k) (mod 2), where H = (1 + x)·G(x²) and ε = a(2k) mod 2.

Up to degree 2k + 1 = n, A_{<n}^p ≡ H^p + ε·x^(2k)·H^(p−1), because the terms with ε² carry x^(4k), of degree above n. Then:

- (1 + x)·H^p = (1 + x)^(p+1)·G(x²)^p ≡ (1 + x²)^((p+1)/2)·G(x²)^p is even in x, so its coefficient of x^(2k+1) vanishes mod 2;
- [x^(2k+1)] ε·x^(2k)·(1 + x)·H^(p−1) = ε·\[x¹](1 + x)^p·G(x²)^(p−1) = ε·p ≡ ε.

So a(2k+1) ≡ a(2k), which completes the induction. ∎

**Corollary (A393867 is odd).** A ≡ (1 + x)·G(x²) (mod 2) gives A' ≡ G(x²), so A'/A ≡ 1/(1 + x) = Σ x^k (mod 2). The converse also holds: if A'/A ≡ 1/(1 + x) and A = (1 + x)·H, then H' ≡ 0, so H is even in x. So A393868 is equivalent to the oddness of A393867, which OMA proved. The proof above is our own.

## 3. A177775: a(n) is odd iff n is a power of 2 (independent)

**Claim.** G(x) = x + x² − 4x³ + 39x⁴ − … satisfies [x^n] G^(n)(x) = [x^n] G^(n−1)(x) for n > 2, where G^(k) is the k-th compositional iterate. "Conjecture: a(n) is odd iff n is a power of 2." (Paul D. Hanna, May 19 2026)

**Proof.**

*Step 1: the recursion for a(n).* Write G = G_{<n} + a(n)·x^n + O(x^(n+1)). The first-order change of the k-th iterate is k·a(n)·x^n + O(x^(n+1)), since every derivative of an iterate is 1 + O(x) and G^(j)(x)^n = x^n + O(x^(n+1)). Higher orders start at x^(2n−1). So [x^n] G^(k) = k·a(n) + [x^n] G_{<n}^(k), and the defining relation gives

a(n) = −\[x^n](G_{<n}^(n) − G_{<n}^(n−1)).

*Step 2: additive series mod 2.* Over F₂, an additive series Σ e_i·x^(2^i) corresponds to the polynomial Σ e_i·F^i, where F is the Frobenius x ↦ x². Composition corresponds to multiplication, and every such series has zero coefficients off the powers of 2.

*Step 3: induction.* Assume a(i) is odd exactly for the powers of 2 below n. Then G_{<n} ≡ Σ_{2^i<n} x^(2^i) (mod 2).

- If n is not a power of 2, both iterates are additive mod 2, so a(n) is even.
- If n = 2^m with m ≥ 2, G_{<n} corresponds to f = 1 + F + … + F^(m−1) = (1 + F^m)/(1 + F). Then:
  - f^(2^m) = f(F^(2^m)) ≡ 1 (mod F^(m+1));
  - f^(2^m − 1) = f^(2^m)·(1 + F)/(1 + F^m) ≡ (1 + F)(1 + F^m) ≡ 1 + F + F^m (mod F^(m+1)).

  So \[F^m](f^n − f^(n−1)) = 1, and a(2^m) is odd.

The base cases a(1) = a(2) = 1 are given. ∎

## 4. A395842 (new): [x^n] G^(n)(x) is even for n ≥ 2

**Claim.** a(n) = [x^n] G^(n)(x), with G the g.f. of A177775. "It appears that all terms are even after the initial term."

**Status: PROVED.** By §3, G ≡ L = Σ_{k≥0} x^(2^k) (mod 2), and L corresponds to f = Σ F^k = (1 + F)^(−1). So G^(n) ≡ L^(n), which corresponds to (1 + F)^(−n).

- If n is not a power of 2, [x^n] L^(n) = 0.
- If n = 2^m with m ≥ 1, [x^n] L^(n) = \[F^m](1 + F)^(−2^m) = \[F^m](1 + F^(2^m))^(−1) = 0, since 1 ≤ m < 2^m.

So a(n) is even for every n ≥ 2, and a(1) = 1.

## Verification

`scripts/dec2026b/hanna_prime_powers_iterates.py` checks:

- A393866 to 130 terms: the pair parity, the run lengths against all 33 listed terms of A393868, and the oddness and divisibility of A393867;
- A381353 to 70 terms;
- A177775 and A395842 to n = 34, against the listed terms.
