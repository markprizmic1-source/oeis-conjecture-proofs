# Integrality of Bala's fractional-factorial ratios: a Landau criterion with a pairing condition

Mark V. Prizmic, December 2026.

## Summary

Peter Bala conjectured that for many integral factorial ratios u(n), the values u(n/d) (d = 2, 3, 4) are integers. Fractional factorials are defined by x! := Γ(x+1).

We prove a general criterion (Theorem A + Lemma B + Landau) and use it to settle **all 24 such conjectures** in the OEIS (table below). One of them, A364175 = A295445(n/3), was proved earlier by D. Radcliffe (Jul 2026, linked on A364175), using a local floor inequality for that single case. Our Theorem A generalizes his idea to every member of the family at once.

As a by-product we also prove Bala's 2023 conjecture on **A324478**: C(r)·(4n)!/(n!(n+r)!³) is an integer for all n ≥ 0, with C(r) = (4r)!/(8·r!) for r ≥ 1.

## 1. Setup

Let c_1, …, c_k be positive rationals with signs ε_i ∈ {+1, −1}. Put

  u(n) = ∏_i Γ(c_i n + 1)^{ε_i},  with Σ_i ε_i c_i = 0 (balanced).

- Let D be the lcm of the denominators of the c_i, so D·c_i ∈ ℤ.
- Define the **Landau function** L(v) = Σ_i ε_i ⌊c_i v⌋ for v ∈ ℝ. L is right-continuous and has period D, since Σ ε_i c_i D = 0 and each c_i D is an integer.

**Pairing condition (P):** for every integer n, the multiset of nonzero fractional parts {c_i n} over ε_i = +1 equals the multiset over ε_i = −1.

(P) depends only on n mod D. It is what makes every Γ at a non-integer argument cancel against a partner with the same fractional part. In particular (P) gives L(n) = Σ ε_i c_i n − Σ ε_i {c_i n} = 0 for all n ∈ ℤ.

**Lemma 0.** Assume (P). Write x_i = c_i n, K_i = ⌊x_i⌋ and f_i = {x_i}. Then

  u(n) = ∏_i ( ∏_{j=1}^{K_i} (j + f_i) )^{ε_i} ∈ ℚ_{>0}.

*Proof.* Γ(K + f + 1) = Γ(f + 1)·∏_{j=1}^{K}(j + f). By (P), the factors Γ(f_i + 1) with f_i ≠ 0 cancel in top/bottom pairs, and Γ(1) = 1. ∎

## 2. Primes not dividing D

**Theorem A.** Assume (P) and L(v) ≥ 0 for all real v. Then v_p(u(n)) ≥ 0 for every n ≥ 0 and every prime p ∤ D.

More precisely, for each e ≥ 1 put q = p^e and choose μ_q ∈ ℤ with qμ_q ≡ n (mod D). Then

  v_p(u(n)) = Σ_{e≥1} L(n/q − μ_q).

*Proof.*

1. Since p ∤ D, every f_i ∈ (1/D)ℤ lies in ℤ_(p). By Lemma 0, v_p(u(n)) = Σ_{e≥1} S_e, where S_e = Σ_i ε_i N_i and N_i = #{1 ≤ j ≤ K_i : q | j + f_i in ℤ_(p)}.
2. The numbers j + f_i (0 ≤ j ≤ K_i) are exactly the elements of (f_i + ℤ) ∩ [0, x_i]. So N_i = M_i − δ_i, where M_i = #{y ∈ (f_i + ℤ) ∩ [0, x_i] : q | y} and δ_i = [q | f_i].
3. Now c_i n − c_i qμ_q = (Dc_i)(n − qμ_q)/D ∈ ℤ. Hence f_i + ℤ = c_i qμ_q + ℤ.
4. An element y = c_i qμ_q + t of this coset is divisible by q exactly when q | t. So the multiples of q in the coset are q(c_iμ_q + ℤ), and M_i = #{w ∈ c_iμ_q + ℤ : 0 ≤ w ≤ c_i n/q}.
5. For α ∈ ℝ and β ≥ 0, #{w ∈ α + ℤ : 0 ≤ w ≤ β} = ⌊β − α⌋ + ⌊α⌋ + 1. (The right side is ≥ 0 because ⌊β − α⌋ ≥ ⌊−α⌋.) Hence M_i = ⌊c_i(n/q − μ_q)⌋ + ⌊c_i μ_q⌋ + 1.
6. δ_i depends only on f_i. For f_i = 0 we have 1 − δ_i = 0, and the f_i ≠ 0 terms are balanced by (P). So Σ ε_i(1 − δ_i) = 0, and
   S_e = L(n/q − μ_q) + L(μ_q) = L(n/q − μ_q) ≥ 0,
   using L(μ_q) = 0 from (P). ∎

(The identity in Theorem A was also checked against brute-force valuations: 360 random cases, 0 mismatches.)

