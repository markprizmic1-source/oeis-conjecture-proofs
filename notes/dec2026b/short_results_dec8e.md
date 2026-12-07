# Short results: A121706, A124405 (with A124403, A086787), A130072, A210695, A003499, A051831, A199397

Notation used throughout:

- p is an odd prime and v_p is the p-adic valuation.
- S_m(N) = Σ_{k=0}^{N−1} k^m.
- B_n are the Bernoulli numbers, with B_1 = −1/2.
- q_b = (b^(p−1) − 1)/p is the Fermat quotient.

Faulhaber's formula reads S_m(N) = Σ_{t=1}^{m+1} C(m, t−1)·B_{m+1−t}·N^t/t. The two standard facts used about B_i are these. By von Staudt–Clausen, v_p(B_i) ≥ −1, with equality for even i ≥ 2 exactly when (p−1) | i. By Adams's theorem, if (p−1) ∤ i then v_p(B_i) ≥ v_p(i).

## A121706: congruences for Σ_{k<n} k^n

**Claims.** a(n) = Σ_{k=1}^{n−1} k^n. The entry states, as "it appears", six claims:

1. p^(3k−1) | a(p^k) for prime p > 2 (the entry lists k = 1, 2, 3);
2. p³ | a(3p);
3. p | a((2j+1)p + 1) for p > 2j + 3;
4. p³ | a(2jp + 1) for j ≥ 1 and p > 2j + 2;
5. p | a((p+1)/2) for the primes p = 4n + 3 with n ≥ 1;
6. p² | a((p+1)/2) for the primes p ≡ 7 (mod 8).

**Status: PROVED**, all six, with the exact valuation in claim 1.

**Claim 1, exactly.** Let N = p^k. Then a(N) = S_N(N) = Σ_t T_t, where T_t = C(N, t−1)·B_{N+1−t}·N^t/t. The terms are:

- T_1 = B_N·N = 0, since N is odd and N ≥ 3.
- T_2 = N³·B_{N−1}/2. Because (p−1) | p^k − 1, v_p(T_2) = 3k − 1.
- T_3 = 0, except when N = 3, where v₃(T_3) = 3.
- For t ≥ 4, v_p(T_t) ≥ kt − 1 − v_p(t) ≥ 3k.

So v_p(a(p^k)) = 3k − 1 exactly.

**Claim 2.** Take N = 3p with p ≥ 5; claim 1 covers p = 3. Then:

- T_1 = 0 and T_3 = 0, since the indices N and N − 2 are odd.
- v_p(T_2) ≥ 3, because (p−1) ∤ 3p − 1 ≡ 2 (mod p − 1), so B_{3p−1} is p-integral.
- For t ≥ 4, v_p(T_t) ≥ t − 1 − v_p(t) ≥ 3.

**Claim 3.** The range 1..(2j+1)p consists of 2j + 1 complete residue systems mod p. Also Σ_{r mod p} r^n ≡ 0 (mod p) unless (p−1) | n. Here n ≡ 2j + 2 (mod p − 1), and 0 < 2j + 2 < p − 1.

**Claim 4.** Let M = 2jp, so n = M + 1. Use Faulhaber's formula in powers of M, with B₁⁺ = +1/2: a(n) = Σ_{k≤M} k^n = Σ_t C(n, t−1)·B⁺_{n+1−t}·M^t/t. Here v_p(M) = 1, and:

- T_1 = 0 and T_3 = 0, since n and n − 2 are odd.
- T_2 = n·B_{2jp}·M²/2. We have (p−1) ∤ 2jp ≡ 2j (mod p − 1), so Adams's theorem gives v_p(B_{2jp}) ≥ 1, and v_p(T_2) ≥ 3.
- For t ≥ 4, v_p(T_t) ≥ t − 1 − v_p(t) ≥ 3.

**Claims 5 and 6.** Let p ≡ 3 (mod 4) with p ≥ 7, and N = m = (p+1)/2. Then a(N) = (B_{m+1}(N) − B_{m+1})/(m+1). Here m + 1 = (p+3)/2 is odd and at least 5, so B_{m+1} = 0. Every B_i with i ≤ m + 1 < p − 1 is p-integral. Expand around 1/2, using N = 1/2 + p/2, B_i(1/2) = (2^(1−i) − 1)·B_i, and B_odd(1/2) = 0. This gives

a((p+1)/2) ≡ (p/2)·(2^(1−m) − 1)·B_m (mod p²).

