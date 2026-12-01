# Hypothesis Q, part 2: the A005259 half (A357507), p = 5, and independent checks

This continues proof_Q.md (§§0–6 there; notation as there). B′ = A005259 = Σ_k C(n,k)²C(n+k,k)².

**Result.** For every prime p ≥ 7 and every r ≥ 2, modulo p^{3r+3}:
- B′(p^r) − B′(p^{r−1}) ≡ 42 d₃ p^{3r−3},
- B′(p^r − 1) − B′(p^{r−1} − 1) ≡ −6 d₃ p^{3r−3}.

With proof_Q.md and Theorem 2 of proof.md, this proves Bala's p^{3r+3} conjecture for **A357507** for all p ≥ 7 and r ≥ 2. All three Apéry-type conjectures (A352655, A357506, A357507) are now proved for p ≥ 7. Unlike the A005258 half, this part uses **no** multiple-harmonic-sum congruences.

## 1. Symmetry and the target Q\*′

Let F′(x,k) = C(x,k)²C(x+k,k)² and 𝔅′(x) = Σ_k F′(x,k).
- Termwise F′(−1−n, k) = F′(n, k), so **𝔅′(−1−n) = B′(n)**.
- Hence B′(pQ − 1) = 𝔅′(−pQ) and B′(Q − 1) = 𝔅′(−Q), where Q = p^{r−1}.

**Theorem Q\*′.** For p ≥ 7, ν ≥ 1 and N = ±p^ν:

  𝔅′(pN) − 𝔅′(N) ≡ (d₃/2) N³ (17𝔅′(N) − 𝔅′(N−1))  (mod p^{3ν+6}).

*Q\*′ implies the result.* Use B′(Q) ≡ 5 and B′(Q−1) ≡ 1 (mod p³); see §5.
- At N = Q the right side is ≡ (d₃/2)Q³(85 − 1) = 42 d₃ Q³.
- At N = −Q it is ≡ (d₃/2)(−Q³)(17 − 5) = −6 d₃ Q³.

## 2. Kernel

As in proof_Q.md §2, 𝔅′(pN) = Σ_j F′(N,j)·e^{Ψ′}·P′(pN, pj), with:
- Ψ′ = 2L(N+j) − 4L(j) − 2L(N−j). We have Ψ′(N,0) = Ψ′(0,j) = 0. The cubic part is **12 d₃ N² j**, and the quintic part is d₅(20N⁴j + 40N²j³).
- P′_s = [(X−Y)↓_s/(Y+1)↑_s]² · [(X+Y+1)↑_s/(Y+1)↑_s]², which lies in 1 + (X−Y)²ℤ_p[[X,Y]].
- By telescoping:
  - **P′_s(0,Y) = (Y/(Y+s))²**, the same as for A005258. Hence c′_{0b} = c_{0b}: c₀₀ = p²H(2), c₀₁ = −2p³H(3), c₀₂ = 3p⁴H(4).
  - **∂_X Q′_s(0,Y) = 2/(Y+s)³**. Hence c′₁₀ = 2p³H(3) and c′₁₁ = −6p⁴H(4), with no depth-2 sums. Also c′₂₀ ∈ p⁴ℤ_p.

## 3. Moments: a three-dimensional basis

The polynomial moments M′_b(N) = Σ_j F′(N,j) j^b do **not** reduce to 𝔅′(N) and 𝔅′(N−1) alone. The correct basis is {𝔅′(N), 𝔅′(N−1), M′₁(N)}.

**Lemma M′.** For all N ∈ ℤ:
- **(i)** M′₂ = 2N(N+1)M′₁ − (N²(17N+12)/12)·𝔅′(N) + (N³/12)·𝔅′(N−1).
  - Certificate: G(N,j) = (j⁴(4N+3j)/(3(N+j)²))·F′(N,j) = (j²(4N+3j)/3)·C(N,j)²C(N+j−1,j−1)². This is polynomial in N and vanishes at both ends of the support, for N of either sign. See cert3.py.
  - We found it after the moment-basis search bp_rel.py turned up the relation.