## 3. Primes dividing D

**Classical Landau (class n = Dm).** All arguments D c_i m are integers. For every prime p, v_p(u(Dm)) = Σ_{e≥1} L(Dm/p^e) ≥ 0.

**Lemma B.** Let D = p^k be a prime power and n = Dm + r with 1 ≤ r < D. Write K_i = A_i m + B_i, where A_i = Dc_i and B_i = ⌊c_i r⌋, and let f_i = {c_i r} = a_i/b_i in lowest terms.

If f_i ≠ 0 then p | b_i and p ∤ a_i, so v_p(j + f_i) = v_p(b_i j + a_i) − v_p(b_i) = −v_p(b_i). With Legendre's formula v_p(K!) = (K − s_p(K))/(p − 1) this gives

  v_p(u(n)) = λ m + μ − (1/(p−1))·Σ_{f_i=0} ε_i s_p(K_i),

where λ = Σ_{f_i=0} ε_i A_i/(p−1) − Σ_{f_i≠0} ε_i v_p(b_i)A_i, and μ is the same expression with B_i in place of A_i.

Use s_p(K) ≤ (p−1)(log₂K + 1) and drop the (nonnegative) bottom digit sums. This gives v_p ≥ g(m) := λm + μ − N₊(log₂(A_max m + B_max) + 1), where N₊ is the number of top terms with f_i = 0.

If λ > 0, then g is convex. Choose M₁ with g(M₁) > 0 and g′(M₁) > 0; then v_p ≥ 0 for all m ≥ M₁. For m ≤ M₁, v_p(u(n)) is computed exactly from the formula above.

## 4. Verification (verify.py, exact rational arithmetic)

For each conjecture the script checks:
- (P) for every r mod D;
- L(v) ≥ 0 at every breakpoint v ∈ (1/c_i)ℤ ∩ [0, D). This is exact, since L is a right-continuous step function with period D;
- λ > 0 and v_p ≥ 0 for m ≤ M₁ in every class r ≠ 0, for the unique p | D.

All 24 pass, with min L = 0. Independent sanity checks:
- exact integrality for all n ≤ 400 (numcheck.py);
- exact factorisation check for 40 random n in [400, 2000] per sequence (sample_check.py).

| Conjecture | u(n) (numerator / denominator) | D | Lemma B data (p | D) |
|---|---|---|---|
| A061164 a(n/2) | (10n)! · (n/2)! / (5n)! · (7n/2)! · (2n)! | 2 | r=1: λ=12 |
| A295433 a(n/2) (=A347856) | (6n)! · (n/2)! / (4n)! · (3n/2)! · (n)! | 2 | r=1: λ=4 |
| A295437 a(n/2) | (9n)! · (n/2)! / (9n/2)! · (3n)! · (2n)! | 2 | r=1: λ=16 |
| A295437 a(n/3) | (6n)! · (n/3)! / (3n)! · (2n)! · (4n/3)! | 3 | r=1: λ=9/2; r=2: λ=9/2 |
| A295445 a(n/3) (=A364175, Radcliffe) | (6n)! · (2n/3)! / (3n)! · (2n)! · (5n/3)! | 3 | r=1: λ=9/2; r=2: λ=9/2 |
| A295454 a(n/2) | (15n)! · (9n/2)! · (5n/2)! / (9n)! · (15n/2)! · (5n)! · (n/2)! | 2 | r=1: λ=4 |
| A295456 a(n/2) | (15n)! · (5n/2)! · (2n)! / (15n/2)! · (6n)! · (5n)! · (n)! | 2 | r=1: λ=20 |
| A295456 a(n/3) | (10n)! · (5n/3)! · (4n/3)! / (5n)! · (4n)! · (10n/3)! · (2n/3)! | 3 | r=1: λ=9/2; r=2: λ=9/2 |
| A295458 a(n/2) | (15n)! · (5n/2)! · (2n)! / (15n/2)! · (5n)! · (4n)! · (3n)! | 2 | r=1: λ=20 |
| A295458 a(n/3) | (10n)! · (5n/3)! · (4n/3)! / (5n)! · (10n/3)! · (8n/3)! · (2n)! | 3 | r=1: λ=27/2; r=2: λ=27/2 |
| A295460 a(n/2) | (15n)! · (3n/2)! · (n)! / (15n/2)! · (5n)! · (3n)! · (2n)! | 2 | r=1: λ=24 |
| A295460 a(n/4) | (15n/2)! · (3n/4)! · (n/2)! / (15n/4)! · (5n/2)! · (3n/2)! · (n)! | 4 | r=1: λ=4; r=2: λ=24; r=3: λ=4 |
| A295464 a(n/2) | (15n)! · (5n/2)! · (3n/2)! / (15n/2)! · (5n)! · (7n/2)! · (3n)! | 2 | r=1: λ=28 |
| A295465 a(n/2) | (15n)! · (5n/2)! · (3n/2)! / (15n/2)! · (6n)! · (5n)! · (n/2)! | 2 | r=1: λ=16 |
| A295468 a(n/2) | (15n)! · (5n/2)! · (3n/2)! · (n)! / (15n/2)! · (5n)! · (4n)! · (3n)! · (n/2)! | 2 | r=1: λ=16 |
| A295470 a(n/2) | (10n)! · (3n)! · (n/2)! / (6n)! · (5n)! · (3n/2)! · (n)! | 2 | r=1: λ=4 |
| A295471 a(n/2) | (10n)! · (n/2)! / (5n)! · (4n)! · (3n/2)! | 2 | r=1: λ=4 |
| A295475 a(n/2) | (10n)! · (3n/2)! / (5n)! · (9n/2)! · (2n)! | 2 | r=1: λ=12 |
| A295477 a(n/2) | (12n)! · (n/2)! / (6n)! · (4n)! · (5n/2)! | 2 | r=1: λ=8 |
| A295477 a(n/4) | (6n)! · (n/4)! / (3n)! · (2n)! · (5n/4)! | 4 | r=1: λ=12; r=2: λ=8; r=3: λ=12 |
| A295479 a(n/2) | (12n)! · (2n)! · (n/2)! / (6n)! · (4n)! · (7n/2)! · (n)! | 2 | r=1: λ=12 |
| A295481 a(n/2) | (12n)! · (2n)! · (3n/2)! / (6n)! · (9n/2)! · (4n)! · (n)! | 2 | r=1: λ=12 |
| A347855 | (4n)! · (n/3)! / (2n)! · (n)! · (4n/3)! | 3 | r=1: λ=9/2; r=2: λ=9/2 |
| A347857 | (6n)! · (3n/2)! / (3n)! · (2n)! · (5n/2)! | 2 | r=1: λ=4 |
**Theorem.** Each of the 24 sequences above is integral for all n ≥ 0. ∎ (Theorem A for p ∤ D; Landau for n ≡ 0 mod D; Lemma B for p | D with n ≢ 0 mod D. D is 2, 3 or 4, a prime power in every case.)

