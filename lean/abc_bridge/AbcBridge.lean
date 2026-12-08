import Mathlib

set_option autoImplicit false
set_option relaxedAutoImplicit false
set_option maxSynthPendingDepth 3

namespace AbcInequalityRationals

section

namespace AbcStatement

open NumberField Height IsDedekindDomain Real Module

def naturalRadical (m : ℕ) : ℕ := ∏ p ∈ m.primeFactors, p

def NaturalInequalityAt (ε K : ℝ) : Prop :=
  ∀ a b c : ℕ, 0 < a → 0 < b → a.Coprime b → a + b = c → (c : ℝ) ≤ K * (naturalRadical (a * b * c) : ℝ) ^ (1 + ε)

end AbcStatement

end

section

namespace AbcStatement

def tower : ℕ → ℕ → ℕ
  | 0, x => x
  | h + 1, x => 2 ^ tower h x

end AbcStatement

end

section

namespace AbcStatement

def AbcInequality : Prop := ∀ n : ℕ, NaturalInequalityAt (1 / (n + 1)) (tower 3 (12 * n + 90) : ℕ)

end AbcStatement

end

def Statement : Prop :=
  AbcStatement.AbcInequality


end AbcInequalityRationals

/-! ## Bridge to the formal-conjectures statement `ABC.abc` -/

namespace AbcBridge

open AbcInequalityRationals AbcInequalityRationals.AbcStatement

/-- Verbatim from formal-conjectures `FormalConjectures/Wikipedia/ABC.lean` (commit ebeedec). -/
def radical (n : ℕ) : ℕ := n.primeFactors.prod id

lemma radical_eq (m : ℕ) : radical m = naturalRadical m := by
  simp [radical, naturalRadical]

lemma one_le_radical (m : ℕ) : 1 ≤ radical m := by
  unfold radical
  exact Finset.one_le_prod' (fun p hp => (Nat.prime_of_mem_primeFactors hp).one_lt.le)

lemma tower_pos (k x : ℕ) (hx : 0 < x) : 0 < tower k x := by
  induction k with
  | zero => simpa [tower]
  | succ k _ => simp [tower]

/-- From pairwise coprimality of `{a, b, c}` with `a + b = c`, `a` and `b` are coprime. -/
lemma coprime_of_pairwise {a b c : ℕ} (ha : 0 < a) (hb : 0 < b)
    (hp : ({a, b, c} : Set ℕ).Pairwise Nat.Coprime) (hc : a + b = c) : a.Coprime b := by
  by_cases hab : a = b
  · subst hab
    have hac : a ≠ c := by omega
    have h := hp (by simp) (by simp) hac
    rw [← hc] at h
    have : a.Coprime a := by
      have := Nat.Coprime.coprime_dvd_right (Dvd.intro 2 (by ring)) h
      exact this
    exact this
  · exact hp (by simp) (by simp) hab

/-- Alpöge's statement gives, for each `ε > 0`, `c ≤ K · rad(abc)^(1+δ)` with some `0 < δ < ε`. -/
lemma pick (h : AbcInequality) (ε : ℝ) (hε : 0 < ε) :
    ∃ δ K : ℝ, 0 < δ ∧ δ < ε ∧ 1 ≤ K ∧ ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c →
      ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
      (c : ℝ) ≤ K * (radical (a * b * c) : ℝ) ^ (1 + δ) := by
  obtain ⟨n, hn⟩ := exists_nat_one_div_lt hε
  refine ⟨1 / (n + 1), (tower 3 (12 * n + 90) : ℕ), by positivity, by simpa using hn, ?_, ?_⟩
  · exact_mod_cast tower_pos _ _ (by omega)
  · intro a b c ha hb _ hp hc
    have := h n a b c ha hb (coprime_of_pairwise ha hb hp hc) hc
    rw [radical_eq]
    exact this

