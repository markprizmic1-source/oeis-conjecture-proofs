# Erdős Problem 291: Wu–Yan's hypothesis, now with a Lean proof that rests on OpenAI's claimed theorem

Mark Vladimir Prizmic, 13 December 2026.

## Background

Let a_n / L_n = 1 + 1/2 + ⋯ + 1/n, where L_n = lcm(1, …, n). Erdős Problem 291 asks whether both gcd(a_n, L_n) = 1 and gcd(a_n, L_n) > 1 happen for infinitely many n.

B.-L. Wu and X.-H. Yan, *On the denominators of harmonic numbers. IV*, C. R. Math. Acad. Sci. Paris 360 (2022) 53–57, doi:10.5802/crmath.282, prove the following. If the numbers 1/log p, for p prime, are linearly independent over ℚ, then the set of n with gcd(a_n, L_n) > 1 has upper density 1. They note that the hypothesis follows from Schanuel's conjecture.

Formal Conjectures states their theorem as `erdos_291.variants.wu_yan`, with that hypothesis as `h_indep` ([`ErdosProblems/291.lean`](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/291.lean)).

## The hypothesis from OpenAI's theorem

OpenAI's December 2026 release contains `OAI.NumberTheory.Transcendence.MixedTate.algebraicIndependent_pi_primeLogs`: π and the numbers log p, p prime, are algebraically independent over ℚ̄ ([openai/math `0a7d702`](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/NumericalPeriods.lean); preprint 11 Dec 2026, not yet refereed).

**Lemma.** If nonzero complex numbers x_i are algebraically independent over ℚ, then the numbers 1/x_i are linearly independent over ℚ.

**Proof.** Suppose ∑_{k∈S} g_k / x_k = 0. Multiply by ∏_{j∈S} x_j. This gives P(x) = 0, where P = ∑_{k∈S} g_k ∏_{j∈S∖{k}} X_j. By algebraic independence P = 0. The monomials ∏_{j∈S∖{k}} X_j are distinct for distinct k, so every g_k = 0. ∎

Applied to x_p = log p, which is nonzero since p > 1, the lemma gives exactly `h_indep`. So if OpenAI's theorem is correct, Wu–Yan's conclusion holds unconditionally: {n : gcd(a_n, L_n) > 1} has upper density 1.

## Lean

`Erdos291OAI.linearIndependent_inv_log_primes` proves Formal Conjectures' `h_indep` word for word:

```lean
LinearIndependent ℚ (fun p : {p : ℕ // p.Prime} ↦ 1 / Real.log (p : ℝ))
```

It is proved from OpenAI's theorem in [markprizmic1-source/openai-math-lean436](https://github.com/markprizmic1-source/openai-math-lean436), file `Erdos291OAI/Basic.lean`, on Lean/Mathlib v4.36.0. `#print axioms` gives `propext`, `Classical.choice`, `Quot.sound`.

Wu–Yan's own argument is not formalized: Formal Conjectures' `wu_yan` is still `sorry`. So the Lean statement here is the hypothesis, not the density result.

## Limits

- This settles neither question of Problem 291. Upper density 1 for gcd > 1 does not give the conjectured density 0 for gcd = 1, and it does not give infinitely many n with gcd = 1.
- It rests on OpenAI's unrefereed claim.
