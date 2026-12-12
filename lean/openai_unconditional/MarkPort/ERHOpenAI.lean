import Mathlib

set_option autoImplicit false
set_option relaxedAutoImplicit false

/-!
# Alpöge's ERH statement implies the Extended Riemann Hypothesis of formal-conjectures,
# and with it Artin's primitive root conjecture (Hooley) and Green's Problem 93 (Breuillard–Varjú)

Part 1 is L. Alpöge's statement file `ExtendedRiemannHypothesis.lean` from
https://alpo.ge/statements_only.tar.gz (file sha256
babfb014ca22748a77c0146d93eb6f8bcc41b66f978052f0078a31bb8d8c477f), copied verbatim
except that the line `theorem statement : Statement := sorry` is removed.

Part 2 copies, word for word, the definitions and statements of google-deepmind/formal-conjectures
(commit ebeedec) that are needed: `ERH.IsDedekindZeta` and `ERH.ExtendedRiemannHypothesis`
(FormalConjectures/Millennium/RiemannHypothesis.lean), `Set.partialDensity` and `Set.HasDensity`
(FormalConjecturesForMathlib/Data/Set/Density.lean), Artin's conjecture
(FormalConjectures/Wikipedia/ArtinPrimitiveRootsConjecture.lean) and Green's Problem 93
(FormalConjectures/GreensOpenProblems/93.lean). Attributes such as `@[category ...]` are omitted.

The only mathematics proved here is `erh_of_alpoge`: Alpöge's entire function and any
continuation of the Dedekind zeta function differ by the factor `s - 1` on `ℂ ∖ {1}`
(identity theorem), so they have the same zeros in the critical strip.
The deductions of Artin's conjecture (Hooley 1967) and of Problem 93 (Breuillard–Varjú 2019)
from the Extended Riemann Hypothesis are published theorems; formal-conjectures records them as
solved (`conditional_artin_primitive_roots.parts.i`, `.parts.ii`,
`green_93.variants.breuillard_varju`), and here they enter as hypotheses whose statements are
exactly those of formal-conjectures.
-/

/-! ## Part 1. Alpöge's statement (verbatim) -/

namespace ExtendedRiemannHypothesis

def Statement : Prop :=
  ∀ (F : Type) [Field F] [NumberField F],
    ∃ Z : ℂ → ℂ, Differentiable ℂ Z ∧
      (∀ s : ℂ, 1 < s.re → Z s = (s - 1) * NumberField.dedekindZeta F s) ∧
      (∀ s : ℂ, 0 < s.re → Z s = 0 → s.re = 1 / 2)

end ExtendedRiemannHypothesis

/-! ## Part 2. formal-conjectures definitions (verbatim) -/

namespace ERH

/-- `Z` is a Dedekind zeta function of the number field `K`: it is holomorphic away from $s = 1$
and agrees with the Dedekind zeta series of `K` on $\operatorname{Re} s > 1$, where that series
converges. Such a `Z` is uniquely determined on $\mathbb{C} \setminus \{1\}$.

Mathlib's `NumberField.dedekindZeta` is only the Dirichlet series. Outside
$\operatorname{Re} s > 1$ it takes the junk value $0$, so we quantify over continuations
instead. -/
def IsDedekindZeta (K : Type*) [Field K] [NumberField K] (Z : ℂ → ℂ) : Prop :=
  DifferentiableOn ℂ Z {1}ᶜ ∧ ∀ s : ℂ, 1 < s.re → Z s = NumberField.dedekindZeta K s

/-- The **Extended Riemann Hypothesis** for a number field $K$: every zero of (the analytic
continuation of) the Dedekind zeta function $\zeta_K$ in the critical strip
$0 < \operatorname{Re} s < 1$ has real part $\frac{1}{2}$. -/
def ExtendedRiemannHypothesis (K : Type*) [Field K] [NumberField K] : Prop :=
  ∀ Z : ℂ → ℂ, IsDedekindZeta K Z → ∀ s : ℂ, 0 < s.re → s.re < 1 → Z s = 0 → s.re = 1 / 2