/-- **`ABC.abc.variants.lt_constant_mul`** from Alpöge's statement. -/
theorem abc_lt_constant_mul (h : AbcInequality) (ε : ℝ) (hε : 0 < ε) : ∃ K,
    ∀ (a b c : ℕ), 0 < a → 0 < b → 0 < c → ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
    c < K * (radical <| a * b * c : ℝ)^(1 + ε) := by
  obtain ⟨δ, K, hδ, hδε, hK, hmain⟩ := pick h ε hε
  refine ⟨K + 1, fun a b c ha hb hc hp habc => ?_⟩
  have hr : (1 : ℝ) ≤ radical (a * b * c) := by exact_mod_cast one_le_radical _
  have h1 := hmain a b c ha hb hc hp habc
  have h2 : (radical (a * b * c) : ℝ) ^ (1 + δ) ≤ (radical (a * b * c) : ℝ) ^ (1 + ε) :=
    Real.rpow_le_rpow_of_exponent_le hr (by linarith)
  have h3 : (0 : ℝ) < (radical (a * b * c) : ℝ) ^ (1 + ε) := by positivity
  nlinarith

/-- **`ABC.abc`** (formal-conjectures) from Alpöge's statement. -/
theorem abc (h : AbcInequality) (ε : ℝ) (hε : 0 < ε) :
    {(a, b, c) : ℕ × ℕ × ℕ | 0 < a ∧ 0 < b ∧ 0 < c ∧ ({a, b, c} : Set ℕ).Pairwise Nat.Coprime ∧
    a + b = c ∧ (radical <| a * b * c : ℝ)^(1 + ε) < c}.Finite := by
  obtain ⟨δ, K, hδ, hδε, hK, hmain⟩ := pick h ε hε
  -- every such triple has `c ≤ C`
  set R : ℝ := K ^ (1 / (ε - δ)) with hR
  set C : ℝ := K * R ^ (1 + δ) with hC
  have hbound : ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c → ({a, b, c} : Set ℕ).Pairwise Nat.Coprime →
      a + b = c → (radical (a * b * c) : ℝ) ^ (1 + ε) < c → (c : ℝ) ≤ C := by
    intro a b c ha hb hc hp habc hq
    set r : ℝ := ((radical (a * b * c) : ℕ) : ℝ) with hrdef
    have hr : (1 : ℝ) ≤ r := by rw [hrdef]; exact_mod_cast one_le_radical (a * b * c)
    have hr0 : (0 : ℝ) < r := by linarith
    have h1 := hmain a b c ha hb hc hp habc
    -- r^(1+ε) < K r^(1+δ), so r^(ε-δ) < K
    have hsplit : r ^ (1 + ε) = r ^ (1 + δ) * r ^ (ε - δ) := by
      rw [← Real.rpow_add hr0]; ring_nf
    have hpos : 0 < r ^ (1 + δ) := by positivity
    have hk : r ^ (ε - δ) < K := by
      have : r ^ (1 + δ) * r ^ (ε - δ) < r ^ (1 + δ) * K := by
        rw [← hsplit]; linarith
      exact lt_of_mul_lt_mul_left this hpos.le
    have hed : 0 < ε - δ := by linarith
    have hrR : r ≤ R := by
      have := Real.rpow_le_rpow (by positivity) hk.le (le_of_lt (by positivity : (0:ℝ) < 1 / (ε - δ)))
      rw [← Real.rpow_mul hr0.le, mul_one_div_cancel hed.ne', Real.rpow_one] at this
      exact this
    calc (c : ℝ) ≤ K * r ^ (1 + δ) := h1
      _ ≤ K * R ^ (1 + δ) := by
        apply mul_le_mul_of_nonneg_left _ (by linarith)
        exact Real.rpow_le_rpow hr0.le hrR (by linarith)
  set N : ℕ := ⌈C⌉₊
  refine (Set.Finite.prod (Set.finite_Iic N) (Set.Finite.prod (Set.finite_Iic N) (Set.finite_Iic N))).subset ?_
  rintro ⟨a, b, c⟩ ⟨ha, hb, hc, hp, habc, hq⟩
  have hcC := hbound a b c ha hb hc hp habc hq
  have hcN : c ≤ N := by
    have : (c : ℝ) ≤ N := hcC.trans (Nat.le_ceil C)
    exact_mod_cast this
  simp only [Set.mem_prod, Set.mem_Iic]
  omega

end AbcBridge
