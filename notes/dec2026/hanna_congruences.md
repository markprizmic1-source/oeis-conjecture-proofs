# Hanna's functional-equation congruences: A376226, A384830 (proved); A355151, A354651 (C1, C2 proved)

Mark Vladimir Prizmic, December 2026.

All four proofs follow one pattern:
1. reduce the functional equation modulo p;
2. use Frobenius, F(x^p) = F(x)^p over F_p;
3. show that the reduced equation has a unique solution;
4. check that the conjectured pattern satisfies it.

## A376226: A(x) = A(x³ + 6xA³)/A(x² + 4xA²)
**Conjecture.** a(n) ≡ 1 (mod 3) iff n = 3^k; a(n) ≡ 2 (mod 3) iff n = (3^i + 3^j)/2 with i < j; otherwise a(n) ≡ 0.

**Uniqueness.** Write the equation as A(x)·A(x² + 4xA²) = A(x³ + 6xA³). Compare coefficients of x^{n+2}. The unknown a(n) enters only through the term a(n)·[x²]A(x² + 4xA²) = a(n)·a(1) = a(n); every other term involves a(j) with j < n. So a(n) is determined by a recursion whose leading coefficient is a unit. The same holds for the equation reduced mod 3, so it has a unique solution in F₃[[x]] with a(1) = 1.

**Reduced equation.** Mod 3 the equation is A·A(x² + xA²) = A(x³). Over F₃, A(x³) = A³. Cancelling A (F₃[[x]] is an integral domain) leaves

    A(x² + xA²) = A².

**The candidate.** Let S(t) = Σ_k t^{3^k} ∈ F₃[[t]]. Then S = t + S³, so S is the unique series with S − S³ = t. Put B(x) = S(√x)² = Σ_k x^{3^k} + 2 Σ_{i<j} x^{(3^i+3^j)/2}. This is exactly the conjectured residue pattern.

**Check.** Let s = S(t) with x = t², so B(x) = s² and t = s − s³. Then

    x² + xB² = t⁴ + t²s⁴ = s⁴(1 − s²)²((1 − s²)² + s²) = s⁴(1 − s²)²(1 + s²)² = u²,  u = s² − s⁶,

where (1 − s²)² + s² = 1 − s² + s⁴ = (1 + s²)² because −1 ≡ 2 (mod 3). Now u = s² − (s²)³, and s² = u + ⋯, so uniqueness of S gives S(u) = s². Hence B(x² + xB²) = B(u²) = S(u)² = s⁴ = B², and B solves the reduced equation. By uniqueness, A ≡ B (mod 3). ∎

## A384830: A(x) = A(x³ − 3xA³)/A(x² − 2xA²)
- **Mod 3 (C2, C3).** The reduced equation is A·A(x² + xA²) = A(x³), the same as for A376226. So the same residue pattern holds.
- **Mod 2 (C1: a(n) odd iff n = 2^k).** The reduced equation is A(x)·A(x²) = A(x³ + xA³), that is, A³ = A(x³ + xA³). Let C = Σ_k x^{2^k}, so C² + C = x. Then

      x³ + xC³ = (C + C²)³ + (C + C²)C³ = C³(1 + C)(1 + C + C²) = C³ + C⁶.

  The series u = C³ satisfies u + u² = w with w = x³ + xC³, so C(w) = C³. The uniqueness argument is the same as above. ∎

## A355151 and A354651: C1 and C2 proved, C3 open
- A355151 = Rev(φ/(1 − φ)) and A354651 = Rev(φ/(1 + φ)), where φ(y) = Σ_{n≥1} (−1)^{n+1} y^{n²}. Equivalently, φ(A) = x/(1 ± x).
- **Mod 2.** Both reduce to Q(A) = R(x), where Q(y) = Σ_{n≥1} y^{n²} and R(x) = x/(1 + x) is an involution over F₂. Hence A = P∘R with P = Q⁻¹.
- **C1 and C2** (a(4n) even; a(4n+1) ≡ a(4n+2) ≡ a(4n+3) mod 2) say exactly that A ∈ (x + x² + x³)·F₂[[x⁴]].
- **Key identity for P.** Over F₂, split the n-sum in Q(P) = t by the parity of n.
  - Even n = 2m: Σ_m P^{4m²} = Q(P)⁴ = t⁴.
  - Odd n: n² = 8T + 1 with T a triangular number, so Σ_{n odd} P^{n²} = P·ψ(P⁸) = P·ψ(P)⁸, where ψ(y) = Σ_{m≥0} y^{m(m+1)/2}.
  - Hence t + t⁴ = P·ψ(P)⁸. Since ψ(P)⁸ is an invertible series in t⁸, this gives **P = (t + t⁴)·c(t⁸)** with c = ψ(P)^{−8}.
- **Composing with R.** Over F₂, R + R⁴ = (x + x² + x³)/(1 + x⁴), and c(R⁸) = c(R(x⁸)) ∈ F₂[[x⁸]]. So

      A = P(R) = (R + R⁴)·c(R⁸) ∈ (x + x² + x³)·F₂[[x⁴]],

  which is C1 and C2. ∎ (The proof in fact gives a little more: A·(1 + x⁴)/(x + x² + x³) ∈ F₂[[x⁸]].)
- **Check.** PARI confirms all three conjectures for n ≤ 400 and P ∈ (t + t⁴)F₂[[t⁴]] for n ≤ 600.
- **C3 (mod 4) is open.** The analogous mod-4 class is *not* closed under composition (random tests fail), so C3 needs an argument specific to φ.
