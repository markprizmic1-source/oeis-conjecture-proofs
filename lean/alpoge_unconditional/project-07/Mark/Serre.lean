import Statements.SerreUniformityQuestionProvedWD

/-!
# Serre's uniformity question over ℚ, from the proved `SerreUniformityRatAbove (2^2^161)`

The bridge of `lean/serre_uniformity/SerreBridge.lean`, now with Alpöge's
`SerreUniformityQuestion.SerreUniformityRatAbove (2 ^ 2 ^ 161)` discharged by `w041520.w765667`
(project-07 of the Alpöge–Anonymous–Claude release, posted by A. Sutherland on 14 Dec 2026).
The classical CM classification (`CMClassification`) is still a hypothesis: it is not in Mathlib.
-/

set_option autoImplicit false
set_option relaxedAutoImplicit false
set_option maxSynthPendingDepth 3

/-! ## formal-conjectures `FormalConjectures/Paper/SerreUniformity.lean` (commit ebeedec, sha256
57eeb314e98c0943248ba12c69ecc2bdb8184544a4d37219fe2e1783a221def3): definitions verbatim, the statement of
`serre_uniformity` below as the conclusion of `serre_uniformity_of_alpoge`. -/

namespace SerreUniformity

/--
The thirteen rational CM $j$-invariants.
-/
def cmJInvariants : Finset ℚ :=
  {0, 1728, -3375, 8000, -32768, 54000, 287496, -884736,
    -12288000, 16581375, -884736000, -147197952000, -262537412640768000}

