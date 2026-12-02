# Bala's divisibility conjectures for integral factorial ratios: an automatic Landau-bracket prover

## Results
- **A211417**, a(n) = (30n)!·n!/((15n)!(10n)!(6n)!): **all four conjectures proved**. These are: 7a(n)/(2n+1), a(n)/(3n+1) and a(n)/(5n+1) are integers, and so is 42a(n)/((2n+1)(3n+1)(5n+1)).
- **A295431**, a(n) = (12n)!·n!/((6n)!(4n)!(3n)!): 5a(n)/(2n+1) and a(n)/(3n+1) are integers. Proved.
- **A211420**, a(n) = (8n)!·n!/((4n)!(3n)!(2n)!): 3a(n)/(2n+1) and 5a(n)/(3n+1) are integers. Proved.
- **A211419**: see A211419.md (hand proof, including the case 5a(n)/(n+1)).
- **Still open** (the automatic bound is too weak): 385a(n)/(n+1) and the joint 770 statement for A295431, and 35a(n)/(n+1) for A211420.

## The prover (`scripts/dec2026/landau_prover.py`)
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