## 5. A324478: Bala's constant C(r)

**Claim.** For r ≥ 1 and n ≥ 0, ((4r)!/(8·r!))·(4n)!/(n!·(n+r)!³) is an integer.

Let q = p^e, X = n/q and Y = r/q. Then

  v_p(product) = Σ_e φ(X, Y) − v_p(8),  where φ(X, Y) = ⌊4Y⌋ − ⌊Y⌋ + ⌊4X⌋ − ⌊X⌋ − 3⌊X + Y⌋.

φ has period 1 in each variable, and for x, y ∈ [0, 1) it equals ⌊4x⌋ + ⌊4y⌋ − 3⌊x + y⌋. This is ≥ 0:
- if x + y < 1, both floors ⌊4x⌋, ⌊4y⌋ are ≥ 0 and the last term vanishes;
- otherwise ⌊4x⌋ + ⌊4y⌋ ≥ ⌊4x + 4y⌋ − 1 ≥ 3.

This settles every odd p.

**p = 2.** Write x_e = {n/2^e} and y_e = {r/2^e}. Then ⌊4x_e⌋ = 2n_{e−1} + n_{e−2} (binary digits) and ⌊x_e + y_e⌋ is the carry out of bit e−1 in (n mod 2^e) + (r mod 2^e). So Σ_e φ_e is the weight of a path in a finite automaton with states (n_{e−2}, r_{e−2}, carry, "r ≠ 0 seen") and nonnegative edge weights.

Dijkstra (a324478_C.py) gives minimum total weight exactly 3 over all n ≥ 0, r ≥ 1. Hence v_2 ≥ 3 − 3 = 0. ∎

The bound is attained, and C(r) equals the lcm of the denominators of (4n)!/(n!(n+r)!³) for n < 300 and r ≤ 8. So Bala's constant appears to be optimal; this was checked numerically, not proved.

## 6. Priority and novelty

- **OEIS pages.** A061164, A295433, A347856, A295437, A295456 and A347855 have no proof links. Their only %H links are Bober 2009 and Rodriguez-Villegas 2007, which concern the integer case u(n). A364175 has Radcliffe's proof (A295445 a(n/3) only).
- **Literature.** Christol and Delaygue–Rivoal–Roques (arXiv:1309.5902) give integrality criteria for hypergeometric terms ∏(α_i)_m/∏(β_j)_m · C^m with rational parameters. They are related in spirit (Dwork maps) but do not directly state integrality of u(n/d) over all residue classes. Theorem A is a natural extension of Landau's criterion and may be folklore. Its proof here is self-contained.
- **Honest value: ~2.5/10.** This is a clean uniform resolution of 23 open OEIS conjectures plus A324478, but the methods are elementary.
