import Statements.FourTermEquationProvedA

/-!
# Four-term equal sums of like powers: unconditional

The consequences proved in `lean/four_term/FourTerm.lean` from L. Alpöge's statement
`FourTermEquation.Statement`, with that hypothesis discharged by the proof
`w532850.w765667` from the Alpöge–Anonymous–Claude Lean release (project-12, as posted by
A. Sutherland, 14 Dec 2026). The statement file imported here is byte-identical to the one
copied into `FourTerm.lean` (checked by `diff`).
-/

set_option autoImplicit false
set_option relaxedAutoImplicit false
set_option maxSynthPendingDepth 3

noncomputable section

/-! ## Consequences over `ℚ` for sign vectors `c ∈ {±1}^4` -/

namespace FourTermFromAlpoge

open FourTermEquation FourTermEquation.Arithmetic.PlaneOctic
open FourTermEquation.Arithmetic.LevelSeven.NumberFieldForm
open NumberField Height IsDedekindDomain

/-- `c` is a vector of signs. -/
def IsSigns (c : Fin 4 → ℤ) : Prop := ∀ i, c i = 1 ∨ c i = -1

lemma cast_inv_eq (c : Fin 4 → ℤ) (hc : IsSigns c) :
    (((↑) : ℤ → ℚ) ∘ c)⁻¹ = ((↑) : ℤ → ℚ) ∘ c := by
  funext i
  simp only [Pi.inv_apply, Function.comp_apply]
  rcases hc i with h | h <;> rw [h] <;> norm_num

lemma gcd_signs (c : Fin 4 → ℤ) (hc : IsSigns c) : Finset.univ.gcd c = 1 := by
  have h0 : Finset.univ.gcd c ∣ c 0 := Finset.gcd_dvd (Finset.mem_univ 0)
  have h1 : Finset.univ.gcd c ∣ 1 := by
    rcases hc 0 with h | h
    · rwa [h] at h0
    · rw [h] at h0; exact dvd_neg.mp h0
  have := Finset.normalize_gcd (s := (Finset.univ : Finset (Fin 4))) (f := c)
  rw [normalize_eq_one.mpr (isUnit_of_dvd_one h1)] at this
  exact this.symm

lemma iSup_abs_signs (c : Fin 4 → ℤ) (hc : IsSigns c) : (⨆ i, |c i|) = 1 := by
  have : (fun i => |c i|) = fun _ => (1 : ℤ) := by
    funext i; rcases hc i with h | h <;> simp [h]
  rw [this, ciSup_const]

lemma logHeight_inv_signs (c : Fin 4 → ℤ) (hc : IsSigns c) :
    logHeight ((((↑) : ℤ → ℚ) ∘ c)⁻¹) = 0 := by
  rw [cast_inv_eq c hc, Rat.logHeight_eq_max_abs_of_gcd_eq_one (gcd_signs c hc),
    iSup_abs_signs c hc]
  simp

lemma count_signs (c : Fin 4 → ℤ) (hc : IsSigns c) :
    count (fun v : HeightOneSpectrum (𝓞 ℚ) => ∃ i, v.valuation ℚ ((((↑) : ℤ → ℚ) ∘ c) i) ≠ 1) = 0 := by
  classical
  unfold count
  have hP : ∀ v : HeightOneSpectrum (𝓞 ℚ), ¬ ∃ i, v.valuation ℚ ((((↑) : ℤ → ℚ) ∘ c) i) ≠ 1 := by
    rintro v ⟨i, hi⟩
    apply hi
    rcases hc i with h | h <;> simp [h]
  apply finsum_eq_zero_of_forall_eq_zero
  intro v
  rw [finsum_eq_if, if_neg (hP v)]

