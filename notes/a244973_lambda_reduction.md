# A244973, case p² | n: the Λ-reduction

Notation and results from final.md are used throughout: p ≥ 7, c(k) = C(2k,k)/k², H(n) = Σ_{k≤n} (−1)^k c(k), Φ(N) = p²H(pN) − H(N), t_j = (−1)^j C(2j,j), and M₀(N) = Σ_{j<N} t_j. By final.md, Proposition R, Sun's conjecture holds for every n with v_p(n) ≤ T as soon as

  **KL_t:** Φ(N) ∈ p^{t+3}Z_p for all N with p^t | N,

holds for every t ≤ T. KL₀ and KL₁ are proved in final.md.

**Main result here (Theorem Λ).** There is a single p-adic constant Λ = Λ_p such that

  Φ(N) ≡ Λ · M₀(N)  (mod p³N Z_p)  for every integer N ≥ 0.

**Consequences.**
- (a) Since M₀(p^t) is a p-adic unit, KL_t ⟺ Λ ∈ p^{t+3} ⟺ the **single** value Φ(p^t) lies in p^{t+3}.
- (b) **Sun's conjecture (all n) ⟺ Λ_p = 0 ⟺ Φ(p^t) → 0 p-adically** as t → ∞, at any rate whatsoever.
- (c) For a given prime, a finite computation of Φ(p^T) proves Sun's conjecture for all n with v_p(n) ≤ T. The completed computations are listed in §4.
- (d) Λ_p has an explicit series (§3). Numerically Λ_p ≡ 0 (mod p²³) for 7 ≤ p ≤ 29, so Λ_p = 0 is strongly supported. A proof of Λ_p = 0 for all p is not achieved (§5).

## 1. Two analytic block functions

**E(j).** By Lemmas 1–2 of the Γ_p engine (s6/t4/proof.md), C(2pj, pj) = C(2j, j)·E(j), where

  E(j) = exp( Σ_{m odd ≥ 3} d_m (2^m − 2) j^m ).

Here v_p(d_m) ≥ 3 for all odd m ≥ 3 (d₃: v ≥ 3; d₅: v ≥ 4; m ≥ 7: v ≥ m − 2 − log_p m ≥ 4), and v_p(d_m) → ∞. So E(j) − 1 = Σ_{m≥3} e_m j^m with every e_m ∈ p³Z_p and e_m → 0. The terms X^k/k! have v ≥ 3k − v_p(k!) ≥ 3.

**Ψ_i (unit blocks).** For k = pj + i with 1 ≤ i ≤ p−1, write x = pj. Then

  c(k) = C(2pj, pj) · ∏_{s=1}^{2i}(2x+s) / ( ∏_{s=1}^{i}(x+s)² · (x+i)² ).

- For i ≤ h, every factor is a unit (s ≤ 2i ≤ p−1). The quotient is Ψ_i(pj), a power series in pj with Z_p coefficients.
- For i > h, the factor s = p gives 2x + p = p(2j+1). The rest is a unit power series in pj.

Hence, with S(j) := Σ_{i=1}^{p−1} (−1)^i c(pj+i)/C(2pj, pj), every non-constant Taylor coefficient of S(j) in j lies in pZ_p.

**Exact decomposition.** Splitting H(pN) into multiples and non-multiples of p, and using (−1)^{pj+i} = (−1)^{j+i}:

  Φ(N) = Σ_{j=0}^{N} t_j f₁(j) + Σ_{j=0}^{N−1} t_j f₂(j),  with f₁(j) = (E(j) − 1)/j²  and  f₂(j) = p² E(j) S(j).

Both are power series in j converging on Z_p (f₁(0) = 0). Their coefficients satisfy:
- every coefficient of f₁ lies in p³Z_p;
- every non-constant coefficient of f₂ lies in p³Z_p.

## 2. The moment functional L

**Lemma 1 (telescoping).** For each polynomial P ∈ Z_p[j] there are a unique constant L(P) ∈ Z_p and a polynomial g_P ∈ Z_p[N] (p ≠ 5) such that for all N ≥ 0

  Σ_{j<N} t_j P(j) = L(P) M₀(N) + N t_N g_P(N).

