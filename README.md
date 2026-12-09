# Erdős Problems 137, 364, 366 and 398 from the abc conjecture (Lean 4)

This repository proves, in Lean 4 with Mathlib, seven consequences of the abc conjecture for problems
recorded in [formal-conjectures](https://github.com/google-deepmind/formal-conjectures):

| Theorem (in `Challenge.lean` / `Solution.lean`) | Statement |
|---|---|
| `Erdos137.erdos_137.variants.finite_of_abc` | for every `k ≥ 3`, only finitely many `n` make `(n+1)(n+2)⋯(n+k)` powerful |
| `Erdos398.erdos_398.variants.finite_of_abc` | `n! + 1 = m²` (Brocard's problem) has only finitely many solutions |
| `Erdos398.erdos_398.variants.dabrowski_of_abc` | for every `A ≥ 1`, `n! + A = m²` has only finitely many solutions |
| `Erdos364.erdos_364.variants.finite_of_abc` | only finitely many `n` make `n`, `n + 1`, `n + 2` all powerful |
| `Erdos366.erdos_366.variants.finite_of_abc` | only finitely many `n > 0` are `2`-full with `n + 1` `3`-full |
| `Erdos366.erdos_366.variants.three_two_finite_of_abc` | only finitely many `n > 0` are `3`-full with `n + 1` `2`-full |
| `Erdos366.erdos_366.variants.weaker_finite_of_abc` | only finitely many `n > 0` are `3`-full with `n + 1` `3`-full |

In each theorem the hypothesis `habc` is the statement of formal-conjectures' `ABC.abc`, written out
(formal-conjectures commit `bac2f2e7484f4ad64ce293add671dfa4774ba5ac`); the sets are those of
`Erdos137.erdos_137`, `Erdos364.erdos_364`, `Erdos366.erdos_366` and `Erdos398.erdos_398`. The abc conjecture is **not** proved here; it is an
explicit hypothesis. The open problems themselves (whether any such product, triple or pair exists;
whether Brocard's equation has solutions other than `n = 4, 5, 7`) are not settled.

## How the proof goes

* `ErdosAbc/Bridge.lean`: from `ABC.abc` at a fixed `ε > 0`, the exceptional triples are finite, so
  with `K` one more than their largest `c`, every coprime `a + b = c` has `c ≤ K · rad(abc)^(1+ε)`.
* `ErdosAbc/Erdos935.lean`, `ErdosAbc/Erdos935All.lean`: Erdős Problem 935, part (i): the powerful
  part of `n(n+1)⋯(n+ℓ)` is below `n^(2+ε)` for large `n`. The abc inequality is applied to
  `A_ℓ(n) = B_ℓ(n) + (A_ℓ(n) − B_ℓ(n))`, where `A_ℓ` and `B_ℓ` are products of the shifted factors
  `X + i` (even and odd `i`, with binomial multiplicities) and `A_ℓ − B_ℓ` has low degree.
* `ErdosAbc/Erdos137.lean`: a powerful product of `k ≥ 3` consecutive integers starting at `m` is its
  own powerful part and is at least `m³`, which contradicts the bound `m^(2+1/2)` for large `m`.
* `ErdosAbc/Brocard.lean`: abc with `ε = 1/2` applied to `n! + A = m²`, with the radical of `n!` at
  most the primorial of `n`, hence at most `4^n`, gives `n! < K⁴ A⁶ 4096^n`, false for large `n`.
* `ErdosAbc/Powerful.lean`: for Erdős 364, abc with `ε = 1/6` applied to `1 + n(n+2) = (n+1)²`,
  with `rad(m)² ≤ m` for powerful `m`, gives `(n+1)² ≪ (n+2)^(7/4)`; for Erdős 366, abc with
  `ε = 1/12` applied to `n + 1 = n + 1`, with `rad(m)^k ≤ m` for `k`-full `m`, gives
  `n + 1 ≪ (n+1)^(65/72)`.
* `ErdosAbc/Main.lean`: combines the bridge with the proofs.

## Build

```
lake exe cache get
lake build
```

Lean `v4.36.0`, Mathlib `v4.36.0`. `#print axioms` for each of the seven theorems gives
`[propext, Classical.choice, Quot.sound]`.

## History

The proofs were first written in Lean v4.33.1 with L. Alpöge's announced explicit abc inequality as
the hypothesis (`lean/erdos935`, `lean/brocard` in
[markprizmic1-source/oeis-conjecture-proofs](https://github.com/markprizmic1-source/oeis-conjecture-proofs)).
This version assumes only the abc conjecture as stated in formal-conjectures.

## License

MIT. See `LICENSE`.
