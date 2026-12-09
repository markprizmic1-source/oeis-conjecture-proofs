module

public import Mathlib

/-!
# Erdős Problems 137, 364, 366 and 398 from the abc conjecture

* Erdős Problem 137 asks whether the product of `k ≥ 3` consecutive positive integers can ever be
  powerful (formal-conjectures: `Erdos137.erdos_137`, open). Under the abc conjecture, for each
  fixed `k ≥ 3` only finitely many such products are powerful.
* Erdős Problem 398 is Brocard's problem: does `n! + 1 = m²` have solutions other than
  `n = 4, 5, 7`? (formal-conjectures: `Erdos398.erdos_398`, open). Overholt (1993) showed that a weak
  form of Szpiro's conjecture, which follows from the abc conjecture, implies that there are only
  finitely many solutions. Dąbrowski (1996) extended this to `n! + A = m²` for every `A ≥ 1`:
  finitely many solutions, unconditionally when `A` is not a square and under the same hypothesis
  when `A` is a square.

* Erdős Problem 364 asks whether three consecutive integers can all be powerful
  (formal-conjectures: `Erdos364.erdos_364`, open). Under the abc conjecture there are only finitely
  many such triples.
* Erdős Problem 366 asks whether some `2`-full `n` has `n + 1` `3`-full (formal-conjectures:
  `Erdos366.erdos_366`, open). Under the abc conjecture there are only finitely many such `n`; the
  same holds with `2` and `3` exchanged, and for two consecutive `3`-full numbers.

In each theorem the hypothesis `habc` is the statement of formal-conjectures' `ABC.abc`, word for
word. `ABC.radical`, `Nat.Full` and `Nat.Powerful` are copied verbatim from formal-conjectures at
commit bac2f2e7484f4ad64ce293add671dfa4774ba5ac (`FormalConjectures/Wikipedia/ABC.lean` and
`FormalConjecturesForMathlib/Data/Nat/Full.lean`); the sets are those of `Erdos137.erdos_137`,
`Erdos364.erdos_364`, `Erdos366.erdos_366` and its variants, and `Erdos398.erdos_398`.
-/

@[expose] public section

namespace ABC

/-- The radical of `n`: the product of the distinct primes dividing `n`. -/
def radical (n : ℕ) : ℕ := n.primeFactors.prod id

end ABC

namespace Nat

/--
A natural number $n$ is said to be $k$-full (or $k$-powerful) if for every prime factor $p$ of $n$,
the $k$-th power $p^k$ also divides $n$.
-/
def Full (k : ℕ) (n : ℕ) : Prop := ∀ p ∈ n.primeFactors, p^k ∣ n

