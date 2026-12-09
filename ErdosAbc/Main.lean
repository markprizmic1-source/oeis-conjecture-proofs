module

public import ErdosAbc.Erdos137
public import ErdosAbc.Brocard
public import ErdosAbc.Powerful

/-!
# Erdős Problems 137, 364, 366 and 398 from the abc conjecture

Each theorem here takes the abc conjecture, in the form of formal-conjectures' `ABC.abc`
(`AbcConsequences.AbcConjecture`), turns it into abc constants with
`AbcConsequences.exists_abcConstants`, and applies the corresponding proof from abc constants.
-/

@[expose] public section

open Nat

namespace AbcConsequences

/-- **Erdős Problem 137 under abc.** For every `k ≥ 3`, only finitely many `n` make the product
`(n+1)(n+2)⋯(n+k)` powerful. -/
theorem erdos_137_finite_of_abc (habc : AbcConjecture) (k : ℕ) (hk : 3 ≤ k) :
    {n : ℕ | (∏ x ∈ Finset.Ioc n (n + k), x).Powerful}.Finite := by
  obtain ⟨T, hT⟩ := exists_abcConstants habc
  exact Erdos137Abc.erdos_137_finite_of_abc hT k hk

/-- **Erdős Problem 935, part (i), under abc.** -/
theorem erdos_935_parts_i_of_abc (habc : AbcConjecture) :
    ∀ ε : ℝ, 0 < ε → ∀ ℓ : ℕ, 1 ≤ ℓ → ∀ᶠ n : ℕ in Filter.atTop,
      ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) < (n : ℝ) ^ (2 + ε) := by
  obtain ⟨T, hT⟩ := exists_abcConstants habc
  exact Erdos935All.erdos_935_parts_i_of_abc hT

/-- **Brocard's problem (Erdős Problem 398) under abc.** `n! + 1 = m²` has only finitely many
solutions. -/
theorem erdos_398_finite_of_abc (habc : AbcConjecture) :
    {n | ∃ m, n ! + 1 = m ^ 2}.Finite := by
  obtain ⟨T, hT⟩ := exists_abcConstants habc
  exact BrocardFromAbc.brocard_finite_of_abcConstants hT

/-- **Dabrowski's theorem under abc.** For every `A ≥ 1`, `x! + A = y²` has only finitely many
solutions. -/
theorem dabrowski_of_abc (habc : AbcConjecture) (A : ℕ) (hA : 0 < A) :
    {p : ℕ × ℕ | p.1 ! + A = p.2 ^ 2}.Finite := by
  obtain ⟨T, hT⟩ := exists_abcConstants habc
  exact BrocardFromAbc.brocard_dabrowski_of_abcConstants hT A hA

/-- **Erdős Problem 364 under abc.** Only finitely many `n` make `n`, `n + 1`, `n + 2` all
powerful. -/
theorem erdos_364_finite_of_abc (habc : AbcConjecture) :
    {n : ℕ | Nat.Powerful n ∧ Nat.Powerful (n + 1) ∧ Nat.Powerful (n + 2)}.Finite := by
  obtain ⟨T, hT⟩ := exists_abcConstants habc
  exact ErdosPowerfulAbc.erdos_364_finite_of_abcConstants hT

/-- **Erdős Problem 366 under abc.** Only finitely many `n > 0` are `2`-full with `n + 1` `3`-full. -/
theorem erdos_366_finite_of_abc (habc : AbcConjecture) :
    {n : ℕ | 0 < n ∧ (2).Full n ∧ (3).Full (n + 1)}.Finite := by
  obtain ⟨T, hT⟩ := exists_abcConstants habc
  exact ErdosPowerfulAbc.erdos_366_finite_of_abcConstants hT

/-- Only finitely many `n > 0` are `3`-full with `n + 1` `2`-full. -/
theorem erdos_366_three_two_finite_of_abc (habc : AbcConjecture) :
    {n : ℕ | 0 < n ∧ (3).Full n ∧ (2).Full (n + 1)}.Finite := by
  obtain ⟨T, hT⟩ := exists_abcConstants habc
  exact ErdosPowerfulAbc.erdos_366_three_two_finite_of_abcConstants hT

/-- Only finitely many `n > 0` are `3`-full with `n + 1` `3`-full. -/
theorem erdos_366_weaker_finite_of_abc (habc : AbcConjecture) :
    {n : ℕ | 0 < n ∧ (3).Full n ∧ (3).Full (n + 1)}.Finite := by
  obtain ⟨T, hT⟩ := exists_abcConstants habc
  exact ErdosPowerfulAbc.erdos_366_weaker_finite_of_abcConstants hT

end AbcConsequences
