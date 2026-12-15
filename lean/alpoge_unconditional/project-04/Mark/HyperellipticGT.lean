import Statements.UniformBombieriLang
import Mark.FunctionFieldDeriv
/-!
# Curves `y² = f(x)` with `f` separable of degree 6 are of general type (Alpöge's definition)

For the function field `K = k(x, y)`, `y² = f(x)`, we produce the data required by
`UniformBombieriLang.BirationalTypes.GeneralType`: the transcendence basis `x`, the derivation
`d/dx`, `m = 1`, and `g = 1/y`. The forms `dx/y` and `x dx/y` are regular at every valuation
ring of `K` containing `k` (three cases: `y` a unit; `y` in the maximal ideal, where `f'(x)` is
a unit; `x` a pole, where `y x⁻³` is a unit). If `x` is algebraic over `k`, `K/k` is algebraic
and the empty transcendence basis works.
-/

open Polynomial IntermediateField UniformBombieriLang.BirationalTypes

set_option linter.style.haveILetI false

namespace HyperellipticGT

variable {k K : Type} [Field k] [CharZero k] [Field K] [Algebra k K]

section Val

variable (O : ValuationSubring K) (hk : ∀ c : k, algebraMap k K c ∈ O)
include hk

lemma v_const_le (c : k) : O.valuation (algebraMap k K c) ≤ 1 :=
  (O.valuation_le_one_iff _).2 (hk c)

lemma v_const_eq (c : k) (hc : c ≠ 0) : O.valuation (algebraMap k K c) = 1 := by
  have h1 := v_const_le O hk c
  have h2 := v_const_le O hk c⁻¹
  have hm : O.valuation (algebraMap k K c) * O.valuation (algebraMap k K c⁻¹) = 1 := by
    rw [← map_mul, ← map_mul, mul_inv_cancel₀ hc, map_one, map_one]
  by_contra hne
  have hlt : O.valuation (algebraMap k K c) < 1 := lt_of_le_of_ne h1 hne
  have : O.valuation (algebraMap k K c) * O.valuation (algebraMap k K c⁻¹) < 1 :=
    mul_lt_one_of_lt_of_le hlt h2
  rw [hm] at this
  exact lt_irrefl _ this

lemma v_aeval_le_one (x : K) (hx : O.valuation x ≤ 1) (p : k[X]) :
    O.valuation (aeval x p) ≤ 1 := by
  rw [aeval_eq_sum_range]
  refine Valuation.map_sum_le _ (fun i _ => ?_)
  rw [Algebra.smul_def, map_mul, map_pow]
  exact mul_le_one' (v_const_le O hk _) (pow_le_one' hx _)

lemma v_aeval_le_pow (x : K) (hx : 1 ≤ O.valuation x) (p : k[X]) :
    O.valuation (aeval x p) ≤ O.valuation x ^ p.natDegree := by
  rw [aeval_eq_sum_range]
  refine Valuation.map_sum_le _ (fun i hi => ?_)
  rw [Algebra.smul_def, map_mul, map_pow]
  have hi' : i ≤ p.natDegree := Nat.lt_succ_iff.mp (Finset.mem_range.mp hi)
  calc O.valuation (algebraMap k K (p.coeff i)) * O.valuation x ^ i
      ≤ 1 * O.valuation x ^ p.natDegree :=
        mul_le_mul' (v_const_le O hk _) (pow_le_pow_right₀ hx hi')
    _ = _ := one_mul _

