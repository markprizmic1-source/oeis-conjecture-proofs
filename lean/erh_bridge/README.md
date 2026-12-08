# Alpöge's ERH statement ⇒ the Extended Riemann Hypothesis of formal-conjectures, Artin's conjecture (via Hooley) and Green's Problem 93 (via Breuillard–Varjú) (Lean 4 + Mathlib)

`ERHBridge.lean` contains L. Alpöge's statement file `statements_only/ExtendedRiemannHypothesis.lean` (sha256
`babfb014ca22748a77c0146d93eb6f8bcc41b66f978052f0078a31bb8d8c477f`) word for word, minus the line
`theorem statement : Statement := sorry`, and the needed definitions and statements of google-deepmind/formal-conjectures
(commit `ebeedec`) word for word (attributes omitted):

| formal-conjectures file | sha256 | copied |
|---|---|---|
| `FormalConjectures/Millennium/RiemannHypothesis.lean` | `7699274d…2152` | `ERH.IsDedekindZeta`, `ERH.ExtendedRiemannHypothesis` |
| `FormalConjectures/Wikipedia/ArtinPrimitiveRootsConjecture.lean` | `1108d923…1e92` | `HooleyHypothesis`, `S`, `ArtinConstant`, statements of `artin_primitive_roots.parts.i/.ii` and `conditional_…` |
| `FormalConjectures/GreensOpenProblems/93.lean` | `8e0a6408…d8d9` | `monicPoly`, `irreducibleProb`, `ZeroOneRootFieldsRH`, statements of `green_93` and `green_93.variants.breuillard_varju` |
| `FormalConjecturesForMathlib/Data/Set/Density.lean` | `b4e4f447…e98f` | `Set.partialDensity`, `Set.HasDensity` |

Proved, with no `sorry`:

```lean
theorem erh_of_alpoge (h : ExtendedRiemannHypothesis.Statement)
    (K : Type) [Field K] [NumberField K] : ERH.ExtendedRiemannHypothesis K

theorem ArtinPrimitiveRootsConjecture.hooleyHypothesis_of_alpoge (h : ExtendedRiemannHypothesis.Statement) (a : ℤ) :
    HooleyHypothesis a
theorem ArtinPrimitiveRootsConjecture.artin_primitive_roots_parts_i_of_alpoge (h) (hooley : …) (a) (ha) (ha') :
    ∃ x > 0, (S a).HasDensity x {p | p.Prime}
theorem ArtinPrimitiveRootsConjecture.artin_primitive_roots_parts_ii_of_alpoge (h) (hooley : …) … :
    (S a).HasDensity ArtinConstant {p | p.Prime}

theorem Green93.zeroOneRootFieldsRH_of_alpoge (h : ExtendedRiemannHypothesis.Statement) : ZeroOneRootFieldsRH
theorem Green93.green_93_of_alpoge (h) (breuillard_varju : ZeroOneRootFieldsRH → Tendsto (fun n ↦ irreducibleProb 1 n) atTop (𝓝 1)) :
    Tendsto (fun n : ℕ ↦ irreducibleProb 1 n) atTop (𝓝 1)
```

`#print axioms`: `propext, Classical.choice, Quot.sound`. Lean v4.33.1, Mathlib `0df444a3`.

## What is proved and what is cited

- **`erh_of_alpoge` is the only new mathematics, and it is short.** Alpöge's statement gives an entire `W` with
  `W(s) = (s − 1) ζ_K(s)` for `Re s > 1` whose zeros with `Re s > 0` lie on `Re s = 1/2`. formal-conjectures'
  `ERH.ExtendedRiemannHypothesis K` quantifies over every `Z` holomorphic on `ℂ ∖ {1}` that agrees with the Dedekind
  series on `Re s > 1`. Then `(s − 1) Z(s)` and `W(s)` are analytic on the connected open set `ℂ ∖ {1}` and agree near
  `s = 2`, so they agree everywhere there (identity theorem), and a zero of `Z` in the critical strip is a zero of `W`.
  This is formal-conjectures' open statement `ERH.extended_riemann_hypothesis` for every number field `K : Type`
  (its binder is `K : Type*`; every use of ERH inside formal-conjectures is at universe 0, as is Alpöge's statement).
- **Artin's conjecture** (both halves; the first half is in the list FC100OpenSet2) follows by **Hooley's theorem**
  (J. reine angew. Math. 225 (1967) 209–220). **Green's Problem 93** follows by the theorem of **Breuillard and Varjú**
  (Acta Math. 223 (2019) 195–249). formal-conjectures records both as solved (`conditional_artin_primitive_roots.parts.i`,
  `.parts.ii`, `green_93.variants.breuillard_varju`) but they are not formalized; here they are explicit hypotheses whose
  statements are exactly those of formal-conjectures. These two deep theorems are not proved here.

Everything is conditional on Alpöge's announced ERH (statement released 7 December 2026, proof not public as of
9 December 2026). His certified November 2026 proof covers GRH for Dirichlet L-functions, which gives ERH only for
abelian fields; the Kummer fields in Hooley's argument are not abelian.
