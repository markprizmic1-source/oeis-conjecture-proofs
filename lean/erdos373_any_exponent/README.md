# Erdős Problem 373 from abc with any one fixed exponent (Lean 4)

`Erdos373Abc.finite_of_exponent` (`Erdos373Abc/AnyExponent.lean`): if `c ≤ K · rad(abc)^(1+ε)` holds for all coprime
`a + b = c` with **one** `ε ≥ 0` and **one** `K`, then `n! = a₁!⋯a_k!` with `n − 1 > a₁ ≥ ⋯ ≥ a_k ≥ 2` has only finitely many
solutions (`Erdos373.S.Finite`, the set of formal-conjectures). The exponent can be arbitrarily large.

- Paper: [`paper/factorials_weak_abc.pdf`](../../paper/factorials_weak_abc.pdf).
- `Bridge`, `Basic`, `Analysis` and `Main` are unchanged from
  [erdos373-lean](https://github.com/markprizmic1-source/erdos373-lean) (commit 9578942). `AnyExponent` is new.
- Lean and Mathlib v4.36.0. Build: `lake exe cache get && lake build`.
- `#print axioms` gives `propext`, `Classical.choice`, `Quot.sound`. No `sorry`. Not registered with Palomar.

Credit: finiteness under abc is due to F. Luca (2007). The averaging idea is from Luca, Saradha and Shorey (2014), whose
argument uses the exponent 7/4. The complete list of solutions was later proved by C. Xiao and by R. Banthia (December 2026).
The Lean code was written with Claude (Anthropic) and checked by the Lean kernel; no human expert has reviewed it.
