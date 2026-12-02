# A122249: numerators of the Hankel transform of 1/(2n+1) are 4^A122247(n)

**Bonus item.** Rank 1053, outside the top 1000.

**Sequence.** A122249 lists the numerators of h_n = det[1/(2(i+j)+1)]_{0≤i,j≤n}.

**Conjecture (P. Barry, in the entry: "Conjecture - requires proof").** a(n) = 4^{A122247(n)}, where A122247(n) = Σ_{k=1..n} Σ_{j≥0} ⌊k/2^j⌋ = Σ_{k≤n} (2k − s₂(k)).

**Status.** **Proved.**

## Proof

**Step 1: Cauchy's determinant.** Apply it with x_i = y_i = 2i + 1/2:

h_n = Π_{0≤i<j≤n} 4(j−i)² / Π_{i,j=0}^{n} (2(i+j)+1) = 4^{C(n+1,2)}·sf(n)² / D_n,

where sf(n) = Π_{k≤n} k! (since Π_{i<j}(j−i) = sf(n)) and D_n is odd.

**Step 2: the power of 2.** D_n is odd, so the 2-part of the numerator is 4^{C(n+1,2)}·2^{2v₂(sf(n))}. Since v₂(sf(n)) = Σ_{k≤n} (k − s₂(k)), this equals 4^{A122247(n)}.

**Step 3: the odd part.** It remains to show that the odd part of sf(n)² divides D_n. Fix an odd prime power q.
- The pairs counted by D_n with q | 2(i+j)+1 are those with i + j ≡ (q−1)/2 (mod q).
- Write u = i + j − n and f(u) = (n + 1 − |u|)₊. There are f(u) pairs for each u, so the number of such pairs is Σ_{u≡a (mod q)} f(u) for a suitable residue a.
- On the other side, 2·Σ_{k≤n} ⌊k/q⌋ = 2Σ_{t≥1} (n + 1 − tq)₊ = Σ_{u≡0, u≠0} f(u).

Now compare the two sums. Each lattice point mq with m ≥ 1 is matched with a + (m−1)q, and each point −mq with a − mq; here 0 ≤ a < q. Both matched points are strictly closer to 0, and f decreases in |u|, so

Σ_{u≡a} f(u) ≥ Σ_{u≡0, u≠0} f(u).

Summing over q = p, p², … gives v_p(D_n) ≥ 2v_p(sf(n)) for every odd prime p. ∎

## Check

`scripts/top1000/check_a122249.py` checks the following:
- the determinant equals the Cauchy formula, and its numerator matches the entry's data, for n ≤ 10;
- the numerator is 4^{A122247(n)} for n < 120;
- the counting inequality for n < 80 and every odd q.

## Suggested OEIS edit

Replace "Conjecture - requires proof." by: "a(n) = 4^A122247(n) is true: by Cauchy's determinant, h_n = Prod_{i<j} 4(j-i)^2 / Prod_{i,j} (2(i+j)+1), and the odd part of the numerator cancels (see link)."