/--
A [Powerful number](https://en.wikipedia.org/wiki/Powerful_number) is a natural number $n$ where
for every prime divisor $p$, $p^2$ divides $n$.
Powerful numbers are also known as "squareful", "square-full", or "$2$-full".
-/
abbrev Powerful : ℕ → Prop := (2).Full

end Nat

namespace Erdos137

/-- **Erdős Problem 137 under abc.** If the abc conjecture holds, in the form of formal-conjectures'
`ABC.abc`, then for every `k ≥ 3` only finitely many `n` make `(n+1)(n+2)⋯(n+k)` powerful. -/
theorem erdos_137.variants.finite_of_abc
    (habc : ∀ (ε : ℝ), 0 < ε →
      {(a, b, c) : ℕ × ℕ × ℕ | 0 < a ∧ 0 < b ∧ 0 < c ∧ ({a, b, c} : Set ℕ).Pairwise Nat.Coprime ∧
        a + b = c ∧ (ABC.radical (a * b * c) : ℝ) ^ (1 + ε) < c}.Finite)
    (k : ℕ) (hk : 3 ≤ k) :
    {n : ℕ | (∏ x ∈ Finset.Ioc n (n + k), x).Powerful}.Finite := by
  sorry

end Erdos137

open Nat

namespace Erdos398

/-- **Brocard's problem (Erdős Problem 398) under abc.** If the abc conjecture holds, in the form of
formal-conjectures' `ABC.abc`, then `n! + 1 = m²` has only finitely many solutions. -/
theorem erdos_398.variants.finite_of_abc
    (habc : ∀ (ε : ℝ), 0 < ε →
      {(a, b, c) : ℕ × ℕ × ℕ | 0 < a ∧ 0 < b ∧ 0 < c ∧ ({a, b, c} : Set ℕ).Pairwise Nat.Coprime ∧
        a + b = c ∧ (ABC.radical (a * b * c) : ℝ) ^ (1 + ε) < c}.Finite) :
    {n | ∃ m, n ! + 1 = m ^ 2}.Finite := by
  sorry

/-- **Dąbrowski's theorem under abc.** If the abc conjecture holds, in the form of
formal-conjectures' `ABC.abc`, then for every `A ≥ 1` the equation `n! + A = m²` has only finitely
many solutions `(n, m)`. -/
theorem erdos_398.variants.dabrowski_of_abc
    (habc : ∀ (ε : ℝ), 0 < ε →
      {(a, b, c) : ℕ × ℕ × ℕ | 0 < a ∧ 0 < b ∧ 0 < c ∧ ({a, b, c} : Set ℕ).Pairwise Nat.Coprime ∧
        a + b = c ∧ (ABC.radical (a * b * c) : ℝ) ^ (1 + ε) < c}.Finite)
    (A : ℕ) (hA : 0 < A) :
    {p : ℕ × ℕ | p.1 ! + A = p.2 ^ 2}.Finite := by
  sorry

end Erdos398

namespace Erdos364

/-- **Erdős Problem 364 under abc.** If the abc conjecture holds, in the form of formal-conjectures'
`ABC.abc`, then only finitely many `n` make `n`, `n + 1` and `n + 2` all powerful. -/
theorem erdos_364.variants.finite_of_abc
    (habc : ∀ (ε : ℝ), 0 < ε →
      {(a, b, c) : ℕ × ℕ × ℕ | 0 < a ∧ 0 < b ∧ 0 < c ∧ ({a, b, c} : Set ℕ).Pairwise Nat.Coprime ∧
        a + b = c ∧ (ABC.radical (a * b * c) : ℝ) ^ (1 + ε) < c}.Finite) :
    {n : ℕ | Powerful n ∧ Powerful (n + 1) ∧ Powerful (n + 2)}.Finite := by
  sorry

end Erdos364

namespace Erdos366

/-- **Erdős Problem 366 under abc.** If the abc conjecture holds, in the form of formal-conjectures'
`ABC.abc`, then only finitely many `n > 0` are `2`-full with `n + 1` `3`-full. -/
theorem erdos_366.variants.finite_of_abc
    (habc : ∀ (ε : ℝ), 0 < ε →
      {(a, b, c) : ℕ × ℕ × ℕ | 0 < a ∧ 0 < b ∧ 0 < c ∧ ({a, b, c} : Set ℕ).Pairwise Nat.Coprime ∧
        a + b = c ∧ (ABC.radical (a * b * c) : ℝ) ^ (1 + ε) < c}.Finite) :
    {n : ℕ | 0 < n ∧ (2).Full n ∧ (3).Full (n + 1)}.Finite := by
  sorry

/-- If the abc conjecture holds, in the form of formal-conjectures' `ABC.abc`, then only finitely
many `n > 0` are `3`-full with `n + 1` `2`-full (such as `n = 8` and `n = 12167`). -/
theorem erdos_366.variants.three_two_finite_of_abc
    (habc : ∀ (ε : ℝ), 0 < ε →
      {(a, b, c) : ℕ × ℕ × ℕ | 0 < a ∧ 0 < b ∧ 0 < c ∧ ({a, b, c} : Set ℕ).Pairwise Nat.Coprime ∧
        a + b = c ∧ (ABC.radical (a * b * c) : ℝ) ^ (1 + ε) < c}.Finite) :
    {n : ℕ | 0 < n ∧ (3).Full n ∧ (2).Full (n + 1)}.Finite := by
  sorry

/-- If the abc conjecture holds, in the form of formal-conjectures' `ABC.abc`, then only finitely
many `n > 0` are `3`-full with `n + 1` `3`-full. -/
theorem erdos_366.variants.weaker_finite_of_abc
    (habc : ∀ (ε : ℝ), 0 < ε →
      {(a, b, c) : ℕ × ℕ × ℕ | 0 < a ∧ 0 < b ∧ 0 < c ∧ ({a, b, c} : Set ℕ).Pairwise Nat.Coprime ∧
        a + b = c ∧ (ABC.radical (a * b * c) : ℝ) ^ (1 + ε) < c}.Finite) :
    {n : ℕ | 0 < n ∧ (3).Full n ∧ (3).Full (n + 1)}.Finite := by
  sorry

end Erdos366
