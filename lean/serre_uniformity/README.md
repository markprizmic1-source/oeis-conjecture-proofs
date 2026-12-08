# Serre's uniformity question over ℚ from Alpöge's statement, modulo the classical CM classification (Lean 4 + Mathlib)

`SerreBridge.lean` contains L. Alpöge's statement file `statements_only/SerreUniformityQuestion.lean` (sha256
`3b3654d52d7d8096451c355c56aec2aa982cf050ce5f8dd8384aad0d6473f8cc`) word for word, minus its `import Mathlib` line and the
line `theorem statement : Statement := sorry`; the definitions `cmJInvariants` and `HasFullTorsionAction` of
google-deepmind/formal-conjectures (`FormalConjectures/Paper/SerreUniformity.lean`, commit `ebeedec`, sha256
`57eeb314…1def3`) word for word; and a proof, with no `sorry`, of

```lean
theorem SerreFromAlpoge.serre_uniformity_of_alpoge (h : SerreUniformityQuestion.Statement) (hCM : CMClassification) :
    ∃ C : ℕ, ∀ (E : WeierstrassCurve ℚ) [E.IsElliptic], E.j ∉ SerreUniformity.cmJInvariants →
      ∀ p : ℕ, p.Prime → C < p → SerreUniformity.HasFullTorsionAction E p
```

The conclusion is the statement of formal-conjectures' `SerreUniformity.serre_uniformity` (marked `research open`, in the
list FC100OpenSet2): is there a bound `C` such that every non-CM elliptic curve over ℚ has surjective mod-`p` Galois
representation for every prime `p > C`? The proof takes `C = 2^2^161`.

`#print axioms`: `propext, Classical.choice, Quot.sound`. Lean v4.33.1, Mathlib `0df444a3`.

## The hypothesis `hCM`

formal-conjectures excludes CM curves by their `j`-invariant (the thirteen rational CM `j`-invariants); Alpöge excludes
them by the period lattice (`g₂ = c₄/12`, `g₃ = c₆/216`) having no multipliers other than integers. Passing from the first
to the second is the classical theorem that an elliptic curve over ℚ with complex multiplication has one of those
thirteen `j`-invariants (theory of complex multiplication plus the class number one theorem of Heegner, Baker and Stark).
That is not in Mathlib, so it is the explicit hypothesis

```lean
def CMClassification : Prop :=
  ∀ (E : WeierstrassCurve ℚ) [E.IsElliptic], E.j ∉ SerreUniformity.cmJInvariants →
    ∀ (σ : ℚ →+* ℂ) (L : PeriodPair), L.g₂ = (E.map σ).c₄ / 12 ∧ L.g₃ = (E.map σ).c₆ / 216 →
      ∀ α : ℂ, (∀ ω ∈ L.lattice, α * ω ∈ L.lattice) → ∃ n : ℤ, α = n
```

What the Lean proof does: Alpöge gives an injective `e : (ZMod p)² →+ E(ℚ̄)` onto `E[p]` such that every matrix in
`GL₂(𝔽_p)` is realised by a Galois automorphism. Given an additive automorphism `f` of `E[p]`, `e⁻¹ ∘ f ∘ e` is
`𝔽_p`-linear, hence a matrix in `GL₂(𝔽_p)`, and the Galois automorphism realising it acts as `f` on `E[p]`.

## Credit and scope

The answer to Serre's question is Alpöge's announced theorem (statement released 7 December 2026, proof not public as of
9 December 2026); the bound `2^2^161` is his. The CM classification is classical. The Lean file only checks that his
formulation implies the formal-conjectures formulation. The conjectured sharp bound `C = 37`
(`serre_uniformity.variants.bound_37`) is **not** obtained and remains open.