This proves claim 5. Moreover 2^(1−m) = 2^(−(p−1)/2) ≡ (2/p) (mod p), which is 1 for p ≡ 7 (mod 8). That proves claim 6. For p ≡ 3 (mod 8), p² | a((p+1)/2) exactly when p divides the numerator of B_{(p+1)/2}. By the classical congruence h(−p) ≡ −2·B_{(p+1)/2} (mod p) and 0 < h(−p) < p, this never happens; none occurs below 30000. (The entry's "n ≥ 1" excludes p = 3, where a(2) = 1.)

## A124405: p² | a(p) exactly for the Wilson primes

**Claims.** a(n) = 1 + Σ_{i,j=1..n} i^j. The entry states three claims:

- "p divides a(p) and a(p-1) for prime p";
- "p^2 divides a(p) for prime p in {5, 13, 563, ...} which seems to coincide with the Wilson primes";
- p² | a(p−1) exactly for the odd primes of A079853, the primes with (p−2)! ≡ 1 (mod p²).

**Status: PROVED** for odd p. For p ≥ 5,

a(p) ≡ (p−1)! + 1 and a(p−1) ≡ (p−1)! + 1 − p (mod p²).

So p² | a(p) if and only if p is a Wilson prime. Likewise p² | a(p−1) if and only if (p−1)! ≡ p − 1, that is, (p−2)! ≡ 1 (mod p²). The cases p = 3 and p = 2 are checked directly. The first comment fails at p = 2, since a(2) = 9.

*Proof.*

1. For 1 ≤ j ≤ p, Faulhaber's formula gives S_j(p) ≡ p·B_j (mod p²). The term t = 2 is (j/2)·B_{j−1}·p². It has p-adic valuation at least 2 even for j = p, where B_{p−1} carries a single p in its denominator. The terms t ≥ 3 have valuation at least t − 1 − v_p(t) ≥ 2.
2. Hence a(p) = 1 + Σ_{j=1}^p (S_j(p) + p^j) ≡ 1 + p + p·Σ_{j=1}^p B_j, and a(p−1) ≡ 1 + p·Σ_{j=1}^{p−1} B_j.
3. *Lemma.* E := Σ_{k=1}^{(p−3)/2} B_{2k} ≡ −3/2 (mod p). Indeed Σ_{k=0}^{p−2} C(p−1, k)·B_k = 0, the standard recurrence. Every B_k with k ≤ p − 2 is p-integral, and C(p−1, k) ≡ (−1)^k. So 0 ≡ B_0 − B_1 + E = 3/2 + E.
4. Steps 2 and 3 give a(p) ≡ 1 − p + p·B_{p−1} and a(p−1) ≡ 1 − 2p + p·B_{p−1} (mod p²). Glaisher's congruence (p−1)! ≡ p·B_{p−1} − p (mod p²) finishes the proof. ∎

### The companion entries A124403 and A086787

Both entries state the following without proof:

- A124403 (a(n) = −1 + Σ_{i,j≤n} i^j): "p divides a(p-2) for prime p>2. p^k divides a(p^k-2) for prime p>2."
- A086787 (Σ_{i,j≤n} i^j): "p divides a(p+1) for all prime p except 3."

**Status: PROVED.**

*Lemma.* For p odd and j ≥ 1, S_j(p^k) ≡ −p^(k−1)·[(p−1) | j] (mod p^k). This follows from Faulhaber's formula: the term t = 1 is p^k·B_j, and every term t ≥ 2 has p-adic valuation at least kt − 1 − v_p(t) ≥ k.

*A124403.* Let N = p^k and n = N − 2. Then

Σ_{i,j≤n} i^j = Σ_{j=1}^{N−2} (S_j(N) − (N−1)^j) ≡ Σ_j S_j(N) + 1 (mod N),

because (N−1)^j ≡ (−1)^j and N − 2 is odd. So a(N − 2) ≡ −p^(k−1)·#{j ≤ N − 2 : (p−1) | j} (mod p^k). That count is (p^k − 1)/(p − 1) − 1 = p + … + p^(k−1), which is divisible by p.

*A086787.* We have Σ_{i≤p+1} i^j ≡ S_j(p) + 1 (mod p). The exponents j ≤ p + 1 divisible by p − 1 are only j = p − 1 when p ≥ 5, but j = 2 and 4 when p = 3. Hence a(p+1) ≡ p − 1 + 1 ≡ 0 (mod p) for p ≥ 5, and a(4) ≡ 2 (mod 3). (For p = 2, a(3) = 56.)

## A130072: 5^n − 3^n − 2^n

**Claim.** "It appears that p^(k+1) divides a(1+(p-1)*p^k*m) for prime p>5 and integer k>=0 with exception for p = 19 where p^(k+2) divides a(1+(p-1)*p^k*m)."

**Status: PROVED**, with an exact criterion for the exceptional primes. Let N = (p−1)·p^k·m. Then b^N = (1 + p·q_b)^(p^k·m) ≡ 1 + p^(k+1)·m·q_b (mod p^(k+2)). So

a(N + 1) ≡ (5 − 3 − 2) + p^(k+1)·m·(5q₅ − 3q₃ − 2q₂) (mod p^(k+2)).

Hence p^(k+1) always divides a(N + 1). The higher power p^(k+2) divides it for every k and m if and only if p | 5q₅ − 3q₃ − 2q₂. Below 2·10⁶ the only such prime is 19. Whether 19 is the only one is a Wieferich-type question, which we leave open.

## A210695: p | a(p − (2/p))

**Claim.** a(n) = 6a(n−1) − a(n−2) + 6, with a(0) = 0 and a(1) = 1. "If p is a prime of the form 8*r +/- 1, a(p-1) == 0 (mod p); and if p is a prime of the form 8*r +/- 3, a(p+1) == 0 (mod p)."

**Status: PROVED.** Mathar's formula gives 2a(n) = 3u(n+1) − 13u(n) − 3, where u = A001109 and u(n) = (α^n − α^(−n))/(4√2) with α = 3 + 2√2 = ε² and ε = 1 + √2. In F_p[√2], ε^p ≡ 1 + 2^((p−1)/2)·√2 = 1 + (2/p)·√2.

- If (2/p) = 1, then α^(p−1) ≡ 1. So u(p−1) ≡ 0 and u(p) ≡ u(1) = 1, which gives 2a(p−1) ≡ 3 − 3 = 0.
- If (2/p) = −1, then ε^p ≡ −ε^(−1), so α^(p+1) ≡ 1. So u(p+1) ≡ 0 and u(p+2) ≡ 1, which gives 2a(p+1) ≡ 0.

## A003499: two prime congruences proved, the composite claim false

**Claims** (Kenneth J. Ramsey, 2012). a(n) = (3+2√2)^n + (3−2√2)^n = ε^(2n) + ε^(−2n). There are three claims:

1. For primes P ≡ ±3 (mod 8), a((P−1)/2) ≡ −6 (mod P).
2. "For all composites C = 8*n +- 3, there is at least one i < (C-1)/2 such that a(i) == -6 (mod P)."
3. For primes P ≡ ±1 (mod 8), a((P−1)/2) + a((P+1)/2) ≡ 8 (mod P).

**Status:** claims 1 and 3 PROVED; claim 2 DISPROVED.

**Claims 1 and 3.** These follow from the same Frobenius computation as for A210695.

- If (2/P) = −1, then ε^(P−1) ≡ −ε^(−2), so a((P−1)/2) ≡ −(ε^(−2) + ε²) = −a(1) = −6.
- If (2/P) = 1, then ε^(P−1) ≡ 1, so a((P−1)/2) ≡ 2 and a((P+1)/2) ≡ a(1) = 6.

**Claim 2.** The comment writes "mod P", but no P is defined in that clause; we read the modulus as C. Then the claim fails at C = 21 ≡ 5 (mod 8). Modulo 7 the sequence runs 2, 6, 6, 2, 6, 6, … and never reaches −6 ≡ 1, so no i at all has a(i) ≡ −6 (mod 21). Further failures are 27, 35, 45, 69, 75, 77, 85, ….

## A051831: F(kp) ≡ ±F(k) (mod p) fails only at p = 5

**Claim** (Gary Detlefs, 2014). "In general, it appears that Fibonacci(k*p) mod p = Fibonacci(k) or p-Fibonacci(k) for prime p > Fibonacci(k)."

**Status: DISPROVED as stated, true for p ≠ 5.** For p = 5 and k = 1, 2, 3, 4 we have F(k) < 5 but F(5k) ≡ 0 (mod 5). For example F(5) = 5.

For p ≠ 5, put φ = (1+√5)/2 in F_p[√5] (for p = 2, use F₄). Then φ^p is φ or φ̄ according to the sign (5/p). So F(kp) ≡ (5/p)·F(k) (mod p) for every k, and the claim holds whenever p > F(k). Below 700, the only failures are the four with p = 5.

## A199397: the XOR of the powers of 3 is a square

**Claim.** a(n) = 3⁰ XOR 3¹ XOR … XOR 3ⁿ. "Appears to be a self-convolution of an integer sequence (true for at least the initial 761 terms)."

**Status: PROVED.** Every power of 3 is odd, and 3^k ≡ 3 (mod 4) exactly for odd k. So:

- bit 0 of a(n) is the parity of n + 1;
- bit 1 of a(n) is the parity of ⌊(n+1)/2⌋, the number of odd k ≤ n.

Hence a(n) mod 4 runs 1, 2, 3, 0, …. That is, a(n) ≡ (−1)^n·(n+1) (mod 4), and the g.f. is A(x) = (1+x)^(−2)·(1 + 4W(x)) with W ∈ Z[[x]]. Since (1 + 4y)^(1/2) = Σ C(1/2, k)·4^k·y^k has integer coefficients, √A(x) = (1+x)^(−1)·(1 + 4W)^(1/2) has integer coefficients too.

## Verification

`scripts/dec2026b/short_results_dec8e.py` checks every statement. It covers:

- A121706, claims 1–6: valuations up to p^k = 81, and primes up to 500, 300, 250 and 30000 for the individual claims;
- the three A124405 congruences for p < 2000, and the A124403 and A086787 statements for p^k < 3000 and p < 3000;
- A130072 for p < 2·10⁶ (the exceptional-prime search), plus the divisibility for small k and m;
- A210695 and A003499 for primes below 30000, with the composite counterexamples below 400;
- A051831 for p < 700;
- the integrality of √A for 800 terms of A199397.
