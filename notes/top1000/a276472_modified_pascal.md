# A276472: the 35 conjectured relations of the modified Pascal triangle

**Bonus item.** Rank 1419 in the December 2026 ranking, so outside the top 1000.

**Triangle.** T(1,1) = T(2,1) = 1, and for n ≥ 2:
- T(n,k) = T(n−1,k) + T(n−1,k−1) for 1 < k < n,
- T(n,1) = T(n−1,1) + T(n,2) for n > 2,
- T(n,n) = T(n,n−1) + T(n−1,n−1).

The first rows are 1; 1, 2; 4, 3, 5; 11, 7, 8, 13; 29, 18, 15, 21, 34; …

**Conjectures (in the entry).** The %F section lists 35 relations: 32 with other sequences and 3 between the two sides of the triangle. %C adds three divisibility observations.

**Status.**
- **34 of the 35 relations are proved.** **Relation 8 is false as printed.** It should read T(2n,n+1) − T(2n,n) = A026671(**n−2**) for n ≥ 2; the n = 1 value is 1. As printed it fails at once: T(2,2) − T(2,1) = 1 ≠ A026671(1) = 3.
- The three divisibility observations in %C are also proved.

We use U(i,j) = T(i+j+1, i+1) for i, j ≥ 0. In these coordinates the rule is Pascal's U(i,j) = U(i,j−1) + U(i−1,j) for i, j ≥ 1, with special rules on the two edges. F and L denote the Fibonacci and Lucas numbers, with F(−1) = 1.

## Lemma 1: the borders

**Left edge.** Put p_j = U(0,j) = T(j+1,1) and q_j = U(1,j) = T(j+2,2). The rules give
- p_j = p_{j−1} + q_{j−1} for j ≥ 2,
- q_j = q_{j−1} + p_j for j ≥ 1,
- p_0 = p_1 = 1 and q_0 = 2.

Induction gives p_j = L(2j−1) for j ≥ 1 and q_j = L(2j).

**Right edge.** Put r_i = U(i,0) = T(i+1,i+1) and s_i = U(i,1). Then r_i = r_{i−1} + s_{i−1} and s_i = s_{i−1} + r_i, with r_0 = s_0 = 1. So r_i = F(2i+1) and s_i = F(2i+2).

**Next column and next diagonal.** Summing Pascal's rule once more gives:
- U(2,j) = 5 + Σ_{t=1}^{j} L(2t) = L(2j+1) + 4,
- U(i,2) = 4 + Σ_{t=1}^{i} F(2t+2) = F(2i+3) + 2.

**In triangle coordinates:**
- T(n,1) = L(2n−3), T(n,2) = L(2n−4), T(n,3) = L(2n−5) + 4,
- T(n,n) = F(2n−1), T(n,n−1) = F(2n−2), T(n,n−2) = F(2n−3) + 2.

## Lemma 2: generating functions

**Whole triangle.** Pascal's rule on the interior gives, with α(y) = (1−y)(1−2y+2y²)/(1−3y+y²) − 1 and β(x) = (1−x)²/(1−3x+x²) taken from Lemma 1,

  Σ U(i,j) x^i y^j = (α(y) + β(x))/(1 − x − y).

**Shifted diagonals.** Let w = √(1−4t) and κ = (1−w)/2 = tC(t), where C is the Catalan g.f.
- [x^{i+d} y^i] x^c/(1−x−y) = C(2i+d−c, i).
- Σ_i C(2i+e, i) t^i = C(t)^e/w for e ≥ 0.

Hence each shifted diagonal D_d(t) = Σ_i U(i+d, i) t^i is a rational function of w:

  D_0 = (w³+w²−w+3)/(w(w²+4w−1)),  D_1 = 2(w²+3)/(w(w²+4w−1)) = 2(1−t)/(w(w−t)),
  D_{−1} = (w²−1)(w²−3)/(2w(w²+4w−1)),  D_{−3} = −(w−1)³(w+1)²(3w²+13w+6)/(16w(w²+4w−1)).

**Row sums.** Setting x = y = t gives Σ_n S(n)t^n = t(2t³−4t²+2t−1)/((2t−1)(t²−3t+1)). Hence

  S(n) = 3(F(2n) − 2^{n−1}) for n ≥ 2.

## Lemma 3: the comparison triangle A026725

A026725 counts walks on ℤ that start at 0, take steps ±1 of weight z, and may also take a loop of weight z² at the site 1. Here T′(n,k) counts such walks of total weight n that end at n − 2k. This matches the defining recurrence exactly: the extra term T′(n−2,k−1) occurs precisely when n − 2k = 1.

