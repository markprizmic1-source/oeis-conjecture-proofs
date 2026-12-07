# Short results: A338482, A341827, A336839, A342681, A302922–A302927, A295220, A387922, A387914, A391105

## A338482: sums of centered triangular numbers

**Claim.** a(n) is the least number of centered triangular numbers that sum to n. "It appears that a(n) = 3 for n == 0 (mod 3), 1 <= a(n) <= 4 for n == 1 (mod 3), and 2 <= a(n) <= 5 for n == 2 (mod 3)." (Robert Israel, Nov 13 2020)

**Status: PROVED**, with the exact values. The centered triangular numbers are C_k = (3k² + 3k + 2)/2 = 1 + 3T_k for k ≥ 0, where T_k = k(k+1)/2. A sum of m of them equals m + 3(T_{k₁} + … + T_{k_m}), so it is ≡ m (mod 3). By Gauss's Eureka theorem every nonnegative integer is a sum of three triangular numbers, and T_0 = 0 pads any shorter sum. So for m ≥ 3, n is a sum of m centered triangular numbers if and only if n ≥ m and n ≡ m (mod 3). Hence, for n ≥ 3:

- n ≡ 0 (mod 3): a(n) = 3;
- n ≡ 1 (mod 3): a(n) = 1 if n is a centered triangular number, and 4 otherwise;
- n ≡ 2 (mod 3): a(n) = 2 if n is a sum of two centered triangular numbers (that is, (n − 2)/3 is a sum of two triangular numbers), and 5 otherwise.

Also a(1) = 1 and a(2) = 2.

## A341827: the records are the maximal prime gaps

**Claim.** a(n) = max(n − prevprime(n), nextprime(n) − n) for n ≥ 3. "It seems that all records are even."

**Status: PROVED**, with the full list of records. Let n ≥ 4 be composite and let p < n < q be the primes next to it. Then p ≥ 3 and

a(p) ≥ q − p = (n − p) + (q − n) > max(n − p, q − n) = a(n),

so no record occurs at a composite number. At a prime p_k ≥ 3, a(p_k) is the larger of the two gaps next to it. Both are even when p_k ≥ 5, and a(3) = max(1, 2) = 2. So every value at a prime, and in particular every record, is even.

More precisely, the first prime with a neighbouring gap of at least G is the lesser prime of the first gap of at least G. So the records occur at the lesser primes of the maximal prime gaps, 3, 7, 23, 89, 113, 523, … (A002386 without its first term). Their values are the maximal gaps 2, 4, 6, 8, 14, 18, … (A005250 without its first term).

## A336839: exponents e with a(p^e) = 1

**Claim.** a(n) is the denominator of the mean of the divisors of A003961(n). "It seems that for all odd primes p, and with the exponents e=5, 11, 17 or 23 (at least these), a(p^e) = 1." The entry already proves this for e = 2^k − 1.

**Status: PROVED**, with the exact set of exponents. For a prime p, let q = nextprime(p) ≥ 3. Then A003961(p^e) = q^e, so a(p^e) = 1 if and only if N = e + 1 divides S = (q^N − 1)/(q − 1).

*Lemma.* N | S if and only if every odd prime r | N satisfies r ≠ q and ord_r(q) | N.

*Proof.*

- The prime 2: if N is even, the lifting-the-exponent lemma gives v₂(q^N − 1) = v₂(q − 1) + v₂(q + 1) + v₂(N) − 1. So v₂(S) = v₂(q + 1) + v₂(N) − 1 ≥ v₂(N).
- An odd prime r with r | N and r = q: then S ≡ 1 (mod q), so r ∤ S.
- An odd prime r with r | N, r ≠ q and q ≡ 1 (mod r): LTE gives v_r(S) = v_r(N).
- An odd prime r with r | N and q ≢ 1 (mod r): then r ∤ q − 1, so v_r(S) = v_r(q^N − 1). This is positive exactly when o = ord_r(q) divides N. In that case it equals v_r(q^o − 1) + v_r(N/o) ≥ 1 + v_r(N), because o | r − 1 is prime to r. ∎

*Theorem.* For e ≥ 1, a(p^e) = 1 holds for every odd prime p if and only if e + 1 = 2^i·3^j with i ≥ 1.