/-- **Height bound over `ℚ`.** Alpöge's `OffLines` for `F = ℚ` and a sign vector `c`:
`N · h(x) ≤ ack 13 30`, where `h` is the (projective) logarithmic height. -/
lemma core (h : FourTermEquation.Statement) {N : ℕ} (hN7 : 7 ≤ N) (hN8 : N ≠ 8)
    (c : Fin 4 → ℤ) (hc : IsSigns c) (x : Fin 4 → ℤ)
    (hsum : ∑ i, c i * x i ^ N = 0)
    (hpair : ∀ i j, i ≠ j → c i * x i ^ N + c j * x j ^ N ≠ 0) :
    (N : ℝ) * logHeight (((↑) : ℤ → ℚ) ∘ x) ≤ (ack 13 30 : ℝ) := by
  have hcQ : ∀ i, (((↑) : ℤ → ℚ) ∘ c) i ≠ 0 := by
    intro i; rcases hc i with h | h <;> simp [h]
  have hsumQ : ∑ i, (((↑) : ℤ → ℚ) ∘ c) i * (((↑) : ℤ → ℚ) ∘ x) i ^ N = 0 := by
    simp only [Function.comp_apply]; exact_mod_cast hsum
  have hpairQ : ∀ i j, i ≠ j → (((↑) : ℤ → ℚ) ∘ c) i * (((↑) : ℤ → ℚ) ∘ x) i ^ N +
      (((↑) : ℤ → ℚ) ∘ c) j * (((↑) : ℤ → ℚ) ∘ x) j ^ N ≠ 0 := by
    intro i j hij
    simp only [Function.comp_apply]; exact_mod_cast hpair i j hij
  have H := h ℚ N hN7 hN8 _ _ hcQ hsumQ hpairQ
  unfold HeightLe at H
  rw [logHeight_inv_signs c hc, count_signs c hc, Module.finrank_self, NumberField.discr_rat] at H
  rw [mul_zero, zero_add, zero_add, Int.cast_one, abs_one, Real.log_one, add_zero, mul_one] at H
  exact H

/-- For a primitive integer vector the height is `log max |x i|`. -/
lemma core_primitive (h : FourTermEquation.Statement) {N : ℕ} (hN7 : 7 ≤ N) (hN8 : N ≠ 8)
    (c : Fin 4 → ℤ) (hc : IsSigns c) (x : Fin 4 → ℤ)
    (hsum : ∑ i, c i * x i ^ N = 0)
    (hpair : ∀ i j, i ≠ j → c i * x i ^ N + c j * x j ^ N ≠ 0)
    (hgcd : Finset.univ.gcd x = 1) :
    (N : ℝ) * Real.log (((⨆ i, |x i|) : ℤ) : ℝ) ≤ (ack 13 30 : ℝ) := by
  have H := core h hN7 hN8 c hc x hsum hpair
  rwa [Rat.logHeight_eq_max_abs_of_gcd_eq_one hgcd] at H

