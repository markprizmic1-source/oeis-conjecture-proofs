# Balanced binomial combinations: A357509, A357568, A357569 — Bala's level-r conjectures mod p^{3r+3}

Mark Vladimir Prizmic, December 2026.

For integers j, k ≥ 1, put K = k²(k−1), J = j²(j−1) and

    u(n) = K·C(jn, n) − J·C(kn, n).

A357509 is the case (j, k) = (3, 2): there K = 4 and J = 18, so u = 2·a. The r = 1 conjecture, u(p) ≡ u(1) (mod p⁵), is already proved; the entry cites Helou–Terjanian and Aidagulov–Alekseyev. Bala's remaining conjecture is that for r ≥ 2,

    u(p^r) ≡ u(p^{r−1}) (mod p^{3r+3}).

**Theorem.** The congruence holds for all j, k ≥ 1 and r ≥ 2 when p ≥ 7, and for r ≥ 3 when p = 5.

The case p = 5, r = 2 was checked numerically for (j,k) ∈ {(3,2), (5,2), (4,3), (7,5), (6,4)} but is not proved here.

## Lemma (scaled Jacobsthal with an explicit cubic term)
Let p ≥ 7, r ≥ 1 and N = p^r. Define

    λ_r = −(N²/2)·Σ_{1≤u<N, p∤u} u^{−2},   so v_p(λ_r) ≥ 3r.

Then for all integers A > B ≥ 1,

    C(AN, BN) / C(AN/p, BN/p) ≡ 1 + λ_r·AB(A−B)   (mod p^{5r}).

**Notation.** Write S_s(B) = Σ_{i≤BN, p∤i} i^{−s} and m = A − B.

*Proof.* The ratio equals Π_{i≤BN, p∤i} (1 + mN/i), so

    log R = Σ_{s≥1} (−1)^{s+1} (mN)^s S_s(B)/s.

Three facts about the sums S_s, each for p ≥ 7:

- **Fact 1.** S_k(1) ≡ 0 (mod p^r) whenever p−1 ∤ k. Multiplying the units mod p^r by a unit g with g^k ≢ 1 (mod p) permutes them.
- **Fact 2.** Pairing u with N − u gives 2S_3(1) = −3N·S_4(1) − …, hence v_p(S_3(1)) ≥ 2r.
- **Fact 3.** Splitting into blocks, S_s(B) = B·S_s(1) − sN·(Σ_{t<B} t)·S_{s+1}(1) + …. Hence:
  - S_2(B) ≡ B·S_2(1) (mod p^{3r});
  - v_p(S_3(B)) ≥ 2r;
  - v_p(S_4(B)) ≥ r.

Now treat the terms of log R in turn.

- **s = 1.** Pairing i with BN − i gives 2S_1(B) = −BN·S_2(B) − (BN)²S_3(B) − (BN)³S_4(B) − ⋯. So mN·S_1(B) ≡ −(mB N²/2)·S_2(B) (mod p^{5r}).
- **s = 2** is −m²N²S_2(B)/2.
- **s ≥ 3** has valuation at least 5r for s = 3, 4 by the facts above, and at least sr − v_p(s) ≥ 5r for s ≥ 5.

Adding these, using B + m = A and Fact 3:

    log R ≡ −(N²/2)·mA·S_2(B) ≡ λ_r·AB(A−B)   (mod p^{5r}).

Finally exponentiate, using v_p(λ_r²) ≥ 6r. ∎

## Proof of the theorem
Set N = p^r and C′_j = C(jp^{r−1}, p^{r−1}). The Lemma with (A, B) = (j, 1) gives

    C(jN, N) = C′_j·(1 + λ_r·j(j−1)) + O(p^{5r}).

Iterating Jacobsthal's congruence gives C′_j ≡ C(j, 1) = j (mod p³) for r ≥ 2. Therefore

    u(p^r) − u(p^{r−1}) ≡ λ_r·[K·C′_j·j(j−1) − J·C′_k·k(k−1)]
                       ≡ λ_r·[k²(k−1)·j²(j−1) − j²(j−1)·k²(k−1)]
                       ≡ 0   (mod p^{3r+3}).

