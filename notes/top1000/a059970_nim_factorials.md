# A059970: nim-factorials at 2^n − 1 and 2^n + 2^(n−1) − 1

**Bonus item.** Rank 1317 in the December 2026 ranking, so outside the top 1000.

**Sequence.** a(1) = 1 and a(n) = n ⊗ a(n−1), where ⊗ is nim-multiplication.

**Conjectures (in the entry).**
1. NimFactorial(2^n − 1) = 1 (verified there for n ≤ 16).
2. NimFactorial(2^n + 2^(n−1) − 1) = 2 (verified there for n ≤ 15).

**Status.** Both are proved below for all n ≥ 1.

## Nim facts used

Nim-addition ⊕ (bitwise XOR) and nim-multiplication ⊗ make the nonnegative integers a field of characteristic 2 (Conway, *On Numbers and Games*, ch. 6). For each j, F_j = {0, …, 2^{2^j} − 1} is its subfield with q = 2^{2^j} elements. Write X_j for the integer 2^{2^j}, viewed as a field element (a "Fermat 2-power").

- **(N1)** If a and b have no binary digit in common, then 2^a ⊗ 2^b = 2^{a+b}. In particular X_j ⊗ u = X_j·u (ordinary product) for every u < X_j.
- **(N2)** X_j ⊗ X_j = X_j ⊕ X_j/2.

From now on, powers and products are taken in the nim field.

For k ≥ 0 let V_k = {0, …, 2^k − 1}. It is an F₂-subspace, since it is closed under XOR. Its subspace polynomial is

  L_k(x) = Π_{v ∈ V_k} (x ⊕ v).

It is a linearized polynomial, L_k(x) = Σ_i c_i x^{2^i} (Lidl–Niederreiter, Thm 3.52), so it is F₂-linear in x. Its x¹-coefficient is c_0 = Π_{v ∈ V_k∖0} v = NimFactorial(2^k − 1) =: N(k).

## Lemma (recursion)

Let 2^j ≤ k < 2^{j+1}, q = 2^{2^j} and X = X_j. Then V_k = F_j ⊕ X⊗V_{k−2^j}, and

  L_k(x) = L_{k−2^j}(x^q ⊕ x).

*Proof.*
1. **Decomposition.** Every v < 2^k is a + X·b with a < q and b < 2^{k−2^j}, and X·b = X⊗b by (N1). This gives V_k = F_j ⊕ X⊗V_{k−2^j}.
2. **The conjugate of X.** By (N2), X is a root of t² + t + X/2. This polynomial lies over F_j, and X ∉ F_j, so the conjugate X^q of X over F_j is the other root, X ⊕ 1.
3. **Shift by X⊗w.** For w ∈ F_j we have w^q = w, so (x ⊕ X⊗w)^q ⊕ (x ⊕ X⊗w) = x^q ⊕ x ⊕ w.
4. **Product.** Since Π_{a ∈ F_j}(y ⊕ a) = y^q ⊕ y,

  L_k(x) = Π_{w ∈ V_{k−2^j}} Π_{a ∈ F_j} (x ⊕ X⊗w ⊕ a) = Π_w (x^q ⊕ x ⊕ w) = L_{k−2^j}(x^q ⊕ x). ∎

## Conjecture 1

Write L_{k−2^j}(y) = Σ_i c_i y^{2^i}. Substitute y = x^q ⊕ x; then y^{2^i} = x^{q·2^i} ⊕ x^{2^i}. Only the i = 0 term contributes to x¹, and it contributes c_0. Hence

  N(k) = N(k − 2^j).

Iterating removes the leading binary digit of k each time and ends at N(0) = 1 (the empty product). So NimFactorial(2^n − 1) = 1 for every n. ∎

## Conjecture 2

**Reduction.** The set {1, …, 2^n + 2^{n−1} − 1} is the disjoint union of V_n∖{0} and 2^n ⊕ V_{n−1}. Hence

  NimFactorial(2^n + 2^{n−1} − 1) = N(n) ⊗ L_{n−1}(2^n) = G(n−1),  where G(k) := L_k(2^{k+1}).

**Claim.** G(k) = 2 for all k ≥ 0.

- **Base.** G(0) = L_0(2) = 2.

