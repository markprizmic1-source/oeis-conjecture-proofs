# A380681–A380686: the "integer series iff p is prime" conjecture (proved)

**Conjecture (Hanna, in A380681–A380686).** Let F(x) satisfy

  p·x = Σ_{n∈Z} (−1)ⁿ x^{pn} (F + xⁿ)^{pn},  F(0) = 1,

for a fixed integer p. Then F ∈ Z[[x]] iff p is prime.

**Theorem.** For p = 1 no such F exists. For every p ≥ 2 a unique F ∈ Q[[x]] exists, and F ∈ Z[[x]] iff p is prime.

## 1. The key identity
**Lemma.** For every power series y ∈ Z[[q]] (or with y a formal variable),

  Σ_{n∈Z} qⁿ (y − qⁿ)ⁿ = 0.

**Proof.** Expand both halves.
- For n ≥ 0, binomially: Σ_{j=0}^{n} C(n,j)(−1)^{n−j} y^j q^{n(n−j+1)}.
- For n = −m with m ≥ 1, the term is (−1)^m q^{m(m−1)}(1 − yq^m)^{−m} = Σ_{j≥0} (−1)^m C(m+j−1, j) y^j q^{m(m+j−1)}.

Fix j and set n = m + j − 1, which is a bijection between {n ≥ j} and {m ≥ 1}. The q-exponents agree: n(n−j+1) = m(m+j−1). The binomials agree: C(n, j) = C(m+j−1, j). The signs are opposite: (−1)^{n−j} = (−1)^{m−1}. So the terms cancel in pairs. Everything converges q-adically, so substituting a power series for y is legitimate. ∎

Replacing y by −G gives K(q; G) := Σ_n (−1)ⁿ qⁿ (G + qⁿ)ⁿ = 0 for every G.

## 2. Existence and the recursion
Write Σ(F) for the right-hand side. For n = −m, the term is (−1)^m x^{pm(m−1)} (1 + x^mF)^{−pm}.
- The constant term of Σ(F) is 1 (from n = 0) − 1 (from m = 1) = 0.
- f(N) first appears at x^{N+1}. The m = 1 term contributes p·f(N) there, through −(1+xF)^{−p} = −1 + p·xF − ….
- For p ≥ 2, no other term reaches x^{N+1}: n = 1 starts at x^p, and every other term starts later still. For p = 1, the n = 1 term −x(F + x) contributes −f(N), and the total coefficient is 0.

For p = 1, Σ(F) = K(x; F) = 0 ≠ x by the Lemma, so there is no solution. For p ≥ 2 the recursion p·f(N) = p·[N=0] − c_N(f(0), …, f(N−1)) determines a unique F ∈ Q[[x]].

## 3. p prime ⇒ F ∈ Z[[x]]
Assume f(0), …, f(N−1) ∈ Z and let F_N be the truncation of F below degree N.
- Mod p we have (F_N + xⁿ)^p ≡ F_N(x^p) + x^{pn}. This also holds for n < 0 in Z((x)), and the leading coefficient of F_N + xⁿ is then a unit, so the n-th power behaves well.
- Hence Σ(F_N) ≡ K(x^p; F_N(x^p)) = 0 (mod p), coefficientwise.
- In particular c_N = [x^{N+1}]Σ(F_N) ≡ 0 (mod p), so f(N) = [N=0] − c_N/p ∈ Z. ∎

## 4. p composite ⇒ F ∉ Z[[x]]
Below degree p, only the n = 0 and m = 1 terms contribute. So the equation reads 1 − (1+xF)^{−p} = px + O(x^p), and

  1 + xF = (1 − px)^{−1/p} + O(x^p).

Expanding the binomial series gives

  f(j) = Π_{i=0}^{j} (1 + ip) / (j+1)!  for 0 ≤ j ≤ p − 2.

This gives f(1) = (p+1)/2 for p ≥ 3, matching 3/2 → 2 at p = 3 and 5/2 at p = 4.

Let q be the smallest prime factor of a composite p, so q ≤ p/2 and j := q − 1 ≤ p − 2. Every factor 1 + ip is ≡ 1 (mod q), while q | (j+1)! = q!. Hence f(q−1) ∉ Z_(q). ∎

Examples: p = 4 gives f(1) = 5/2, p = 9 gives f(2) = 95/3, and p = 6 gives f(1) = 7/2. These match a direct solve (scripts/dec2026/A380681_k2.py, p = 2…12).

## Consequences
- A380681 (p = 2), A380682 (3), A380683 (5), A380684 (7), A380685 (11) and A380686 (13) are all integer sequences.
- The "only if" direction holds for every composite p, and also for p = 1, where no solution exists.
- For prime p, the initial terms are f(j) = Π_{i≤j}(1+ip)/(j+1)! for j ≤ p − 2.
