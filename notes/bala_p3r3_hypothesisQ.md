# Hypothesis Q for the Apéry numbers A005258: a proof for p ≥ 7

**Result.** For every prime p ≥ 7 and every r ≥ 2:

  B(p^r) − B(p^{r−1}) ≡ 15 d₃ p^{3r−3}  and  B(p^r − 1) − B(p^{r−1} − 1) ≡ −15 d₃ p^{3r−3}  (mod p^{3r+3}).

Here B = A005258 = Σ_k C(n,k)²C(n+k,k), and d₃ is the Γ_p coefficient of proof.md, Lemma 2 (d₃ ≡ −p³B_{p−3}/9 mod p⁴).

**Consequences** (via Theorem 2 of proof.md):
- Bala's p^{3r+3} conjectures for **A352655** and **A357506** hold for all p ≥ 7 and r ≥ 2.
- For p = 5 they are verified for r = 2, 3 only.
- **A357507** (built on A005259) remains open; see §7.

Status of the inputs:
- Two cited congruences (Z.-H. Sun 2000; J. Zhao 2008) are used in §5. Both were re-verified numerically for 7 ≤ p ≤ 53.
- Everything else is proved here.
- Scripts in this folder: qstar.py, frob2.py, n4sym.py, cert.py, gammap.py.

## 0. Notation
- F(x,k) = C(x,k)²C(x+k,k), with generalized binomials, for x ∈ ℤ and k ≥ 0.
- 𝔅(x) = Σ_{k≥0} F(x,k). This is a finite sum, since F(x,k) = 0 for k > max(x, −1−x).
- For n ≥ 0, 𝔅(n) = B(n).
- L(M) = log(−Γ_p(1+pM)) = Σ_{t odd} d_t M^t (proof.md, Lemma 2).
- ν = v_p(N) for the integers N = ±p^ν that we use.

## 1. Symmetry: two statements become one

**Lemma 1.** 𝔅(−1−n) = (−1)ⁿ B(n) for n ≥ 0.

*Proof.*
- First, F(−1−n, k) = (−1)^k C(n,k) C(n+k,k)².
- Next, (−1)ⁿ Σ_k (−1)^{n−k} C(n,k)C(n+k,k)·C(n+k,k) = (−1)ⁿ B(n). To see this, expand C(n+k,k) = Σ_i C(n,i)C(k,i).
- Then use the shifted-Legendre identity Σ_k (−1)^{n−k} C(n,k)C(n+k,k)C(k,i) = C(n,i)C(n+i,i). It is the coefficient comparison of P̃_n(x) = Σ_k (−1)^{n−k}C(n,k)C(n+k,k)x^k = Σ_i C(n,i)C(n+i,i)(x−1)^i. ∎

Put Q = p^{r−1}, which is odd. Then B(pQ − 1) = 𝔅(−pQ) and B(Q − 1) = 𝔅(−Q). So both lines of Q are statements about 𝔅(pN) − 𝔅(N) at N = ±Q.

**Theorem Q\*.** For p ≥ 7, ν ≥ 1 and N = ±p^ν:

  𝔅(pN) − 𝔅(N) ≡ 3 d₃ N³ (2𝔅(N) − 𝔅(N−1))  (mod p^{3ν+6}).

*Q\* implies Q.* Take N = Q:
- B(Q) ≡ 3 and B(Q−1) ≡ 1 (mod p³), by §6.
- So the right side is ≡ 15 d₃ Q³ (mod p^{3r+3}).

Take N = −Q:
- 𝔅(−Q) = B(Q−1) ≡ 1, and 𝔅(−Q−1) = −B(Q) ≡ −3.
- So the right side is ≡ −15 d₃ Q³.

(Numerically Q\* holds for **every** integer N: mod p⁵N³ when p ∤ N, and mod p⁷N³ when p | N. See qstar.py.)

## 2. Block decomposition (the kernel)

Write k = pj + s with 0 ≤ s < p. Lemma 1 of proof.md extends to C(pA, pB) = C(A,B)·G(pA)/(G(pB)G(p(A−B))) for all A ∈ ℤ: both sides are continuous in A ∈ ℤ_p and agree on a dense set. Elementary Pochhammer algebra then gives

  𝔅(pN) = Σ_j F(N,j)·Φ(N,j),  Φ = e^{Ψ(N,j)}·P(pN, pj),

