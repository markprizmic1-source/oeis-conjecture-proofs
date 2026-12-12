import OAI.NumberTheory.ABC.Main
import Erdos373Abc

/-!
# Erdős Problem 373, unconditionally

`Erdos373Abc.finite_of_abc` (Palomar record PALOMAR-2026-12-10-000029; formal-conjectures
`erdos_373.variants.of_abc`, merged in PR #10113) proves `Erdos373.S.Finite` from the statement of
formal-conjectures' `ABC.abc`. OpenAI's library proves that statement word for word
(`OAI.NumberTheory.ABC.abc`, openai/math commit 0a7d702). Composing the two gives finiteness of
the solutions of `n! = a₁! ⋯ a_k!` with `n - 1 > a₁ ≥ ⋯ ≥ a_k ≥ 2`, which is formal-conjectures'
`Erdos373.erdos_373` (the set `S`, copied verbatim).
-/

namespace Unconditional

theorem erdos_373 : Erdos373.S.Finite :=
  Erdos373Abc.finite_of_abc fun ε hε => OAI.NumberTheory.ABC.abc ε hε

end Unconditional

#print axioms Unconditional.erdos_373
