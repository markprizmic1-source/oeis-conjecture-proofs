# Bala's sum families A357565, A357566, A357671–A357674: the level-1 (mod p⁵) conjectures

Mark Vladimir Prizmic, December 2026.

For m ≥ 1 and e ≥ 1, put

    S_e(n) = Σ_{k=0}^{mn} C(n+k−1, k)^e.

By the hockey-stick identity, S_1(n) = C((m+1)n, n). Throughout, p ≥ 7 is prime, H^{(s)} = Σ_{j<p} j^{−s}, and

    λ = −p²·H^{(2)}/2,   so v_p(λ) ≥ 3.

**Lemma A (Jacobsthal with explicit cubic term; proved in `balanced_binomials.md`).**

    C(Ap, Bp) ≡ C(A, B)·(1 + λ·AB(A−B))   (mod p⁵).

**Lemma B (two harmonic identities).**

- (a) 2p·H(1,2) ≡ 3H^{(2)} (mod p³), where H(1,2) = Σ_{i<j} 1/(i j²).
- (b) H(1,1,2) ≡ 0 (mod p).

*Proof.* Use Legendre's identity Σ_{j=0}^{p} (−1)^j C(p,j) C(p+j,j) = P_p(−1) = −1. For 0 < j < p,

    C(p,j)·C(p+j,j) = (−1)^{j−1} (p/j)(1 + p/j) Π_{i<j}(1 − p²/i²).

So Legendre's identity becomes

    C(2p,p) − 2 = −p(H + pH^{(2)} − p²H(2,1))   (mod p⁵).

Expanding C(2p,p) = 2·exp(Σ_i log(1 + p/i)) gives C(2p,p) − 2 ≡ 2pH − p²H^{(2)} (mod p⁵). Two standard facts, both valid for p ≥ 7, finish the argument:

- pairing j with p − j gives pH ≡ −p²H^{(2)}/2 (mod p⁵);
- reflection gives H(2,1) ≡ −H(1,2) (mod p²), because H(1,3) ≡ H(2,2) ≡ 0 (mod p).

Together these yield (a). For (b), Vandermonde's identity Σ_j C(p,j)² = C(2p,p) gives H^{(2)} − 2pH(1,2) + 4p²H(1,1,2) ≡ −2H^{(2)} (mod p³). Combined with (a), this forces p²H(1,1,2) ≡ 0 (mod p³). ∎

**Proposition (level-1 weights).** For p ≥ 7 and every m ≥ 1:

    S_2(p) ≡ S_2(1)·(1 − 2m²·λ)   and   S_3(p) ≡ S_3(1)·(1 + m(m+2)·λ)   (mod p⁵),

where S_e(1) = m + 1.

*Proof.* Split the sum over k into multiples of p and the rest.

**Multiples of p.** For k = pk′ with 0 ≤ k′ ≤ m, Lemma A gives C(p+pk′−1, pk′) = C(p(k′+1), pk′)/(k′+1) ≡ 1 + λk′(k′+1). These terms contribute

- (m+1) + 2λ·m(m+1)(m+2)/3 to S_2(p);
- (m+1) + λ·m(m+1)(m+2) to S_3(p).

**Non-multiples.** For k = pk′ + j with 0 ≤ k′ < m and 0 < j < p, factorial bookkeeping gives

    C(p+k−1, k) = (p(k′+1)/j)·E,   E = Π_{t>j}(1 + pk′/t)·Π_{t<j}(1 + p(k′+1)/t).

In particular log E ≡ p(H_{j−1} − k′/j) + O(p²).

- **Cubes.** The non-multiple terms are p³(k′+1)³·Σ_j j^{−3}(1 + 3p(…)), which is ≡ 0 (mod p⁵) because H^{(3)} ≡ 0 (mod p²), H(1,3) ≡ 0 and H^{(4)} ≡ 0 (mod p). This proves the S_3 claim.
- **Squares.** Expanding E² to order p² gives

      Σ_j j^{−2} E² ≡ H^{(2)} + 2p·H(1,2) + 4p²·H(1,1,2) ≡ 4H^{(2)}   (mod p³),

  by Lemma B. This is independent of k′. So the non-multiple terms contribute 4p²H^{(2)}·m(m+1)(2m+1)/6 = −8λ·m(m+1)(2m+1)/6.