with:
- Ψ(N,j) = L(N) + L(N+j) − 3L(j) − 2L(N−j);
- P(X,Y) = Σ_{s=0}^{p−1} P_s(X,Y), where P_s = [(X−Y)↓_s / (Y+1)↑_s]² · (X+Y+1)↑_s / (Y+1)↑_s.

This holds for all N ∈ ℤ, positive or negative, with finite support in j.

Facts:
- **(K1)** Ψ(N,0) = 0 and Ψ(0,j) = 0, using the oddness of L. The cubic part of Ψ is d₃(9N²j − 3Nj²).
- **(K2)** Each P_s with s ≥ 1 lies in (X−Y)²·ℤ_p[[X,Y]], because the denominators Y+i with i < p are units. So P − 1 = p²(N−j)² Σ_{a,b} q_{ab} p^{a+b} N^a j^b with q_{ab} ∈ ℤ_p.
- **(K3)** Explicit values (proofs by telescoping):
  - P_s(0,Y) = (Y/(Y+s))², hence q_{0b} = (b+1)(−1)^b H(b+2), where H(n) = Σ_{k<p} k^{−n};
  - ∂_X Q_s(0,Y) = 1/(Y+s)³ − h_{s−1}(Y)/(Y+s)², with h_{s−1}(Y) = Σ_{i<s} 1/(Y+i).
  - Hence q₁₀ = H(3) − S with S = Σ_{1≤i<s≤p−1} 1/(i s²), and q₁₁ = −3H(4) + T with T = Σ_{i<s} [1/(i²s²) + 2/(i s³)].
- **(K4)** Write c_{ab} = p^{2+a+b} q_{ab}. Every coefficient κ_{ab} of Φ − 1 = Σ κ_{ab} N^a j^b has v_p(κ_{ab}) ≥ 3. For p ≥ 11 and a + b ≤ p−4, v_p(κ_{ab}) ≥ a + b; this uses v_p(d_t) ≥ t for t ≤ p−4, read off Lemma 2's series. The series for Φ converges absolutely on ℤ_p².

So, exactly:

  𝔅(pN) − 𝔅(N) = Σ_{(a,b) ≠ (0,0)} κ_{ab} N^a M_b(N),  with M_b(N) = Σ_j F(N,j) j^b.

## 3. Moments

**Lemma M.** For all N ∈ ℤ:
- (i) 5 M₁(N) = N(3𝔅(N) + 𝔅(N−1)).
  - Telescoping certificate: G(N,j) = −4j³F(N,j)/(N(N+j)) = −4j²C(N,j)²C(N+j−1,j−1)/N, which is polynomial in N. See cert.py.
- (ii) For m ≥ 0:
  (N−1−m)M_{m+2} + (C(m,2) + N² + 2N)M_{m+1} − (C(m,3) + N²(N+1))M_m + Σ_{k≥4} (−1)^k C(m,k) M_{m+3−k} = 0.
  - This comes from summing (j+1)³F(N,j+1) j^m = (N−j)²(N+j+1)F(N,j) j^m over j.
- (iii) Consequently:
  - M₂ = N²[(2N−1)𝔅 − (N+2)𝔅′]/(5(N−1));
  - Σ_j F(N,j)(N−j)² = N³(𝔅 − 3𝔅′)/(5(N−1));
  - for 3 ≤ b and as long as the denominators N−1−m are nonzero, M_b ∈ N³·p^{−λ_b}(ℤ_p𝔅 + ℤ_p𝔅′), where λ_b = Σ_{2≤c<b} v_p(N−c).

  Here 𝔅 = 𝔅(N) and 𝔅′ = 𝔅(N−1). For |N| = p^ν and b ≤ p^ν, λ_b = v_p((b−1)!).
- (iv) Crude bound: v_p(M_b(N)) ≥ 2ν for b ≥ 2.
  - The j-th term has v ≥ 2(ν − v_p(j)) + b·v_p(j). For N = −p^ν, use carries in C(p^ν−1+j, j).

## 4. The low part: Taylor coefficients in N

For the finitely many (a,b) with a + b ≤ 6, Lemma M writes Σ κ_{ab}N^aM_b(N) = U(N)𝔅(N) + V(N)𝔅(N−1). Here U and V are rational in N, with poles only at N ∈ {1,…,5}; for p ≥ 7 these are units, so U and V are p-adically analytic on pℤ_p. The symbolic expansion n4sym.py uses the kernel truncated to the relevant precision (§5 explains why the omitted terms are negligible). It gives, with 𝒰 := U − 6d₃N³ and 𝒱 := V + 3d₃N³:

