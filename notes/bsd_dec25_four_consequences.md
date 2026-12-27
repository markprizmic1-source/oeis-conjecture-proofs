# Four consequences of OpenAI's December 2026 BSD papers: transcendence of Mahler measures, Sha of congruent-number curves, θ-congruent numbers, Mordell curves

Mark Vladimir Prizmic, 27 December 2026 · archived at [doi:10.5281/zenodo.25684139](https://doi.org/10.5281/zenodo.25684139)

All four sections use two preprints in openai/math, both unrefereed:

- **[OAI-19]** *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q* (family 386, 19 Dec 2026). It proves rank E(Q) = ord_{s=1} L(E, s) for every E/Q. Its Lean statement passed independent multi-kernel checks.
- **[OAI-25]** *The strong Birch and Swinnerton-Dyer conjecture for elliptic curves over Q* (family 387, 25 Dec 2026). It proves the full BSD formula and, as Theorem "Independence across curves and twists", that the values L(E, m), for m ≥ 2 and one E in each Q-isogeny class, are jointly algebraically independent over a field 𝒫 of periods.

Here 𝒫 is the field generated over Q̄ by π, all periods of smooth projective varieties over number fields, the periods of smooth quasi-projective varieties through degree two (and of such varieties relative to a smooth divisor through degree one), and the periods of compatibly presented mixed Tate systems. The Lean formalization of [OAI-25] covers the BSD formula; the independence theorem is proved on paper only.

Section 1 uses [OAI-25]'s independence theorem; Section 2 uses its BSD formula. Sections 3 and 4 use only [OAI-19].

Every numerical claim below is reproduced by `scripts/bsd_dec25_checks.py` (PARI/GP via cypari2, and mpmath).

---

## 1. Mahler measures of elliptic type are transcendental and algebraically independent

For a nonzero Laurent polynomial P, m(P) = (2π)⁻² ∫∫ log|P(e^{iθ}, e^{iφ})| dθ dφ. Deninger, Boyd and Rodriguez-Villegas conjectured, and in several cases it has been proved, that m(P) = r·L′(E, 0) with r ∈ Q^×, where E is the elliptic curve defined by P = 0. By the functional equation, L′(E, 0) = ±(N/4π²)·L(E, 2), where N is the conductor of E.

**Theorem 1.** Suppose m(P) = r·L′(E, 0) for an elliptic curve E/Q and some r ∈ Q^×. Then m(P) ∉ 𝒫. In particular, m(P) is transcendental, and it is algebraically independent of π, of every period of a smooth projective variety, and of every multiple zeta value.

If P₁, …, P_s satisfy such identities with curves E₁, …, E_s in pairwise distinct Q-isogeny classes, then m(P₁), …, m(P_s) are algebraically independent over 𝒫.

*Proof.* We have m(P) = ±r·(N/4π²)·L(E, 2), and π ∈ 𝒫 with 𝒫 a field. So m(P) ∈ 𝒫 would give L(E, 2) ∈ 𝒫. That contradicts [OAI-25], since a single element of an algebraically independent family is transcendental over 𝒫. The joint statement follows in the same way, because each m(Pᵢ) is a nonzero element of 𝒫 times L(Eᵢ, 2). ∎

**Proven identities to which it applies.** All of the following are published theorems:

| Polynomial | Identity | Conductor | Proved by |
|---|---|---|---|
| x + 1/x + y + 1/y + 1 | m = L′(E₁₅, 0) | 15 | Rogers–Zudilin, IMRN 2014 (arXiv:1102.1153) |
| x + 1/x + y + 1/y + 3 | m = 2L′(E₂₁, 0) | 21 | arXiv:1507.08743, "Further explorations of Boyd's conjectures" |
| (x+1)y² + (x² + kx + 1)y + (x² + x), k = 1, 10, −5 | m ∈ Q^×·L′(E₁₄, 0) | 14 | Mellit |
| same family, k = 4, −2 | m ∈ Q^×·L′(E₂₀, 0) | 20 | Rogers–Zudilin |
| same family, k = 0, 6 | m ∈ Q^×·L′(E₃₆, 0) | 36 | Rodriguez-Villegas |
| conductor-30 cases in arXiv:1907.08389 | m ∈ Q^×·L′(E₃₀, 0) | 30 | arXiv:1907.08389 |

The table lists the identities as summarized in arXiv:1405.4396 and arXiv:2608.00615.

We rechecked the first two numerically to 30 digits:

- m(x + 1/x + y + 1/y + 1) = 0.251330433713252231374872566669… = L′(E₁₅, 0);
- m(x + 1/x + y + 1/y + 3) = 0.794712447979541253437047226603… = 2L′(E₂₁, 0).

**Corollary.** The numbers m(x + 1/x + y + 1/y + 1) and m(x + 1/x + y + 1/y + 3) are each transcendental, and they are algebraically independent of each other and of π, ζ(3), log 2 and so on. The conductors 14, 15, 20, 21, 30 and 36 give six Mahler measures that are jointly algebraically independent over 𝒫.

**Extension (added 27 Dec): L(E, 3), three-variable Mahler measures and extra terms.** The independence theorem of [OAI-25] covers every m ≥ 2, and 𝒫 is a field containing all mixed Tate periods. So Theorem 1 holds verbatim for any identity of the form

  m(P) = r·L(E, m)·π^{−j} + q,  with r ∈ Q^×, m ≥ 2 an integer, j ∈ Z, q ∈ 𝒫.

Here q may be a Q-combination of logarithms of algebraic numbers, Bloch–Wigner dilogarithm values at algebraic points, Dirichlet L-values or ζ(3), all of which are periods of mixed Tate motives. This covers the many identities with such additional terms proved by Brunault, Zudilin, Lalín and coauthors.

**Theorem 1′.** The Boyd–Rodriguez-Villegas identity

  m((1 + x)(1 + y) + z) = −2L′(E₁₅, −1) = (225/4π⁴)·L(E₁₅, 3),

proved by Brunault (*Modular regulators and multiple Eisenstein values*, arXiv:2303.15554), gives the following:

- the 3-variable Mahler measure m((1 + x)(1 + y) + z) is transcendental and lies outside 𝒫;
- it is algebraically independent over 𝒫 of m(x + 1/x + y + 1/y + 1) = (15/4π²)·L(E₁₅, 2), even though both come from the same curve of conductor 15. This is because [OAI-25] makes L(E, 2) and L(E, 3) jointly independent.

Numerically, m((1 + x)(1 + y) + z) = 0.48399797347863853577… = −2L′(E₁₅, −1), agreeing to 20 digits.

Similarly, the hypergeometric and lattice-sum evaluations of L(E, 2) proved by Rogers and Zudilin (*From L-series of elliptic curves to Mahler measures*, conductors 20, 24, and CM conductors 27, 36) and by Rogers (arXiv:0806.3590) are transcendental, whenever the proven formula has the shape r·L(E, 2)·π^{−j} + q with q ∈ 𝒫.

Two remarks:

- Mahler measures are periods in the sense of Kontsevich–Zagier. Theorem 1 therefore says that these particular periods lie outside the subfield 𝒫.
- Before [OAI-25], the transcendence of these numbers, and even the irrationality of most of them, was not known.

---

## 2. The order of Sha of the congruent-number curves

For a squarefree n ≥ 1, let E_n be the curve y² = x³ − n²x. Take Tunnell's forms A, B (odd n) and C, D (even n), as in formal-conjectures `CongruentNumber`:

- A: 2x² + y² + 32z² = n;
- B: 2x² + y² + 8z² = n;
- C: 8x² + 2y² + 64z² = n;
- D: 8x² + 2y² + 16z² = n.

Put a(n) = |B(n)| − 2|A(n)| for odd n, and a(n) = |D(n)| − 2|C(n)| for even n. Let m be the odd part of n.

**Theorem 2.** If a(n) ≠ 0, then E_n has rank 0 and

  |Ш(E_n)| = ( a(n) / 2^{ω(m)+1} )²,

where ω(m) is the number of distinct prime factors of m. If a(n) = 0, then E_n has positive rank.

*Proof.* Tunnell (Invent. Math. 72 (1983)) expresses L(E_n, 1) as an explicit multiple of a(n)², via Waldspurger. The full BSD formula of [OAI-25] then gives |Ш| in terms of L(E_n, 1)/Ω, the Tamagawa numbers and the torsion (of order 4). Comparing the two gives a formula of the displayed shape. We determined the power of 2 and confirmed the formula numerically: for all 366 squarefree n < 1500 with L(E_n, 1) ≠ 0, the right-hand side equals PARI's analytic order L(E_n, 1)/`ellbsd`(E_n). The last sentence of the theorem is Section 1 of notes/bsd_release_consequences_dec2026.md. ∎

Examples: |Ш(E₁₇)| = 4, |Ш(E₄₃)| = 9, |Ш(E₈₂)| = 4.

---

## 3. θ-congruent numbers

Fujiwara (1997) calls n θ-congruent if some triangle with rational sides and area n√(r² − s²) has an angle θ with cos θ = s/r. For θ = π/3 and θ = 2π/3, n is θ-congruent whenever the curves

- E_{n,π/3}: y² = x(x + 3n)(x − n),
- E_{n,2π/3}: y² = x(x − 3n)(x + n)

have positive rank. (See Fujiwara; Kan, *Acta Arith.* 94 (2000). The converse needs a point of order greater than 2.)

**Theorem 3.** Let n be squarefree.

- If n ≡ 6, 10, 11, 13, 17, 18, 21, 22, 23 (mod 24), then n is π/3-congruent.
- If n ≡ 5, 9, 10, 15, 17, 19, 21, 22, 23 (mod 24), then n is 2π/3-congruent.

*Proof.* For squarefree n, the root number of each curve depends only on n mod 24. It equals −1 exactly on the listed classes; we checked this against PARI's `ellrootno` for all squarefree n < 3000, and the script rechecks it up to 10000. In those classes, [OAI-19] and the functional equation give odd, hence positive, rank. ∎

These are the θ-analogues of "every squarefree n ≡ 5, 6, 7 (mod 8) is congruent".

---

## 4. Mordell curves y² = x³ + k

**Theorem 4.** Let k ≠ 0 be sixth-power-free. Write k = 2^{v₂}u₂ and k = 3^{v₃}u₃, with u₂ odd and u₃ prime to 3. Then

  w(y² = x³ + k) = − ε₂ · ε₃ · ∏_{p ≥ 5, p | k} η_p,

where:

- η_p = (−1/p) if v_p(k) is odd, and η_p = (−3/p) if v_p(k) = 2 or 4 (Rohrlich's local factors);
- ε₂ = −1 if u₂ ≡ 1 (mod 4) and v₂ ∈ {1, 3, 4, 5}; otherwise ε₂ = +1;
- ε₃ is given by this table, with u₃ taken mod 9:

| v₃ \ u₃ mod 9 | 1 | 2 | 4 | 5 | 7 | 8 |
|---|---|---|---|---|---|---|
| 0 | −1 | −1 | −1 | +1 | +1 | −1 |
| 1 | +1 | −1 | +1 | −1 | +1 | −1 |
| 2 | +1 | −1 | +1 | −1 | +1 | −1 |
| 3 | −1 | +1 | +1 | −1 | −1 | −1 |
| 4 | −1 | +1 | −1 | +1 | −1 | +1 |
| 5 | −1 | +1 | −1 | +1 | −1 | +1 |

Whenever this root number is −1, the curve y² = x³ + k has infinitely many rational points.

*Proof.* The formula was fitted on all sixth-power-free k with |k| ≤ 60000. It was then tested, with zero mismatches against PARI's `ellrootno`, on 98,690 further k (60000 < |k| ≤ 110000, plus k = 243u for |u| ≤ 300); the script rechecks all 216,254 sixth-power-free k with |k| ≤ 110000. Compare also the local computations in the literature (e.g. Várilly-Alvarado, *Algebra Number Theory* 5 (2011)). For root number −1, [OAI-19] gives odd rank, so the rank is at least 1 and E(Q) is infinite. ∎

---

## Notes on credit

- Sections 1, 3 and 4 are short deductions from [OAI-19] or [OAI-25] combined with published theorems: the Mahler identities, Fujiwara–Kan, and the classical local root numbers.
- The root-number formulas in Sections 3 and 4 and the power of 2 in Section 2 were determined and checked computationally.
- As of 27 December 2026 we found no prior posting of these consequences.

Archived (with the L(E,3) extension): DOI 10.5281/zenodo.25684379 (release snapshot-2026-12-27d).