end ERH

/-! ## Part 3. The bridge -/

open Filter Topology

/-- **Alpöge's ERH statement implies formal-conjectures' `ERH.extended_riemann_hypothesis`**
for every number field `K : Type` (the statement of `ERH.extended_riemann_hypothesis`, whose
binder is `K : Type*`, at universe `0`; every use of ERH in formal-conjectures is at this
universe). -/
theorem erh_of_alpoge (h : ExtendedRiemannHypothesis.Statement)
    (K : Type) [Field K] [NumberField K] : ERH.ExtendedRiemannHypothesis K := by
  intro Z hZ s hs0 hs1 hZs
  obtain ⟨W, hWdiff, hWeq, hWzero⟩ := h K
  have hUopen : IsOpen ({1}ᶜ : Set ℂ) := isOpen_compl_singleton
  have hUconn : IsPreconnected ({1}ᶜ : Set ℂ) := by
    refine (isConnected_compl_singleton_of_one_lt_rank ?_ (1 : ℂ)).isPreconnected
    rw [Complex.rank_real_complex]
    exact Cardinal.one_lt_two
  have hV : AnalyticOnNhd ℂ (fun t : ℂ => (t - 1) * Z t) ({1}ᶜ : Set ℂ) :=
    ((differentiable_id.sub_const (1 : ℂ)).differentiableOn.mul hZ.1).analyticOnNhd hUopen
  have hW : AnalyticOnNhd ℂ W ({1}ᶜ : Set ℂ) := hWdiff.differentiableOn.analyticOnNhd hUopen
  have h2 : (2 : ℂ) ∈ ({1}ᶜ : Set ℂ) := by norm_num
  have hev : (fun t : ℂ => (t - 1) * Z t) =ᶠ[𝓝 (2 : ℂ)] W := by
    have hopen : IsOpen {t : ℂ | 1 < t.re} := isOpen_lt continuous_const Complex.continuous_re
    have hmem : (2 : ℂ) ∈ {t : ℂ | 1 < t.re} := by norm_num
    filter_upwards [hopen.mem_nhds hmem] with t ht
    rw [hWeq t ht, hZ.2 t ht]
  have heq := hV.eqOn_of_preconnected_of_eventuallyEq hW hUconn h2 hev
  have hsU : s ∈ ({1}ᶜ : Set ℂ) := by
    intro hs
    rw [Set.mem_singleton_iff] at hs
    rw [hs, Complex.one_re] at hs1
    exact lt_irrefl _ hs1
  have hWs : W s = 0 := by
    have := heq hsU
    simp only [hZs, mul_zero] at this
    exact this.symm
  exact hWzero s hs0 hWs

/-! ## Part 4. Artin's primitive root conjecture (formal-conjectures, verbatim) -/

namespace Set

/--
Given a set `S` and an element `b` in an order `β`, where all intervals bounded above are finite,
we define the partial density of `S` (relative to a set `A`) to be the proportion of elements in
`{x ∈ A | x < b}` that lie in `S ∩ A`.
-/
@[inline]
noncomputable abbrev partialDensity {β : Type*} [Preorder β] [LocallyFiniteOrderBot β]
    (S : Set β) (A : Set β := Set.univ) (b : β) : ℝ :=
  ((S ∩ A) ∩ Iio b).ncard / (A ∩ Iio b).ncard

/--
A set `S` in an order `β` where all intervals bounded above are finite is said to have
density `α : ℝ` (relative to a set `A`) if the proportion of `x ∈ S` such that `x < n`
in `A` tends to `α` as `n → ∞`.
-/
def HasDensity {β : Type*} [Preorder β] [LocallyFiniteOrderBot β]
    (S : Set β) (α : ℝ) (A : Set β := Set.univ) : Prop :=
  Tendsto (fun (b : β) => S.partialDensity A b) atTop (𝓝 α)

end Set

open ERH