lemma v_aeval_monic (f : k[X]) (hmon : f.Monic) {n : ℕ} (hdeg : f.natDegree = n) (hn : 0 < n)
    (x : K) (hx : 1 < O.valuation x) : O.valuation (aeval x f) = O.valuation x ^ n := by
  have hxn : O.valuation x ^ (n - 1) < O.valuation x ^ n :=
    pow_lt_pow_right₀ hx (Nat.sub_lt hn one_pos)
  have hlow : O.valuation (aeval x (f - X ^ n)) < O.valuation x ^ n := by
    by_cases h0 : f - X ^ n = 0
    · rw [h0, map_zero, map_zero]
      exact lt_of_le_of_lt zero_le (lt_of_le_of_lt (zero_le (a := O.valuation x ^ (n - 1))) hxn)
    · have hdeg' : (f - X ^ n).natDegree < n := by
        have hlt : (f - X ^ n).degree < f.degree := by
          apply degree_sub_lt_left
          · rw [degree_X_pow, degree_eq_natDegree hmon.ne_zero, hdeg]
          · exact hmon.ne_zero
          · rw [hmon.leadingCoeff, leadingCoeff_X_pow]
        have := natDegree_lt_natDegree h0 hlt
        omega
      calc O.valuation (aeval x (f - X ^ n)) ≤ O.valuation x ^ (f - X ^ n).natDegree :=
            v_aeval_le_pow O hk x hx.le _
        _ ≤ O.valuation x ^ (n - 1) := pow_le_pow_right₀ hx.le (by omega)
        _ < _ := hxn
  have : aeval x f = x ^ n + aeval x (f - X ^ n) := by simp
  rw [this, Valuation.map_add_eq_of_lt_left _ (by rwa [map_pow]), map_pow]

