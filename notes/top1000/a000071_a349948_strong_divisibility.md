# A000071 and A349948: Bala's strong-divisibility conjectures for a(k^n)

**Bonus item.** A000071 is ranked 3424, outside the top 1000. A349948 is not ranked; it carries the same conjecture by the same author and is proved by the same argument.

**Status:** 1 of the items here already have complete Lean proofs or disproofs in the Open Math Agents repository, and are not counted as new results: A349948. Still new here: A000071.

**Prior art (Open Math Agents).** The Open Math Agents repository (github.com/open-math-agents; snapshot of 2 Dec 2026, 08:48 UTC, before this run started) contains complete Lean proofs or disproofs for A349948, in `proofs/oeis-aNNNNNN.lean` (`OMA.solution` or `OMA.disproof`). Those proofs predate this run. I missed them in my first prior-art check, which searched the proof filenames case-sensitively. The arguments and computations below are independent and agree with them.


Script: `scripts/top1000/check_a000071_a349948.py`.

## The conjectures (P. Bala, Dec 2022)

**A000071**, a(n) = F(n) − 1 with offset 1: for every odd k ≥ 1, the sequence {a(k^n)}_{n≥1} is a strong divisibility sequence. That is,

gcd(a(k^n), a(k^m)) = a(k^gcd(n,m)).

The other conjecture in A000071, McGarvey's floor formula, was already proved in the entry by R. J. Hendel (2015).

**A349948**, a(n) = (2+√3)^n + (2−√3)^n − 4 with offset 1: the same statement for every k ≥ 1.

## Lemma

Let f ∈ ℤ[x] and c_n = f^{∘n}(0), so that c_0 = 0. Then gcd(c_n, c_m) = |c_{gcd(n,m)}| for all n, m ≥ 0.

*Proof.* Any g ∈ ℤ[x] satisfies g(x) ≡ g(y) mod d whenever x ≡ y mod d. Apply this with g = f^{∘m}:

c_{n+m} = f^{∘m}(c_n) ≡ f^{∘m}(0) = c_m (mod c_n).

Hence gcd(c_{n+m}, c_n) = gcd(c_m, c_n). Running Euclid's algorithm on the indices gives gcd(c_n, c_m) = gcd(c_{gcd(n,m)}, c_0) = |c_{gcd(n,m)}|. ∎

This is standard; see for example Bliss, Fulan, Lovett and Sommars, *Strong divisibility, cyclotomic polynomials, and iterated polynomials*, Amer. Math. Monthly 120 (2013). Bala's 2026 note linked from A002814 settles his A002814 conjecture in the same way. The two entries here, however, still list their conjectures as open.

## A000071 (odd k)

Let φ be the golden ratio and ψ = −1/φ. Fix an odd N and put u = φ^N, so ψ^N = −1/u. Then

√5·F(N) = u + 1/u.

For odd k we also have √5·F(kN) = u^k + u^{−k}. This equals D_k(u + 1/u), where D_k(s) = 2T_k(s/2) is an odd integer polynomial. It follows that F(kN) = P_k(F(N)) for every odd N, where

P_k(x) = Σ_{j=0}^{(k−1)/2} (−1)^j · (k/(k−j))·C(k−j, j) · 5^{(k−1)/2−j} · x^{k−2j}.

This polynomial has integer coefficients. For example, P_3(x) = 5x³ − 3x, the familiar identity F(3N) = 5F(N)³ − 3F(N) for odd N.

Every power k^n is odd. So c_n := a(k^n) = F(k^n) − 1 satisfies c_0 = F(1) − 1 = 0 and

c_{n+1} = P_k(c_n + 1) − 1.

That is, c_n is the orbit of 0 under Q(y) = P_k(y+1) − 1 ∈ ℤ[y], and the Lemma gives the conjecture.

The restriction to odd k is needed. For k = 2, gcd(a(2), a(4)) = gcd(0, 2) = 2, but a(2^1) = 0.

## A349948 (all k)

Let V(N) = (2+√3)^N + (2−√3)^N. Because (2+√3)(2−√3) = 1, we have V(kN) = D_k(V(N)) for all k and N, where D_k is the integer Dickson polynomial above. So c_n := a(k^n) = V(k^n) − 4 has c_0 = V(1) − 4 = 0, and it is the orbit of 0 under R(y) = D_k(y+4) − 4 ∈ ℤ[y]. The Lemma applies again.

## Checks

The script checks:

- the composition identities F(kN) = P_k(F(N)) for odd k ≤ 15 and odd N < 60;
- V(kN) = D_k(V(N)) for k ≤ 11 and N < 40;
- the OEIS data of both entries;
- the gcd identity directly, for odd k ≤ 13 with k^n ≤ 6·10^5 (A000071) and for k ∈ {2, 3, 4, 5, 6, 7, 10} with k^n ≤ 2·10^4 (A349948).
