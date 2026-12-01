# Bala's p^{3r+3} conjectures: A357508 (the full (m,k) family), A352655, A357506, A357507

Sweep 6, target #4. Prepared 1 Dec 2026.

Scripts in this folder:
- `gammap.py`: the Γ_p coefficients d_j and a check of Lemma 2.
- `verify_binom.py`: Theorem 1 on Bala's (m,k) family.
- `verify_Q.py`: Hypothesis Q and the three Apéry conjectures.
- `apery_num.py`, `ratio.py`, `split*.py`: exploration.

## Status

| A-number | Bala conjecture (r ≥ 2, p ≥ 5) | Status |
|---|---|---|
| A357508, m = 2, k = 1 | u(p^r) ≡ u(p^{r−1}) (mod p^{3r+3}) | Already proved (sorry-free Lean, open-math-agents `proofs/oeis-a357508.lean`). Reproved here as a special case. |
| **A357508, the general family u_{m,k}(n) = C((m+2)n,(k+1)n) − C(m,k)·C((m+2)n,n)** | the same congruence; this is how Bala states it on the A357508 page | **Proved here** (Theorem 1), for all m ≥ k ≥ 0. The Lean statement covers only m = 2, k = 1. |
| A352655 = (B(n)+B(n−1))/2 | a(p^r) ≡ a(p^{r−1}) (mod p^{3r+3}) | **Not proved.** Reduced to Hypothesis Q (Theorem 2). Verified numerically. |
| A357506 = B(n)³B(n−1) | the same | **Not proved.** Reduced to Q. Verified numerically. |
| A357507 = B′(n)⁵B′(n−1)⁷ | the same | **Not proved.** Reduced to Q. Verified numerically. |

Notation: B = A005258 (Σ C(n,k)²C(n+k,k)) and B′ = A005259 (Σ C(n,k)²C(n+k,k)²).

### Priority check (1 Dec 2026)
- OEIS pages A357508, A352655, A357506 and A357507 were read.
  - The only proof note is on A357508: Helou–Terjanian give u(n) ≡ u(1) (mod p⁵), not the p^{3r+3} statement.
  - Sun–Wan (arXiv:math/0603462) gives a(p) ≡ −2 (mod p⁵).
- open-math-agents (1 Dec):
  - There are sorry-free proofs of A357508 (m = 2, k = 1, r ≥ 2) and of A357507's a(p) ≡ 3125 (mod p⁵).
  - A352655 and A357506 are open there, and so is A357507's r ≥ 2 statement.
- arXiv/web searches found no prior proof of any p^{3r+3} statement for Apéry numbers. Papers checked:
  - Chan–Cooper–Sica, arXiv:0906.3413;
  - Straub, arXiv:1401.0854;
  - arXiv:2103.05830 (moduli p^{4+3ν}, p^{6+3ν}, for weighted sums only);
  - arXiv:1803.11442 (B(p−1) only);
  - arXiv:2403.19503;
  - Gessel–Lucas sporadic, arXiv:2301.12248.

## 1. The Γ_p engine

Let p ≥ 5 and G(x) := −Γ_p(1+x) for x ∈ pZ_p.

**Lemma 1.** For integers A ≥ B ≥ 0,

  C(pA, pB) = C(A, B) · G(pA) / (G(pB) · G(p(A−B))).

*Proof.*
- From Γ_p(n) = (−1)^n ∏_{i<n, p∤i} i, we get G(pM) = (−1)^{pM} ∏_{i≤pM, p∤i} i = (−1)^M ∏_{i≤pM, p∤i} i.
- Also (pM)! = p^M · M! · ∏_{i≤pM, p∤i} i.
- Substitute into C(pA, pB) = (pA)!/((pB)!(p(A−B))!). The powers of p cancel, and so do the signs. ∎

**Lemma 2 (expansion).** There are d_j ∈ Q_p with |d_j| → 0 such that log G(pM) = Σ_{j≥1} d_j M^j for all M ∈ Z_p. Moreover:
- (a) d_j = 0 for every even j.
- (b) v_p(d_3) ≥ 3.
- (c) v_p(d_5) ≥ 4 for p ≥ 7, and v_p(d_5) ≥ 3 for p = 5.
- (d) v_p(d_j) ≥ j − 2 − log_p j for odd j ≥ 7.

Also d_3 ≡ −p³B_{p−3}/9 (mod p⁴). (Checked for p ≤ 37; not used below.)

*Proof.*

*The series.* Put W = −(p−1)! ∈ 1 + pZ_p (Wilson). Then G(pM) = W^M ∏_{0≤i<M} ∏_{k=1}^{p−1} (1 + ip/k). Hence

  log G(pM) = M log W + Σ_{n≥1} (−1)^{n+1} (pⁿ/n) H(n) S_n(M),

where H(n) = Σ_{k<p} k^{−n} and S_n(M) = Σ_{i<M} iⁿ. By Faulhaber's formula S_n(M) = (1/(n+1)) Σ_t C(n+1, t) B_t M^{n+1−t}, with B_1 = −1/2. Rearranging gives, for j ≥ 2,

  d_j = Σ_{n ≥ j−1} (−1)^{n+1} pⁿ H(n) C(n+1, j) B_{n+1−j} / (n(n+1)).