/-- No non-cancelling solution has all entries in `{-1, 0, 1}`. -/
lemma no_small (c y : Fin 4 → ℤ) (hc : IsSigns c) {N : ℕ} (hN : 0 < N)
    (hsum : ∑ i, c i * y i ^ N = 0)
    (hpair : ∀ i j, i ≠ j → c i * y i ^ N + c j * y j ^ N ≠ 0)
    (hsmall : ∀ i, |y i| ≤ 1) : False := by
  have ht : ∀ i, c i * y i ^ N = -1 ∨ c i * y i ^ N = 0 ∨ c i * y i ^ N = 1 := by
    intro i
    have hy : y i = -1 ∨ y i = 0 ∨ y i = 1 := by
      have := hsmall i; rw [abs_le] at this; omega
    rcases hy with h | h | h <;> rcases hc i with h' | h' <;> rw [h, h']
    · rcases neg_one_pow_eq_or ℤ N with e | e <;> rw [e] <;> norm_num
    · rcases neg_one_pow_eq_or ℤ N with e | e <;> rw [e] <;> norm_num
    · rw [zero_pow hN.ne']; norm_num
    · rw [zero_pow hN.ne']; norm_num
    · norm_num
    · norm_num
  have h0 := ht 0
  have h1 := ht 1
  have h2 := ht 2
  have h3 := ht 3
  have p01 := hpair 0 1 (by decide)
  have p02 := hpair 0 2 (by decide)
  have p03 := hpair 0 3 (by decide)
  have p12 := hpair 1 2 (by decide)
  have p13 := hpair 1 3 (by decide)
  have p23 := hpair 2 3 (by decide)
  rw [Fin.sum_univ_four] at hsum
  omega

/-- Dividing out the gcd preserves the equation and the non-cancellation conditions. -/
lemma primitive_part (c x : Fin 4 → ℤ) {N : ℕ} (hN : 0 < N)
    (hsum : ∑ i, c i * x i ^ N = 0)
    (hpair : ∀ i j, i ≠ j → c i * x i ^ N + c j * x j ^ N ≠ 0) :
    ∃ y : Fin 4 → ℤ, Finset.univ.gcd y = 1 ∧ (∑ i, c i * y i ^ N = 0) ∧
      (∀ i j, i ≠ j → c i * y i ^ N + c j * y j ^ N ≠ 0) ∧ ∀ i, |y i| ≤ |x i| := by
  obtain ⟨y, hxy, hy⟩ := Finset.extract_gcd x (Finset.univ_nonempty (α := Fin 4))
  have hd0 : Finset.univ.gcd x ≠ 0 := by
    intro hd
    rw [Finset.gcd_eq_zero_iff] at hd
    apply hpair 0 1 (by decide)
    rw [hd 0 (Finset.mem_univ _), hd 1 (Finset.mem_univ _)]
    simp [zero_pow hN.ne']
  set d := Finset.univ.gcd x with hd
  have hx : ∀ i, x i = d * y i := fun i => hxy i (Finset.mem_univ i)
  have hdN : d ^ N ≠ 0 := pow_ne_zero _ hd0
  refine ⟨y, hy, ?_, ?_, ?_⟩
  · have : ∑ i, c i * x i ^ N = d ^ N * ∑ i, c i * y i ^ N := by
      rw [Finset.mul_sum]; congr 1; funext i; rw [hx i, mul_pow]; ring
    rw [this] at hsum
    exact (mul_eq_zero.mp hsum).resolve_left hdN
  · intro i j hij hyij
    apply hpair i j hij
    rw [hx i, hx j, mul_pow, mul_pow]
    linear_combination d ^ N * hyij
  · intro i
    rw [hx i, abs_mul]
    have : 1 ≤ |d| := Int.one_le_abs hd0
    nlinarith [abs_nonneg (y i)]

/-- **No solutions for large exponents.** If `N · log 2 > ack 13 30`, the equation
`∑ c i * x i ^ N = 0` (signs `c`) has no integer solution without a cancelling pair. -/
theorem no_solution_large (h : FourTermEquation.Statement) {N : ℕ}
    (hN : (ack 13 30 : ℝ) < N * Real.log 2)
    (c : Fin 4 → ℤ) (hc : IsSigns c) (x : Fin 4 → ℤ)
    (hsum : ∑ i, c i * x i ^ N = 0)
    (hpair : ∀ i j, i ≠ j → c i * x i ^ N + c j * x j ^ N ≠ 0) : False := by
  have hA : (30 : ℝ) < (ack 13 30 : ℝ) := by exact_mod_cast lt_ack_right 13 30
  have hl0 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hl1 : Real.log 2 < 1 := by have := Real.log_two_lt_d9; norm_num at this; linarith
  have hN9 : 9 ≤ N := by
    by_contra hlt
    have hN8 : (N : ℝ) ≤ 8 := by exact_mod_cast (show N ≤ 8 by omega)
    have : (N : ℝ) * Real.log 2 ≤ 8 * 1 :=
      mul_le_mul hN8 hl1.le hl0.le (by norm_num)
    linarith
  obtain ⟨y, hg, hs, hp, -⟩ := primitive_part c x (by omega) hsum hpair
  have H := core_primitive h (by omega) (by omega) c hc y hs hp hg
  -- some entry of `y` has absolute value at least 2
  have hbig : ∃ i, 2 ≤ |y i| := by
    by_contra hno
    push Not at hno
    exact no_small c y hc (by omega) hs hp (fun i => by have := hno i; omega)
  obtain ⟨i, hi⟩ := hbig
  have hM : (2 : ℤ) ≤ ⨆ j, |y j| := hi.trans (Finite.le_ciSup_of_le i le_rfl)
  have hMR : (2 : ℝ) ≤ (((⨆ j, |y j|) : ℤ) : ℝ) := by exact_mod_cast hM
  have hlog : Real.log 2 ≤ Real.log (((⨆ j, |y j|) : ℤ) : ℝ) :=
    Real.log_le_log (by norm_num) hMR
  have : (N : ℝ) * Real.log 2 ≤ (N : ℝ) * Real.log (((⨆ j, |y j|) : ℤ) : ℝ) :=
    mul_le_mul_of_nonneg_left hlog (Nat.cast_nonneg N)
  linarith

/-- **Finiteness for each admissible exponent.** For `N ≥ 7`, `N ≠ 8`, and any sign vector `c`,
there are only finitely many primitive integer solutions of `∑ c i * x i ^ N = 0` without a
cancelling pair. -/
theorem primitive_solutions_finite (h : FourTermEquation.Statement) {N : ℕ} (hN7 : 7 ≤ N)
    (hN8 : N ≠ 8) (c : Fin 4 → ℤ) (hc : IsSigns c) :
    {x : Fin 4 → ℤ | Finset.univ.gcd x = 1 ∧ (∑ i, c i * x i ^ N = 0) ∧
      ∀ i j, i ≠ j → c i * x i ^ N + c j * x j ^ N ≠ 0}.Finite := by
  generalize hA : (ack 13 30 : ℝ) = A
  refine (Set.Finite.pi (t := fun _ : Fin 4 => Set.Icc (-⌈Real.exp (A / N)⌉) ⌈Real.exp (A / N)⌉)
    (fun _ => Set.finite_Icc _ _)).subset ?_
  rintro x ⟨hg, hs, hp⟩
  have H := core_primitive h hN7 hN8 c hc x hs hp hg
  rw [hA] at H
  simp only [Set.mem_univ_pi, Set.mem_Icc]
  intro i
  have hNpos : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  have habs : |x i| ≤ ⌈Real.exp (A / N)⌉ := by
    rcases eq_or_ne (x i) 0 with h0 | h0
    · rw [h0, abs_zero]
      exact Int.ceil_nonneg (Real.exp_pos _).le
    · have h1 : (1 : ℤ) ≤ |x i| := Int.one_le_abs h0
      have hle : |x i| ≤ ⨆ j, |x j| := Finite.le_ciSup_of_le i le_rfl
      have hxR : (0 : ℝ) < ((|x i| : ℤ) : ℝ) := by exact_mod_cast (show (0 : ℤ) < |x i| by omega)
      have hleR : ((|x i| : ℤ) : ℝ) ≤ (((⨆ j, |x j|) : ℤ) : ℝ) := by exact_mod_cast hle
      have hlog : Real.log ((|x i| : ℤ) : ℝ) ≤ A / N := by
        rw [le_div_iff₀ hNpos]
        calc Real.log ((|x i| : ℤ) : ℝ) * N
            ≤ Real.log (((⨆ j, |x j|) : ℤ) : ℝ) * N :=
              mul_le_mul_of_nonneg_right (Real.log_le_log hxR hleR) hNpos.le
          _ = N * Real.log (((⨆ j, |x j|) : ℤ) : ℝ) := mul_comm _ _
          _ ≤ A := H
      have hexp : ((|x i| : ℤ) : ℝ) ≤ Real.exp (A / N) := by
        rw [← Real.log_le_iff_le_exp hxR]; exact hlog
      have := Int.le_ceil (Real.exp (A / N))
      exact_mod_cast hexp.trans this
  exact abs_le.mp habs

/-! ## The Lander–Parkin–Selfridge and Euler statements of formal-conjectures

The two definitions below repeat, word for word, the bodies of
`LanderParkinSelfridge.lander_parkin_selfridge` and
`EulerSumOfPowers.eulers_sum_of_powers_conjecture` from google-deepmind/formal-conjectures
(`FormalConjectures/Wikipedia/LanderParkinAndSelfridgeConjecture.lean` and
`FormalConjectures/Wikipedia/EulerSumOfPowers.lean`, commit `ebeedec`). -/

/-- Body of `LanderParkinSelfridge.lander_parkin_selfridge`, verbatim. -/
def LanderParkinSelfridgeStatement : Prop :=
    ∀ (k n m : ℕ) (x : Fin n → ℕ) (y : Fin m → ℕ),
      0 < n → 0 < m →
      (∀ i, 0 < x i) → (∀ j, 0 < y j) →
      (∀ i j, x i ≠ y j) →
      ∑ i, x i ^ k = ∑ j, y j ^ k →
      k ≤ n + m

/-- The case `(k, n, m)` of the Lander–Parkin–Selfridge statement. -/
def LPSInstance (k n m : ℕ) : Prop :=
  ∀ (x : Fin n → ℕ) (y : Fin m → ℕ),
      0 < n → 0 < m →
      (∀ i, 0 < x i) → (∀ j, 0 < y j) →
      (∀ i j, x i ≠ y j) →
      ∑ i, x i ^ k = ∑ j, y j ^ k →
      k ≤ n + m

example : LanderParkinSelfridgeStatement ↔ ∀ k n m, LPSInstance k n m := Iff.rfl

set_option linter.unusedVariables false in
/-- Statement of `EulerSumOfPowers.eulers_sum_of_powers_conjecture`, verbatim, as a proposition. -/
def EulerSumOfPowersStatement : Prop :=
  ∀ (n k b : ℕ) (hn : 1 < n) (hk : 5 < k) (a : Fin n → ℕ)
    (ha : ∀ i, a i > 0) (hsum : ∑ i, (a i) ^ k = b ^ k), k ≤ n

set_option linter.unusedVariables false in
/-- The case `(n, k)` of Euler's statement. -/
def EulerInstance (n k : ℕ) : Prop :=
  ∀ (b : ℕ) (hn : 1 < n) (hk : 5 < k) (a : Fin n → ℕ)
    (ha : ∀ i, a i > 0) (hsum : ∑ i, (a i) ^ k = b ^ k), k ≤ n

example : EulerSumOfPowersStatement ↔ ∀ n k, EulerInstance n k := Iff.rfl

/-- The non-cancellation hypothesis holds for positive entries when entries with opposite
signs are distinct. -/
lemma pair_of (c : Fin 4 → ℤ) (hc : IsSigns c) (v : Fin 4 → ℕ) (hv : ∀ i, 0 < v i)
    (hdist : ∀ i j, c i ≠ c j → v i ≠ v j) {N : ℕ} (hN : 0 < N) :
    ∀ i j, i ≠ j → c i * (fun i => (v i : ℤ)) i ^ N + c j * (fun i => (v i : ℤ)) j ^ N ≠ 0 := by
  intro i j _
  simp only
  have hpi : (0 : ℤ) < (v i : ℤ) ^ N := pow_pos (by exact_mod_cast hv i) N
  have hpj : (0 : ℤ) < (v j : ℤ) ^ N := pow_pos (by exact_mod_cast hv j) N
  by_cases hcij : c i = c j
  · rw [hcij, ← mul_add]
    rcases hc j with hj | hj <;> rw [hj] <;> intro H <;> linarith
  · have hne : (v i : ℤ) ^ N ≠ (v j : ℤ) ^ N := by
      intro H
      apply hdist i j hcij
      exact Nat.pow_left_injective hN.ne' (by exact_mod_cast H)
    rcases hc i with hi | hi <;> rcases hc j with hj | hj
    · exact absurd (hi.trans hj.symm) hcij
    · rw [hi, hj]; intro H; apply hne; linarith
    · rw [hi, hj]; intro H; apply hne; linarith
    · exact absurd (hi.trans hj.symm) hcij

lemma pos_of_large {k : ℕ} (hk : (ack 13 30 : ℝ) < k * Real.log 2) : 0 < k := by
  rcases Nat.eq_zero_or_pos k with h0 | h0
  · rw [h0, Nat.cast_zero, zero_mul] at hk
    exact absurd hk (not_lt.mpr (Nat.cast_nonneg _))
  · exact h0

/-- **Lander–Parkin–Selfridge for four terms and large exponents.** Under Alpöge's
`FourTermEquation` statement, the formal-conjectures LPS statement holds for every `(k, n, m)` with
`n + m = 4` and `k · log 2 > ack 13 30`. (Its conclusion `k ≤ 4` then fails, so this says there
are no solutions at all.) -/
theorem lps_four_terms_of_alpoge (h : FourTermEquation.Statement) {k n m : ℕ} (hnm : n + m = 4)
    (hk : (ack 13 30 : ℝ) < k * Real.log 2) : LPSInstance k n m := by
  intro x y hn hm hx hy hxy hsum
  exfalso
  have hk0 := pos_of_large hk
  have hsumZ : ((∑ i, x i ^ k : ℕ) : ℤ) = ((∑ j, y j ^ k : ℕ) : ℤ) := congrArg _ hsum
  push_cast at hsumZ
  obtain ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ :
      (n = 1 ∧ m = 3) ∨ (n = 2 ∧ m = 2) ∨ (n = 3 ∧ m = 1) := by omega
  · -- `x₀^k = y₀^k + y₁^k + y₂^k`
    let v : Fin 4 → ℕ := ![x 0, y 0, y 1, y 2]
    let c : Fin 4 → ℤ := ![1, -1, -1, -1]
    have hc : IsSigns c := by intro i; fin_cases i <;> simp [c]
    have hv : ∀ i, 0 < v i := by intro i; fin_cases i <;> simp [v, hx, hy]
    have hdist : ∀ i j, c i ≠ c j → v i ≠ v j := by
      intro i j hij
      fin_cases i <;> fin_cases j <;> simp [c, v] at hij ⊢
      all_goals first | exact hxy _ _ | exact (hxy _ _).symm
    refine no_solution_large h hk c hc (fun i => (v i : ℤ)) ?_ (pair_of c hc v hv hdist hk0)
    simp only [Fin.sum_univ_four, Fin.sum_univ_one, Fin.sum_univ_three] at hsumZ ⊢
    simp only [c, v, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.cons_val_three, Matrix.vecHead, Matrix.vecTail,
      Function.comp_apply, Fin.succ_zero_eq_one, Fin.succ_one_eq_two]
    norm_num
    linarith
  · -- `x₀^k + x₁^k = y₀^k + y₁^k`
    let v : Fin 4 → ℕ := ![x 0, x 1, y 0, y 1]
    let c : Fin 4 → ℤ := ![1, 1, -1, -1]
    have hc : IsSigns c := by intro i; fin_cases i <;> simp [c]
    have hv : ∀ i, 0 < v i := by intro i; fin_cases i <;> simp [v, hx, hy]
    have hdist : ∀ i j, c i ≠ c j → v i ≠ v j := by
      intro i j hij
      fin_cases i <;> fin_cases j <;> simp [c, v] at hij ⊢
      all_goals first | exact hxy _ _ | exact (hxy _ _).symm
    refine no_solution_large h hk c hc (fun i => (v i : ℤ)) ?_ (pair_of c hc v hv hdist hk0)
    simp only [Fin.sum_univ_four, Fin.sum_univ_two] at hsumZ ⊢
    simp only [c, v, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.cons_val_three, Matrix.vecHead, Matrix.vecTail,
      Function.comp_apply, Fin.succ_zero_eq_one, Fin.succ_one_eq_two]
    norm_num
    linarith
  · -- `x₀^k + x₁^k + x₂^k = y₀^k`
    let v : Fin 4 → ℕ := ![x 0, x 1, x 2, y 0]
    let c : Fin 4 → ℤ := ![1, 1, 1, -1]
    have hc : IsSigns c := by intro i; fin_cases i <;> simp [c]
    have hv : ∀ i, 0 < v i := by intro i; fin_cases i <;> simp [v, hx, hy]
    have hdist : ∀ i j, c i ≠ c j → v i ≠ v j := by
      intro i j hij
      fin_cases i <;> fin_cases j <;> simp [c, v] at hij ⊢
      all_goals first | exact hxy _ _ | exact (hxy _ _).symm
    refine no_solution_large h hk c hc (fun i => (v i : ℤ)) ?_ (pair_of c hc v hv hdist hk0)
    simp only [Fin.sum_univ_four, Fin.sum_univ_one, Fin.sum_univ_three] at hsumZ ⊢
    simp only [c, v, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.cons_val_three, Matrix.vecHead, Matrix.vecTail,
      Function.comp_apply, Fin.succ_zero_eq_one, Fin.succ_one_eq_two]
    norm_num
    linarith

/-- **Euler's conjecture for three terms and large exponents.** Under Alpöge's `FourTermEquation`
statement, `a₁^k + a₂^k + a₃^k = b^k` has no solution in positive integers once
`k · log 2 > ack 13 30`; this is the case `n = 3` of the formal-conjectures statement. -/
theorem euler_three_of_alpoge (h : FourTermEquation.Statement) {k : ℕ}
    (hk : (ack 13 30 : ℝ) < k * Real.log 2) : EulerInstance 3 k := by
  intro b _ hk5 a ha hsum
  have hk0 : 0 < k := by omega
  have hlt : ∀ i, a i < b := by
    intro i
    have hne : (Finset.univ.erase i).Nonempty := by
      rw [← Finset.card_pos, Finset.card_erase_of_mem (Finset.mem_univ i)]
      simp
    have hpos' : 0 < ∑ j ∈ Finset.univ.erase i, a j ^ k :=
      Finset.sum_pos (fun j _ => pow_pos (ha j) k) hne
    have hsplit := Finset.add_sum_erase Finset.univ (fun j => a j ^ k) (Finset.mem_univ i)
    beta_reduce at hsplit
    have hpow : a i ^ k < b ^ k := by omega
    exact (pow_lt_pow_iff_left₀ (Nat.zero_le _) (Nat.zero_le _) hk0.ne').mp hpow
  have H := lps_four_terms_of_alpoge h (n := 3) (m := 1) (by norm_num) hk a ![b]
    (by norm_num) (by norm_num) ha
    (by intro j; fin_cases j; simpa using (Nat.zero_le _).trans_lt (hlt 0))
    (by intro i j; fin_cases j; simpa using (hlt i).ne)
    (by simpa [Fin.sum_univ_one] using hsum)
  omega

end FourTermFromAlpoge

#print axioms FourTermFromAlpoge.no_solution_large
#print axioms FourTermFromAlpoge.primitive_solutions_finite
#print axioms FourTermFromAlpoge.lps_four_terms_of_alpoge
#print axioms FourTermFromAlpoge.euler_three_of_alpoge

namespace FourTermUnconditional

open FourTermFromAlpoge

theorem statement : FourTermEquation.Statement := w532850.w765667

/-- Over `ℚ`, for `c ∈ {±1}⁴`, `N ≥ 7`, `N ≠ 8`: finitely many primitive solutions of
`∑ cᵢ xᵢ^N = 0` without a cancelling pair. -/
theorem primitive_solutions_finite {N : ℕ} (hN7 : 7 ≤ N) (hN8 : N ≠ 8) (c : Fin 4 → ℤ)
    (hc : IsSigns c) :
    {x : Fin 4 → ℤ | Finset.univ.gcd x = 1 ∧ (∑ i, c i * x i ^ N = 0) ∧
      ∀ i j, i ≠ j → c i * x i ^ N + c j * x j ^ N ≠ 0}.Finite :=
  FourTermFromAlpoge.primitive_solutions_finite statement hN7 hN8 c hc

theorem no_solution_large {N : ℕ} (hN : (ack 13 30 : ℝ) < N * Real.log 2)
    (c : Fin 4 → ℤ) (hc : IsSigns c) (x : Fin 4 → ℤ) (hsum : ∑ i, c i * x i ^ N = 0)
    (hpair : ∀ i j, i ≠ j → c i * x i ^ N + c j * x j ^ N ≠ 0) : False :=
  FourTermFromAlpoge.no_solution_large statement hN c hc x hsum hpair

theorem lps_four_terms {k n m : ℕ} (hnm : n + m = 4) (hk : (ack 13 30 : ℝ) < k * Real.log 2) :
    LPSInstance k n m :=
  lps_four_terms_of_alpoge statement hnm hk

theorem euler_three {k : ℕ} (hk : (ack 13 30 : ℝ) < k * Real.log 2) : EulerInstance 3 k :=
  euler_three_of_alpoge statement hk

end FourTermUnconditional

#print axioms FourTermUnconditional.primitive_solutions_finite
#print axioms FourTermUnconditional.no_solution_large
#print axioms FourTermUnconditional.lps_four_terms
#print axioms FourTermUnconditional.euler_three
