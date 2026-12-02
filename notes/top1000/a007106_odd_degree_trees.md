# A007106: the e.g.f. of odd-degree trees, as a series reversion and as an x-adic limit

**Bonus item.** Rank 1565, outside the top 1000.

**Sequence.** a(n) is the number of labeled trees on 2n nodes in which every node has odd degree.

**Conjectures (in the entry).**
1. "The expansion arcsinh(x)/√(1+x²) = x − 4x³/3! + 64x⁵/5! − ⋯ has series reversion x + 4x³/3! + 96x⁵/5! + 5888x⁷/7! + ⋯. The coefficients appear to be the terms of this sequence."
2. P. Bala: as an x-adic limit, the e.g.f. is lim sinh(x·cosh(x·cosh(⋯ x))), via sinh(x), sinh(x cosh x), sinh(x cosh(x cosh x)), ….

**Status.** **Proved** (both).

## Proof

**Step 1: the e.g.f.** Plant a tree at an edge to its parent.
- A node then has odd degree exactly when it has an even number of children.
- So planted trees with all degrees odd have e.g.f. R = x·cosh(R).
- Rooting an odd-degree tree at a node, the root has an odd number of children. Node-rooted trees therefore have e.g.f. x·sinh(R).
- Rooting at a node multiplies the count by the number of nodes N, so Σ t_N x^{N−1}/(N−1)! = sinh(R).

Hence the e.g.f. of a(n), taken over odd powers, is E(x) = sinh(R(x)), where R is the reversion of x/cosh x. This is Burstein's formula in the entry.

**Step 2: Conjecture 1.** Put y = E(x) = sinh R. Then arcsinh(y) = R and √(1+y²) = cosh R, so

arcsinh(y)/√(1+y²) = R/cosh R = x.

So E is the compositional inverse of arcsinh(x)/√(1+x²).

**Step 3: Conjecture 2.** Let R₀ = x and R_{k+1} = x·cosh(R_k). Then

R_{k+1} − R = x·(cosh R_k − cosh R) = x·(R_k − R)·(sinh R + O(R_k − R)).

Since sinh R = O(x), the x-adic valuation of R_k − R grows by at least 2 at each step. Hence sinh(R_k) → sinh(R) = E x-adically; sinh(R_k) agrees with E through x^{2k+1}. ∎

## Check

`scripts/top1000/check_a007106.py` uses exact rational series modulo x²⁶ and checks the following:
- E = sinh(R) against the entry's data;
- a Prüfer-code enumeration for 2n ≤ 8;
- Burstein's sum formula;
- the identities R = x cosh R, 1 + E² = cosh²R and (arcsinh E)′ = R′;
- the agreement of the approximants through x^{2k+1} for k ≤ 9.

## Suggested OEIS edit

Replace "appear to be" and "Conjectural e.g.f." by statements: the e.g.f. Sum a(n)x^(2n-1)/(2n-1)! = sinh(R), R = x*cosh(R), is the series reversion of arcsinh(x)/sqrt(1+x^2) and the x-adic limit of sinh(x*cosh(x*cosh(...))).