The n-th term has valuation at least n − 1 − v_p(n(n+1)) → ∞, so the rearrangement is legitimate. The resulting power series is continuous on Z_p and agrees with log G(pM) on ℕ. Since Γ_p is continuous, the identity holds on all of Z_p.

*(a) Oddness.* For x ∈ pZ_p:
- The reflection formula gives Γ_p(1+x)Γ_p(−x) = (−1)^1 = −1.
- Since −x ∈ pZ_p, Γ_p(1−x) = −Γ_p(−x).
- So G(x)G(−x) = 1, and log G(pM) is an odd function on Z_p.
- Its even part is a power series with coefficients tending to 0 that vanishes on all of Z_p. By Strassmann's theorem it is identically 0.

*Valuation facts used for (b)–(d).*
- v_p(H(n)) ≥ 1 if (p−1) ∤ n.
- By von Staudt–Clausen, v_p(B_t) ≥ −1, with v_p(B_t) ≥ 0 unless (p−1) | t.
- B_t = 0 for odd t ≥ 3.
- v_p(n(n+1)) ≤ log_p(n+1).

*(b) d_3.*
- n = 2: the term is p²H(2)/6 with v_p(H(2)) ≥ 1, so v ≥ 3.
- n = 3: v ≥ 3.
- n = 4: v ≥ 4 − v_p(20) ≥ 3.
- odd n ≥ 5: the term is 0, since B_{n−2} = 0.
- even n ≥ 6: v ≥ n − 1 − log_p(n+1) ≥ 3.

*(c) d_5.*
- n = 4: the term is p⁴H(4)/20. Its valuation is ≥ 5 for p ≥ 7, and equals 3 for p = 5.
- n = 5, 6: v ≥ 4.
- even n ≥ 8: v ≥ n − 1 − log_p(n+1) ≥ 5.

*(d) j ≥ 7.* Every term has v ≥ n − 1 − log_p(n+1) ≥ j − 2 − log_p j, since the minimum is at n = j−1. ∎

`gammap.py` checks the d_j numerically. The even coefficients vanish, and Σ_j d_j φ_j(a,b) reproduces C(ap,bp)/C(a,b) to p^{10+}.

## 2. Theorem 1 (balanced binomial combinations)

Put φ_j(a, b) = a^j − b^j − (a−b)^j, so φ_3(a, b) = 3ab(a−b). Also, 5 | φ_5(a, b) by Fermat's little theorem.

**Theorem 1.** Let p ≥ 5 and w(n) = Σ_i e_i C(a_i n, b_i n), with e_i ∈ ℤ and a_i ≥ b_i ≥ 0. Assume

  Σ_i e_i a_i b_i (a_i − b_i) C(a_i, b_i) = 0.

Then w(p^r) ≡ w(p^{r−1}) (mod p^{3r+3}) for every r ≥ 2.

*Proof.*

*Step 1 (one level).* By Lemmas 1 and 2, with X_i(s) := C(a_i p^s, b_i p^s),

  X_i(s) = X_i(s−1) · exp Λ_i(s),  Λ_i(s) = Σ_{j odd ≥ 3} d_j p^{j(s−1)} φ_j(a_i, b_i).

The j = 1 terms cancel because φ_1 = 0. By Lemma 2, v_p(Λ_i(s)) ≥ 3s.

*Step 2 (the j ≥ 5 terms are negligible for r ≥ 2).*
- j = 5: v ≥ 4 + 5(r−1) = 5r − 1 ≥ 3r + 3. For p = 5 this uses 5 | φ_5.
- j ≥ 7: v ≥ jr − 2 − log_p j ≥ 3r + 3, because 2j − 11 ≥ log_p j.
- exp Λ − 1 − Λ has valuation ≥ 6r.

Hence

  w(p^r) − w(p^{r−1}) ≡ d_3 p^{3(r−1)} · Σ_i e_i φ_3(a_i, b_i) X_i(r−1)  (mod p^{3r+3}).

*Step 3 (the sum is divisible by p³).* Since X_i(r−1) = C(a_i, b_i) · exp(Σ_{s<r} Λ_i(s)), we have X_i(r−1) ≡ C(a_i, b_i) (mod p³). So the sum is ≡ 3 Σ_i e_i a_i b_i (a_i−b_i) C(a_i, b_i) = 0 (mod p³). Together with v_p(d_3 p^{3r−3}) ≥ 3r, the right-hand side vanishes mod p^{3r+3}. ∎

(The same proof works for integer combinations of products of such binomials. The balance condition then becomes Σ_i e_i ∏C · Σ φ_3 = 0.)

