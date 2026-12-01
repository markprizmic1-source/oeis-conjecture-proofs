# Λ_p = 0: proof via a Frobenius-twisted dilogarithm

Notation follows final.md and kl2.md:
- p ≥ 7 is prime, and t_k = (−1)^k C(2k,k).
- H(N) = Σ_{k≤N} t_k/k², Φ(N) = p²H(pN) − H(N), and M₀(N) = Σ_{j<N} t_j.
- y(x) = Σ t_k x^k = (1+4x)^{−1/2}.
- G(x) = Σ_{k≥1} t_k x^k/k², so θ²G = y − 1, where θ = x d/dx.
- φ = (1+√5)/2, and √5 := 2φ − 1.

Theorem Λ (kl2.md) says: Φ(N) ≡ Λ·M₀(N) (mod p³N) for all N ≥ 0, where Λ = Σ_a L(F_a) is given below.

**Theorem.** Λ_p = 0 for every prime p ≥ 7.

Consequently Φ(N) ∈ p³N Z_p for all N, so KL_t holds for every t. By Proposition R of final.md, **Sun's conjecture (a(pn) − a(n))/(pn)³ ∈ Z_p holds for all n ≥ 1 and all p ≥ 7.** For p = 7 see the remark at the end.

The proof has two parts:
- **Steps 1–2 are elementary.** They identify Λ with the value at x = 1 of an explicit rigid-analytic function.
- **Steps 3–4 use Coleman's p-adic dilogarithm.** They show that value is 0. The key input is that ζ_p(2) = 0, which makes the p-adic analogue of Li₂(φ^{−2}) = π²/15 − log²φ read Li₂,p(φ^{−2}) = −log_p²φ.

## Step 1: D(x) := p²G(x) − G(x^p) equals y(x^p)·B̃(x), with B̃ rigid analytic on U

Let U = {x ∈ C_p : |x| ≤ 1, |1+4x| = 1}. This is the affinoid with O(U) = C_p⟨x, 1/(1+4x)⟩. Its sup norm is multiplicative, and its reduction is F̄_p[x̄, 1/(1+4x̄)].

Write the coefficients of D as d_m, so d_m = p²t_m/m² − [p|m]·t_{m/p}/(m/p)². Fix a residue a ∈ {0, …, p−1}.

- **a = 0.** We have t_{pj} = (−1)^j C(2pj,pj) = t_j E(j), where E(j) := C(2pj,pj)/C(2j,j). By the Γ_p lemma (s6/t4/proof.md, Lemmas 1–2), E(j) = exp(Σ_{m odd ≥ 3} d_m(2^m − 2)j^m) is a convergent power series on Z_p, and E − 1 = O(j³). Hence d_{pj} = t_j F₀(j) with F₀(j) = (E(j) − 1)/j². This F₀ is analytic on Z_p.
- **a ≥ 1.** Here t_{pj+a}/t_j = (−1)^a E(j)·∏_{s=1}^{2a}(2pj+s) / ∏_{s=1}^{a}(pj+s)². Every factor pj+s with s ≤ a < p is a unit on Z_p. If a > (p−1)/2, the numerator factor at s = p equals p(2j+1). Hence d_{pj+a} = p²t_{pj+a}/(pj+a)² = t_j F_a(j), where F_a is analytic on Z_p.

These F_a are exactly kl2.md's f₁ = F₀ and f₂ = Σ_{a≥1} F_a.

Each F_a is continuous, so its Mahler expansion F_a(j) = Σ_r α_r^{(a)} C(j,r) has α_r^{(a)} → 0. We use:

  Σ_j t_j C(j,r) u^j = (u^r/r!)·y^{(r)}(u) = y(u)·C(−1/2,r)·(4u/(1+4u))^r.

It follows that

  ψ_a(u) := Σ_j d_{pj+a} u^j = y(u)·R_a(u),  where R_a(u) := Σ_r α_r^{(a)} C(−1/2,r)(4u/(1+4u))^r.

This is an identity of formal power series; each u-degree involves finitely many r. The series for R_a converges in O(U), because |C(−1/2,r)4^r| = |C(2r,r)| ≤ 1 and |u/(1+4u)| ≤ 1 on U. Hence

  **D(x) = Σ_a x^a ψ_a(x^p) = y(x^p)·B̃(x),  with B̃(x) := Σ_{a=0}^{p−1} x^a R_a(x^p) ∈ O(U).**

Here B̃ ∈ O(U) because x ↦ x^p maps U to U: the reduction of 1+4x^p is (1+4x̄)^p.

## Step 2: Λ = B̃(1)

By kl2.md, Λ = L(F₀) + Σ_{a≥1} L(F_a), with L(C(j,r)) = (−1)^r C(2r,r)/5^r = C(−1/2,r)(4/5)^r. That is exactly the value at u = 1 of the r-th term of R_a. So L(F_a) = R_a(1), and

  **Λ = Σ_a R_a(1) = B̃(1).**

The point 1 lies in U because p ≠ 5.

Now pass to the double cover V → U given by c ↦ x = −c/(1+c)²:
- V = P¹ ∖ {residue disks of c = 1 and c = −1}, and the map is finite étale of degree 2. The branch points c = ±1 lie over x = −1/4 and x = ∞, outside U.
- On V we have y = (1+c)/(1−c) ∈ O(V)^×.
- Write Y := y(x^p) = y^p·ε, where ε = ((1+4x)^p/(1+4x^p))^{1/2} ∈ 1 + pO(U), taken via the binomial series. So Y ∈ O(V)^×.
- Hence D = Y·(B̃∘π) ∈ O(V). It is odd under the deck involution ι: c ↦ 1/c.