*Proof.* If e + 1 = 2^i·3^j with i ≥ 1, then q ≥ 5 and the only odd prime factor of N is 3. Since q ≠ 3 and ord₃(q) ∈ {1, 2} divides the even number N, the lemma applies.

Conversely, suppose a prime r ≥ 5 divides e + 1. Take p = prevprime(r), which is an odd prime with q = r; then S ≡ 1 (mod r). Suppose instead that e + 1 is odd and divisible by 3. Take p = 3, so q = 5; then ord₃(5) = 2 does not divide N. ∎

The exponents are 1, 3, 5, 7, 11, 15, 17, 23, 31, 35, 47, 53, 63, 71, …. They include 5, 11, 17, 23 and the known 2^k − 1. The first exponent of the form 6k − 1 that fails is 29: a(3^29) ≠ 1, because 5 | 30 while S ≡ 1 (mod 5) for q = 5. The lemma also decides a(p^e) = 1 for each single prime p, including p = 2.

## A342681: no term has an even number of digits

**Claim.** The primes p for which p + reverse(p) is a palindromic prime. "It appears that all terms have an odd number of digits." (Robert Israel, Mar 24 2021)

**Status: PROVED.** Let p have 2k digits, p = Σ_{i<2k} d_i·10^i. Since 10 ≡ −1 (mod 11),

- p ≡ Σ d_i(−1)^i (mod 11), and
- reverse(p) = Σ d_i·10^(2k−1−i) ≡ −Σ d_i(−1)^i (mod 11).

So 11 | p + reverse(p). For a two-digit prime p = 10a + b, the sum is 11(a + b) ≥ 22. For more digits, the sum exceeds 1000. Either way p + reverse(p) is composite.

## A302922–A302927: integrality and parity of the Fibonacci-geometric moments

**Claims.** p(k) = F(k−1)/2^k is a probability distribution on the positive integers, with g.f. g(x) = x²/(4 − 2x − x²). The six entries state the following:

- A302922: the raw moments "appear to be integers", and are even for n ≥ 1;
- A302924: the central moments appear to be integers, even for n ≥ 1;
- A302926: the cumulants appear to be integers, even for n ≥ 0;
- A302923, A302925 and A302927: the halves of these three.

**Status: PROVED** (all six). Put u = e^t − 1. Then g(e^t) = e^(2t)/(4 − 2e^t − e^(2t)) = (1 + u)²/(1 − 4u − u²) = Σ_j b_j u^j, where:

- the b_j are integers: b_j = c_j + 2c_{j−1} + c_{j−2}, with c_0 = 1, c_1 = 4, c_j = 4c_{j−1} + c_{j−2};
- the first values are 1, 6, 26, 110, ….

Since u^j = j!·Σ_n S(n, j)·t^n/n!, the raw moments are a(n) = Σ_{j=1..n} b_j·j!·S(n, j) for n ≥ 1. These are integers, and a(n) ≡ b_1 = 6 ≡ 0 (mod 2) because j! is even for j ≥ 2.

The central moments Σ_i C(n,i)·a(i)·(−6)^(n−i) are then integers, and even for n ≥ 1, term by term.

For the cumulants, factor 1 − 4u − u² = (1 − αu)(1 − βu) with α + β = 4 and αβ = −1. Then log g(e^t) = 2t + Σ_{m≥1} L_m·u^m/m, where L_m = α^m + β^m satisfies L_0 = 2, L_1 = 4, L_m = 4L_{m−1} + L_{m−2}. So every L_m is an even integer, and κ_n = 2[n = 1] + Σ_{m=1..n} L_m·(m − 1)!·S(n, m) is an even integer (κ_0 = 0). The method is the standard one for integer moments; we found no earlier write-up for this distribution.

## A295220: the fixed points are exactly the odd primes

**Claim.** a(n) = Σ_{i=1..⌊n/2⌋} (⌊(n+i)/i⌋ − ⌊(n−i−1)/i⌋). "It appears that the odd prime numbers are fixed points of the sequence."

**Status: PROVED**, with a closed form. For i ≥ 1:

- ⌊(n+i)/i⌋ = ⌊n/i⌋ + 1;
- ⌊(n−i−1)/i⌋ = ⌊(n−1)/i⌋ − 1;
- ⌊n/i⌋ − ⌊(n−1)/i⌋ = [i | n].