*Proof.* Put T(j) = j t_j g(j). Since (j+1)t_{j+1} = −2(2j+1)t_j,

  T(j+1) − T(j) = t_j·[−2(2j+1)g(j+1) − j g(j)].

If deg g = d with leading coefficient a, the bracket has degree d+1 and leading coefficient −5a. So any P of degree ≥ 1 equals the bracket for some g plus a constant, with denominators only powers of 5. Then sum over j < N (T(0) = 0). ∎

**Lemma 2 (values).** L(C(j, r)) = (−1)^r C(2r, r)/5^r. Equivalently, L(P) = √5·[P(x d/dx)(1+4x)^{−1/2}]_{x=1}.

*Proof.* L kills every telescoping image and L(1) = 1. Applying it to the image of g = e^{zj} shows that ℓ(z) = L(e^{zj}) solves 2e^zℓ + (1+4e^z)ℓ′ = 0 with ℓ(0) = 1, so ℓ(z) = (5/(1+4e^z))^{1/2}. This is √5·(1+4x)^{−1/2} at x = e^z. Then Σ_j t_j C(j,r) x^j = x^r F^{(r)}(x)/r! with F = (1+4x)^{−1/2}, which gives the Mahler values. ∎

**Extension.** L and g extend continuously to power series f = Σ a_r j^r with a_r → 0: put L(f) = Σ a_r L(j^r) and g_f = Σ a_r g_{j^r}. Lemma 1 still holds exactly, because evaluation at integers is continuous and each g_{j^r} has Z_p coefficients. If a_r ∈ p³Z_p for all r ≥ 1, then g_f(N+1) − g_f(1) ∈ p³N Z_p and N·g_f(N) ∈ p³N Z_p for every integer N. Here g_f(N+1) − g_f(1) = Σ a_r (g_r(N+1) − g_r(1)), and each g_r has integer-like coefficients, so N divides each difference.

## 3. Proof of Theorem Λ

Put Λ := L(f₁) + L(f₂). Applying Lemma 1 to the decomposition of §1 (with N+1 in the f₁ sum), and using (N+1)t_{N+1} = −2(2N+1)t_N and M₀(N+1) = M₀(N) + t_N:

  Φ(N) − Λ M₀(N) = t_N · Γ(N),  Γ(N) := L(f₁) − 2(2N+1) g₁(N+1) + N g₂(N).

At N = 0 every term vanishes (Φ(0) = M₀(0) = 0, t₀ = 1), so Γ(0) = 0, i.e. L(f₁) = 2g₁(1). Therefore

  Γ(N) = −2(2N+1)[g₁(N+1) − g₁(1)] − 4N g₁(1) + N g₂(N).

The coefficients of f₁ lie in p³, and the non-constant coefficients of f₂ lie in p³; the constant term of f₂ enters only through L, since the telescoping polynomial of a constant is zero. So every term is in p³N Z_p. ∎

**Corollary (a).** M₀(p^t) ≡ (Σ_{i<p} t_i)^t ≡ 5^{ht} ≢ 0 (mod p). This is Lucas: t_{pj+i} ≡ t_j t_i, and Σ_{i<p} t_i ≡ Σ_{i≤h} 4^i C(h,i) = 5^h. So Φ(p^t) ≡ Λ·unit (mod p^{t+3}), and KL_t for all N ⟺ Λ ∈ p^{t+3}. Since KL₀ and KL₁ are proved, **Λ ∈ p⁴ for every p ≥ 7.**

**Corollary (b).** Λ ≡ Φ(p^t)/M₀(p^t) (mod p^{t+3}), so Λ = lim_t Φ(p^t)/M₀(p^t). Hence Sun's conjecture ⟺ Λ = 0 ⟺ Φ(p^t) → 0.

**Explicit series.**

  Λ = Σ_{r≥0} Δ^r(f₁ + f₂)(0) · (−1)^r C(2r, r)/5^r,

