import MarkPort.Erdos367Abc
import MarkPort.Erdos935All

/-!
# Erdős Problem 367, part (i), for every k, from Alpöge's abc statement

The product of the powerful parts of `n, …, n+k-1` is at most the powerful part of the product
(`prod_B_le_B_prod`), so part (i) of #935 for `ℓ = max k 2 - 1` (`Erdos935All`) gives part (i)
of #367 for every `k`.
-/

open Filter AbcStatement Erdos367Abc

namespace Erdos367All

theorem erdos_367_parts_i_of_abc (h : AbcInequality) :
    ∀ k : ℕ, 1 ≤ k →
    ∃ e : ℕ → ℝ,
      e =o[atTop] (1 : ℕ → ℝ) ∧
      ∀ᶠ n in atTop,
        ((∏ m ∈ .Ico n (n + k), Erdos367.B 2 m : ℕ) : ℝ) ≤ (n : ℝ) ^ (2 + e n) := by
  intro k hk1
  apply littleO_form (fun n => ∏ m ∈ .Ico n (n + k), Erdos367.B 2 m)
  · intro n; exact Finset.one_le_prod' (fun m _ => one_le_B 2 m)
  · intro ε hε
    set K := max k 2 with hK
    have hK2 : 2 ≤ K := le_max_right _ _
    have h935 := Erdos935All.erdos_935_parts_i_of_abc h ε hε (K - 1) (by omega)
    filter_upwards [h935, eventually_ge_atTop 1] with n hn hn1
    have hsub : Finset.Ico n (n + k) ⊆ Finset.Ico n (n + K) :=
      Finset.Ico_subset_Ico_right (by omega)
    have step1 : ∏ m ∈ Finset.Ico n (n + k), Erdos367.B 2 m ≤
        ∏ m ∈ Finset.Ico n (n + K), Erdos367.B 2 m :=
      Finset.prod_le_prod_of_subset_of_one_le' hsub (fun m _ _ => one_le_B 2 m)
    have step2 : ∏ m ∈ Finset.Ico n (n + K), Erdos367.B 2 m ≤
        Erdos367.B 2 (∏ m ∈ Finset.Ico n (n + K), m) :=
      prod_B_le_B_prod 2 _ (fun m hm => by
        have := (Finset.mem_Ico.mp hm).1; omega)
    have hIcc : ∏ m ∈ Finset.Ico n (n + K), m = ∏ m ∈ Finset.Icc n (n + (K - 1)), m := by
      rw [Ico_eq_Icc n K (by omega)]
    rw [hIcc] at step2
    have hle : ((∏ m ∈ Finset.Ico n (n + k), Erdos367.B 2 m : ℕ) : ℝ) ≤
        ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + (K - 1)), m) : ℕ) : ℝ) := by
      exact_mod_cast step1.trans step2
    exact lt_of_le_of_lt hle hn

end Erdos367All

#print axioms Erdos367All.erdos_367_parts_i_of_abc