So each summand is 2 + [i | n], and for n ≥ 2, a(n) = 2⌊n/2⌋ + d(n) − 1. The divisors up to n/2 are all of them except n itself. Hence:

- for even n, a(n) = n + d(n) − 1 > n;
- for odd n ≥ 3, a(n) = n + d(n) − 2;
- a(1) = 0.

So a(n) = n exactly when n is an odd prime.

## A387922: (n+1)² divides a(n) when n + 1 is prime

**Claim.** a(n) = 3·C(2n+1, n+1) − n² − 2n − 4. "When n+1 >= 3 is prime, a(n) seems to be divisible by (n+1)^2."

**Status: PROVED.** With p = n + 1, a(p − 1) = 3·C(2p−1, p−1) − p² − 3. Babbage's theorem gives C(2p−1, p−1) ≡ 1 (mod p²) for p ≥ 3, so p² | a(p − 1). For p ≥ 5, Wolstenholme's theorem gives the congruence mod p³, so a(p − 1) ≡ −p² (mod p³) and p² is the exact power.

## A387914: n + 1 divides a(n) when n + 1 ≥ 5 is prime

**Claim.** a(n) = 3·C(2n+4, n+3)/(n+4) − (n+2)(n+3)/2 − 1 = A000245(n+2) − A000124(n+2). "When n+1 >= 5 is prime, a(n) seems to be divisible by n+1."

**Status: PROVED.** Let p = n + 1 ≥ 5. Then A000245(p+1) = 3·C(2p+2, p+2)/(p+3). By Lucas's theorem, C(2p+2, p+2) ≡ C(2,1)·C(2,2) = 2 (mod p). Since p + 3 ≡ 3 is invertible, A000245(p+1) ≡ 3·2/3 = 2 (mod p). Also A000124(p+1) = (p+1)(p+2)/2 + 1 ≡ 2 (mod p). So p | a(p − 1).

## A391105: one direction proved; the general claim is false

**Claims.** a(n) = C(4n, n) − C(3n, n). The entry makes two claims:

1. "It appears that a(n) mod n^3 == 1 iff n is an odd prime (tested to 500000)."
2. "In general, it appears that C((k+1)*n,n)-C(k*n,n) == 1 (mod n^k) if n is prime."

**Status:**

- Claim 1: the "if" direction is PROVED; the converse is open.
- Claim 2: DISPROVED.

**Claim 1, "if".** For p ≥ 5, the Jacobsthal–Ljunggren congruence C(ap, bp) ≡ C(a, b) (mod p³) gives a(p) ≡ 4 − 3 = 1 (mod p³). For p = 3, a(3) = 136 = 5·27 + 1. (For p = 2, a(2) = 13 ≡ 5 (mod 8).) The converse asks that no composite n satisfy the congruence. It is of the same kind as the converse of Wolstenholme's theorem, and we do not settle it.

**Claim 2, counterexamples.**

- k = 4, n = 3: C(15,3) − C(12,3) = 235 ≡ 73 (mod 81).
- k = 4, n = 5: C(25,5) − C(20,5) = 37626 ≡ 126 (mod 625).
- k = 3, n = 2: 13 ≢ 1 (mod 8). The entry already lists 2 as an exception for k = 3.

The claim holds for k = 1 and 2 at every prime and for k = 3 at every odd prime. For k ≥ 4 it fails in general. For p ≥ 5, the mod p⁴ refinement of the congruence gives

C((k+1)p, p) − C(kp, p) ≡ 1 − k(3k+1)·p³·B_{p−3}/3 (mod p⁴).

This was checked numerically for 5 ≤ p < 150 and 2 ≤ k ≤ 8. So for k ≥ 4 the claim already fails mod p⁴ at every prime p ≥ 5 that divides neither k(3k+1) nor the numerator of B_{p−3}.

## Verification

`scripts/dec2026b/short_results_dec8d.py` checks every statement numerically. It covers:

- A338482 up to 20000;
- the A341827 records up to 300000, compared with the maximal prime gaps;
- the A336839 lemma for q < 300 and N < 300, and the exponent set for all odd p < 3000;
- A342681 for primes below 10⁶;
- the moment formulas for A302922–A302927 against the entries' terms and a direct sum;
- A295220 up to 5000;
- A387922 and A387914 for primes up to 4000 and 6000;
- the A391105 congruences and counterexamples.