- **(ii)** Write W = N² + N. For m ≥ 0:
  −(m+2)M′_{m+3} + (C(m,2) − 1 + 2W)M′_{m+2} + (2W − C(m,3))M′_{m+1} − W²M′_m + Σ_{k≥4}(−1)^k C(m,k) M′_{m+4−k} = 0.
  - This comes from (j+1)⁴F′(N,j+1) = (N−j)²(N+j+1)²F′(N,j).
  - The denominators m+2 do not depend on N, so the recursion is valid for every N and b.
- **(iii)** For b ≥ 3, M′_b ∈ N³ℤ₍p₎[N]·𝔅′(N) + N³ℤ₍p₎[N]·𝔅′(N−1) + N²ℤ₍p₎[N]·M′₁, up to the factor ∏_{m<b−2} (m+2)^{−1}.
  - By induction: at m = 0 the M′₁ terms cancel and the N²𝔅′ terms cancel. For m ≥ 1, M′₁ and M′₂ only enter multiplied by W or W².
- **(iv)** v_p(M′₁(±p^ν)) ≥ ν, termwise, since v(F′(N,j)) ≥ 2(ν − v_p(j)).

## 4. Taylor coefficients

Write Σ κ_{ab}N^a M′_b = U(N)𝔅′(N) + V(N)𝔅′(N−1) + 𝒲(N)M′₁(N). Here 𝒲 is the coefficient of the third basis element M′₁ (not to be confused with W = N² + N in §3). Let Ū = U − 1 − (17/2)d₃N³ and V̄ = V + (1/2)d₃N³. The symbolic computation n4symB2.py gives:

| N^k | Ū and V̄ | 𝒲 (coefficient of M′₁) | needed |
|---|---|---|---|
| 0, 1, 2 | exactly 0 | 0, 0, (6c₀₀ − 3c₀₁ + c₀₂ + 36d₃)/3 | Ū, V̄ exactly 0; 𝒲₂ ≡ 0 mod p⁶ |
| 3 | ±(6c₀₀ − 3c₀₁ + c₀₂ + 36d₃)/24 | (2c′₁₀ − c′₁₁)/1 | Ū, V̄ ≡ 0 mod p⁶ |
| 4 | combinations of c₀₁, c₀₂, c′₁₀, c′₁₁ | involves c₀₁, c₀₂, c′₂₀ | ≡ 0 mod p⁵ |
| 5 | combinations of c₀₁, c₀₂, c′₁₁, c′₂₀ | 2c′₁₁ | ≡ 0 mod p⁴ |
| ≥ 6 | v ≥ 3 | v ≥ 3 | v ≥ 9 − k |

(The 𝒲 column is the D₁-coefficient printed by n4symB2.py, multiplied by 6.)

How each condition is met:
- **N³:** this is the **same** identity as for A005258, 36d₃ ≡ −6c₀₀ + 3c₀₁ − c₀₂ (mod p⁶). It is Lemma 2's series for d₃ to n = 4 (proof_Q.md §5).
- **N⁴ and N⁵:** every constant involved has v ≥ 5 or v ≥ 4:
  - v(c₀₁) ≥ 5 because H(3) ≡ 0 (mod p²);
  - v(c₀₂) ≥ 5 because H(4) ≡ 0 (mod p) for p ≥ 7;
  - v(c′₁₀) ≥ 5;
  - v(c′₁₁) ≥ 5;
  - v(c′₂₀) ≥ 4.

  So both conditions hold automatically.
- **M′₁ term:** by Lemma M′(iv), v(𝒲_k N^k M′₁) ≥ v(𝒲_k) + (k+1)ν.
  - This is ≥ 3ν + 6 since 𝒲₀ = 𝒲₁ = 0, v(𝒲₂) ≥ 6, v(𝒲₃) ≥ 5, and v(𝒲_k) ≥ 3 for k ≥ 4.
  - So no finer information about M′₁ is needed. Numerically M′₁ ≡ N(5𝔅′(N) − 𝔅′(N−1))/6 (mod p^{ν+3}), but this is not used.