Adding the two parts:

    S_2(p) − (m+1) ≡ λ·m(m+1)·[2(m+2)/3 − 4(2m+1)/3] = −2m²(m+1)·λ.   ∎

## Consequences: the Conjecture 1 statements and the level-1 parts of Conjecture 3 (p ≥ 7)
Weights add under products and must cancel under linear combinations, exactly as in the balanced-binomial theorem. Here S_1 = C((m+1)n, n) has weight m(m+1), S_2 has weight −2m², and S_3 has weight m(m+2).

| Entry | Statement | Weight check |
|---|---|---|
| A357671 (m = 1) | a(p) = S_1 + S_2 ≡ 2(1+2λ) + 2(1−2λ) = 4 (mod p⁵) | ✓ |
| A357673 (m = 2) | 4S_1 + 3S_2: 4·3·6λ + 3·3·(−8λ) = 0 | ✓ |
| A357671/3 Conj 3 (general m) | 2m·S_1 + (m+1)·S_2: 2m(m+1)·m(m+1) − (m+1)²·2m² = 0 | ✓ |
| A357672 (m = 1), Conj 3 | S_1^{2m}·S_2^{m+1}: 2m·m(m+1) + (m+1)(−2m²) = 0 | ✓ |
| A357674 Conj 3 | same form as A357672 (Conj 1 was already proved in OEIS Open) | ✓ |
| A357565 Conj 1 (m = 1), Conj 3 | (m+2)·S_2 + 2m·S_3: (m+1)(m+2)(−2m²) + 2m(m+1)·m(m+2) = 0 | ✓ |
| A357566 Conj 1 (m = 1), Conj 3 | S_2^{m+2}·S_3^{2m}: (m+2)(−2m²) + 2m·m(m+2) = 0 | ✓ |

Hence a(p) ≡ a(1) (mod p⁵) for every prime p ≥ 7 in all of these, and for every m in the Conjecture 3 forms.

## Scope and prior art
**Not proved here:**

- primes p ∈ {3, 5}, where Bala claims p = 3 for some entries and excludes p = 5 for others;
- the level-r (r ≥ 2) conjectures mod p^{3r+3}. These need the analogue of the Proposition at level r. The weights are numerically the same (`s2.py`, p = 7, r = 2).

**Already proved elsewhere:** A357565 Conjecture 2 and A357674 Conjecture 1 are proved in the OEIS Open benchmark. As of 2 Dec 2026, open-math-agents and laurits-rognerud do not list A357565/6 or A357671–4.

## Verification
`sums_r1.py` checks all four forms (two linear, two product) for m = 1..4 and every prime 7 ≤ p < 48, and checks Lemma B(a). `s2.py` reproduces the weights −2m² and m(m+2) numerically.

## Addendum: exact prime ranges and the small primes
The stated prime ranges, checked against the OEIS text on 2 Dec 2026, are:

- **Conjecture 3**, the general-m level-1 statements, are claimed for p ≥ 7 in A357565, A357671, A357672, A357673 and A357674. **They are fully proved above.** A357566 Conjecture 3 is claimed for p ≥ 5, so only its p = 5 case (all m) remains open.
- **Conjecture 1** is claimed for the following small primes, each a single finite check:

  | Entry | Small primes claimed |
  |---|---|
  | A357565 | 3 |
  | A357566 | 3 |
  | A357672 | 3 |
  | A357673 | 3 and 5 |
  | A357674 | 3 and 5 |
  | A357671 | none (claimed only for p ≥ 7) |

  Direct computation confirms each of these. It also confirms the stated exceptions: p = 5 genuinely fails for A357565, A357566 and A357672, and p = 3, 5 fail for A357671. **So Conjecture 1 is now completely proved in all six entries.**

**Level r ≥ 2 (Conjecture 2), numerical status.** The modulus p^{3r+3} holds for p = 5 and p = 7 at r = 2.

At p = 3, the general-m linear forms can fail. For example, with m = 1, 2·C(2n,n) + 2·S_2(n) has 3-adic valuation 7 < 9 at r = 2. This is consistent with Bala restricting A357671 Conjecture 2 to p ≥ 5. The stated p = 3 claims of A357565, A357672, A357673 and A357674 hold numerically at r = 2, 3.

The level-r proof remains open here. A357565 Conjecture 2 is proved in OEIS Open.
