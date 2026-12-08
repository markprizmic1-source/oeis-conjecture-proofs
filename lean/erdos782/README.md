# Erdős #782 — Lean check of the elementary reduction

`Erdos782.lean` proves `Erdos782.cube_dim_le`: every presentation `(a₀; b₁,…,b_d)` with
positive generators of a Hilbert cube contained in the squares has `d ≤ max (B+1) 2`, given

* `hB` — for `0 < a₁ < a₂`, at most `B` integers `x ≥ 0` make `(x²+a₁)(x²+a₂)(x²+a₁+a₂)` a square;
* `hFermat` — no four squares in arithmetic progression (Fermat; not in Mathlib).

Under Lang's conjecture, `hB` follows from Caporaso–Harris–Mazur (not formalized).
No `sorry`; `#print axioms Erdos782.cube_dim_le` gives `[propext, Classical.choice, Quot.sound]`.

Build: Lean `v4.33.1`, Mathlib rev `0df444a360eaa60ab8c11dca51a86af692955474`:

    lake exe cache get && lake env lean Erdos782.lean

Paper: `paper/erdos782_hilbert_cubes.pdf`.
