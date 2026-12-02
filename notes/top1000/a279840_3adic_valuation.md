# A279840: the 3-adic valuation of n![x^n] exp(∫₀ˣ e^{t²} dt)

**Sequence.** a(n) = n! [x^n] A(x), where A(x) = exp(F(x)) and F(x) = ∫₀ˣ e^{t²} dt = Σ_{k≥0} x^{2k+1}/((2k+1)·k!).
Data: 1, 1, 1, 3, 9, 33, 153, 723, 4209, 25377, ...

**Conjectures (P. D. Hanna, Jan 2017).**
1. 3^{⌊(n+6)/9⌋} divides a(n) for n ≥ 0.
2. a(9n+2) is the last term with exactly n factors of 3.

**Status.** Both conjectures are proved below. The proof also gives the exact residue of a(n)/3^{⌊(n+6)/9⌋} mod 3.

## Theorem

Let w(n) = ⌊(n+6)/9⌋ and write n = 9m + r with 0 ≤ r ≤ 8. Then

  a(n) ≡ (−1)^m · c_r · 3^{w(n)}  (mod 3^{w(n)+1}),  with (c_0, …, c_8) = (1, 1, 1, 1, 0, 2, 0, 1, 2).

Consequences:
- v₃(a(n)) = w(n) when r ∉ {4, 6}.
- v₃(a(n)) ≥ w(n) + 1 when r ∈ {4, 6}.
- Conjecture 1 holds.
- Conjecture 2 holds: v₃(a(9m+2)) = m because c₂ = 1, and every n ≥ 9m+3 has w(n) ≥ m+1.

## Proof

**Step 1: a ring of e.g.f.s.** Let M be the set of e.g.f.s G = Σ g_n xⁿ/n! with g_n ∈ Z₍₃₎ and v₃(g_n) ≥ w(n).

*Lemma.* For 0 ≤ k ≤ n, v₃(C(n,k)) + w(k) + w(n−k) ≥ w(n). Hence M is a ring, since (GH)_n = Σ C(n,k) g_k h_{n−k}.

*Proof of the lemma.* Write k = 9q₁ + r₁ and n−k = 9q₂ + r₂ with 0 ≤ r_i ≤ 8. Then w(k) = q₁ + [r₁ ≥ 3] and w(n−k) = q₂ + [r₂ ≥ 3].
- **r₁ + r₂ ≤ 8.** Here w(n) = q₁ + q₂ + [r₁ + r₂ ≥ 3]. The only critical case is r₁, r₂ ≤ 2 with r₁ + r₂ ≥ 3. Then r₁ and r₂ are the base-3 units digits of k and n−k, so adding them carries, and 3 | C(n,k) by Kummer's theorem.
- **r₁ + r₂ ≥ 9.** Here w(n) = q₁ + q₂ + 1 + [r₁ + r₂ ≥ 12]. If r₁ + r₂ ≥ 12, both r_i ≥ 4. Otherwise at least one r_i ≥ 5. Either way the bound holds. ∎

M is closed under x-adic limits because its conditions are coefficientwise, and 3M is an ideal. Define the residue map ρ(G)_n = g_n/3^{w(n)} mod 3, which sends M onto M/3M. In M/3M, write t_n for the n-th unit vector. Then

  t_k t_l = [C(k+l, k) · 3^{w(k)+w(l)−w(k+l)} mod 3] · t_{k+l}.

The bracketed factor is 3-integral by the lemma.

**Step 2: factorization.** The x^{2k+1} coefficient of F is c_k = 1/((2k+1)k!), so

  A = exp(x + x³/3) · Π_{k≥2} exp(c_k x^{2k+1}),  and  exp(x + x³/3) = E₃(x) · Π_{i≥2} exp(−x^{3^i}/3^i),

