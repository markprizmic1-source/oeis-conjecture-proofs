/-
Erdős Problem #212 (Erdős–Ulam): no dense rational-distance set in the plane,
from the Zariski non-density of rational-distance sets.

Mark Vladimir Prizmic, 8 December 2026.

`Erdos212Statement` is the body of `Erdos212.erdos_212` in google-deepmind/formal-conjectures
(FormalConjectures/ErdosProblems/212.lean), word for word.

The single hypothesis `NotZariskiDense` says that every rational-distance set in ℝ² lies in the
zero set of a nonzero real polynomial in two variables. This is the published consequence of the
Bombieri–Lang conjecture for surfaces of general type over ℚ:
  * T. Tao, blog post of 20 Dec 2014, Remark 5;
  * J. Shaffaf, Discrete Comput. Geom. 60 (2018) 283–293;
  * K. Ascher, L. Braune, A. Turchet, Bull. LMS 52 (2020) 1053–1063, §1.
L. Alpöge announced a proof of Vojta's conjecture, including Bombieri–Lang, on 7–8 Dec 2026.
Mathlib cannot yet state "surface of general type", so the step Bombieri–Lang ⟹ `NotZariskiDense`
(Tao's Theorem 4, a computation of global differential forms) is not formalized here.

Everything below that hypothesis is fully formal: no `sorry`; see `#print axioms` at the end.
-/
import Mathlib

open Set

namespace Erdos212

/-- Erdős #212, as stated in formal-conjectures: a dense subset of `ℂ ≅ ℝ²` with all pairwise
distances rational. -/
def Erdos212Statement : Prop :=
  ∃ u : Set ℂ, Dense u ∧ u.Pairwise fun c₁ c₂ => dist c₁ c₂ ∈ Set.range Rat.cast

/-- A rational-distance set. -/
def IsRationalDistanceSet (u : Set ℂ) : Prop :=
  u.Pairwise fun c₁ c₂ => dist c₁ c₂ ∈ Set.range (Rat.cast : ℚ → ℝ)

/-- Coordinates of a point of `ℂ` in `ℝ²`. -/
def coords (z : ℂ) : Fin 2 → ℝ := ![z.re, z.im]

lemma continuous_coords : Continuous coords := by
  refine continuous_pi fun i => ?_
  fin_cases i
  · simpa [coords] using Complex.continuous_re
  · simpa [coords] using Complex.continuous_im

/-- **Hypothesis** (Tao 2014, Shaffaf 2018, from Bombieri–Lang for surfaces over ℚ): no
rational-distance set is Zariski dense in `ℝ²`. -/
def NotZariskiDense : Prop :=
  ∀ u : Set ℂ, IsRationalDistanceSet u →
    ∃ p : MvPolynomial (Fin 2) ℝ, p ≠ 0 ∧ ∀ z ∈ u, MvPolynomial.eval (coords z) p = 0

/-- The zero set of a real polynomial, viewed in `ℂ`, is closed. -/
lemma isClosed_zeroSet (p : MvPolynomial (Fin 2) ℝ) :
    IsClosed {z : ℂ | MvPolynomial.eval (coords z) p = 0} :=
  isClosed_eq ((MvPolynomial.continuous_eval p).comp continuous_coords) continuous_const

/-- **Unconditional.** A set contained in the zero set of a nonzero real polynomial in two
variables is not dense in `ℝ²`. -/
theorem not_dense_of_subset_zeroSet {u : Set ℂ} {p : MvPolynomial (Fin 2) ℝ} (hp : p ≠ 0)
    (hu : ∀ z ∈ u, MvPolynomial.eval (coords z) p = 0) : ¬ Dense u := by
  intro hd
  have huniv : {z : ℂ | MvPolynomial.eval (coords z) p = 0} = univ := by
    apply eq_univ_of_univ_subset
    rw [← hd.closure_eq]
    exact closure_minimal (fun z hz => hu z hz) (isClosed_zeroSet p)
  apply hp
  apply MvPolynomial.funext
  intro x
  have hz : (⟨x 0, x 1⟩ : ℂ) ∈ {z : ℂ | MvPolynomial.eval (coords z) p = 0} := by
    rw [huniv]; exact mem_univ _
  have hx : coords ⟨x 0, x 1⟩ = x := by
    funext i
    fin_cases i <;> rfl
  simp only [Set.mem_ofPred_eq, hx] at hz
  simp [hz]

/-- **Erdős #212, negative answer**, from the Zariski non-density of rational-distance sets. -/
theorem not_erdos_212_of_notZariskiDense (h : NotZariskiDense) : ¬ Erdos212Statement := by
  rintro ⟨u, hd, hu⟩
  obtain ⟨p, hp0, hpu⟩ := h u hu
  exact not_dense_of_subset_zeroSet hp0 hpu hd

end Erdos212

#print axioms Erdos212.not_erdos_212_of_notZariskiDense
