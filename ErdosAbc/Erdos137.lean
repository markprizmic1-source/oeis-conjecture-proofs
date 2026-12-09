module

public import ErdosAbc.Erdos935All

/-!
# Erdős Problem 137 under abc: for each k ≥ 3, only finitely many powerful products

Erdős Problem 137 asks whether the product of `k ≥ 3` consecutive positive integers can ever be
powerful. We prove, from abc constants (`AbcConsequences.AbcConstants`, which follow from formal-conjectures'
`ABC.abc`), that for each fixed
`k ≥ 3` only finitely many `n` make `(n+1)(n+2)⋯(n+k)` powerful.

The product is written exactly as in `Erdos137.erdos_137` of google-deepmind/formal-conjectures,
`∏ x ∈ Finset.Ioc n (n + k), x`. `Nat.Full` and `Nat.Powerful` are copied verbatim from
`FormalConjecturesForMathlib/Data/Nat/Full.lean` (formal-conjectures commit bac2f2e).

The proof is three lines of mathematics on top of `Erdos935All.erdos_935_parts_i_of_abc`:
the powerful part `Q₂` of `m(m+1)⋯(m+ℓ)` is `< m^(2+ε)` for large `m`, while a powerful product is
its own powerful part and is `≥ m^(ℓ+1) ≥ m^3`.
-/

@[expose] public section

open Filter

namespace Nat

/-- Verbatim from formal-conjectures `FormalConjecturesForMathlib/Data/Nat/Full.lean`. -/
def Full (k : ℕ) (n : ℕ) : Prop := ∀ p ∈ n.primeFactors, p^k ∣ n

/-- Verbatim from formal-conjectures `FormalConjecturesForMathlib/Data/Nat/Full.lean`. -/
abbrev Powerful : ℕ → Prop := (2).Full

end Nat

namespace Erdos137Abc

open AbcConsequences

/-- A powerful number is its own powerful part. -/
lemma B_two_eq_self_of_powerful {M : ℕ} (hM : M ≠ 0) (hP : M.Powerful) :
    Erdos367.B 2 M = M := by
  have hsupp : M.factorization.support = M.primeFactors := Nat.support_factorization M
  unfold Erdos367.B
  rw [Finset.filter_true_of_mem]
  · conv_rhs => rw [← Nat.prod_factorization_pow_eq_self hM]
    rfl
  · intro p hp
    rw [hsupp] at hp
    have hpp : p.Prime := Nat.prime_of_mem_primeFactors hp
    have hdvd : p ^ 2 ∣ M := hP p hp
    exact (hpp.pow_dvd_iff_le_factorization hM).1 hdvd

/-- `Ioc n (n+k) = Icc (n+1) ((n+1)+(k-1))` for `k ≥ 1`. -/
lemma Ioc_eq_Icc (n k : ℕ) (hk : 1 ≤ k) :
    Finset.Ioc n (n + k) = Finset.Icc (n + 1) ((n + 1) + (k - 1)) := by
  ext x; simp only [Finset.mem_Ioc, Finset.mem_Icc]; omega

/-- The product of the `ℓ+1` integers `m, …, m+ℓ` is at least `m^(ℓ+1)`. -/
lemma pow_le_prod (m ℓ : ℕ) : m ^ (ℓ + 1) ≤ ∏ x ∈ Finset.Icc m (m + ℓ), x := by
  have hcard : (Finset.Icc m (m + ℓ)).card = ℓ + 1 := by simp; omega
  calc m ^ (ℓ + 1) = ∏ _x ∈ Finset.Icc m (m + ℓ), m := by rw [Finset.prod_const, hcard]
    _ ≤ ∏ x ∈ Finset.Icc m (m + ℓ), x :=
        Finset.prod_le_prod' (fun x hx => (Finset.mem_Icc.1 hx).1)

/-- **Erdős 137 under abc.** For every `k ≥ 3`, for all sufficiently large `n`, the product
`(n+1)⋯(n+k)` is not powerful. -/
theorem erdos_137_eventually_not_powerful_of_abc {Tc : ℕ → ℕ} (h : AbcConstants Tc) (k : ℕ) (hk : 3 ≤ k) :
    ∀ᶠ n : ℕ in atTop, ¬ (∏ x ∈ Finset.Ioc n (n + k), x).Powerful := by
  have h935 := Erdos935All.erdos_935_parts_i_of_abc h (1 / 2) (by norm_num) (k - 1) (by omega)
  -- shift `m = n + 1`
  have hshift : ∀ᶠ n : ℕ in atTop,
      ((Erdos367.B 2 (∏ m ∈ Finset.Icc (n + 1) ((n + 1) + (k - 1)), m) : ℕ) : ℝ)
        < ((n + 1 : ℕ) : ℝ) ^ (2 + (1 / 2 : ℝ)) :=
    (tendsto_add_atTop_nat 1).eventually h935
  filter_upwards [hshift] with n hn hpow
  set m := n + 1 with hm
  set M := ∏ x ∈ Finset.Icc m (m + (k - 1)), x with hMdef
  rw [Ioc_eq_Icc n k (by omega)] at hpow
  have hm1 : 1 ≤ m := by omega
  have hM0 : M ≠ 0 := by
    rw [hMdef, Finset.prod_ne_zero_iff]
    intro x hx; have := (Finset.mem_Icc.1 hx).1; omega
  rw [B_two_eq_self_of_powerful hM0 hpow] at hn
  have hlow : m ^ 3 ≤ M := by
    calc m ^ 3 ≤ m ^ (k - 1 + 1) := Nat.pow_le_pow_right hm1 (by omega)
      _ ≤ M := pow_le_prod m (k - 1)
  have hlowR : (m : ℝ) ^ (3 : ℝ) ≤ (M : ℝ) := by
    rw [show (3 : ℝ) = ((3 : ℕ) : ℝ) by norm_num, Real.rpow_natCast]; exact_mod_cast hlow
  have hm1R : (1 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm1
  have hexp : (m : ℝ) ^ (2 + (1 / 2 : ℝ)) ≤ (m : ℝ) ^ (3 : ℝ) :=
    Real.rpow_le_rpow_of_exponent_le hm1R (by norm_num)
  linarith

/-- Equivalent form: for each `k ≥ 3`, the set of `n` with `(n+1)⋯(n+k)` powerful is finite. -/
theorem erdos_137_finite_of_abc {Tc : ℕ → ℕ} (h : AbcConstants Tc) (k : ℕ) (hk : 3 ≤ k) :
    {n : ℕ | (∏ x ∈ Finset.Ioc n (n + k), x).Powerful}.Finite := by
  have := erdos_137_eventually_not_powerful_of_abc h k hk
  rw [Filter.eventually_atTop] at this
  obtain ⟨N, hN⟩ := this
  refine (Set.finite_lt_nat N).subset ?_
  intro n hn
  by_contra hlt
  exact hN n (by simpa using hlt) hn

end Erdos137Abc