where E₃(x) = exp(Σ_{i≥0} x^{3^i}/3^i) is the Artin–Hasse exponential, which lies in Z₍₃₎[[x]] (Dwork's lemma). The e.g.f. coefficients of exp(c x^d) are (dj)!·c^j/j! at n = dj and 0 elsewhere.

**Step 3: each factor lies in M; here are their residues.**

**(a) E₃.** Its e.g.f. coefficients are e_n = n!·(3-integral), so v₃(e_n) ≥ v₃(n!) ≥ w(n). For n ≥ 6, v₃(n!) ≥ ⌊n/3⌋ ≥ w(n) + 1.
For n ≤ 8, E₃ ≡ exp(x + x³/3) (mod x⁹), so e_n counts the σ ∈ S_n with σ³ = 1: 1, 1, 1, 3, 9, 21, …
Hence ρ(E₃) = 1 + t₁ + t₂ + t₃ + t₅.

**(b) exp(−x^{3^i}/3^i) for i ≥ 2.** The coefficient at 3^i·j has valuation j((3^i − 1)/2 − i). This is ≥ w(3^i j) + 1. So the factor is ≡ 1 mod 3M.

**(c) exp(c_k x^d) for d = 2k+1 and k ≥ 2, k ≠ 4.** The coefficient at dj is

  [(dj)!/(j!(d!)^j)] · ((2k)!/k!)^j,

so its valuation V(k,j) ≥ j·u_k, where u_k = v₃((2k)!/k!) ≥ ⌊k/3⌋. Since w(dj) + 1 ≤ (dj + 15)/9, it suffices that j(9u_k − d) ≥ 15.
- For k ≥ 22, 9u_k − d ≥ k − 7 ≥ 15.
- For 2 ≤ k ≤ 21 with k ≠ 4, 9u_k − d ≥ 2. The finitely many pairs with j(9u_k − d) < 15 are checked exactly.

The only pairs with V(k,j) = w(dj) rather than ≥ w(dj) + 1 are (k, j) = (2, 1) and (3, 1). Their coefficients are 5!/10 = 12 = 3·4 and 7!/42 = 120 = 3·40.
So ρ(exp(x⁵/10)) = 1 + t₅, ρ(exp(x⁷/42)) = 1 + t₇, and every other factor is ≡ 1 mod 3M.

**(d) k = 4: exp(x⁹/216).** The coefficient at 9j is (9j)!/(j!·216^j). We have

  (9j)!/(3^{4j}·j!) = Π_{m≤9j, 3∤m} m · Π_{m≤3j, 3∤m} m ≡ (−1)^{3j}(−1)^j = 1 (mod 3),

and 216^j = 3^{3j}·8^j with 8 ≡ −1. So the coefficient is ≡ (−1)^j·3^j (mod 3^{j+1}), while w(9j) = j.
Hence ρ = Σ_j (−1)^j t_{9j}. This factor is the source of the slope 1/9.

**Step 4: multiply.**
- The cross terms of (1 + t₁ + t₂ + t₃ + t₅)(1 + t₅) carry the factors 6, 21, 3·56 and 3·252. All are ≡ 0, so the product is 1 + t₁ + t₂ + t₃ + 2t₅.
- Multiplying by (1 + t₇) gives the new terms t₇ and t₁t₇ = 8·t₈ = 2t₈. The products t₂t₇, t₃t₇ and t₅t₇ carry 36, 3·120 and 792, which are all ≡ 0. Result: 1 + t₁ + t₂ + t₃ + 2t₅ + t₇ + 2t₈, i.e. Σ_r c_r t_r.
- Finally, t_r·t_{9j} = t_{9j+r} for 0 ≤ r ≤ 8, because C(9j+r, r) ≡ 1 (Lucas) and w(r) + w(9j) = w(9j+r).

Therefore ρ(A) = Σ_{m,r} (−1)^m c_r t_{9m+r}. This is the theorem. ∎

## Verification

`scripts/top1000/check_a279840.py` checks:
- the lemma for n < 600;
- that E₃ is 3-integral up to degree 120, and its residues;
- V(k,j) for k < 60 and j < 80, plus the tail bound for k ≥ 22 (k < 3000);
- the (9j)! congruence;
- that the product of the factor residues equals ρ(A) through n = 120;
- the stated residue pattern for all n ≤ 400.
