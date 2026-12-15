import Mark.HyperellipticGT
/-!
# Uniform bound for rational points on `y² = f(x)` from Alpöge's `UniformBombieriLang.Count`
-/

open Polynomial UniformBombieriLang UniformBombieriLang.UniformPoints.PointBounds
open UniformBombieriLang.UniformBounds.GeneralPosition

set_option linter.style.haveILetI false

namespace HyperellipticCount

/-- `y² - f(x)` as a polynomial in two variables. -/
noncomputable def curvePoly (f : ℂ[X]) : MvPolynomial (Fin 2) ℂ :=
  MvPolynomial.X 1 ^ 2 - aeval (MvPolynomial.X 0) f

/-- The affine curve `y² = f(x)` in `ℂ²`. -/
def curve (f : ℂ[X]) : Set (Fin 2 → ℂ) := {p | MvPolynomial.eval p (curvePoly f) = 0}

lemma totalDegree_aeval_X (f : ℂ[X]) :
    (aeval (MvPolynomial.X 0 : MvPolynomial (Fin 2) ℂ) f).totalDegree ≤ f.natDegree := by
  rw [aeval_eq_sum_range]
  refine (MvPolynomial.totalDegree_finsetSum _ _).trans (Finset.sup_le fun i hi => ?_)
  have hi' : i ≤ f.natDegree := Nat.lt_succ_iff.mp (Finset.mem_range.mp hi)
  rw [Algebra.smul_def, MvPolynomial.algebraMap_eq]
  refine (MvPolynomial.totalDegree_mul _ _).trans ?_
  rw [MvPolynomial.totalDegree_C, zero_add]
  refine (MvPolynomial.totalDegree_pow _ _).trans ?_
  rw [MvPolynomial.totalDegree_X, mul_one]
  exact hi'

lemma cutOut (f : ℂ[X]) (hdeg : f.natDegree = 6) : CutOutInWeight 6 (curve f) := by
  refine ⟨{curvePoly f}, ?_, ?_⟩
  · intro A hA
    rw [Set.mem_singleton_iff] at hA
    subst hA
    refine (MvPolynomial.totalDegree_sub _ _).trans (max_le ?_ ?_)
    · refine (MvPolynomial.totalDegree_pow _ _).trans ?_
      rw [MvPolynomial.totalDegree_X]; norm_num
    · exact (totalDegree_aeval_X f).trans hdeg.le
  · ext p; simp [curve]

lemma eval_curvePoly {L : Type} [Field L] [Algebra ℂ L] (f : ℂ[X]) (ξ : Fin 2 → L) :
    MvPolynomial.aeval ξ (curvePoly f) = ξ 1 ^ 2 - aeval (ξ 0) f := by
  simp [curvePoly, ← Polynomial.aeval_algHom_apply]

lemma eval_curvePoly' (f : ℂ[X]) (p : Fin 2 → ℂ) :
    MvPolynomial.eval p (curvePoly f) = p 1 ^ 2 - f.eval (p 0) := by
  have := eval_curvePoly (L := ℂ) f p
  simpa [MvPolynomial.coe_aeval_eq_eval, Polynomial.coe_aeval_eq_eval] using this

/-- **Uniform bound.** If Alpöge's `UniformBombieriLang` statement holds, then for every monic
separable `f ∈ ℂ[X]` of degree 6, the curve `y² = f(x)` has at most `ack 23 7` points with both
coordinates rational. -/
theorem card_rat_points_le (hU : UniformBombieriLang.Statement) (f : ℂ[X]) (hmon : f.Monic)
    (hdeg : f.natDegree = 6) (hsep : f.Separable) :
    {p : Fin 2 → ℂ | p ∈ curve f ∧ ∀ i, ∃ q : ℚ, p i = q}.encard ≤ ack 23 7 := by
  classical
  have hC := hU.2.2
  let t : Set ℂ := ∅
  have ht : AlgebraicIndepOn ℚ id t := by
    simp only [t, AlgebraicIndepOn]
    exact algebraicIndependent_empty_type_iff.mpr (algebraMap ℚ ℂ).injective
  have hrank : Module.rank (IntermediateField.adjoin ℚ t) (⊥ : IntermediateField
      (IntermediateField.adjoin ℚ t) ℂ) ≤ 6 := by
    rw [IntermediateField.rank_bot]; norm_num
  have key := hC ℂ 6 2 (by norm_num) t ht ⊥ hrank (curve f) (cutOut f hdeg)
  have hgt : ∀ (L : Type) [Field L] [Algebra ℂ L] (ξ : Fin 2 → L),
      (∀ P, (∀ x ∈ curve f, MvPolynomial.eval x P = 0) → MvPolynomial.aeval ξ P = 0) →
      BirationalTypes.GeneralType ℂ (IntermediateField.adjoin ℂ (Set.range ξ)) := by
    intro L _ _ ξ hξ
    have h0 := hξ (curvePoly f) (fun x hx => hx)
    rw [eval_curvePoly, sub_eq_zero] at h0
    set E := IntermediateField.adjoin ℂ (Set.range ξ)
    let x : E := ⟨ξ 0, IntermediateField.subset_adjoin _ _ ⟨0, rfl⟩⟩
    let y : E := ⟨ξ 1, IntermediateField.subset_adjoin _ _ ⟨1, rfl⟩⟩
    have hy : y ^ 2 = aeval x f := by
      apply Subtype.val_injective
      rw [IntermediateField.coe_pow, ← IntermediateField.aeval_coe]
      exact h0
    have htop : IntermediateField.adjoin ℂ {x, y} = (⊤ : IntermediateField ℂ E) := by
      rw [eq_top_iff]
      intro z _
      have hle : E ≤ (IntermediateField.adjoin ℂ {x, y}).map E.val := by
        show IntermediateField.adjoin ℂ (Set.range ξ) ≤ _
        rw [IntermediateField.adjoin_le_iff]
        rintro _ ⟨i, rfl⟩
        rw [SetLike.mem_coe, IntermediateField.mem_map]
        fin_cases i
        · exact ⟨x, IntermediateField.subset_adjoin _ _ (by simp), rfl⟩
        · exact ⟨y, IntermediateField.subset_adjoin _ _ (by simp), rfl⟩
      have h := hle z.2
      rw [IntermediateField.mem_map] at h
      obtain ⟨w, hw, hwz⟩ := h
      have : w = z := Subtype.val_injective hwz
      rwa [← this]
    exact HyperellipticGT.generalType f hmon hdeg hsep x y hy htop
  have hb := key hgt
  refine le_trans (Set.encard_le_encard ?_) hb
  rintro p ⟨hp, hq⟩
  refine ⟨hp, fun i => ?_⟩
  obtain ⟨q, hq⟩ := hq i
  rw [SetLike.mem_coe, IntermediateField.mem_bot]
  refine ⟨⟨(q : ℂ), ?_⟩, ?_⟩
  · simpa only [eq_ratCast] using IntermediateField.algebraMap_mem (IntermediateField.adjoin ℚ t) q
  · rw [hq]; rfl

end HyperellipticCount