This works because v_p(λ_r) ≥ 3r, the bracket vanishes mod p³, and the error terms O(p^{5r}) satisfy 5r ≥ 3r + 3 for r ≥ 2. ∎

**The case p = 5.** Fact 1 fails for k = 4 = p − 1, so S_4 is only a unit. The error terms then have valuation at least 4r, which is enough only when r ≥ 3.

**Remark (r = 1).** The same Lemma at r = 1 gives a short proof of the known case: for p ≥ 7 and all j, k ≥ 1, u(p) ≡ u(1) (mod p⁵), because C(j,1) = j exactly. Here λ₁ = −p²H^{(2)}_{p−1}/2, in agreement with Helou–Terjanian.

## Verification
`a357509.py` checks:

- the Lemma at p = 7, r = 2;
- the theorem for p ∈ {5, 7, 11, 13} and r ∈ {2, 3}, with five (j, k) pairs each.

The valuation of u(p^r) − u(p^{r−1}) is often exactly 3r + 3, so the modulus is sharp.

**Prior art.** As of 2 Dec 2026, neither open-math-agents nor laurits-rognerud/bala-apery-supercongruences lists A357509. The OEIS entry records only the r = 1 proof.

## General form, covering A357568 and A357569
**Theorem (balanced products).** Let

    u(n) = Σ_i c_i Π_t C(A_{it} n, B_{it} n)^{e_{it}},

with integers c_i, e_{it} ≥ 0 and A_{it} > B_{it} ≥ 1. Put P_i = Π_t C(A_{it}, B_{it})^{e_{it}} and w_i = Σ_t e_{it} A_{it} B_{it} (A_{it} − B_{it}). Suppose the combination is balanced:

    Σ_i c_i · P_i · w_i = 0.

Then u(p^r) ≡ u(p^{r−1}) (mod p^{3r+3}) for p ≥ 7 and r ≥ 2, and for p = 5 and r ≥ 3. At r = 1 the same argument gives u(p) ≡ u(1) (mod p⁵) for p ≥ 7.

*Proof.* By the Lemma, each product changes from level r−1 to level r by a factor 1 + λ_r·w_i + O(p^{5r}). Its value at level r−1 is ≡ P_i (mod p³), by Jacobsthal when r ≥ 2, or exactly P_i when r = 1. So u(p^r) − u(p^{r−1}) ≡ λ_r·Σ_i c_i P_i w_i ≡ 0 (mod p^{3r+3}). ∎

**Applications.**

- **A357509**, and Bala's (j,k)-family in that entry: the products C(jn,n) and C(kn,n) have w = j(j−1) and k(k−1). The combination is balanced.
- **A357568**, 9·C(2n,n)^k − k·2^k·C(3n,n): the check is 9·2^k·(2k) − k·2^k·3·6 = 0. This proves **Conjecture 2 (all k ≥ 1)** and **Conjecture 1 (k = 2)** for p ≥ 7 (r ≥ 2) and for p = 5 (r ≥ 3).
- **A357569**, 2·C(3n,n)^k − k·3^{k+1}·C(2n,n): the check is 2·3^k·(6k) − k·3^{k+1}·2·2 = 0. This proves **Conjecture 2 (all k)** in the same ranges.
  - Conjecture 1 (k = 2) was already proved, in the OEIS Open paper (Adamczewski, arXiv:2608.11941, Appendix A).

**Not covered:** Bala states Conjecture 1 for all p ≥ 3. The cases p = 3 (all r) and p = 5 with r = 2 are only numerical here. `balanced.py` checks:

- k = 1..4 for both families, plus (j,k) = (5,2) for A357509;
- p ∈ {3, 5, 7, 11, 13} and r ∈ {2, 3}.

Every check passes, with valuation excess ≥ 0 over 3r+3.

**Prior art.** OEIS Open solved only A357569 Conjecture 1. Neither open-math-agents nor laurits-rognerud lists A357509 or A357568.
