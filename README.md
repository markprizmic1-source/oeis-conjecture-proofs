# The Lindelöf hypothesis for Dirichlet L-functions from GRH (Lean 4)

```lean
def DirichletLNonvanishingRightOfHalf : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    1 / 2 < s.re → (χ ≠ 1 ∨ s ≠ 1) → DirichletCharacter.LFunction χ s ≠ 0

theorem Lindelof.lindeloef_hypothesis_dirichletL_of_GRH (hGRH : DirichletLNonvanishingRightOfHalf)
    {N : ℕ} [NeZero N] (χ : DirichletCharacter ℂ N) :
    ∀ ε : ℝ, ε > 0 → ∃ C : ℝ, ∀ t : ℝ,
      ‖DirichletCharacter.LFunction χ (1 / 2 + t * Complex.I)‖ ≤ C * (1 + |t|) ^ ε

theorem Lindelof.lindeloef_hypothesis_of_GRH (hGRH : DirichletLNonvanishingRightOfHalf) :
    ∀ ε : ℝ, ε > 0 → ∃ C : ℝ, ∀ t : ℝ,
      ‖riemannZeta (1 / 2 + t * Complex.I)‖ ≤ C * (1 + |t|) ^ ε
```

`DirichletLNonvanishingRightOfHalf` is copied word for word from `src/Statements.lean` of
[leanprover-community/riemann-hypothesis](https://github.com/leanprover-community/riemann-hypothesis)
(commit `bb09755`). At that commit, `src/Main.lean` of the same repository proves it as
`theorem LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf` (L. Alpöge's proof,
released 20 Nov 2026; the repository's README records that Comparator checks it there). That proof is **not** imported here (it is a very
large library), so the theorems are stated with GRH as an explicit hypothesis. `DirichletCharacter`,
`DirichletCharacter.LFunction` and `riemannZeta` are Mathlib's. The first theorem covers every
Dirichlet character, primitive or not, including the trivial one; the second is the character mod 1,
i.e. the Lindelöf hypothesis for `ζ` (Problem 7 of the AIM list *AI and Number Theory*, with `ε` typed
as a real number).

## The proof (Littlewood 1912; Titchmarsh §14.2)

| File | Content |
|---|---|
| `LindelofGRH/ThreeCircles.lean`, `Eta.lean`, `Crude.lean` | from [lindelof-rh-lean](https://github.com/markprizmic1-source/lindelof-rh-lean), unchanged: Hadamard's three circles theorem, the alternating zeta function, and the crude bound `‖ζ(s)‖ ≤ C (Im s + 5)` |
| `LindelofGRH/Littlewood.lean` | Littlewood's argument for an abstract `F` with the properties `Hyp F` (holomorphic on `Re s > 1/8, Im s > 1`; no zeros for `Re s > 1/2, Im s > 1`; `‖F‖ ≤ ∑ n^(-5/4)` for `Re s ≥ 5/4`; `‖F(2 + t i)‖ ≥ 2 - π²/6`; `‖F(s)‖ ≤ C (Im s + 5)` for `1/4 ≤ Re s ≤ 4`): Borel–Carathéodory for `log F` on discs around `2 + t i`, then three circles twice; gives `‖F(1/2 + t i)‖ ≤ C' (1 + t)^ε` for large `t` |
| `LindelofGRH/Dirichlet.lean` | for `χ ≠ 1`, `L(s, χ) = ∑ₖ ∑_{j<N} χ(kN+j+1)(kN+j+1)^(-s)` on `Re s > 0` (each block's character sum is `0`, so the blocks are `O(N² ‖s‖ k^(-1-Re s))`; identified with Mathlib's `LFunction` by the identity theorem), hence `‖L(s, χ)‖ ≤ N² K ‖s‖`; for `χ = 1`, `L(s, χ) = ∏_{p∣N}(1 - p^(-s)) ζ(s)`; the bounds at `Re s ≥ 5/4` and `Re s = 2` from the Dirichlet series; `Hyp` for `L(·, χ)` and for `s ↦ conj L(conj s, χ)` under GRH |
| `LindelofGRH/Main.lean` | `t ≥ T` from `L(·, χ)`, `t ≤ -T` from `conj L(conj ·, χ)`, `|t| ≤ T` by compactness |

## Build

```
lake exe cache get
lake build
```

Lean `v4.36.0`, Mathlib `v4.36.0`. `#print axioms` for both theorems gives
`[propext, Classical.choice, Quot.sound]`.

## Authorship

Mark Vladimir Prizmic (maintainer). The Lean code was written by an AI agent (Claude Opus 5.5) and
checked by the Lean kernel; there was no line-by-line human review.

## License

MIT. See `LICENSE`.