- **N⁰, N¹, N²: exactly 0.**
  - N¹ vanishes because κ₁₀ = κ₀₁ = 0, by (K1)–(K2).
  - N² vanishes because the only contributions are c₀₀(N²𝔅 − 2N·M₁ + M₂), and by Lemma M(iii) this sum is O(N³).
- **N³:** [N³]𝒰 = −(6c₀₀ − 3c₀₁ + c₀₂ + 36d₃)/30 and [N³]𝒱 = (6c₀₀ − 3c₀₁ + c₀₂ + 36d₃)/10.
- **N⁴:** both are unit multiples of 18(3c₀₀ + 2c₁₀ − c₁₁), modulo terms of valuation ≥ 5.
- **N⁵:** both are unit multiples of 108(3c₀₀ + 2c₁₀), modulo terms of valuation ≥ 4.
- **N^k, k ≥ 6:** v ≥ 3, because every κ ≠ κ₀₀ has v ≥ 3 and the Taylor coefficients of the rational functions are p-integral for p ≥ 7.

For N = ±p^ν we need v([N^k]) + kν ≥ 3ν + 6 for all ν ≥ 1. This means exact vanishing for k ≤ 2, and v ≥ 9 − k for k ≥ 3. So it remains to check k = 3, 4, 5.

## 5. The three congruences among the constants

**(k = 3, mod p⁶).** By Lemma 2 of proof.md, d₃ = −c₀₀/6 + c₀₁/12 − c₀₂/36 + (terms with n ≥ 6). The n ≥ 6 terms have v ≥ 6 for p ≥ 7; at p = 7 the n = 6 term has v = 6 exactly. Hence 36d₃ ≡ −6c₀₀ + 3c₀₁ − c₀₂ (mod p⁶). That is exactly [N³]𝒰 ≡ [N³]𝒱 ≡ 0. So the leading term of Q\* is just the Γ_p series for d₃ written out to n = 4.

Completeness check for k = 3: the omitted kernel terms are listed below; none contributes at N³ modulo p⁶.
- P-terms of degree 5 (v ≥ 5) reach only N^{≥4}.
- c₀₄ j⁶ (v ≥ 6) is negligible.
- d₅- and d₇-terms all carry a factor N together with b ≥ 3, so they reach only N^{≥4}.
- e^Ψ second-order terms and Ψ·(P−1) cross terms have v ≥ 6.

**(k = 4, mod p⁵).** We need 3c₀₀ + 2c₁₀ − c₁₁ ≡ 0 (mod p⁵), i.e.

  3H(2) − 2pS + [2pH(3) + 3p²H(4) − p²T] ≡ 0 (mod p³).

The bracket vanishes mod p³:
- H(3) ≡ 0 (mod p²);
- H(4) ≡ 0 (mod p) for p ≥ 7;
- T = H(2,2) + 2H(3,1) ≡ 0 (mod p). Indeed H(2,2) = (H(2)² − H(4))/2. Also H(3,1) + H(1,3) = H(3)H(1) − H(4) ≡ 0, and reflection k ↦ p−k gives H(3,1) ≡ H(1,3) (mod p).

What remains is **3H(2) ≡ 2p·S (mod p³)**. This follows from two known congruences:
- H(2) ≡ p(2B_{2p−4}/(2p−4) − 4B_{p−3}/(p−3)) (mod p³) [Z.-H. Sun, Discrete Appl. Math. 105 (2000), Thm 5.1];
- S ≡ 3(B_{2p−4}/(2p−4) − 2B_{p−3}/(p−3)) (mod p²) [J. Zhao, Int. J. Number Theory 4 (2008), Thm 3.1].

Both were checked numerically for 7 ≤ p ≤ 53, and the congruence 3H(2) ≡ 2pS itself was checked directly over the same range.

**(k = 5, mod p⁴).** We need 3c₀₀ + 2c₁₀ ≡ 0 (mod p⁴), i.e. 3H(2) ≡ 2pS (mod p²). This is weaker than the k = 4 congruence.

