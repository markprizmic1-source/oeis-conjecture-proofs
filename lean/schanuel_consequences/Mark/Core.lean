import Mathlib

open Set Cardinal

namespace MarkSchanuel

/-- Schanuel's conjecture, as stated in formal-conjectures and proved by OpenAI. -/
def SchanuelStatement : Prop :=
  ∀ (n : ℕ) (z : Fin n → ℂ), LinearIndependent ℚ z →
    (n : Cardinal) ≤ Algebra.trdeg ℚ (IntermediateField.adjoin ℚ
      (Set.range z ∪ Set.range (Complex.exp ∘ z)))

/-- An algebraically independent set lying in the algebraic closure of `T` has at most
`|T|` elements. -/
theorem encard_le_of_isAlgebraic {I T : Set ℂ}
    (hI : AlgebraicIndependent ℚ ((↑) : I → ℂ))
    (h : ∀ y ∈ I, IsAlgebraic (Algebra.adjoin ℚ T) y) : I.encard ≤ T.encard := by
  have hind : (AlgebraicIndependent.matroid ℚ ℂ).Indep I :=
    AlgebraicIndependent.matroid_indep_iff.mpr hI
  have hsub : I ⊆ (AlgebraicIndependent.matroid ℚ ℂ).closure T := by
    rw [AlgebraicIndependent.matroid_closure_eq]
    intro y hy
    exact h y hy
  calc I.encard ≤ (AlgebraicIndependent.matroid ℚ ℂ).eRk
        ((AlgebraicIndependent.matroid ℚ ℂ).closure T) := hind.encard_le_eRk_of_subset hsub
    _ = (AlgebraicIndependent.matroid ℚ ℂ).eRk T := Matroid.eRk_closure_eq _ _
    _ ≤ T.encard := Matroid.eRk_le_encard _ _

open scoped IntermediateField.algebraAdjoinAdjoin in
theorem isAlgebraic_of_mem_adjoin {G : Set ℂ} {x : ℂ} (hx : x ∈ IntermediateField.adjoin ℚ G) :
    IsAlgebraic (Algebra.adjoin ℚ G) x := by
  have h1 : IsAlgebraic (Algebra.adjoin ℚ G) (⟨x, hx⟩ : IntermediateField.adjoin ℚ G) :=
    Algebra.IsAlgebraic.isAlgebraic _
  exact h1.algHom (IsScalarTower.toAlgHom (Algebra.adjoin ℚ G) (IntermediateField.adjoin ℚ G) ℂ)

/-- The working form of Schanuel: if every `zᵢ` and `exp zᵢ` is algebraic over `ℚ[T]`,
then `T` has at least `n` elements. -/
theorem le_encard (hS : SchanuelStatement) (n : ℕ) (z : Fin n → ℂ) (hz : LinearIndependent ℚ z)
    (T : Set ℂ)
    (hT : ∀ g ∈ Set.range z ∪ Set.range (Complex.exp ∘ z), IsAlgebraic (Algebra.adjoin ℚ T) g) :
    (n : ℕ∞) ≤ T.encard := by
  set G := Set.range z ∪ Set.range (Complex.exp ∘ z)
  set L := IntermediateField.adjoin ℚ G
  have htr := hS n z hz
  obtain ⟨s, hs⟩ := exists_isTranscendenceBasis ℚ L
  have hcard : #s = Algebra.trdeg ℚ L := hs.cardinalMk_eq_trdeg
  set f : s → ℂ := fun x => ((x : L) : ℂ)
  have hf : AlgebraicIndependent ℚ f :=
    hs.1.map' (f := L.val) Subtype.val_injective
  have hfinj : Function.Injective f := fun a b h => Subtype.ext (Subtype.ext h)
  have hI := hf.to_subtype_range
  have halg : ∀ y ∈ Set.range f, IsAlgebraic (Algebra.adjoin ℚ T) y := by
    rintro _ ⟨x, rfl⟩
    have hx : IsAlgebraic (Algebra.adjoin ℚ G) (f x) := isAlgebraic_of_mem_adjoin (x : L).2
    exact IsAlgebraic.adjoin_of_forall_isAlgebraic (fun g hg => hT g hg.1) hx
  have h1 := encard_le_of_isAlgebraic hI halg
  have h2 : (Set.range f).encard = (#s).toENat := by
    rw [← Set.toENat_cardinalMk, Cardinal.mk_range_eq f hfinj]
  have h3 : (n : ℕ∞) ≤ (#s).toENat := by
    rw [hcard]
    have := Cardinal.toENat.monotone' htr
    simpa using this
  exact h3.trans (h2 ▸ h1)

end MarkSchanuel
