import Mathlib

/-!
# Erdős Problem #782: the elementary reduction (Cilleruelo–Granville, completed)

We formalize the bound `|X| ≥ d − 1` of Theorem 6 of the accompanying note: if every curve
`y² = (x²+a₁)(x²+a₂)(x²+a₁+a₂)` with `0 < a₁ < a₂` has at most `B` integer points with
`x ≥ 0` (counted by `x`), then every presentation `(a₀; b₁,…,b_d)` with all `bᵢ > 0` of a
Hilbert cube contained in the squares has `d ≤ max (B+1) 2`.

Fermat's theorem (no four squares in arithmetic progression) is not in Mathlib; it enters
as the explicit hypothesis `hFermat`, used only in the degenerate case where all `bᵢ`
are equal. The uniform bound `B` is the hypothesis `hB`; under Lang's conjecture it is
supplied by Caporaso–Harris–Mazur (not formalized here).
-/

open Finset

namespace Erdos782

/-- `n` is the square of an integer. -/
def IsSq (n : ℤ) : Prop := ∃ m : ℤ, n = m * m

/-- `m` positive integers have at least `m + 1` distinct subset sums. -/
lemma card_subsetSums_ge {ι : Type*} [DecidableEq ι] (b : ι → ℤ) (hb : ∀ i, 0 < b i)
    (R : Finset ι) :
    R.card + 1 ≤ (R.powerset.image (fun J => ∑ i ∈ J, b i)).card := by
  induction R using Finset.induction_on with
  | empty => simp
  | insert a R ha ih =>
    set S := R.powerset.image (fun J => ∑ i ∈ J, b i) with hS
    have hsub : insert (∑ i ∈ R, b i + b a) S ⊆
        (insert a R).powerset.image (fun J => ∑ i ∈ J, b i) := by
      intro x hx
      rcases mem_insert.1 hx with rfl | hx
      · refine mem_image.2 ⟨insert a R, by simp, ?_⟩
        rw [sum_insert ha, add_comm]
      · obtain ⟨J, hJ, rfl⟩ := mem_image.1 hx
        refine mem_image.2 ⟨J, ?_, rfl⟩
        exact mem_powerset.2 ((mem_powerset.1 hJ).trans (subset_insert _ _))
    have hnot : (∑ i ∈ R, b i + b a) ∉ S := by
      intro h
      obtain ⟨J, hJ, hJs⟩ := mem_image.1 h
      have : ∑ i ∈ J, b i ≤ ∑ i ∈ R, b i :=
        sum_le_sum_of_subset_of_nonneg (mem_powerset.1 hJ) (fun i _ _ => (hb i).le)
      linarith [hb a]
    have h1 := card_le_card hsub
    rw [card_insert_of_notMem hnot] at h1
    rw [card_insert_of_notMem ha]
    omega

lemma isSq_mul {m n : ℤ} (hm : IsSq m) (hn : IsSq n) : IsSq (m * n) := by
  obtain ⟨u, rfl⟩ := hm
  obtain ⟨v, rfl⟩ := hn
  exact ⟨u * v, by ring⟩

