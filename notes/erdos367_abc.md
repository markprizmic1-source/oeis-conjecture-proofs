# Erdős Problem #367 under abc: formal proof of part (i) for k ≤ 3

Mark Vladimir Prizmic, 8 Dec 2026. **Conditional on abc** (Levent Alpöge announced a proof on 7 Dec 2026; only the statements are released so far).

## The problem

Let B₂(m) be the 2-full part of m.

- **Part (i):** is ∏_{n≤m<n+k} B₂(m) ≪ n^(2+o(1)) for every fixed k ≥ 1?
- **Part (ii):** or even ≪_k n²? This is false for k ≥ 3 (van Doorn, 20 Nov 2025, verified by Tao, formalized by Alexeev).

## What is known, and what is new here

- **Due to S. Hughes** (#367 forum thread, 10 June 2026; we found the same argument independently through #935): under abc, part (i) holds for every k. The proof is the Granville–Langevin radical bound applied to ∏(x+i). See [`paper/erdos935_abc.pdf`](../paper/erdos935_abc.pdf) for the full argument.
- **New here:** a machine-checked proof of part (i) for k ≤ 3 from Alpöge's exact Lean statement of abc. The conclusion is `erdos_367.parts.i` from google-deepmind/formal-conjectures, restricted to k ≤ 3, with its `o(1)` error term.

## The formal proof

[`lean/erdos935/Erdos367Abc.lean`](../lean/erdos935/Erdos367Abc.lean), theorem `Erdos367Abc.erdos_367_parts_i_of_abc_le_three`.

1. `B_mul_le`: B_r(a)·B_r(b) ≤ B_r(ab) for a, b ≠ 0, so ∏ B₂(m) ≤ B₂(∏ m).
2. For k ≤ 3, ∏_{[n,n+k)} B₂ ≤ ∏_{[n,n+K)} B₂ ≤ B₂(n⋯(n+K−1)) with K = max(k, 2).
3. Erdős #935(i) for ℓ = K − 1 ∈ {1, 2}, proved from abc in `Erdos935.lean`, gives B₂(⋯) < n^(2+ε) eventually.
4. `littleO_form` converts "for every ε, eventually < n^(2+ε)" into the `∃ e = o(1)` form used by formal-conjectures, with e(n) = max(0, log P(n)/log n − 2).

There is no `sorry`. `#print axioms` gives `[propext, Classical.choice, Quot.sound]`. Toolchain: Lean 4.33.1, Mathlib `0df444a`.

k ≤ 2 holds unconditionally (B₂(m) ≤ m). k = 3 is the first case that needs abc. k ≥ 4 needs a formal proof of Langevin's radical bound.
