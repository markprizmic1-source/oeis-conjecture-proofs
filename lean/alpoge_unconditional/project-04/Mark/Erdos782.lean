import Mark.HyperellipticCount
import Mark.Erdos782Reduction
/-!
# Erdős #782 (ii): the squares contain no arbitrarily large Hilbert cubes

From Alpöge's `UniformBombieriLang.Statement` (uniform bound for rational points on curves of
general type), via the Cilleruelo–Granville reduction in `Erdos782.main_case`. The degenerate case
(all generators equal) is handled with the genus-2 curve `y² = x(x+1)⋯(x+5)` instead of Fermat's
four-squares theorem.
-/

open Polynomial HyperellipticCount

namespace Erdos782

/-- Verbatim from formal-conjectures `FormalConjectures/ErdosProblems/782.lean` (commit 91804c0). -/
def hilbertCube {d : ℕ} (a₀ : ℤ) (b : Fin d → ℤ) : Set ℤ :=
  {x | ∃ ε : Finset (Fin d), x = a₀ + ∑ i ∈ ε, b i}

end Erdos782

namespace Erdos782Unconditional

open Erdos782

/-- The bound. -/
abbrev B : ℕ := ack 23 7

/-- Rational points: an injective family of rational points on `y² = f(x)` has at most `B`
members. -/
lemma card_le_of_points (hU : UniformBombieriLang.Statement) (f : ℂ[X]) (hmon : f.Monic)
    (hdeg : f.natDegree = 6) (hsep : f.Separable) {α : Type} (T : Finset α) (φ : α → ℚ × ℚ)
    (hφ : Set.InjOn φ T) (hon : ∀ a ∈ T, f.eval ((φ a).1 : ℂ) = ((φ a).2 : ℂ) ^ 2) :
    T.card ≤ B := by
  let ψ : α → (Fin 2 → ℂ) := fun a => ![((φ a).1 : ℂ), ((φ a).2 : ℂ)]
  have hψ : Set.InjOn ψ T := by
    intro a ha b hb hab
    apply hφ ha hb
    have h0 := congrFun hab 0
    have h1 := congrFun hab 1
    simp only [ψ, Matrix.cons_val_zero, Matrix.cons_val_one, Rat.cast_inj] at h0 h1
    exact Prod.ext h0 h1
  have hsub : ψ '' (T : Set α) ⊆
      {p : Fin 2 → ℂ | p ∈ curve f ∧ ∀ i, ∃ q : ℚ, p i = q} := by
    rintro _ ⟨a, ha, rfl⟩
    refine ⟨?_, fun i => ?_⟩
    · show MvPolynomial.eval _ (curvePoly f) = 0
      rw [eval_curvePoly']
      simp [ψ, hon a ha]
    · fin_cases i
      · exact ⟨(φ a).1, rfl⟩
      · exact ⟨(φ a).2, rfl⟩
  have h := (Set.encard_le_encard hsub).trans (card_rat_points_le hU f hmon hdeg hsep)
  rw [hψ.encard_image, Set.encard_coe_eq_coe_finsetCard] at h
  exact_mod_cast h

/-- `X² + c`, `c ≠ 0`, is separable. -/
lemma separable_sq_add (c : ℂ) (hc : c ≠ 0) : (X ^ 2 + C c).Separable := by
  have := separable_X_pow_sub_C (n := 2) (-c) (by norm_num) (neg_ne_zero.mpr hc)
  simpa [sub_eq_add_neg] using this

lemma isCoprime_sq_add (c d : ℂ) (h : c ≠ d) : IsCoprime (X ^ 2 + C c) (X ^ 2 + C d) := by
  refine ⟨C (c - d)⁻¹, -C (c - d)⁻¹, ?_⟩
  have hcd : c - d ≠ 0 := sub_ne_zero.mpr h
  rw [neg_mul, ← sub_eq_add_neg, ← mul_sub, show X ^ 2 + C c - (X ^ 2 + C d) = C (c - d) by
    rw [C_sub]; ring, ← C_mul, inv_mul_cancel₀ hcd, C_1]

/-- The main case: `hB` of `Erdos782.main_case` holds with `B = ack 23 7`. -/
lemma hB (hU : UniformBombieriLang.Statement) : ∀ a₁ a₂ : ℤ, 0 < a₁ → a₁ < a₂ →
    ∀ T : Finset ℤ, (∀ x ∈ T, 0 ≤ x ∧ IsSq ((x ^ 2 + a₁) * (x ^ 2 + a₂) * (x ^ 2 + a₁ + a₂))) →
      T.card ≤ B := by
  classical
  intro a₁ a₂ h1 h12 T hT
  let f : ℂ[X] := (X ^ 2 + C (a₁ : ℂ)) * (X ^ 2 + C (a₂ : ℂ)) * (X ^ 2 + C ((a₁ + a₂ : ℤ) : ℂ))
  have hm : ∀ c : ℂ, (X ^ 2 + C c).Monic := fun c => monic_X_pow_add_C c two_ne_zero
  have hmon : f.Monic := ((hm _).mul (hm _)).mul (hm _)
  have hdeg : f.natDegree = 6 := by
    rw [((hm _).mul (hm _)).natDegree_mul (hm _), (hm _).natDegree_mul (hm _)]
    rw [natDegree_X_pow_add_C, natDegree_X_pow_add_C, natDegree_X_pow_add_C]
  have ha1 : (a₁ : ℂ) ≠ 0 := by exact_mod_cast h1.ne'
  have ha2 : (a₂ : ℂ) ≠ 0 := by exact_mod_cast (h1.trans h12).ne'
  have ha3 : ((a₁ + a₂ : ℤ) : ℂ) ≠ 0 := by exact_mod_cast (by omega : a₁ + a₂ ≠ 0)
  have h12' : (a₁ : ℂ) ≠ a₂ := by exact_mod_cast h12.ne
  have h13 : (a₁ : ℂ) ≠ ((a₁ + a₂ : ℤ) : ℂ) := by exact_mod_cast (by omega : a₁ ≠ a₁ + a₂)
  have h23 : (a₂ : ℂ) ≠ ((a₁ + a₂ : ℤ) : ℂ) := by exact_mod_cast (by omega : a₂ ≠ a₁ + a₂)
  have hsep : f.Separable := by
    refine ((separable_sq_add _ ha1).mul (separable_sq_add _ ha2)
      (isCoprime_sq_add _ _ h12')).mul (separable_sq_add _ ha3) ?_
    exact IsCoprime.mul_left (isCoprime_sq_add _ _ h13) (isCoprime_sq_add _ _ h23)
  have hsq : ∀ x ∈ T, ∃ m : ℤ, (x ^ 2 + a₁) * (x ^ 2 + a₂) * (x ^ 2 + a₁ + a₂) = m * m :=
    fun x hx => (hT x hx).2
  choose! m hm' using hsq
  refine card_le_of_points hU f hmon hdeg hsep T (fun x => ((x : ℚ), (m x : ℚ))) ?_ ?_
  · intro x _ y _ hxy
    have := congrArg Prod.fst hxy
    simp only at this
    exact_mod_cast this
  · intro x hx
    have e := congrArg (fun z : ℤ => (z : ℂ)) (hm' x hx)
    simp only [Int.cast_mul, Int.cast_add, Int.cast_pow] at e
    simp only [f, eval_mul, eval_add, eval_pow, eval_X, eval_C, Rat.cast_intCast, Int.cast_add]
    rw [sq (m x : ℂ), ← e]; ring

/-- `x(x+1)⋯(x+5)`. -/
noncomputable def sixProd : ℂ[X] := ∏ i ∈ Finset.range 6, (X + C (i : ℂ))

lemma sixProd_monic : sixProd.Monic :=
  monic_prod_of_monic _ _ (fun i _ => monic_X_add_C _)

lemma sixProd_natDegree : sixProd.natDegree = 6 := by
  rw [sixProd, natDegree_prod_of_monic _ _ (fun _ _ => monic_X_add_C _),
    Finset.sum_congr rfl (fun _ _ => natDegree_X_add_C _)]
  simp

lemma sixProd_separable : sixProd.Separable := by
  have : sixProd = ∏ i ∈ Finset.range 6, (X - C (-(i : ℂ))) := by
    simp [sixProd, sub_eq_add_neg]
  rw [this, separable_prod_X_sub_C_iff']
  intro i _ j _ h
  have : (i : ℂ) = j := neg_inj.mp h
  exact_mod_cast this

/-- **Degenerate case** (all generators equal), without Fermat: if `a₀ + j r` is a square for every
`j ≤ d`, then `d ≤ B + 4`. -/
lemma degenerate (hU : UniformBombieriLang.Statement) {d : ℕ} (a₀ r : ℤ) (hr : 0 < r)
    (hsq : ∀ j : ℕ, j ≤ d → IsSq (a₀ + j * r)) : d ≤ B + 4 := by
  classical
  by_cases hd : d ≤ 4
  · omega
  push Not at hd
  choose! s hs using hsq
  let φ : ℕ → ℚ × ℚ := fun m =>
    (((a₀ + m * r : ℤ) : ℚ) / r, ((∏ i ∈ Finset.range 6, s (m + i) : ℤ) : ℚ) / (r : ℚ) ^ 3)
  have hr0 : (r : ℚ) ≠ 0 := by exact_mod_cast hr.ne'
  have hcard := card_le_of_points hU sixProd sixProd_monic sixProd_natDegree sixProd_separable
    (Finset.range (d - 4)) φ ?_ ?_
  · rw [Finset.card_range] at hcard; omega
  · intro m _ n _ hmn
    have h := congrArg Prod.fst hmn
    simp only [φ] at h
    rw [div_left_inj' hr0] at h
    push_cast at h
    have : (m : ℚ) * r = n * r := by linarith
    exact_mod_cast mul_right_cancel₀ hr0 this
  · intro m hm
    rw [Finset.mem_range] at hm
    have hrc : (r : ℂ) ≠ 0 := by exact_mod_cast hr.ne'
    simp only [φ, sixProd, eval_prod, eval_add, eval_X, eval_C]
    push_cast
    rw [div_pow, ← Finset.prod_pow, ← pow_mul]
    have hprod : ∀ i ∈ Finset.range 6, ((a₀ : ℂ) + m * r) / r + i =
        ((s (m + i) : ℂ) ^ 2) / r := by
      intro i hi
      rw [Finset.mem_range] at hi
      have e := congrArg (fun z : ℤ => (z : ℂ)) (hs (m + i) (by omega))
      push_cast at e
      rw [sq, ← e]; field_simp; ring
    rw [Finset.prod_congr rfl hprod, Finset.prod_div_distrib, Finset.prod_const, Finset.card_range]

/-- **Hilbert cubes with positive generators in the squares have dimension `≤ B + 4`.** -/
theorem cube_dim_le_pos (hU : UniformBombieriLang.Statement) {d : ℕ} (a₀ : ℤ) (b : Fin d → ℤ)
    (hb : ∀ i, 0 < b i) (hcube : ∀ I : Finset (Fin d), IsSq (a₀ + ∑ i ∈ I, b i)) :
    d ≤ B + 4 := by
  classical
  by_cases hall : ∀ i j, b i = b j
  · by_cases hd0 : d = 0
    · omega
    let i0 : Fin d := ⟨0, by omega⟩
    refine degenerate hU a₀ (b i0) (hb i0) (fun j hj => ?_)
    have h := hcube (Finset.univ.filter (fun i : Fin d => (i : ℕ) < j))
    have hsum : ∑ i ∈ Finset.univ.filter (fun i : Fin d => (i : ℕ) < j), b i = j * b i0 := by
      rw [Finset.sum_congr rfl (fun i _ => hall i i0), Finset.sum_const, nsmul_eq_mul]
      congr 1
      have := Fin.card_filter_val_lt (n := d) (m := j)
      push_cast
      rw [show (Finset.univ.filter (fun i : Fin d => (i : ℕ) < j)) =
        ({i : Fin d | (i : ℕ) < j} : Finset (Fin d)) from rfl, this, min_eq_right hj]
    rwa [hsum] at h
  · push Not at hall
    obtain ⟨i, j, hij⟩ := hall
    rcases lt_or_gt_of_ne hij with h | h
    · have := main_case B (hB hU) a₀ b hb hcube i j h; omega
    · have := main_case B (hB hU) a₀ b hb hcube j i h; omega

/-- Making the generators positive: flip the negative ones. -/
theorem cube_dim_le (hU : UniformBombieriLang.Statement) {d : ℕ} (a₀ : ℤ) (b : Fin d → ℤ)
    (hb : ∀ i, b i ≠ 0) (hsub : hilbertCube a₀ b ⊆ {n : ℤ | IsSquare n}) : d ≤ B + 4 := by
  classical
  let N : Finset (Fin d) := Finset.univ.filter (fun i => b i < 0)
  let a' : ℤ := a₀ + ∑ i ∈ N, b i
  let b' : Fin d → ℤ := fun i => |b i|
  refine cube_dim_le_pos hU a' b' (fun i => abs_pos.mpr (hb i)) (fun J => ?_)
  have hmem := hsub ⟨symmDiff J N, rfl⟩
  obtain ⟨m, hm⟩ := hmem
  refine ⟨m, ?_⟩
  rw [← hm]
  simp only [a', b']
  have key : ∀ i : Fin d, (if i ∈ symmDiff J N then b i else 0) =
      (if i ∈ N then b i else 0) + (if i ∈ J then |b i| else 0) := by
    intro i
    by_cases hN : i ∈ N
    · have hneg : b i < 0 := (Finset.mem_filter.mp hN).2
      rw [abs_of_neg hneg]
      by_cases hJ : i ∈ J <;> simp [Finset.mem_symmDiff, hN, hJ]
    · have hpos : 0 ≤ b i := by
        by_contra h; exact hN (Finset.mem_filter.mpr ⟨Finset.mem_univ _, by omega⟩)
      rw [abs_of_nonneg hpos]
      by_cases hJ : i ∈ J <;> simp [Finset.mem_symmDiff, hN, hJ]
  rw [← Finset.sum_ite_mem_eq (symmDiff J N), Finset.sum_congr rfl (fun i _ => key i),
    Finset.sum_add_distrib, Finset.sum_ite_mem_eq, Finset.sum_ite_mem_eq]
  ring

/-- **Erdős #782 (ii), answered: no.** The negation of formal-conjectures' `erdos_782.parts.ii`
(statement copied verbatim), assuming Alpöge's `UniformBombieriLang.Statement`. -/
theorem not_erdos_782_parts_ii (hU : UniformBombieriLang.Statement) :
    ¬ ∀ d : ℕ, ∃ (a : ℤ) (b : Fin d → ℤ),
      (∀ i, b i ≠ 0) ∧ hilbertCube a b ⊆ {n : ℤ | IsSquare n} := by
  intro h
  obtain ⟨a, b, hb, hsub⟩ := h (B + 5)
  have := cube_dim_le hU a b hb hsub
  omega

end Erdos782Unconditional