- **Case A: 2^j ≤ k ≤ 2^{j+1} − 2.** Write k + 1 = 2^j + r with 1 ≤ r ≤ 2^j − 1. By (N1), 2^{k+1} = X⊗u with u = 2^r ∈ F_j. By step 2 of the lemma, (X⊗u)^q ⊕ X⊗u = (X^q ⊕ X)⊗u = u. The lemma then gives

  G(k) = L_{k−2^j}(2^r) = G(k − 2^j),

  because r = (k − 2^j) + 1.

- **Case B: k = 2^{j+1} − 1.** Let K = F_{j+1}, with Q = q² elements. Then V_k is the hyperplane {0, …, Q/2 − 1} of K, and K∖V_k = Q/2 ⊕ V_k. Put Y = X_{j+1} = 2^{k+1}.
  1. L_k(Q/2) = Π_{u ∈ K∖V_k} u = (Π_{K∖0} u)/(Π_{V_k∖0} u) = 1/1 = 1. The numerator is 1 because the product of all nonzero elements of a finite field is −1 = 1. The denominator is N(k) = 1 by Conjecture 1.
  2. By additivity of L_k, x^Q ⊕ x = Π_{a ∈ K}(x ⊕ a) = L_k(x)⊗L_k(x ⊕ Q/2) = L_k(x)⊗(L_k(x) ⊕ 1).
  3. As in the lemma, Y ∉ K and Y^Q = Y ⊕ 1, so Y^Q ⊕ Y = 1.

  So g := G(k) = L_k(Y) satisfies g² ⊕ g = 1. Hence g is 2 or 3, the two roots of t² + t + 1 in F_1 = {0, 1, 2, 3}. In particular g ≠ 0.

  4. Now apply the lemma: g = L_{2^j−1}(Z), where Z = Y^q ⊕ Y.
     - Let c = Y/2. From Y² = Y ⊕ c, induction gives Y^{2^i} = Y ⊕ c ⊕ c² ⊕ ⋯ ⊕ c^{2^{i−1}}. So Z = Σ_{t<m} c^{2^t}, where m = 2^j (so that q = 2^m).
     - By (N1), c = 2^{2^{j+1}−1} = X⊗d with d = X/2 ∈ F_j. Likewise X^{2^t} = X ⊕ Σ_{s<t} d^{2^s}, from X² = X ⊕ d.
     - Combining, Z = X⊗e_1 ⊕ e_2, where e_1 = Σ_{t<m} d^{2^t} and e_2 = Σ_{s<t<m} d^{2^s} d^{2^t}.
     - These are the first two coefficients of the characteristic polynomial Π_{t<m}(x − d^{2^t}) of d over F₂, so e_1, e_2 ∈ {0, 1}.
     - If j ≥ 1, then 1 ∈ V_{2^j−1}, so L_{2^j−1}(1) = 0. If j = 0, then e_2 is an empty sum.
     - Either way, g = e_1⊗L_{2^j−1}(X) = e_1⊗G(2^j − 1).
     - Since g ≠ 0, we get e_1 = 1 and G(2^{j+1} − 1) = G(2^j − 1).

In both cases G(k) equals G(k′) for some k′ < k, so induction ends at G(0) = 2. Therefore NimFactorial(2^n + 2^{n−1} − 1) = 1 ⊗ 2 = 2 for every n ≥ 1. ∎

**By-product.** Tr_{F_j/F₂}(2^{2^j − 1}) = 1 for every j, since this trace is the e_1 above.

## Check

`scripts/top1000/check_a059970.py` checks the following:
- It reproduces the 70 OEIS terms.
- It verifies Conjecture 1 for n ≤ 17 and Conjecture 2 for n ≤ 16 by direct products.
- It checks the lemma at random points for k ≤ 10.
- It checks X^q = X ⊕ 1, Y^q ⊕ Y ∈ {X, X ⊕ 1} and Tr(X/2) = 1 for j ≤ 4.

## Suggested OEIS edit

Replace "Conjectures:" by "Both statements are true" and link this note. Possible comment: "{0, …, 2^k−1} is an F₂-subspace of the nim field whose subspace polynomial L_k satisfies L_k(x) = L_{k−2^j}(x^q + x) for 2^j ≤ k < 2^{j+1}, q = 2^{2^j}. Comparing the x-coefficients gives (1). Evaluating at 2^{k+1} gives (2)."
