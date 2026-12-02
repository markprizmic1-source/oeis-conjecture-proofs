# Bala's divisibility conjectures for factorial ratios, settled by an exact digit automaton

## Results (all proved)
- **A211417**: 7a/(2n+1), a/(3n+1), a/(5n+1) and 42a/((2n+1)(3n+1)(5n+1)) are integers (all four).
- **A295431**: 385a/(n+1), 5a/(2n+1), a/(3n+1) and 770a/((n+1)(2n+1)(3n+1)) are integers (all four).
- **A211420**: 35a/(n+1), 3a/(2n+1) and 5a/(3n+1) are integers (all three).
- **A211419**: 5a/(n+1), a/(4n+1) and a/(6n−1) are integers (also proved by hand in A211419.md).

In every case the computed minimum margin is exactly 0, so Bala's constants cannot be made smaller.

## Method: `scripts/dec2026/landau_automaton.py` (exact)
Let R(n) = Π(a·n)!/Π(b·n)!. Landau's formula gives v_p(R(n)) = Σ_{i≥1} g(t_i), where t_i = frac(n/p^i) and g(t) = Σ⌊a·t⌋ − Σ⌊b·t⌋.

Reading the base-p digits d_i of n from the least significant end, t_{i+1} = (d_i + t_i)/p. The function g is constant on the cells [j/D, (j+1)/D), where D = lcm(a, b). The image of cell j under t ↦ (d + t)/p lies inside the single cell ⌊(dD + j)/p⌋. So the sequence of cells, and hence of g-values, is computed exactly by a finite automaton.

Divisibility p^i | αn + β is tracked by the integer c_i = (α·(n mod p^i) + β)/p^i, with the update c_{i+1} = (c_i + α·d_i)/p. Once this is not an integer, it is never an integer again.

The quantity v_p(C·R(n)) − Σ_j v_p(L_j(n)) is therefore a path weight in a finite graph. Every n corresponds to a finite digit string followed by zeros. The script computes the exact minimum over all n ≥ 0 by min-plus relaxation; there are no negative cycles, so it converges. A nonnegative minimum proves the claim for that prime.

**Which primes are checked.** The automaton is run for:
- every prime at which the local check in `landau_brackets.check` fails (finitely many);
- every prime dividing a pairwise resultant α_iβ_j − α_jβ_i, since only these can charge the same level twice.

For every other prime, each charged level already has g ≥ 1 and is charged by at most one factor. So the margin is ≥ 0 automatically.

Output (for each prime: (minimum margin, number of automaton states)):
```
A211419 [(1, 1)] 5 ({2: (0, 17), 5: (0, 15)}, [])
A211419 [(4, 1)] 1 ({}, [])
A211419 [(6, -1)] 1 ({}, [])
A295431 [(1, 1)] 385 ({2: (0, 17), 3: (0, 16), 5: (0, 15), 7: (0, 15), 11: (0, 15)}, [])
A295431 [(2, 1)] 5 ({3: (0, 15), 5: (0, 15)}, [])
A295431 [(3, 1)] 1 ({2: (0, 16)}, [])
A295431 [(1, 1), (2, 1), (3, 1)] 770 ({2: (0, 19), 3: (0, 18), 5: (0, 19), 7: (0, 17), 11: (0, 18)}, [])
A211417 [(2, 1)] 7 ({3: (0, 34), 5: (0, 33), 7: (0, 33)}, [])
A211417 [(3, 1)] 1 ({2: (0, 36), 5: (0, 34)}, [])
A211417 [(5, 1)] 1 ({2: (0, 37), 3: (0, 36)}, [])
A211417 [(2, 1), (3, 1), (5, 1)] 42 ({2: (0, 41), 3: (0, 38), 5: (0, 36), 7: (0, 39)}, [])
A211420 [(1, 1)] 35 ({2: (0, 30), 3: (0, 28), 5: (0, 27), 7: (0, 27)}, [])
A211420 [(2, 1)] 3 ({3: (0, 28)}, [])
A211420 [(3, 1)] 5 ({2: (0, 29), 5: (0, 28)}, [])
```

## Earlier, weaker prover (kept for reference)
### Landau-bracket prover with compensation levels (`scripts/dec2026/landau_prover.py`)
For R(n) = Π(a·n)!/Π(b·n)! with Σa = Σb, Landau's formula gives

  v_p(R(n)) = Σ_{i≥1} g(frac(n/p^i)),  where g(t) = Σ⌊a·t⌋ − Σ⌊b·t⌋.

For a linear factor L = αn + β, v_p(L(n)) is the number of levels i with p^i | L(n). We say level i is **charged** by L when p^i | L(n).

1. **Local check (`check`).** At a charged level, write m = n mod p^i; then t = m/p^i = (k − β/p^i)/α for some integer k.
   - For large p^i, g(t) equals a one-sided limit of g at k/α, and these values are checked symbolically. The check only uses k with k·u ≡ β mod α for some unit u, since p^i is a unit mod α.
   - All prime powers below the explicit bound where this limit becomes valid are checked one by one.
   - The output is a finite list of failing pairs (p^i, m) where g < 1.
2. **Deficiency.** For each prime p that fails, the script enumerates every residue r mod p^I, where p^I exceeds the largest failing p^i. It computes the worst total shortfall over the low levels.
   - Several L's can charge the same level only at primes dividing their pairwise resultants. In the cases above these primes (2 and 3) are all among the enumerated primes.
3. **Compensation (`min_hits`).** Let p^{i₀} be the least power of p exceeding n. For i ≥ i₀ we have t_i = s/p^{i−i₀}, where s = n/p^{i₀} lies in [1/p, 1).
   - Levels with t_i < τ = min_j 1/(α_j + β_j) satisfy p^i > L_j(n) for every j, so they are uncharged.
   - The script computes, exactly over rational breakpoints, the minimum over s of the number of such levels with g ≥ 1.
4. **Conclusion.** The constant C, the guaranteed extra levels from step 3, and the fact that g ≥ 0 everywhere (Landau) together cover the worst deficiency. So v_p(C·R(n)) ≥ Σ_j v_p(L_j(n)) for every n ≥ 1. The case n = 0 is trivial.

The output of `run_bala_factorial.py` is below. Each line gives, per prime: (worst deficiency, v_p(C), guaranteed extra levels, proved?).

```
A211417 [(2, 1)] 7 {3: (1, 0, 1, True), 5: (1, 0, 1, True), 7: (1, 1, 0, True)}
A211417 [(3, 1)] 1 {2: (2, 0, 2, True), 5: (1, 0, 1, True)}
A211417 [(5, 1)] 1 {2: (2, 0, 2, True), 3: (1, 0, 1, True)}
A211417 [(2, 1), (3, 1), (5, 1)] 42 {2: (3, 1, 2, True), 3: (2, 1, 1, True), 5: (1, 0, 1, True), 7: (1, 1, 0, True)}
A295431 [(2, 1)] 5 {3: (1, 0, 1, True), 5: (1, 1, 0, True)}
A295431 [(3, 1)] 1 {2: (1, 0, 1, True)}
A211420 [(2, 1)] 3 {3: (1, 1, 0, True)}
A211420 [(3, 1)] 5 {2: (1, 0, 1, True), 5: (1, 1, 0, True)}
```

**Check.** All of these statements also hold numerically for n < 400.
