# A276469 — cyclotomic values C_m(k) mod m: all conjectures settled (conjecture 2 is false as stated; corrected version proved)

**Status:** settled in full.
- Conjectures 1 and 3: proved.
- Conjecture 2: false as stated. The corrected statement is proved.
- Conjecture 4 (a–d): proved, including the exact rule for which m give "all 1's" that the entry says is unclear.
- The closing remark, that 4 partitions the naturals into primes ∪ A253235 ∪ A276628: proved.

**Check:** `scripts/top1000/check_a276469.gp` compares the formula below with the true table for every m <= 420 and 0 <= k < m. It found 0 mismatches.

Notation: C_m = Phi_m is the m-th cyclotomic polynomial, T(m,k) = C_m(k) mod m, and P = gpf(m) is the largest prime factor of m.

## Theorem

Let m >= 2 and 0 <= k < m.

1. **m = p prime.** C_p(k) ≡ 1 (mod p) for k ≠ 1, and C_p(1) = p ≡ 0.
2. **m = 2^e, e >= 2.** C_m(k) ≡ 1 (mod 2^e) for k even and ≡ 2 for k odd.
   - So conjecture 2 ("≡ 1 if k odd, ≡ 0 if k even") is false for every e >= 2. Counterexamples: C_4(0) = 1 and C_4(1) = 2. The table in the entry shows the correct values.
3. **m = p^e, p odd, e >= 2.** C_m(k) ≡ p (mod p^e) if k ≡ 1 (mod p), and ≡ 1 otherwise. This is conjecture 3.
4. **m not a prime power.** Write m = P^a d with P ∤ d (so d > 1). Then
   - C_m(k) ≡ P (mod m) if k mod P has multiplicative order exactly d, and
   - C_m(k) ≡ 1 (mod m) otherwise.

   Consequences:
   - The values are 1 and x = P = gpf(m) (4.b, 4.d).
   - The pattern depends only on k mod P, so it has period P (4.c).
   - All values are 1 exactly when d ∤ P - 1, because an element of order d mod P exists iff d | P - 1. This is the rule 4.a asks for.

**Corollary (the partition remark).**
- A276628 (composite m whose row is not all 1's) = {p^a : a >= 2} ∪ {P^a d : d > 1, d | P - 1}.
- A253235 = {1} ∪ {m not a prime power : d ∤ P - 1}. For m > 1, C_m has a root mod p for some p <= m iff p | m and m/p^(v_p(m)) divides p - 1, and only p = P can satisfy that.

Hence primes ∪ A253235 ∪ A276628 is a partition of the positive integers.

## Proof

Fix a prime q with q^b || m and write m = q^b m_q with q ∤ m_q. We compute C_m(k) mod q^b, and CRT then assembles the residues.

**(A) q | k.** For m > 1, C_m(x) = Prod_{e | m} (1 - x^e)^{mu(m/e)}. Every e with mu(m/e) ≠ 0 satisfies e >= m/rad(m). So C_m(x) - 1 is divisible by x^{m/rad(m)} in Z[x]. Since m/rad(m) >= q^(b-1) >= b, we get C_m(k) ≡ 1 (mod q^b).

**(B) q ∤ k.** Use C_m(x) C_{m_q}(x^(q^(b-1))) = C_{m_q}(x^(q^b)). Put K = k^(q^(b-1)). Euler's theorem gives k^(q^(b-1)(q-1)) ≡ 1 (mod q^b), so K^q ≡ K (mod q^b).

- **(B1) q ∤ C_{m_q}(K).** Then C_m(k) = C_{m_q}(K^q)/C_{m_q}(K) ≡ 1 (mod q^b).
- **(B2) q | C_{m_q}(K).** Since q ∤ m_q, this means ord_q(K) = ord_q(k) = m_q, so m_q | q - 1. Then every other prime factor of m is smaller than q, so q = P, b = a, m_q = d, and ord_P(k) = d.

So C_m(k) ≡ 1 modulo every prime power of m, except modulo P^a in case (B2). We now evaluate that case.

**Case (B2) with m = P^a d, d > 1.** Here P >= 3. Since d | P - 1, the polynomial C_d splits over Z_P into simple roots that are distinct mod P. Let zeta be the root with zeta ≡ k (mod P); it is the Teichmüller lift w(k). Write k = w(k)(1 + Pt). Then

    K = k^(P^(a-1)) = w(k)(1 + Pt)^(P^(a-1)) ≡ zeta (mod P^a).

So y := K/zeta - 1 has v_P(y) >= a.

Next, zeta^P = zeta because P ≡ 1 (mod d). The factors of C_d(K^P) and C_d(K) at the other roots zeta' are units, and they agree mod P^a because K^P ≡ K. Therefore

    C_m(k) = C_d(K^P)/C_d(K) ≡ (K^P - zeta^P)/(K - zeta) = zeta^(P-1) [(1+y)^P - 1]/y   (mod P^(a+1)).

Expanding, [(1+y)^P - 1]/y = P + sum_{j=2}^{P-1} C(P,j) y^(j-1) + y^(P-1).
- Each middle term is divisible by P y, so by P^(a+1).
- The last term has valuation at least (P-1)a >= a + 1.

Also zeta^(P-1) = 1. Hence C_m(k) ≡ P (mod P^a).

**Assembling.** Every prime power q^b || m with q ≠ P divides d, and d | P - 1, so P ≡ 1 (mod q^b). The CRT residue is therefore P when ord_P(k) = d, and 1 otherwise.

**Prime powers.**
- For m = p^e with p odd: m_q = 1, so (B2) means p | C_1(K) = K - 1, that is, k ≡ 1 (mod p). Then K ≡ 1 (mod p^e), and C_{p^e}(k) = 1 + K + ... + K^(p-1) ≡ p (mod p^e).
- For m = 2^e: C_m(k) = k^(2^(e-1)) + 1.
  - For k even, 2^(e-1) >= e gives C_m(k) ≡ 1.
  - For k odd and e >= 2, k^(2^(e-1)) ≡ 1 (mod 2^(e+1)) gives C_m(k) ≡ 2.

QED.