- **Exact vanishing at N⁰–N²:**
  - κ₀₁ = κ₁₀ = 0;
  - 𝒲₁ = κ₁₁ + 2κ₀₂ = −2c₀₀ + 2c₀₀ = 0;
  - U₂ = κ₂₀ − κ₀₂ = c₀₀ − c₀₀ = 0;
  - V₂ = 0.

  Higher moments are O(N²M′₁, N³𝔅′) by Lemma M′(iii).

frobB2.py checks this numerically (exact rationals, kernel to total degree 7–8):
- p = 7, 11: 𝒲_k has v ≥ 8 for k ≥ 2;
- Ū, V̄: v ≥ 9 at N³, ≥ 10 at N⁴, ≥ 5 at N⁵, ≥ 6 from N⁶ on.

## 5. Tail and base cases

**The tail** (a + b ≥ 7) follows as in proof_Q.md §6, and it is simpler: the recursion of Lemma M′(ii) has N-independent denominators, so no "b > |N|" case split is needed. The only losses are λ_b ≤ v_p((b−1)!).

**For p = 7:** v(d₇) = 5 and v(d₉) = 9. The case N = ±7 is the direct computation of B′(49) and B′(48) (verify_Q.py).

**Base facts** (elementary):
- B′(p−1) = 1 + Σ_{k≥1}(p²/k²)(1 + O(p)) ≡ 1 (mod p³);
- B′(p) ≡ 1 + C(2p,p)² + p²H(2) ≡ 5 (mod p³).

Q\*′ at levels 2, …, s then gives B′(p^s) ≡ 5 and B′(p^s − 1) ≡ 1 (mod p³). ∎

## 6. p = 5 (both sequences)

- The low-part coefficient conditions **still hold numerically** for p = 5:
  - frob2.py 5 8: v = 10, 8, 4, 6, 5, 4 at N³ … N⁸;
  - frobB2.py 5 8: Ū, V̄ have v = 11, 12, 4, 6, 7, 7 at N³ … N⁸, and 𝒲 has v ≥ 7 for k ≥ 2.

  The thresholds 6, 5, 4, 3, 2, 1 are met, and N⁵ is exactly at 4.
- But the general-p proof uses facts that fail at p = 5:
  - H(4) ≢ 0 (mod 5);
  - v(d₅) = 3;
  - the n = 6 term of d₃ has v = 5;
  - M₁ for A005258 carries a 1/5;
  - the factor (N−5) appears in A005258's moment denominators.

  A proof for p = 5 would be a fixed-prime certified computation (explicit 5-adic constants plus truncation error bounds). That is plausible, but **not written up**.
- **Direct verification** (check_qstar_nu2.py): Q\* and Q\*′ hold at N = ±25 and ±125. Together with r = 2, this means Bala's three conjectures are verified for p = 5 with r = 2, 3, 4.

## 7. Independent check (check_qstar_nu2.py)

This uses exact big-integer arithmetic, and the proved symmetries for negative N.

| p | N | v(Q\* residual) | v(Q\*′ residual) | required |
|---|---|---|---|---|
| 7 | +49 | 15 | 15 | 12 |
| 7 | −49 | 16 | 15 | 12 |
| 11 | +121 | 15 | 15 | 12 |
| 11 | −121 | 15 | 15 | 12 |
| 5 | +25 | 15 | 14 | 12 |
| 5 | −25 | 15 | 14 | 12 |
| 5 | +125 | 20 | 19 | 15 |
| 5 | −125 | 20 | 19 | 15 |

Every case has a margin of at least 3 over the required 3ν + 6. This supports the tail estimates.

## Status

| Sequence | Result |
|---|---|
| A352655 | Proved for p ≥ 7, r ≥ 2. For p = 5, verified for r = 2, 3, 4. |
| A357506 | Proved for p ≥ 7, r ≥ 2. For p = 5, verified for r = 2, 3, 4. |
| A357507 | Proved for p ≥ 7, r ≥ 2 (this file). For p = 5, verified for r = 2, 3, 4. |

- The A005258 half (proof_Q.md) cites two congruences: Z.-H. Sun 2000 and Zhao 2008.
- The A005259 half (this file) cites nothing.