/-- The local computation: `dx/y` and `x dx/y` are regular at `O`. -/
lemma regular_local (D : Derivation k K K) (f : k[X]) (hmon : f.Monic) (hdeg : f.natDegree = 6)
    (hsep : f.Separable) (x y : K) (hy : y ^ 2 = aeval x f) (hy0 : y ≠ 0) (hD : D x = 1) :
    (∃ a u : K, a ∈ O ∧ u ∈ O ∧ y⁻¹ = a * D u) ∧
      (∃ a u : K, a ∈ O ∧ u ∈ O ∧ y⁻¹ * x = a * D u) := by
  have h2 : (2 : K) ≠ 0 := by
    rw [← map_ofNat (algebraMap k K) 2]; exact (_root_.map_ne_zero _).2 two_ne_zero
  have hv2 : O.valuation (2 : K) = 1 := by
    rw [← map_ofNat (algebraMap k K) 2]; exact v_const_eq O hk 2 two_ne_zero
  have hDy : 2 * y * D y = aeval x (derivative f) := by
    have e := congrArg D hy
    rw [Derivation.leibniz_pow, Derivation.map_aeval, hD] at e
    simp only [smul_eq_mul, mul_one, nsmul_eq_mul] at e
    rw [← e]; push_cast; ring
  have hmem : ∀ z : K, O.valuation z ≤ 1 → z ∈ O := fun z h => (O.valuation_le_one_iff z).1 h
  have hle : ∀ z : K, z ∈ O → O.valuation z ≤ 1 := fun z h => (O.valuation_le_one_iff z).2 h
  by_cases hx : O.valuation x ≤ 1
  · have hfx : O.valuation (aeval x f) ≤ 1 := v_aeval_le_one O hk x hx f
    have hvy : O.valuation y ≤ 1 := by
      by_contra h
      push Not at h
      have : 1 < O.valuation y ^ 2 := one_lt_pow₀ h two_ne_zero
      rw [← map_pow, hy] at this
      exact absurd hfx (not_le.mpr this)
    by_cases hyu : O.valuation y = 1
    · have hyi : O.valuation y⁻¹ = 1 := by rw [map_inv₀, hyu, inv_one]
      refine ⟨⟨y⁻¹, x, hmem _ hyi.le, hmem _ hx, by rw [hD, mul_one]⟩,
        ⟨y⁻¹ * x, x, hmem _ ?_, hmem _ hx, by rw [hD, mul_one]⟩⟩
      rw [map_mul, hyi, one_mul]; exact hx
    · have hylt : O.valuation y < 1 := lt_of_le_of_ne hvy hyu
      have hflt : O.valuation (aeval x f) < 1 := by
        rw [← hy, map_pow]; exact pow_lt_one₀ zero_le hylt two_ne_zero
      obtain ⟨A, B, hAB⟩ := hsep
      have e := congrArg (aeval x) hAB
      rw [map_add, map_mul, map_mul, map_one] at e
      have hAf : O.valuation (aeval x A * aeval x f) < 1 := by
        rw [map_mul]
        exact lt_of_le_of_lt (mul_le_of_le_one_left' (v_aeval_le_one O hk x hx A)) hflt
      have hBf : O.valuation (aeval x B * aeval x (derivative f)) = 1 := by
        have : aeval x B * aeval x (derivative f) = 1 - aeval x A * aeval x f := by
          rw [← e]; ring
        rw [this]; exact Valuation.map_one_sub_of_lt _ hAf
      have hf' : O.valuation (aeval x (derivative f)) = 1 := by
        apply le_antisymm (v_aeval_le_one O hk x hx _)
        by_contra h
        push Not at h
        have : O.valuation (aeval x B * aeval x (derivative f)) < 1 := by
          rw [map_mul]; exact lt_of_le_of_lt (mul_le_of_le_one_left' (v_aeval_le_one O hk x hx B)) h
        rw [hBf] at this; exact lt_irrefl _ this
      have hf'0 : aeval x (derivative f) ≠ 0 := by
        intro h0; rw [h0, map_zero] at hf'; exact zero_ne_one hf'
      have hDy' : D y = aeval x (derivative f) / (2 * y) := by
        rw [eq_div_iff (mul_ne_zero h2 hy0), mul_comm]; exact hDy
      have hyO : y ∈ O := hmem _ hvy
      refine ⟨⟨2 / aeval x (derivative f), y, hmem _ ?_, hyO, ?_⟩,
        ⟨2 * x / aeval x (derivative f), y, hmem _ ?_, hyO, ?_⟩⟩
      · rw [map_div₀, hv2, hf', div_one]
      · rw [hDy']; field_simp
      · rw [map_div₀, map_mul, hv2, hf', div_one, one_mul]; exact hx
      · rw [hDy']; field_simp
  · push Not at hx
    have hx0 : x ≠ 0 := by intro h; rw [h, map_zero] at hx; exact not_lt.mpr zero_le hx
    have hfx : O.valuation (aeval x f) = O.valuation x ^ 6 :=
      v_aeval_monic O hk f hmon hdeg (by norm_num) x hx
    set w := x⁻¹ with hw
    have hw0 : w ≠ 0 := inv_ne_zero hx0
    have hvw : O.valuation w = (O.valuation x)⁻¹ := map_inv₀ _ _
    have hwle : O.valuation w ≤ 1 := by
      rw [hvw]; exact inv_le_one_of_one_le₀ hx.le
    set s := y * w ^ 3 with hs
    have hs0 : s ≠ 0 := mul_ne_zero hy0 (pow_ne_zero _ hw0)
    have hvs : O.valuation s = 1 := by
      have hsq : O.valuation s ^ 2 = 1 := by
        have hvx0 : O.valuation x ≠ 0 := by
          intro h; rw [h] at hx; exact not_lt.mpr zero_le hx
        have e : s ^ 2 = aeval x f * w ^ 6 := by rw [hs, mul_pow, ← pow_mul, hy]
        rw [← map_pow, e, map_mul, hfx, map_pow, hvw, inv_pow]
        exact mul_inv_cancel₀ (pow_ne_zero _ hvx0)
      rcases lt_trichotomy (O.valuation s) 1 with h | h | h
      · have := pow_lt_one₀ zero_le h two_ne_zero; rw [hsq] at this; exact absurd this (lt_irrefl _)
      · exact h
      · have := one_lt_pow₀ h two_ne_zero; rw [hsq] at this; exact absurd this (lt_irrefl _)
    have hDw : D w = -w ^ 2 := by
      rw [hw, Derivation.leibniz_inv, hD, smul_eq_mul, mul_one]
    have hwO : w ∈ O := hmem _ hwle
    have hsi : O.valuation s⁻¹ = 1 := by rw [map_inv₀, hvs, inv_one]
    refine ⟨⟨-w * s⁻¹, w, hmem _ ?_, hwO, ?_⟩, ⟨-s⁻¹, w, hmem _ ?_, hwO, ?_⟩⟩
    · rw [map_mul, Valuation.map_neg, hsi, mul_one]; exact hwle
    · rw [hDw, hs, hw]; field_simp
    · rw [Valuation.map_neg, hsi]
    · rw [hDw, hs, hw]; field_simp

end Val

/-- **Main lemma.** `K = k(x, y)` with `y² = f(x)`, `f` monic separable of degree 6, is of
general type in the sense of `UniformBombieriLang.BirationalTypes.GeneralType`. -/
theorem generalType (f : k[X]) (hmon : f.Monic) (hdeg : f.natDegree = 6) (hsep : f.Separable)
    (x y : K) (hy : y ^ 2 = aeval x f) (htop : k⟮x, y⟯ = ⊤) : GeneralType k K := by
  classical
  have hFG : (⊤ : IntermediateField k K).FG := by
    refine ⟨{x, y}, ?_⟩
    rw [← htop]; congr 1; simp
  refine ⟨hFG, ?_⟩
  by_cases hx : Transcendental k x
  · obtain ⟨⟨D, hD⟩, hTB⟩ := FunctionFieldDeriv.exists_derivation x y hx f hy htop
    have hy0 : y ≠ 0 := by
      intro h0
      apply hx
      refine ⟨f, hmon.ne_zero, ?_⟩
      rw [← hy, h0]; ring
    have hreg := fun (O : ValuationSubring K) (hk : ∀ c : k, algebraMap k K c ∈ O) =>
      regular_local O hk D f hmon hdeg hsep x y hy hy0 hD
    refine ⟨1, ![x], ![D], 1, y⁻¹, hTB, ?_, one_pos, inv_ne_zero hy0, ?_, ?_⟩
    · ext i j
      fin_cases i; fin_cases j
      simp [hD]
    · intro O _ hk
      obtain ⟨a, u, ha, hu, he⟩ := (hreg O hk).1
      refine ⟨⟨a, ha⟩, ![⟨u, hu⟩], ?_⟩
      simp [Matrix.det_unique, he]
    · intro i
      fin_cases i
      intro O _ hk
      obtain ⟨a, u, ha, hu, he⟩ := (hreg O hk).2
      refine ⟨⟨a, ha⟩, ![⟨u, hu⟩], ?_⟩
      simp [Matrix.det_unique, he]
  · -- `x` algebraic: then `K / k` is algebraic
    have hxa : IsAlgebraic k x := not_not.mp hx
    have hfa : IsAlgebraic k (aeval x f) := by
      let xa : algebraicClosure k K := ⟨x, (mem_algebraicClosure_iff).2 hxa⟩
      have : aeval x f ∈ algebraicClosure k K := by
        rw [show x = (xa : K) from rfl, IntermediateField.aeval_coe]; exact (aeval xa f).2
      exact (mem_algebraicClosure_iff).1 this
    have hya : IsAlgebraic k y := IsAlgebraic.of_pow two_pos (by rw [hy]; exact hfa)
    haveI : Algebra.IsAlgebraic k K := by
      have hle : k⟮x, y⟯ ≤ algebraicClosure k K := by
        rw [IntermediateField.adjoin_le_iff]
        intro z hz
        rcases hz with rfl | rfl
        · exact (mem_algebraicClosure_iff).2 hxa
        · exact (mem_algebraicClosure_iff).2 hya
      rw [htop] at hle
      exact ⟨fun z => (mem_algebraicClosure_iff).1 (hle (IntermediateField.mem_top (x := z)))⟩
    refine ⟨0, ![], ![], 1, 1, ?_, ?_, one_pos, one_ne_zero, ?_, ?_⟩
    · rw [isTranscendenceBasis_iff_algebraicIndependent_isAlgebraic]
      refine ⟨algebraicIndependent_empty_type, ?_⟩
      exact Algebra.IsAlgebraic.extendScalars (R := k)
        (FaithfulSMul.algebraMap_injective k _)
    · ext i; exact i.elim0
    · intro O _ _
      exact ⟨1, ![], by simp⟩
    · intro i; exact i.elim0

end HyperellipticGT
