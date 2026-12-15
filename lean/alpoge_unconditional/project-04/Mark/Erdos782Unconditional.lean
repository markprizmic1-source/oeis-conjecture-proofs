import Mark.Erdos782
import Statements.UniformBombieriLangProved

/-!
# Erdős #782 (ii), unconditional

`Erdos782Unconditional.not_erdos_782_parts_ii` assumes `UniformBombieriLang.Statement`. That
statement is proved as `w823025.w765667` in project-04 of the Alpöge–Anonymous–Claude Lean
release (received by A. Sutherland on 12 Dec 2026, posted 14 Dec 2026).
-/

namespace Erdos782Unconditional

/-- **Erdős #782 (ii): no.** The squares do not contain arbitrarily large Hilbert cubes: this is
the negation of formal-conjectures' `erdos_782.parts.ii` (statement copied verbatim). -/
theorem erdos_782_parts_ii_false :
    ¬ ∀ d : ℕ, ∃ (a : ℤ) (b : Fin d → ℤ),
      (∀ i, b i ≠ 0) ∧ Erdos782.hilbertCube a b ⊆ {n : ℤ | IsSquare n} :=
  not_erdos_782_parts_ii w823025.w765667

/-- The explicit form: every Hilbert cube in the squares with nonzero generators has dimension at
most `ack 23 7 + 4`. -/
theorem cube_dim_le_unconditional {d : ℕ} (a₀ : ℤ) (b : Fin d → ℤ) (hb : ∀ i, b i ≠ 0)
    (hsub : Erdos782.hilbertCube a₀ b ⊆ {n : ℤ | IsSquare n}) : d ≤ ack 23 7 + 4 :=
  cube_dim_le w823025.w765667 a₀ b hb hsub

end Erdos782Unconditional

#print axioms Erdos782Unconditional.erdos_782_parts_ii_false
#print axioms Erdos782Unconditional.cube_dim_le_unconditional