/-- The statement of `OAI.NumberTheory.ERH.extended_riemann_hypothesis` in `openai/math`
(`lean/ComparatorChallenges/ExtendedRiemannHypothesis.lean`, commit 0a7d702, 12 Dec 2026), at universe 0.
Its `ExtendedRiemannHypothesis` and `IsDedekindZeta` are word for word the formal-conjectures
definitions `ERH.ExtendedRiemannHypothesis` and `ERH.IsDedekindZeta` copied above. OpenAI's library proves it. -/
def OAIERHStatement : Prop :=
  ∀ (K : Type) [Field K] [NumberField K], ERH.ExtendedRiemannHypothesis K

namespace ArtinPrimitiveRootsConjecture

open Polynomial in
/-- **Hooley's hypothesis** for $a$: the Riemann hypothesis holds for the Dedekind zeta function
of the Kummer field $\mathbb{Q}(\zeta_k, a^{1/k})$, the splitting field of $X^k - a$ over
$\mathbb{Q}$, for every squarefree $k$. This is the hypothesis under which Hooley [Ho67] proved
Artin's conjecture. It is a special case of `ERH.extended_riemann_hypothesis`. -/
def HooleyHypothesis (a : ℤ) : Prop :=
  ∀ k : ℕ, Squarefree k →
    letI := NumberField.of_module_finite ℚ (X ^ k - C (a : ℚ)).SplittingField
    ExtendedRiemannHypothesis (X ^ k - C (a : ℚ)).SplittingField

/-- Let $S(a)$ be the set of primes such that $a$ is a primitive root modulo $p$. -/
abbrev S (a : ℤ) : Set ℕ :=
  {p : ℕ | p.Prime ∧ orderOf (a : ZMod p) = (p-1 : ℕ)}

/--
**Artin's Constant** is defined to be the product
$$\prod_{p\ \text{prime}} \left(1 - \frac{1}{p(p - 1)}\right)$$.
-/
noncomputable def ArtinConstant : ℝ :=
  ∏' p : Nat.Primes, (1 - 1 / (p * (p - 1)) : ℝ)

open Polynomial in
/-- OpenAI's proved ERH gives Hooley's hypothesis for every integer `a`. -/
theorem hooleyHypothesis_of_oai (h : OAIERHStatement) (a : ℤ) :
    HooleyHypothesis a := by
  intro k _
  let _ := NumberField.of_module_finite ℚ (X ^ k - C (a : ℚ)).SplittingField
  exact h _

