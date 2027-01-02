module

public import Erdos373Abc.Main

/-!
# Any fixed exponent suffices

`Erdos373.S` is finite as soon as `c ≤ K rad(abc)^(1+ε)` holds for one pair `ε ≥ 0`, `K`, however
large `ε` is. Same argument as in `Analysis.lean`, with `1/20` replaced by `1/d`, `d = ⌈10(1+ε)⌉`.
-/

@[expose] public section

open Finset Filter
open scoped Nat

namespace Erdos373Abc

open AbcConsequences

lemma small_case_gen {s d L ℓ κ A m lA lR la c2 c4 : ℝ} (hs : 1 ≤ s) (hd : 10 * s ≤ d)
    (hκ0 : 0 ≤ κ) (hL2 : κ + 2 * s * Real.exp (24 * s + 1) ≤ L) (hL3 : 4 * κ + 4 ≤ L)
    (hℓ0 : 0 < ℓ) (hcase : d * ℓ ≤ L) (hm : 2 ≤ m) (hA : 0 < A)
    (hc2 : c2 < 0.6932) (hc4 : 0 < c4) (hc4' : c4 < 1.3863)
    (hlA : Real.exp (24 * s + 1) < A → 24 * s + 1 < lA)
    (hF3 : A * lA - A ≤ m * L) (hF2 : L ≤ κ + s * (A * c4))
    (hF5a : (m - 1) * lR ≤ 2 * (m * ℓ + A * c4)) (hlR : 0 ≤ lR)
    (hF5b : la ≤ κ + s * (lR + ℓ)) (hlow : L - c2 ≤ la) : False := by
  have hL0 : 0 < L := by linarith
  have hs0 : 0 < s := by linarith
  have hsA : s * (A * c4) < s * (A * 2) :=
    mul_lt_mul_of_pos_left (mul_lt_mul_of_pos_left (by linarith) hA) hs0
  have hAexp : Real.exp (24 * s + 1) < A := by
    have : s * Real.exp (24 * s + 1) < s * A := by linarith
    exact lt_of_mul_lt_mul_left this hs0.le
  have hlA' := hlA hAexp
  have h35 : A * (24 * s + 1) ≤ A * lA := mul_le_mul_of_nonneg_left hlA'.le hA.le
  have hAm : 24 * (s * A) ≤ m * L := by linarith
  have hm0 : 0 < m := by linarith
  have hm2 : 0 ≤ (m - 2) * lR := mul_nonneg (by linarith) hlR
  have h1 : m * lR ≤ 4 * (m * ℓ) + 4 * (A * c4) := by linarith
  have h2 : m * (s * lR) ≤ m * (4 * (s * ℓ) + c4 * L / 6) := by
    have e1 := mul_le_mul_of_nonneg_left h1 hs0.le
    have e2 := mul_le_mul_of_nonneg_right hAm hc4.le
    linarith
  have h3 : s * lR ≤ 4 * (s * ℓ) + c4 * L / 6 := le_of_mul_le_mul_left h2 hm0
  have h4 : c4 * L ≤ 1.3863 * L := mul_le_mul_of_nonneg_right hc4'.le hL0.le
  have h5 : 10 * s * ℓ ≤ d * ℓ := mul_le_mul_of_nonneg_right hd hℓ0.le
  linarith

lemma A_le_gen {d L ℓ A m lA cd : ℝ} (hcase : L < d * ℓ) (hℓ0 : 0 < ℓ)
    (hcd : 1 < cd) (hA : 0 < A) (hm : 0 < m) (hF3 : A * lA - A ≤ m * L)
    (hlA : d * m < A → cd + ℓ < lA) : A ≤ d * m := by
  by_contra hcon
  push Not at hcon
  have hlA' := hlA hcon
  have h1 : 0 < A * (lA - 1 - ℓ) := mul_pos hA (by linarith)
  have h2 : d * m * ℓ < A * ℓ := mul_lt_mul_of_pos_right hcon hℓ0
  have h3 : m * L < m * (d * ℓ) := mul_lt_mul_of_pos_left hcase hm
  linarith

lemma large_case_gen {d L ℓ m la P : ℝ} (hd : 0 < d) (hcase : L < d * ℓ) (hℓ0 : 0 < ℓ)
    (hL0 : 0 < L) (hm : 0 < m) (hP : P ≤ 2 * d * m / ℓ) (hF4 : m * la ≤ m * ℓ + P * L) :
    la < ℓ + 2 * d ^ 2 := by
  have h1 : P * L ≤ 2 * d * m / ℓ * L := mul_le_mul_of_nonneg_right hP hL0.le
  have h2 : 2 * d * m / ℓ * L < 2 * d ^ 2 * m := by
    rw [div_mul_eq_mul_div, div_lt_iff₀ hℓ0]
    have : 2 * d * m * L < 2 * d * m * (d * ℓ) := mul_lt_mul_of_pos_left hcase (by positivity)
    linarith
  have : m * la < m * (ℓ + 2 * d ^ 2) := by linarith
  exact lt_of_mul_lt_mul_left this hm.le

/-- If large `n` admit no solution then `S` is finite (the bookkeeping of `finite_of_abc`). -/
theorem finite_of_eventually
    (hev : ∀ᶠ n : ℕ in atTop, ∀ a A : ℕ, ¬ Sol n a A) : Erdos373.S.Finite := by
  obtain ⟨N, hN⟩ := Filter.eventually_atTop.mp hev
  have hmem : ∀ n l, (n, l) ∈ Erdos373.S → n < N ∧ (∀ a ∈ l, a < N) ∧ l.length ≤ N ! := by
    intro n l h
    have hn : n < N := by
      by_contra hcon
      push Not at hcon
      obtain ⟨a, A, hsol⟩ := sol_of_mem h
      exact hN n hcon a A hsol
    simp only [Erdos373.S, Set.mem_ofPred_eq] at h
    obtain ⟨hfac, hsort, hhead, hgt⟩ := h
    refine ⟨hn, ?_, ?_⟩
    · intro a ha
      have : a ≤ l.headI := by
        cases l with
        | nil => simp at ha
        | cons b t =>
          simp only [List.headI_cons]
          rcases List.mem_cons.mp ha with rfl | ha
          · exact le_rfl
          · exact (List.pairwise_cons.mp hsort).1 a ha
      omega
    · have h1 := two_pow_length_le hgt
      rw [← hfac] at h1
      have h2 : l.length < 2 ^ l.length := Nat.lt_two_pow_self
      have h3 : n ! ≤ N ! := Nat.factorial_le hn.le
      omega
  refine Set.Finite.subset ((Set.finite_Iio N).prod
    ((List.finite_length_le (Fin N) (N !)).image (List.map Fin.val))) ?_
  rintro ⟨n, l⟩ h
  obtain ⟨hn, hl, hlen⟩ := hmem n l h
  refine ⟨hn, l.pmap (fun a ha => (⟨a, ha⟩ : Fin N)) hl, ?_, ?_⟩
  · simpa [List.length_pmap] using hlen
  · simp [List.map_pmap]

/-- **For large `n` there is no solution**, from the abc inequality with one exponent `1 + ε`. -/
theorem eventually_not_sol_of_exponent {ε : ℝ} (hε : 0 ≤ ε) {K : ℕ} (hK : 0 < K)
    (hab : NaturalInequalityAt ε (K : ℝ)) :
    ∀ᶠ n : ℕ in atTop, ∀ a A : ℕ, ¬ Sol n a A := by
  obtain ⟨X, hX1, hX⟩ := exists_primeCounting_le
  obtain ⟨s, hsdef⟩ : ∃ s : ℝ, s = 1 + ε := ⟨_, rfl⟩
  have hs1 : 1 ≤ s := by linarith
  obtain ⟨d, hdef⟩ : ∃ d : ℕ, d = ⌈10 * s⌉₊ := ⟨_, rfl⟩
  have hds : 10 * s ≤ (d : ℝ) := by rw [hdef]; exact Nat.le_ceil _
  have hd10 : (10 : ℝ) ≤ d := by linarith
  have hd0 : (0 : ℝ) < d := by linarith
  have hη : (0 : ℝ) < 1 / (1 + Real.exp (2 * (d : ℝ) ^ 2)) := by positivity
  have hpnt : ∀ᶠ n : ℕ in atTop, ∃ p : ℕ, p.Prime ∧
      (p : ℝ) ∈ Set.Ioc ((1 - 1 / (1 + Real.exp (2 * (d : ℝ) ^ 2))) * n) n :=
    tendsto_natCast_atTop_atTop.eventually (Nat.eventually_exists_prime_mem_Ioc_sub hη)
  have hK1 : (1 : ℝ) ≤ K := by exact_mod_cast hK
  have hκ0 : 0 ≤ Real.log K := Real.log_nonneg hK1
  have hlogev : ∀ᶠ n : ℕ in atTop,
      max (d * Real.log X) (max (Real.log K + 2 * s * Real.exp (24 * s + 1)) (4 * Real.log K + 4)) ≤
        Real.log n :=
    (Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop).eventually_ge_atTop _
  filter_upwards [hpnt, hlogev] with n hpn hL a A hsol
  have hn2 := hsol.two_le
  have hlt := hsol.lt_two_mul
  have hA2 := hsol.two_le_A
  have hL1 : d * Real.log X ≤ Real.log n := (le_max_left _ _).trans hL
  have hL2 : Real.log K + 2 * s * Real.exp (24 * s + 1) ≤ Real.log n :=
    ((le_max_left _ _).trans (le_max_right _ _)).trans hL
  have hL3 : 4 * Real.log K + 4 ≤ Real.log n :=
    ((le_max_right _ _).trans (le_max_right _ _)).trans hL
  clear hL
  have hnR : (0 : ℝ) < n := by exact_mod_cast (by omega : 0 < n)
  have hAR : (2 : ℝ) ≤ (A : ℝ) := by exact_mod_cast hA2
  -- the facts of `Basic.lean`, with `m = n - a`
  have hfact := hsol.factorial_le
  have hpow := hsol.pow_le
  have habc1 := hsol.abc_first (ε := ε) (K := K) hε (by positivity) hab
  obtain ⟨R, hR1, hRpow, hRabc⟩ :=
    hsol.abc_second (ε := ε) (K := K) hε (by positivity) hab
  have hpa : ∀ p : ℕ, p.Prime → p ≤ n → p ≤ a := by
    intro p hp hpn
    by_contra hcon
    push Not at hcon
    exact hsol.not_prime (mem_Ioc.mpr ⟨hcon, hpn⟩) hp
  have hnam : (n : ℝ) = a + ((n - a : ℕ) : ℝ) := by
    rw [Nat.cast_sub hsol.a_le]; ring
  have hlow' : n ≤ 2 * (a + 1) := by omega
  obtain ⟨m, hm⟩ : ∃ m, m = n - a := ⟨_, rfl⟩
  rw [← hm] at hfact hpow hRpow hRabc hnam
  have hm2 : 2 ≤ m := by omega
  clear hsol hm hlt
  have hmR : (2 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm2
  have hm0 : (0 : ℝ) < m := by linarith
  have hℓ0 : 0 < Real.log (m : ℝ) := Real.log_pos (by linarith)
  have hL0 : 0 < Real.log (n : ℝ) := by linarith
  have hlog2 : Real.log 2 < 0.6932 := by have := Real.log_two_lt_d9; norm_num at this ⊢; linarith
  have hlog4 : Real.log 4 < 1.3863 := by
    have : Real.log 4 = 2 * Real.log 2 := by
      rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]; norm_num
    have := Real.log_two_lt_d9
    norm_num at this
    linarith
  have hlog4pos : 0 < Real.log 4 := Real.log_pos (by norm_num)
  -- `A log A - A ≤ m L`, from `A! ≤ n^m` and `A^A / A! ≤ e^A`
  have hF3 : (A : ℝ) * Real.log A - A ≤ m * Real.log n := by
    have h1 : ((A ! : ℕ) : ℝ) ≤ (n : ℝ) ^ m := by exact_mod_cast hfact
    have h2 : (A : ℝ) ^ A / (A ! : ℝ) ≤ Real.exp A :=
      Real.pow_div_factorial_le_exp (A : ℝ) (by positivity) A
    have hfpos : (0 : ℝ) < (A ! : ℝ) := by exact_mod_cast Nat.factorial_pos A
    have h3 : (A : ℝ) ^ A ≤ Real.exp A * (A ! : ℝ) := by
      rw [div_le_iff₀ hfpos] at h2; exact h2
    have h4 := Real.log_le_log (by positivity) h3
    rw [Real.log_mul (Real.exp_pos _).ne' hfpos.ne', Real.log_exp, Real.log_pow] at h4
    have h5 := Real.log_le_log hfpos h1
    rw [Real.log_pow] at h5
    linarith
  -- abc on `(n - 1) + 1 = n`
  have hF2 : Real.log n ≤ Real.log K + s * (A * Real.log 4) := by
    have hpos : (0 : ℝ) < ((4 : ℝ) ^ A) ^ (1 + ε) := by positivity
    have h' := Real.log_le_log hnR habc1
    rw [Real.log_mul (by positivity) hpos.ne', Real.log_rpow (by positivity), Real.log_pow, ← hsdef] at h'
    linarith
  -- `m log(a+1) ≤ m ℓ + π(A) L`
  have hF4 : (m : ℝ) * Real.log ((a : ℝ) + 1) ≤
      m * Real.log m + (Nat.primeCounting A : ℝ) * Real.log n := by
    have h' : ((a : ℝ) + 1) ^ m ≤ (m : ℝ) ^ m * (n : ℝ) ^ (Nat.primeCounting A) := by
      exact_mod_cast hpow
    have h'' := Real.log_le_log (by positivity) h'
    rw [Real.log_pow, Real.log_mul (by positivity) (by positivity), Real.log_pow,
      Real.log_pow] at h''
    exact h''
  -- abc inside the block
  have hRR : (1 : ℝ) ≤ R := by exact_mod_cast hR1
  have hlR : 0 ≤ Real.log R := Real.log_nonneg hRR
  have hF5a : ((m : ℝ) - 1) * Real.log R ≤ 2 * (m * Real.log m + A * Real.log 4) := by
    have h1 : R ^ (m - 1) ≤ (m ^ m * 4 ^ A) ^ 2 :=
      hRpow.trans (Nat.pow_le_pow_left
        (Nat.mul_le_mul (Nat.factorial_le_pow m) (primorial_le_four_pow A)) 2)
    have h2 : (R : ℝ) ^ (m - 1) ≤ ((m : ℝ) ^ m * 4 ^ A) ^ 2 := by exact_mod_cast h1
    have h3 := Real.log_le_log (by positivity) h2
    rw [Real.log_pow, Real.log_pow, Real.log_mul (by positivity) (by positivity), Real.log_pow,
      Real.log_pow] at h3
    have hcast : ((m - 1 : ℕ) : ℝ) = (m : ℝ) - 1 := by
      rw [Nat.cast_sub (by omega)]; simp
    rw [hcast] at h3
    push_cast at h3
    linarith
  have hF5b : Real.log ((a : ℝ) + 1) ≤ Real.log K + s * (Real.log R + Real.log m) := by
    have hpos : (0 : ℝ) < ((R : ℝ) * (m : ℝ)) ^ (1 + ε) := by positivity
    have h := Real.log_le_log (by positivity) hRabc
    push_cast at h
    rw [Real.log_mul (by positivity) hpos.ne', Real.log_rpow (by positivity),
      Real.log_mul (by positivity) (by positivity), ← hsdef] at h
    linarith
  -- no prime in `(a, n]`, prime number theorem
  obtain ⟨p, hp, hp1, hp2⟩ := hpn
  have hF6 : (1 - 1 / (1 + Real.exp (2 * (d : ℝ) ^ 2))) * (n : ℝ) < a :=
    hp1.trans_le (by exact_mod_cast hpa p hp (by exact_mod_cast hp2))
  by_cases hcase : d * Real.log m ≤ Real.log n
  · -- `m ≤ n^(1/20)`
    have hlow : Real.log n - Real.log 2 ≤ Real.log ((a : ℝ) + 1) := by
      have h1 : (n : ℝ) / 2 ≤ (a : ℝ) + 1 := by
        have : (n : ℝ) ≤ 2 * ((a : ℝ) + 1) := by exact_mod_cast hlow'
        linarith
      have h2 := Real.log_le_log (by positivity) h1
      rw [Real.log_div hnR.ne' (by norm_num)] at h2
      linarith
    exact small_case_gen hs1 hds hκ0 hL2 hL3 hℓ0 hcase hmR (by linarith) hlog2 hlog4pos hlog4
      (fun h => (Real.lt_log_iff_exp_lt (by positivity)).mpr h) hF3 hF2 hF5a hlR hF5b hlow
  · -- `m > n^(1/20)`
    push Not at hcase
    have hmX : X < (m : ℝ) := by
      have : Real.log X < Real.log m := lt_of_mul_lt_mul_left (hL1.trans_lt hcase) hd0.le
      exact (Real.log_lt_log_iff (by linarith) (by linarith)).mp this
    have hlog20 : 1 < Real.log d := by
      rw [Real.lt_log_iff_exp_lt hd0]
      have := Real.exp_one_lt_d9
      norm_num at this
      linarith
    have hA20 : (A : ℝ) ≤ d * m := A_le_gen hcase hℓ0 hlog20 (by linarith) hm0 hF3 (by
      intro h
      rw [← Real.log_mul hd0.ne' (by positivity)]
      exact Real.log_lt_log (by positivity) h)
    have hA20' : A ≤ d * m := by exact_mod_cast hA20
    have hpiA : (Nat.primeCounting A : ℝ) ≤ 2 * d * m / Real.log m := by
      have h1 : Nat.primeCounting A ≤ Nat.primeCounting (d * m) :=
        Nat.monotone_primeCounting hA20'
      have h2 := hX (d * m) (by
        push_cast
        have := mul_le_mul_of_nonneg_right (by linarith : (1 : ℝ) ≤ d) hm0.le
        linarith)
      have hlog20m : Real.log m < Real.log ((d * m : ℕ) : ℝ) := by
        push_cast
        rw [Real.log_mul hd0.ne' (by positivity)]
        linarith
      have h3 : 2 * ((d * m : ℕ) : ℝ) / Real.log ((d * m : ℕ) : ℝ) ≤ 2 * d * m / Real.log m := by
        have hpos : (0 : ℝ) < Real.log ((d * m : ℕ) : ℝ) := hℓ0.trans hlog20m
        rw [div_le_div_iff₀ hpos hℓ0]
        push_cast
        have h40 : (0 : ℝ) ≤ 2 * d * m := by positivity
        have := mul_le_mul_of_nonneg_left hlog20m.le h40
        push_cast at this
        linarith
      calc (Nat.primeCounting A : ℝ) ≤ Nat.primeCounting (d * m) := by exact_mod_cast h1
        _ ≤ _ := h2
        _ ≤ _ := h3
    have h800 := large_case_gen hd0 hcase hℓ0 hL0 hm0 hpiA hF4
    have hexp : (a : ℝ) + 1 < m * Real.exp (2 * (d : ℝ) ^ 2) := by
      have := Real.exp_lt_exp.mpr h800
      rw [Real.exp_log (by positivity), Real.exp_add, Real.exp_log (by positivity)] at this
      exact this
    have he : 0 < Real.exp (2 * (d : ℝ) ^ 2) := Real.exp_pos _
    have h1e : (0 : ℝ) < 1 + Real.exp (2 * (d : ℝ) ^ 2) := by positivity
    have hkey : Real.exp (2 * (d : ℝ) ^ 2) * m < a := by
      rw [hnam] at hF6
      have e : (1 - 1 / (1 + Real.exp (2 * (d : ℝ) ^ 2))) = Real.exp (2 * (d : ℝ) ^ 2) / (1 + Real.exp (2 * (d : ℝ) ^ 2)) := by
        field_simp; ring
      rw [e, div_mul_eq_mul_div, div_lt_iff₀ h1e] at hF6
      linarith
    linarith

/-- **Erdős Problem 373 from abc with any one exponent.** -/
theorem finite_of_exponent {ε K : ℝ} (hε : 0 ≤ ε) (hab : NaturalInequalityAt ε K) :
    Erdos373.S.Finite := by
  have hab' : NaturalInequalityAt ε ((⌈K⌉₊ + 1 : ℕ) : ℝ) := by
    intro a b c ha hb hcop hsum
    refine (hab a b c ha hb hcop hsum).trans (mul_le_mul_of_nonneg_right ?_ (by positivity))
    push_cast
    linarith [Nat.le_ceil K]
  exact finite_of_eventually (eventually_not_sol_of_exponent hε (Nat.succ_pos _) hab')

end Erdos373Abc


