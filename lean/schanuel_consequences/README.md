# Consequences of Schanuel's conjecture, in Lean 4 (Mathlib only)

Mark Vladimir Prizmic, 13 December 2026.

`MarkSchanuel.SchanuelStatement` is Schanuel's conjecture, stated exactly as
`Schanuel.schanuel_conjecture` in google-deepmind/formal-conjectures and as
`OAI.NumberTheory.Transcendence.schanuel` in openai/math (commit 0a7d702, 12 Dec 2026).
Every theorem below takes it as a hypothesis `hS`; nothing else beyond Mathlib is used.
With OpenAI's theorem the hypothesis is discharged (see `Mark/Unconditional.lean` once added).

Core tool (`Mark/Core.lean`): if `z₁,…,zₙ` are ℚ-linearly independent and every `zᵢ` and
`exp zᵢ` is algebraic over `ℚ[T]`, then `|T| ≥ n` (`MarkSchanuel.le_encard`), proved via the
algebraic matroid of ℂ over ℚ.

| Result | Lean name | z used |
|---|---|---|
| log π transcendental | `transcendental_log_pi` | πi, log π |
| e^(π²) transcendental | `transcendental_exp_pi_sq` | πi, π² |
| π^π transcendental (not algebraic over ℚ(π, log π)) | `pi_pow_pi_strong`, `transcendental_pi_pow_pi` | πi, log π, π log π |
| π^√2 transcendental | `transcendental_pi_pow_sqrt_two` | πi, log π, √2 log π |
| sin e transcendental | `transcendental_sin_e` | 1, ei |
| e not algebraic over ℚ(π, log π) | `e_strong` | 1, πi, log π |
| π^e transcendental | `transcendental_pi_pow_e` | 1, πi, log π, e log π |
| π^(π^π) transcendental | `pi3_strong`, `transcendental_pi_pow_pi_pow_pi` | πi, log π, π log π, π^π log π |
| π^(π^(π^π)) transcendental, not an integer | `pi4_strong`, `pi_tower4_not_integer` | … , π^(π^π) log π |
| log log 2 transcendental | `transcendental_log_log_two` | log 2, log log 2 |
| e + π, eπ transcendental | `transcendental_e_add_pi`, `transcendental_e_mul_pi` | 1, πi |

Build: Lean v4.34.1, Mathlib d13f23b7 (`lake exe cache get && lake build`). No `sorry`, no axioms
beyond `propext`, `Classical.choice`, `Quot.sound`.

## Unconditional versions (OpenAI, openai/math commit 0a7d702)

`Mark/UnconditionalS1.lean` restates formal-conjectures' `Transcendental.exp_add_pi_transcendental`,
`Transcendental.exp_mul_pi_transcendental`, `Irrational.irrational_e_plus_pi`,
`Irrational.irrational_e_times_pi` and `Irrational.irrational_e_to_e` word for word and proves them
from OpenAI's `algebraicIndependent_e_add_pi_e_mul_pi` and `transcendental_e_pow_e`.
Checked 13 Dec 2026: OpenAI's import closure (≈860 modules, Mathlib only) compiled on Lean v4.34.1 /
Mathlib d13f23b7; `#print axioms` = `[propext, Classical.choice, Quot.sound]` for every theorem; a source
scan of the closure found no `sorry`, `axiom`, `native_decide`, `implemented_by` or `extern`.

To build it, copy the import closure of the OAI modules it imports from openai/math (`closure.py`
computes it from a sparse checkout) into the source directory next to `Mark/`.

## OEIS A114362, conjecture 1

`Mark/A114362.lean` (Mathlib only): if π and ζ(n) are algebraically independent over ℚ, then
ζ(2n)/ζ(n)² is irrational (`MarkA114362.key`). `Mark/UnconditionalA114362.lean` proves
formal-conjectures `OeisA114362.conjecture1` (statement copied character for character): for every odd
n > 1, Re(ζ(2n)/ζ(n)²) is irrational, from OpenAI's
`OAI.NumberTheory.Transcendence.MixedTate.Hoffman.algebraicIndependent_pi_oddZeta` (compiled here;
`#print axioms` = `[propext, Classical.choice, Quot.sound]`).