**Corollary (Bala's family, from the A357508 page).** Take u(n) = C((m+2)n, (k+1)n) − C(m,k)·C((m+2)n, n). The balance condition holds:
- C(m+2, k+1)·(m+2)(k+1)(m−k+1) = (m+2)²(m+1)·C(m,k);
- C(m,k)·(m+2)·(m+2)·1·(m+1) = (m+2)²(m+1)·C(m,k).

The two sides are equal. So u(p^r) ≡ u(p^{r−1}) (mod p^{3r+3}) for all m ≥ k ≥ 0, p ≥ 5 and r ≥ 2.
- **Numerics:** all 1 ≤ k ≤ m ≤ 8 with (p, r) ∈ {(5,2), (7,2), (11,2), (13,2), (5,3)}: 180 cases, 0 failures. 68 cases are sharp (valuation exactly 3r+3).
- At r = 1 this method gives only p⁴. Helou–Terjanian / Sun–Wan give p⁵.

## 3. The Apéry siblings: reduction to one hypothesis

Let t_r := d_3 p^{3(r−1)}, so v_p(t_r) ≥ 3r.

**Hypothesis Q.** For p ≥ 5 and r ≥ 2, modulo p^{3r+3}:
- B(p^r) − B(p^{r−1}) ≡ 15 t_r,
- B(p^r − 1) − B(p^{r−1} − 1) ≡ −15 t_r,
- B′(p^r) − B′(p^{r−1}) ≡ 42 t_r,
- B′(p^r − 1) − B′(p^{r−1} − 1) ≡ −6 t_r.

**Known level-1 facts (K).**
- B(p) ≡ 3, B(p−1) ≡ 1, B′(p) ≡ 5 and B′(p−1) ≡ 1 (mod p³).
- These are classical Apéry supercongruences: Gessel 1982, Beukers 1985, Coster 1988; see the comments on A357506 and A357507.
- Combined with Q, they give B(p^s) ≡ 3, B(p^s − 1) ≡ 1, B′(p^s) ≡ 5 and B′(p^s − 1) ≡ 1 (mod p³) for all s ≥ 1.

**Theorem 2 (conditional).** Assume Q and K. Then for p ≥ 5 and r ≥ 2, the conjectures for A352655, A357506 and A357507 all hold mod p^{3r+3}.

*Proof.* Write β = B(p^{r−1}), γ = B(p^{r−1} − 1), and β′, γ′ for the corresponding values of B′. In each case the t_r² terms have valuation ≥ 6r, which is enough.
- **A352655:** 2[a(p^r) − a(p^{r−1})] ≡ 15t_r − 15t_r = 0.
- **A357506:** (β + 15t)³(γ − 15t) − β³γ ≡ 15t·β²(3γ − β) ≡ 15t·9·(3 − 3) ≡ 0, since 3γ − β ≡ 0 (mod p³).
- **A357507:** (β′ + 42t)⁵(γ′ − 6t)⁷ − β′⁵γ′⁷ ≡ 42t·β′⁴γ′⁶(5γ′ − β′) ≡ 0, since 5γ′ − β′ ≡ 5 − 5 = 0 (mod p³). ∎

So the three conjectures reduce to one structural statement: modulo p^{3r+3}, the Apéry numbers at p^r and p^r − 1 move by **exact rational multiples (15, −15, 42, −6) of the universal Γ_p coefficient d_3**. In the binomial case of Theorem 1, those multiples are C(a,b)·φ_3(a,b).

**Evidence for Q** (`verify_Q.py`, exact arithmetic):
- p ∈ {5, 7, 11, 13, 17, 19, 23} with r = 2, and p ∈ {5, 7} with r = 3: all four congruences of Q hold, and all three Bala conjectures hold.
- Valuations are typically exactly 3r+3, so Q is sharp.
- At r = 1, Q holds mod p⁵ for B. That would also give A352655's a(p) ≡ 2 and A357506's a(p) ≡ 27 (mod p⁵).

**Why Q is not proved here.**
- For n = p^r, split B(n) = Σ_{p|k} + Σ_{p∤k}. Numerically:
  - Σ_{p∤k} C(p^r, k)² C(p^r+k, k) ≡ 0 (mod p^{3r+3}) for r ≥ 2.
  - The Σ_{p|k} part is Σ_j F(p^{r−1}, j)·exp(Σ_s d_s Ψ_s(p^{r−1}, j)), with Ψ_3(Q, j) = 3Qj(3Q−j).
- To evaluate this mod p^{3r+3}, one needs the moments Σ_j C(Q,j)²C(Q+j,j) j^v (v ≤ 6) to precision p^{2r+1}. One also needs a Coster-type proof of the Σ_{p∤k} vanishing.
- For B(p^r − 1), neither part is small on its own: both have valuation 3r and they cancel.
- A complete proof needs an induction on r that tracks these moments. That is plausible, but substantially more work.

## Value
- **Theorem 1:** a short, complete proof of Bala's general (m,k) conjecture. Only the case m = 2, k = 1 was previously settled (in Lean). Value about 2.5/10.
- **Theorem 2 + Q:** a clean reduction plus strong numerics, but no proof. Proving Q would settle all three remaining conjectures, and would be worth about 4–5/10.