where f₂(j) = p² Σ_i (−1)^i c(pj+i)/C(2j, j) and f₁(j) = (C(2pj, pj)/C(2j, j) − 1)/j².

## 4. Computations

**Validation of Lemma 1/2 with L ≠ 0** (test_L.py, p = 7). For f(j) = 5 + p³/(1+pj) + p³j²/(1−2pj), L(f) is a p-adic unit. The congruence Σ_{j<N} t_j f(j) ≡ L(f)M₀(N) (mod p³N) holds for all N < 60 and for N = 49, 98, 147, 343, the last needing precision up to p⁶.

**Λ via the Mahler series**, truncated at r ≤ 20 (lam_mahler.py, exact rationals). The values v_p(Δ^r f(0)) grow like r + 2, and the truncated sum has

| p | 7 | 11 | 13 | 17 | 19 | 23 | 29 |
|---|---|---|---|---|---|---|---|
| v_p(Λ_{≤20}) | 24 | 24 | 24 | 23 | 24 | 23 | 24 |

This is exactly the truncation level, so **Λ ≡ 0 to about p²³.** This is evidence only, since the tail bound is empirical.

**Rigorous per-prime results** (kl_fast.py: exact Φ(p^T) mod p^{T+7} by p-adic unit arithmetic; the outputs are T2.txt to T5.txt in this folder). If v_p(Φ(p^T)) ≥ T+3, then Corollary (a) gives KL_t for all t ≤ T, and Proposition R gives Sun's conjecture for all n with v_p(n) ≤ T:
- T = 2: all primes 7 ≤ p < 100 (T2.txt);
- T = 3: all primes 7 ≤ p < 40 (T3.txt);
- T = 4: p ∈ {7, 11, 13} (T4.txt);
- T = 5: p ∈ {7, 11} (T5.txt, T5b.txt);
- T = 6: p = 7 (T6.txt).

In every case v_p(Φ(p^T)) = T+3 exactly, so the bound is sharp. **Sun's conjecture therefore holds for all n with v_p(n) ≤ T for each listed (p, T).** For example, for p = 7 it holds whenever 7⁷ ∤ n.

**Direct checks** (direct.py, p = 7):
- a(7n) ≡ a(n) (mod 7⁹) for n = 49, 98, 147, 196.
- v_7(Φ(49y)) = 5 for y = 1, 2, 3, consistent with Corollary (a).

## 5. Toward Λ = 0 (not proved)

By Lemma 2, Λ/√5 is the value at x = 1 of the analytic continuation of the generating function of the block sums. That function is a Frobenius-twisted dilogarithm:

  D(x) = p²G(x) − G(x^p),  G(x) = Σ_k (−1)^k c(k) x^k.

Over ℂ, G(1) = −2Li₂(φ^{−2}) − 2log²φ = −2π²/15 = −(4/5)ζ(2). So the natural statement is that the p-adic (Coleman) analogue vanishes because ζ_p(2) = 0, equivalently Li₂,p(φ^{−2}) = −log_p²φ. A proof along these lines needs:
- (i) identifying Λ with the Coleman/Dwork value of D at the Teichmüller point x = 1 of x ↦ x^p;
- (ii) the p-adic Landen/inversion functional equations (Coleman 1982) to evaluate it.

Both are plausible but were not carried out. An elementary proof of KL₂ for all p would instead need the block constants of §1 to second order. These are new alternating central-binomial harmonic sums mod p³, p², p (the analogues of C1–C2, one level up), and the same obstacle recurs at each level, so this route does not scale.

## Status
- **Proved:** Theorem Λ and its corollaries, for all p ≥ 7. In particular, Sun's full conjecture is equivalent to the single condition Φ(p^t) → 0.
- **Proved by finite computation:** Sun's conjecture for v_p(n) ≤ T, for the (p, T) listed in §4.
- **Not proved:** KL₂ (and Λ = 0) for all p.

Scripts in kl2/: lam_mahler.py, test_L.py, direct.py, and the T*.txt logs (produced with ../kl_fast.py).
