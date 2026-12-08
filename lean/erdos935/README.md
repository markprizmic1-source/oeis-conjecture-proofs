# Erdős #935 (ℓ ≤ 2) and #367 (k ≤ 3), part (i), from Alpöge's abc statement (Lean 4)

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

The underlying abc deduction was obtained independently; S. Hughes had recorded the same radical-bound argument earlier for the equivalent Problem #367 (forum thread, 10 June 2026). This file is a formal verification of the ℓ ≤ 2 case. Once Alpöge's proof of `AbcInequalityRationals.statement` is released, applying this theorem to it gives part (i) for ℓ ≤ 2 unconditionally. For all ℓ, see `notes/erdos935_abc_ell2.md`; that case needs Langevin's theorem, which is not yet formalized here.

## Erdős #367, part (i), k ≤ 3

`Erdos367Abc.lean` (imports `Erdos935`) proves

```
theorem Erdos367Abc.erdos_367_parts_i_of_abc_le_three (h : AbcStatement.AbcInequality) :
    ∀ k : ℕ, 1 ≤ k → k ≤ 3 →
    ∃ e : ℕ → ℝ, e =o[atTop] (1 : ℕ → ℝ) ∧
      ∀ᶠ n in atTop, ((∏ m ∈ .Ico n (n + k), Erdos367.B 2 m : ℕ) : ℝ) ≤ (n : ℝ) ^ (2 + e n)
```

- The conclusion is `Erdos367.erdos_367.parts.i` from formal-conjectures, restricted to `k ≤ 3`.
- No `sorry`. Axioms: `[propext, Classical.choice, Quot.sound]`.
- Build: `lake exe cache get && lake build`.
- Write-up: `notes/erdos367_abc.md`. The abc deduction for all k is due to S. Hughes (#367 forum thread, 10 June 2026).
