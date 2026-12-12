import MarkPort.Erdos935All
import MarkPort.Erdos935iii

/-!
# Erdős Problem 935: parts (i) and (iii) for every ℓ, from Alpöge's abc statement

Both conclusions are stated exactly as `Erdos935.erdos_935.parts.i` and
`Erdos935.erdos_935.parts.iii` in google-deepmind/formal-conjectures. Part (ii) is unconditional
(van Doorn; see the #367 discussion), so abc settles every part of the problem.
-/

open Filter

theorem erdos_935_parts_i_and_iii_of_abc (h : AbcStatement.AbcInequality) :
    (∀ ε : ℝ, 0 < ε → ∀ ℓ : ℕ, 1 ≤ ℓ → ∀ᶠ n : ℕ in atTop,
      ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) < (n : ℝ) ^ (2 + ε)) ∧
    (∀ ℓ : ℕ, 2 ≤ ℓ → Tendsto
      (fun n : ℕ ↦ ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) / (n : ℝ) ^ (ℓ + 1))
      atTop (nhds 0)) :=
  ⟨Erdos935All.erdos_935_parts_i_of_abc h, Erdos935iii.erdos_935_parts_iii_of_abc h⟩

#print axioms erdos_935_parts_i_and_iii_of_abc
