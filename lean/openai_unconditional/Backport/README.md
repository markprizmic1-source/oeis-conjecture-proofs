# Backport of the prime number theorem (Mathlib v4.36.0 → Mathlib d13f23b7)

OpenAI's Lean library pins Mathlib `d13f23b7`, which does not yet contain `Nat.isEquivalent_primeCounting`
or `Nat.eventually_exists_prime_mem_Ioc_sub`. The Erdős #373 proof needs both. These files are copied from
Mathlib v4.36.0 (Apache-2.0, © the Mathlib contributors):

- `WeakPNT.lean`, `WienerIkehara.lean`: `Mathlib/NumberTheory/LSeries/{WeakPNT,WienerIkehara}.lean`, imports redirected.
- `CompactSupport.lean`: `Mathlib/Analysis/Distribution/SchwartzSpace/CompactSupport.lean`.
- `Chebyshev.lean`: only the lemmas of v4.36.0 `Mathlib/NumberTheory/Chebyshev.lean` that d13f23b7 lacks.
- `Extra.lean`: `integral_cexp_neg_mul_Ioi_neg_log` and `FourierTransform.fourier_sub` from v4.36.0.

Changes, all to proofs only (no statement changed): four tactic steps in `WienerIkehara.lean` (`fun_prop`, `grw`, `grind`)
were rewritten by hand, and `isLittleO_psi_sub_theta_id` uses `Asymptotics.isLittleO_iff_tendsto'`
in place of the newer `isLittleO_id_iff_tendsto`.