open scoped Classical in
/--
Every additive automorphism of $E[p]$ is induced by a Galois automorphism.
For elliptic $E$ and prime $p$, this means that the mod-$p$ representation is surjective.
-/
def HasFullTorsionAction (E : WeierstrassCurve ℚ) (p : ℕ) : Prop :=
  let T := AddSubgroup.torsionBy (E.baseChange (AlgebraicClosure ℚ)).toAffine.Point (p : ℤ)
  ∀ f : T ≃+ T, ∃ σ : AlgebraicClosure ℚ ≃ₐ[ℚ] AlgebraicClosure ℚ,
    ∀ P : T, WeierstrassCurve.Affine.Point.map (W' := E) σ.toAlgHom P.val = (f P).val

end SerreUniformity

/-! ## The bridge -/

namespace SerreFromAlpoge

open WeierstrassCurve

/-- **The classical input, stated as a hypothesis.** An elliptic curve over `ℚ` whose `j`-invariant is not one of the
thirteen rational CM `j`-invariants has no complex multiplication, in the sense of Alpöge's statement: the period lattice
`L` of the curve (via `ℚ → ℂ`, with `g₂ = c₄/12`, `g₃ = c₆/216`) has no multipliers other than integers. This is the
classical theory of complex multiplication together with the class number one theorem (Heegner, Baker, Stark), not
proved here. -/
def CMClassification : Prop :=
  ∀ (E : WeierstrassCurve ℚ) [E.IsElliptic], E.j ∉ SerreUniformity.cmJInvariants →
    ∀ (σ : ℚ →+* ℂ) (L : PeriodPair), L.g₂ = (E.map σ).c₄ / 12 ∧ L.g₃ = (E.map σ).c₆ / 216 →
      ∀ α : ℂ, (∀ ω ∈ L.lattice, α * ω ∈ L.lattice) → ∃ n : ℤ, α = n

/-- **Serre's uniformity question over `ℚ`** (formal-conjectures `SerreUniformity.serre_uniformity`, in the list
FC100OpenSet2): yes, with `C = 2^2^161`, from Alpöge's `SerreUniformityQuestion` statement and the classical
classification of rational CM `j`-invariants. -/
theorem serre_uniformity_of_ratAbove (h : SerreUniformityQuestion.SerreUniformityRatAbove (2 ^ 2 ^ 161))
    (hCM : CMClassification) :
    ∃ C : ℕ, ∀ (E : WeierstrassCurve ℚ) [E.IsElliptic], E.j ∉ SerreUniformity.cmJInvariants →
      ∀ p : ℕ, p.Prime → C < p → SerreUniformity.HasFullTorsionAction E p := by
  classical
  refine ⟨2 ^ 2 ^ 161, ?_⟩
  intro E _ hj p hp hCp
  have : Fact p.Prime := ⟨hp⟩
  obtain ⟨e, ⟨he_inj, he_surj⟩, hgal⟩ := h E p E.isUnit_Δ.ne_zero (hCM E hj) hp hCp
  set T := AddSubgroup.torsionBy (E.baseChange (AlgebraicClosure ℚ)).toAffine.Point (p : ℤ) with hT
  intro f
  -- the image of `e` lies in the `p`-torsion
  have hmem : ∀ v, e v ∈ T := by
    intro v
    rw [AddSubgroup.torsionBy.nsmul_iff, ← map_nsmul]
    have : p • v = 0 := by
      ext i
      simp [nsmul_eq_mul]
    rw [this, map_zero]
  let e₀ : (Fin 2 → ZMod p) →+ T := e.codRestrict T hmem
  have he₀ : Function.Bijective e₀ := by
    refine ⟨fun v w hvw => he_inj (congrArg Subtype.val hvw), fun P => ?_⟩
    obtain ⟨v, hv⟩ := he_surj P.val (AddSubgroup.torsionBy.nsmul_iff.mp P.property)
    exact ⟨v, Subtype.ext hv⟩
  let e' : (Fin 2 → ZMod p) ≃+ T := AddEquiv.ofBijective e₀ he₀
  -- the automorphism `g' = e'⁻¹ ∘ f ∘ e'` of `(ZMod p)²`, as a matrix
  let g' : (Fin 2 → ZMod p) ≃+ (Fin 2 → ZMod p) := (e'.trans f).trans e'.symm
  let L : (Fin 2 → ZMod p) →ₗ[ZMod p] (Fin 2 → ZMod p) := g'.toAddMonoidHom.toZModLinearMap p
  let Linv : (Fin 2 → ZMod p) →ₗ[ZMod p] (Fin 2 → ZMod p) := g'.symm.toAddMonoidHom.toZModLinearMap p
  have hLLinv : L.comp Linv = LinearMap.id := by
    ext v i
    simp [L, Linv]
  have hLinvL : Linv.comp L = LinearMap.id := by
    ext v i
    simp [L, Linv]
  let g : GL (Fin 2) (ZMod p) :=
    ⟨LinearMap.toMatrix' L, LinearMap.toMatrix' Linv,
      by rw [← LinearMap.toMatrix'_comp, hLLinv, LinearMap.toMatrix'_id],
      by rw [← LinearMap.toMatrix'_comp, hLinvL, LinearMap.toMatrix'_id]⟩
  obtain ⟨σ, hσ⟩ := hgal g
  refine ⟨σ, fun P => ?_⟩
  obtain ⟨v, rfl⟩ := he₀.2 P
  have h1 := hσ v
  have hg : (g : Matrix (Fin 2) (Fin 2) (ZMod p)).mulVec v = g' v := by
    show (LinearMap.toMatrix' L).mulVec v = g' v
    rw [LinearMap.toMatrix'_mulVec]
    rfl
  rw [hg] at h1
  have h2 : e (g' v) = (f (e₀ v)).val := by
    have : e' (g' v) = f (e' v) := by simp [g']
    exact congrArg Subtype.val this
  calc Affine.Point.map (W' := E) σ.toAlgHom (e₀ v).val
      = Affine.Point.map (W' := E) (σ : AlgebraicClosure ℚ →ₐ[ℚ] AlgebraicClosure ℚ) (e v) := rfl
    _ = e (g' v) := h1
    _ = (f (e₀ v)).val := h2

end SerreFromAlpoge



namespace SerreUnconditional

open SerreFromAlpoge

/-- **Serre's uniformity question over ℚ** (formal-conjectures `SerreUniformity.serre_uniformity`),
with `C = 2^2^161`, from the proved theorem and the classical CM classification. -/
theorem serre_uniformity (hCM : CMClassification) :
    ∃ C : ℕ, ∀ (E : WeierstrassCurve ℚ) [E.IsElliptic], E.j ∉ SerreUniformity.cmJInvariants →
      ∀ p : ℕ, p.Prime → C < p → SerreUniformity.HasFullTorsionAction E p :=
  serre_uniformity_of_ratAbove w041520.w765667 hCM

end SerreUnconditional

#print axioms SerreUnconditional.serre_uniformity