Over x = 1 lie the two points c₁ = −φ^{−2} and c₂ = −φ² = ιc₁. At c₁ we have y(c₁) = 1/√5, and Y(c₁) = (5/p)/√5, since ε(1) = (5/p)·5^{(p−1)/2}. Therefore

  **Λ = B̃(1) = (5/p)·√5·D(c₁).**

## Step 3: D(c₁) = p²𝔊(c₁) − 𝔊(σc₁)

Let 𝔊(c) := −2Li₂(−c) − 2log²(1+c), built from Coleman's Li₂ and log_p (with log_p(p) = 0; all relevant arguments are units). For |c| < 1, i.e. near x = 0 on the principal sheet, 𝔊 = G(x), since Σ t_k x^k/k = 2log(1+c).

Let W = {|c| ≤ 1, |c−1| = |c+1| = 1}, the affinoid unit disk with the residue disks of ±1 removed. Then 0, c₁, c₂ ∈ W.

The map σ := (Y−1)/(Y+1) is the c-coordinate of x^p. It is an overconvergent Frobenius lift W → W, with σ ≡ c^p (mod p).

**Coleman's theory** (Coleman, Invent. Math. 69 (1982) and Ann. Math. 121 (1985); Besser, Israel J. Math. 2002) gives:
- (i) 𝔊 and 𝔊∘σ are Coleman functions on W, by functoriality under rigid maps.
- (ii) A Coleman function on a connected wide open that vanishes on a residue disk vanishes identically.

The function 𝔇 := p²𝔊 − 𝔊∘σ agrees with D ∈ O(V) on |c| < 1. By (ii) it agrees with D on W. Hence D(c₁) = p²𝔊(c₁) − 𝔊(σ(c₁)). Since σ(c₁) lies over 1^p = 1, it is c₁ when (5/p) = 1 and c₂ when (5/p) = −1.

## Step 4: 𝔊(c₁) = 𝔊(c₂) = 0

At c₁ we have −c₁ = φ^{−2}, 1 + c₁ = φ^{−1} and log_p(−1) = 0. So 𝔊(c₁) = −2[Li₂(φ^{−2}) + log²φ].

Coleman's Li₂ satisfies four functional equations, each with p-adic constants. Each identity's derivative vanishes, and a Coleman function with zero differential is constant. The constants are:
- Landen, Li₂(z) + Li₂(z/(z−1)) = −½log²(1−z): constant fixed at z = 0, so 0.
- Duplication, Li₂(z) + Li₂(−z) = ½Li₂(z²): constant fixed at z = 0, so 0.
- Inversion, Li₂(z) + Li₂(1/z) = −½log²(−z): constant 2Li₂(−1) = −Li₂(1) = 0.
- Reflection, Li₂(z) + Li₂(1−z) = −log z·log(1−z): constant Li₂(1) = 0.

The vanishing Li₂(1) = 0 is Coleman's result: Li₂(1) is a multiple of ζ_p(2) = L_p(2, ω^{−1}) = 0.

Put a = Li₂(φ^{−1}), b = Li₂(φ^{−2}), c = Li₂(−φ), d = Li₂(−φ^{−1}) and L = log²φ. All arguments are units outside the residue disk of 1. The four identities at z = φ^{−1}, φ^{−1}, −φ and φ^{−1} respectively give:
- a + b = −2L;
- a + c = −2L;
- c + d = −L/2;
- a + d = b/2.

Solving gives **b = −L** (over ℂ the same system gives b = (2/5)ζ(2) − L). Hence 𝔊(c₁) = 0.

By inversion at z = φ², 𝔊(c₂) = −𝔊(c₁) − log_p²(1) = 0. So D(c₁) = 0 and **Λ = 0**. ∎

## Numerical confirmation of each step

- **Steps 1–3 with a nonzero test case** (lam/calib.py, lam/calib2.py). The same argument at weight 1 (H₁(N) = Σ t_k/k, Φ₁ = pH₁(pN) − H₁(N), 𝔊₁ = 2log(1+c)) predicts

  Λ₁ = (5/p)·√5·(p − (5/p))·𝔊₁(c₁) = −2(5/p)(p − (5/p))·√5·log_pφ ≠ 0.

  This is compared with Φ₁(p^t)/M₀(p^t):
  - exact agreement mod p⁴ (t = 2) for p = 13, 17, 19, 23, 29, 31;
  - mod 7⁵ (t = 3) for p = 7;
  - mod 11⁴ for p = 11.

  Both classes (5/p) = ±1 are covered, which checks the Frobenius branch σ(c₁) ∈ {c₁, c₂} and the sign conventions.
- **Step 4** (lam/coleman_li2.py). Coleman's Li₂ was computed independently via Frobenius: the analytic element Σ_{p∤n} zⁿ/n² at the Teichmüller point, then Taylor-integrating to φ^{−2}. The result is Li₂,p(φ^{−2}) + log_p²φ ≡ 0 (mod p⁸) for p = 11, 19, 29, with log_pφ ≢ 0.
- **Λ itself:**
  - kl2.md: Λ ≡ 0 to about p²³ via the Mahler series.
  - calib.py: Φ(p^t)/M₀(p^t) ≡ 0 at the computed precision.

## Status and caveats
- Steps 1–2 are elementary and self-contained, given Theorem Λ and the Γ_p lemma.
- Steps 3–4 cite standard facts of Coleman integration: functoriality under Frobenius lifts, the identity principle, and Li₂(1) = ζ_p(2)-type vanishing. Our σ is a non-standard Frobenius lift, but functoriality covers any rigid-analytic map.
- p = 7 needs no special treatment: Theorem Λ and Steps 1–4 only use p ≥ 7 and p ≠ 5.
- Not refereed. The Coleman-theoretic step is where an expert should look first.