The free Green's functions are G_{ab} = ρ^{|a−b|}/w, with ρz = κ. Dyson's equation for the loop at site 1 gives:
- Σ A026726(n) t^n = G′_{00} = 1/w + κ²/(w(w−t)),
- Σ A026732(n) z^n = (1/(1−2z))(1 + κz/(w−t)), with t = z².

The script checks both against the A026725 recurrence (20 and 40 terms).

## The relations

**(a) Edge relations: 1, 2, 3, 4, 11, 12, 13, 16, 17, 18, 20, 21, 24, 26–30, 33, 34, 35.** Lemma 1 turns each of these into an identity among F, L and the cited sequences. The cited sequences are taken from their definitions, either an explicit formula (e.g. A081018 = (L(4m+1)−1)/5) or a defining recurrence (e.g. A004187, A003482, A023039, A097842). Examples of the identities used:
- F(m+2) − F(m−2) = L(m), for 33 and 34;
- 2F(2n−2) + F(2n−2) = 3F(2n−2), for 35;
- L(2k) = 5F(k)² + 2(−1)^k, for 17;
- 5F(k−1)F(k+1) = L(2k) + 3(−1)^k with k = 2n − 1, for 18.

Both sides of every relation are combinations of at most 5 exponentials (powers of φ^{2q}, ψ^{2q}, 1, 2). So equality on 30 consecutive terms, which the script checks, proves each relation.

**(b) Column-3 and (n−2)-diagonal relations: 14, 15, 19, 22, 23, 25, 31, 32.** These use T(n,3) = L(2n−5) + 4 and T(n,n−2) = F(2n−3) + 2, together with:
- L(m+4) − L(m−4) = 15F(m), for 31;
- L(m+5) − L(m−5) = 11L(m), for 32;
- the defining recurrences of A206351, A092521, A119032, A133273.

These are checked the same way.

**(c) Row sums: 6 and 7.** Relation 6 is Lemma 2. Relation 7 follows from 6 and 35, because A258109(n) = F(2n−1) − 2^{n−1}. That formula comes from A258109's g.f. x³/((1−2x)(1−3x+x²)), which is the g.f. for Dyck paths of height ≤ 3 minus the g.f. for height ≤ 2.

**(d) Central relations: 5, 8, 9, 10.** In each case both sides are rational functions of w (or of z), and the differences simplify to 0 exactly:
- **(5)** D_0 − 1 = 3t/(w(w−t)), the g.f. of 3·A054441.
- **(8, corrected)** Σ_{n≥1} (T(2n,n+1) − T(2n,n)) t^n = tD_1 − D_{−1} = t + t²/(w−t), where 1/(w−t) is the g.f. of A026671.
- **(9)** D_{−3}/t − D_{−1} + t = 2t(Σ A026726(n)t^n − 1).
- **(10)** (D_{−1} − tD_0) + z(D_0 − 1 − D_{−1}) = 2z³ Σ A026732(n) z^n.

## The divisibility observations in %C

- **3 | T(2n−1,n) for n ≥ 2.** This is relation 5.
- **4 | T(2n,n+1) for n ≥ 2.** We have D_1 = 2(1−t)B with B = (1/w)·(1/(w−t)). Modulo 2, w ≡ 1, so B ≡ 1/(1−t) (mod 2), and every coefficient b_i of B is odd. Hence U(i+1,i) = 2(b_i − b_{i−1}) ≡ 0 (mod 4) for i ≥ 1.
- **2 | T(2n,n−2) for n ≥ 3.** Write D_{−5} = t²κ³·Q(w)/(4w(w−t)) with Q = 9w⁴+63w³+127w²+93w+12. Since w = 1 + 2u with u an integer series, the expansion of Q(1+2u) has coefficients 304, 1144, 1480, 792, 144, all divisible by 8. So D_{−5} = 2t²κ³(Q/8)/(w(w−t)) has even coefficients.

## Check

`scripts/top1000/check_a276472.py`, with its helpers `a276472_setup.py`, `a276472_diag.py` and `a276472_central.py`, checks the following:
- It reproduces the OEIS data.
- It verifies Lemma 1 for n < 200.
- It checks every C-finite relation on 30 consecutive terms, using the cited sequences from their definitions.
- It confirms the A026725 walk model.
- It shows that the four central identities reduce to 0 symbolically.
- It exhibits the failure of relation 8 as printed.

## Suggested OEIS edit

- Replace "Conjectures:" with "The following relations are true (see link); relation 8 needs the offset n-2."
- Correct relation 8 to "T(2n,n+1) - T(2n,n) = A026671(n-2), n >= 2."
- Add T(n,1) = L(2n-3), T(n,n) = F(2n-1), T(n,3) = L(2n-5) + 4, and the g.f. (alpha(y) + beta(x))/(1-x-y).