frob2.py also checks the coefficients numerically (exact rationals, p = 7, 11, 13, 17):
- [N³] and [N⁴] come out with v ≥ 9;
- [N⁵] has v = 5 (≥ 4 needed);
- [N⁶] has v ≥ 6;
- [N⁷] has v ≥ 6.

## 6. The tail, and the base cases

**The high part** consists of the terms with a + b ≥ 7. We need v(κ_{ab} N^a M_b(N)) ≥ 3ν + 6.
- **a = 0** (pure P-terms): v(κ) ≥ b.
  - For b ≤ p^ν, Lemma M(iii) gives v ≥ b + 3ν − v_p((b−1)!) ≥ 3ν + 6.
  - For b > p^ν, Lemma M(iv) gives v ≥ b + 2ν ≥ p^ν + 1 + 2ν ≥ 3ν + 6 (p ≥ 7).
- **a ≥ 1, p ≥ 11:**
  - If a + b ≤ p − 4, then v(κ) ≥ a + b ≥ 7 and M_b contributes ≥ min(b,3)·ν, so the bound holds.
  - If a + b ≥ p − 3, then v(κ) ≥ a + b − 2 − log_p(a+b) ≥ 6.
  - In both cases the losses λ_b ≤ (b−1)/(p−1) are absorbed.
- **p = 7:** the needed valuations are v(d₇) = 5 and v(d₉) = 9 (gammap.py). The single case ν = 1 (N = ±7) is the direct computation of B(49) and B(48) (verify_Q.py).

**Base facts** (elementary, mod p³, using H(1) ≡ 0 mod p² and H(2) ≡ 0 mod p):
- B(p−1) = 1 + Σ_{k≥1} (p/k)(1 + pH_{k−1})(1 − 2pH_k) + O(p³) ≡ 1.
- B(p) = 1 + C(2p,p) + Σ_{0<k<p} (p²/k²)(1 + O(p)) ≡ 1 + 2 + 0 = 3, using Wolstenholme.
- Q\* at levels 2, …, s gives B(p^s) ≡ 3 and B(p^s − 1) ≡ 1 (mod p³) for every s ≥ 1.

This completes the proof of Q for p ≥ 7. ∎

## 7. What is still open

- **p = 5:** M₁ carries a 1/5, so §4–§6 lose one power. Q and the conjectures are verified for r = 2, 3 (verify_Q.py), but r ≥ 4 is not proved.
- **A005259 (A357507):** the same symmetry holds (𝔅′(−1−n) = B′(n)). The kernel is also nice:
  - Ψ′ = 2L(N+j) − 4L(j) − 2L(N−j), with cubic part 12d₃N²j;
  - P′_s(0,Y) = (Y/(Y+s))² again;
  - ∂_X Q′_s(0,Y) = 2/(Y+s)³, which has no depth-2 sums.

  But the first moment Σ_j j·C(N,j)²C(N+j,j)² is **not** in the ℚ(N)-span of 𝔅′(N) and 𝔅′(N−1): no certificate was found up to degree 10. So the moment reduction of §3 needs a larger basis, and Q for B′ (B′(p^r) − B′(p^{r−1}) ≡ 42d₃p^{3r−3} and B′(p^r−1) − B′(p^{r−1}−1) ≡ −6d₃p^{3r−3}) remains numerically verified only.
- **Remaining citations:** the two congruences in §5 are cited, not reproved.

## Value
- This proves two of Bala's 2022 conjectures (A352655 and A357506, r ≥ 2) for all p ≥ 7, by a new and fairly clean method: Γ_p block kernel + creative-telescoping moments + Taylor coefficients in N.
- As a by-product: Q\*, a uniform first-order "Frobenius" congruence for Apéry numbers at all N, extending Liu's mod p^{3m+1} theorem (arXiv:2404.16636) to p^{3m+3} on prime powers. It also covers the n = p^r − 1 side.
- Value about 4/10. It would be 5 if completed for p = 5 and for A005259.

## Review note (1 Dec 2026)
At review we re-ran cert.py, qstar.py and n4sym.py. We also checked by hand that the N³ and N⁴ coefficients reduce as claimed, using 36d₃ ≡ −6c₀₀ + 3c₀₁ − c₀₂ and v_p(c₀₂) ≥ 5.

The argument relies on three inputs:
- symbolic computation (n4sym.py);
- the tail estimates in §6;
- two cited congruences (Z.-H. Sun 2000; Zhao 2008).

It has not been independently refereed.
