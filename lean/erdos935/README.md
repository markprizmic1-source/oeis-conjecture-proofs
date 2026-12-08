# Erdős #935 part (i), ℓ ≤ 2, from Alpöge's abc statement (Lean 4)

`Erdos935.lean` proves

```
theorem Erdos935Abc.erdos_935_parts_i_of_abc_le_two (h : AbcStatement.AbcInequality) :
    ∀ ε : ℝ, 0 < ε → ∀ ℓ : ℕ, 1 ≤ ℓ → ℓ ≤ 2 → ∀ᶠ n : ℕ in atTop,
      ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) < (n : ℝ) ^ (2 + ε)
```

- The hypothesis `AbcStatement.AbcInequality` is copied verbatim from Levent Alpöge's `statements_only/AbcInequalityRationals.lean` (7 Dec 2026).
- The conclusion is `Erdos935.erdos_935.parts.i` from google-deepmind/formal-conjectures, restricted to ℓ ≤ 2, with `Erdos367.B` copied verbatim.
- No `sorry`. `#print axioms` gives `[propext, Classical.choice, Quot.sound]`.
- Toolchain `leanprover/lean4:v4.33.1`, Mathlib `0df444a` (the formal-conjectures pin).

Build: `lake exe cache get && lake env lean Erdos935.lean`

The underlying abc deduction was recorded earlier by S. Hughes (Erdős #367 forum thread, 10 June 2026); this file is a formal verification of the ℓ ≤ 2 case. Once Alpöge's proof of `AbcInequalityRationals.statement` is released, applying this theorem to it gives part (i) for ℓ ≤ 2 unconditionally. For all ℓ, see `notes/erdos935_abc_ell2.md`; that case needs Langevin's theorem, which is not yet formalized here.