/-- The main case: two generators `b i < b j`. -/
lemma main_case (B : ℕ)
    (hB : ∀ a₁ a₂ : ℤ, 0 < a₁ → a₁ < a₂ → ∀ T : Finset ℤ,
      (∀ x ∈ T, 0 ≤ x ∧ IsSq ((x ^ 2 + a₁) * (x ^ 2 + a₂) * (x ^ 2 + a₁ + a₂))) →
        T.card ≤ B)
    {d : ℕ} (a₀ : ℤ) (b : Fin d → ℤ) (hb : ∀ i, 0 < b i)
    (hcube : ∀ I : Finset (Fin d), IsSq (a₀ + ∑ i ∈ I, b i))
    (i j : Fin d) (hij : b i < b j) : d ≤ B + 1 := by
  have hne : i ≠ j := fun h => by rw [h] at hij; exact lt_irrefl _ hij
  set R : Finset (Fin d) := (univ.erase i).erase j with hR
  have hiR : i ∉ R := by simp [hR]
  have hjR : j ∉ R := by simp [hR]
  have hRcard : R.card = d - 2 := by
    rw [hR, card_erase_of_mem (by simp [Ne.symm hne]), card_erase_of_mem (mem_univ _),
      card_univ, Fintype.card_fin]
    omega
  set S := R.powerset.image (fun J => ∑ l ∈ J, b l) with hS
  have hScard : R.card + 1 ≤ S.card := card_subsetSums_ge b hb R
  set T := S.image (fun s => Int.sqrt (a₀ + s)) with hT
  -- for s ∈ S, a₀ + s is a square, and `Int.sqrt` recovers a nonnegative root
  have hroot : ∀ s ∈ S, Int.sqrt (a₀ + s) * Int.sqrt (a₀ + s) = a₀ + s := by
    intro s hs
    obtain ⟨J, -, rfl⟩ := mem_image.1 hs
    obtain ⟨m, hm⟩ := hcube J
    rw [hm, Int.sqrt_eq]
    rcases Int.natAbs_eq m with h | h <;> nth_rewrite 3 [h] <;> nth_rewrite 4 [h] <;> ring
  have hinj : Set.InjOn (fun s => Int.sqrt (a₀ + s)) S := by
    intro s hs t ht hst
    have h1 := hroot s hs
    have h2 := hroot t ht
    simp only at hst
    rw [hst] at h1
    linarith
  have hTcard : T.card = S.card := card_image_of_injOn hinj
  have hTgood : ∀ x ∈ T, 0 ≤ x ∧
      IsSq ((x ^ 2 + b i) * (x ^ 2 + b j) * (x ^ 2 + b i + b j)) := by
    intro x hx
    obtain ⟨s, hs, rfl⟩ := mem_image.1 hx
    refine ⟨Int.sqrt_nonneg _, ?_⟩
    obtain ⟨J, hJ, rfl⟩ := mem_image.1 hs
    have hJR := mem_powerset.1 hJ
    have hiJ : i ∉ J := fun h => hiR (hJR h)
    have hjJ : j ∉ J := fun h => hjR (hJR h)
    have hsq : Int.sqrt (a₀ + ∑ l ∈ J, b l) ^ 2 = a₀ + ∑ l ∈ J, b l := by
      rw [sq]; exact hroot _ hs
    rw [hsq]
    have e1 := hcube (insert i J)
    have e2 := hcube (insert j J)
    have e3 := hcube (insert i (insert j J))
    rw [sum_insert hiJ] at e1
    rw [sum_insert hjJ] at e2
    have hijJ : i ∉ insert j J := by
      rw [mem_insert]; push Not; exact ⟨hne, hiJ⟩
    rw [sum_insert hijJ, sum_insert hjJ] at e3
    refine isSq_mul (isSq_mul ?_ ?_) ?_
    · convert e1 using 1; ring
    · convert e2 using 1; ring
    · convert e3 using 1; ring
  have hTB := hB (b i) (b j) (hb i) hij T hTgood
  have hd2 : 2 ≤ d := by
    have : (2 : ℕ) ≤ (univ : Finset (Fin d)).card := by
      have : ({i, j} : Finset (Fin d)) ⊆ univ := subset_univ _
      have h := card_le_card this
      rwa [card_pair hne] at h
    simpa using this
  omega

/-- **Theorem 6 of the note (the bound `|X| ≥ d − 1`).** Every presentation with positive generators of a Hilbert
cube contained in the squares has dimension at most `max (B + 1) 2`. -/
theorem cube_dim_le (B : ℕ)
    (hB : ∀ a₁ a₂ : ℤ, 0 < a₁ → a₁ < a₂ → ∀ T : Finset ℤ,
      (∀ x ∈ T, 0 ≤ x ∧ IsSq ((x ^ 2 + a₁) * (x ^ 2 + a₂) * (x ^ 2 + a₁ + a₂))) →
        T.card ≤ B)
    (hFermat : ∀ a r : ℤ, 0 < r → IsSq a → IsSq (a + r) → IsSq (a + 2 * r) →
      IsSq (a + 3 * r) → False)
    {d : ℕ} (a₀ : ℤ) (b : Fin d → ℤ) (hb : ∀ i, 0 < b i)
    (hcube : ∀ I : Finset (Fin d), IsSq (a₀ + ∑ i ∈ I, b i)) :
    d ≤ max (B + 1) 2 := by
  by_cases hall : ∀ i j, b i = b j
  · -- degenerate case: an arithmetic progression of squares
    by_contra hd
    have h3 : 3 ≤ d := by omega
    let i0 : Fin d := ⟨0, by omega⟩
    let i1 : Fin d := ⟨1, by omega⟩
    let i2 : Fin d := ⟨2, by omega⟩
    have h01 : i0 ≠ i1 := by simp [i0, i1, Fin.ext_iff]
    have h02 : i0 ≠ i2 := by simp [i0, i2, Fin.ext_iff]
    have h12 : i1 ≠ i2 := by simp [i1, i2, Fin.ext_iff]
    set r := b i0
    have e0 := hcube ∅
    have e1 := hcube {i0}
    have e2 := hcube {i0, i1}
    have e3 := hcube {i0, i1, i2}
    rw [sum_empty, add_zero] at e0
    rw [sum_singleton] at e1
    rw [sum_pair h01, hall i1 i0] at e2
    rw [sum_insert (by simp [h01, h02]), sum_pair h12, hall i1 i0, hall i2 i0] at e3
    exact hFermat a₀ r (hb i0) e0 e1 (by convert e2 using 1; ring)
      (by convert e3 using 1; ring)
  · push Not at hall
    obtain ⟨i, j, hij⟩ := hall
    rcases lt_or_gt_of_ne hij with h | h
    · exact le_max_of_le_left (main_case B hB a₀ b hb hcube i j h)
    · exact le_max_of_le_left (main_case B hB a₀ b hb hcube j i h)

end Erdos782
