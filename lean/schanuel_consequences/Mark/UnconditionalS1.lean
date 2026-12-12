import Mark.Cor4
import OAI.NumberTheory.Transcendence.Exponential.EulerPi
import OAI.NumberTheory.Transcendence.Exponential.Powers

/-!
# formal-conjectures transcendence items closed by OpenAI's e–π results

Each theorem restates an open statement of google-deepmind/formal-conjectures
(`Wikipedia/Transcendental.lean`, `Wikipedia/Irrational.lean`) word for word and proves it from
OpenAI's Lean theorems in openai/math (commit 0a7d702, 12 Dec 2026):
`OAI.NumberTheory.Transcendence.Exponential.algebraicIndependent_e_add_pi_e_mul_pi` and
`OAI.NumberTheory.Transcendence.Exponential.transcendental_e_pow_e`.
-/

open Real

namespace UnconditionalS1

private theorem sumProd (i : Fin 2) :
    Transcendental ℚ ((![((exp 1 + π : ℝ) : ℂ), ((exp 1 * π : ℝ) : ℂ)] : Fin 2 → ℂ) i) :=
  (OAI.NumberTheory.Transcendence.Exponential.algebraicIndependent_e_add_pi_e_mul_pi.transcendental
    i).restrictScalars (algebraMap ℚ (algebraicClosure ℚ ℂ)).injective

namespace Transcendental

theorem exp_add_pi_transcendental : Transcendental ℚ (exp 1 + π) :=
  (transcendental_algebraMap_iff (algebraMap ℝ ℂ).injective).mp (by simpa using sumProd 0)

theorem exp_mul_pi_transcendental : Transcendental ℚ (exp 1 * π) :=
  (transcendental_algebraMap_iff (algebraMap ℝ ℂ).injective).mp (by simpa using sumProd 1)

end Transcendental

namespace Irrational
local notation "e" => exp 1

theorem irrational_e_plus_pi : Irrational (e + π) :=
  MarkSchanuel.irrational_of_transcendental Transcendental.exp_add_pi_transcendental

theorem irrational_e_times_pi : Irrational (e * π) :=
  MarkSchanuel.irrational_of_transcendental Transcendental.exp_mul_pi_transcendental

theorem irrational_e_to_e : Irrational (e ^ e) :=
  MarkSchanuel.irrational_of_transcendental
    OAI.NumberTheory.Transcendence.Exponential.transcendental_e_pow_e

end Irrational

end UnconditionalS1