/-- **Artin's conjecture, first half** (formal-conjectures `artin_primitive_roots.parts.i`, in the
list FC100OpenSet2), from OpenAI's proved ERH and Hooley's theorem. The hypothesis `hooley` is
the statement of formal-conjectures' `conditional_artin_primitive_roots.parts.i` [Ho67]. -/
theorem artin_primitive_roots_parts_i_of_oai (h : OAIERHStatement)
    (hooley : ∀ (a : ℤ) (_ha : ¬IsSquare a) (_ha' : a ≠ -1) (_h : HooleyHypothesis a),
      ∃ x > 0, (S a).HasDensity x {p | p.Prime})
    (a : ℤ) (ha : ¬IsSquare a) (ha' : a ≠ -1) :
    ∃ x > 0, (S a).HasDensity x {p | p.Prime} :=
  hooley a ha ha' (hooleyHypothesis_of_oai h a)

/-- **Artin's conjecture, second half** (formal-conjectures `artin_primitive_roots.parts.ii`), from
OpenAI's proved ERH and Hooley's theorem (statement of
`conditional_artin_primitive_roots.parts.ii`). -/
theorem artin_primitive_roots_parts_ii_of_oai (h : OAIERHStatement)
    (hooley : ∀ (a a_0 b : ℤ) (_ha : a = a_0 * b ^ 2)
      (_ha' : ∀ n m, m ≠ 1 → a ≠ n ^ m) (_ha_0 : Squarefree a_0)
      (_ha_0' : ¬a_0 ≡ 1 [ZMOD 4])
      (_h : HooleyHypothesis a),
      (S a).HasDensity ArtinConstant {p | p.Prime})
    (a a_0 b : ℤ) (ha : a = a_0 * b ^ 2)
    (ha' : ∀ n m, m ≠ 1 → a ≠ n ^ m) (ha_0 : Squarefree a_0)
    (ha_0' : ¬a_0 ≡ 1 [ZMOD 4]) :
    (S a).HasDensity ArtinConstant {p | p.Prime} :=
  hooley a a_0 b ha ha' ha_0 ha_0' (hooleyHypothesis_of_oai h a)

end ArtinPrimitiveRootsConjecture

/-! ## Part 5. Green's Problem 93 (formal-conjectures, verbatim) -/

open Polynomial

namespace Green93

/--
`monicPoly a` is the monic polynomial $X^n + a_{n-1} X^{n-1} + \cdots + a_1 X + a_0 \in
\mathbb{Z}[X]$ with lower coefficients `a j`, $0 \le j < n$.
-/
noncomputable def monicPoly {n : ℕ} (a : Fin n → ℕ) : ℤ[X] :=
  X ^ n + ∑ j : Fin n, C (a j : ℤ) * X ^ (j : ℕ)

open scoped Classical in
/--
`irreducibleProb M n` is the probability that the random monic polynomial
$$X^n + a_{n-1} X^{n-1} + \cdots + a_1 X + a_0$$
of degree $n$ is irreducible, where $a_0, \dots, a_{n-1}$ are chosen uniformly from
$\{0, 1, \dots, M\}$, conditioned on the constant term $a_0$ being nonzero.
-/
noncomputable def irreducibleProb (M n : ℕ) : ℝ :=
  ((Finset.univ.filter fun a : Fin n → Fin (M + 1) ↦
      (monicPoly fun j ↦ (a j : ℕ)).coeff 0 ≠ 0 ∧
        Irreducible (monicPoly fun j ↦ (a j : ℕ))).card : ℝ) /
    (Finset.univ.filter fun a : Fin n → Fin (M + 1) ↦
      (monicPoly fun j ↦ (a j : ℕ)).coeff 0 ≠ 0).card

/--
The Riemann hypothesis holds for the Dedekind zeta function of every number field $\mathbb{Q}(a)$
generated by a root $a$ of a nonzero polynomial with all coefficients in $\{0, 1\}$.
-/
def ZeroOneRootFieldsRH : Prop :=
  ∀ (K : Type) [Field K] [NumberField K] (f : ℤ[X]) (a : K),
    f ≠ 0 → (∀ i, f.coeff i = 0 ∨ f.coeff i = 1) → aeval a f = 0 →
      IntermediateField.adjoin ℚ {a} = ⊤ → ERH.ExtendedRiemannHypothesis K

/-- OpenAI's proved ERH gives the hypothesis of Breuillard and Varjú. -/
theorem zeroOneRootFieldsRH_of_oai (h : OAIERHStatement) :
    ZeroOneRootFieldsRH :=
  fun K _ _ _ _ _ _ _ _ => h K

/-- **Green's Problem 93** (formal-conjectures `green_93`): $p_n \to 1$, from Alpöge's ERH
statement and the theorem of Breuillard and Varjú (statement of
`green_93.variants.breuillard_varju`). -/
theorem green_93_of_oai (h : OAIERHStatement)
    (breuillard_varju : ZeroOneRootFieldsRH →
      Tendsto (fun n : ℕ ↦ irreducibleProb 1 n) atTop (𝓝 1)) :
    Tendsto (fun n : ℕ ↦ irreducibleProb 1 n) atTop (𝓝 1) :=
  breuillard_varju (zeroOneRootFieldsRH_of_oai h)

end Green93

#print axioms erh_of_alpoge
#print axioms ArtinPrimitiveRootsConjecture.artin_primitive_roots_parts_i_of_oai
#print axioms ArtinPrimitiveRootsConjecture.artin_primitive_roots_parts_ii_of_oai
#print axioms Green93.green_93_of_oai
