# A143007: Bala's ζ(3) series along every diagonal

Mark Vladimir Prizmic, December 2026.

Let T(x,y) = Σ_j C(x+j,2j)·C(2j,j)²·C(y+j,2j). This is the square array A143007: it is symmetric, T(0,y) = 1, and the main diagonal is the Apéry numbers A005259.

**Conjecture (Bala, OEIS A143007).** For every k ≥ 0,

    ζ(3) = H⁽³⁾_k + Σ_{n≥1} (2n+k)(3n²+3nk+k²) / ( n³(n+k)³ · T(n−1,n+k−1) · T(n,n+k) ).

**Theorem.** The conjecture is true. The same argument also proves Bala's row identity, ζ(3) = H⁽³⁾_x + Σ_{j≥1} 1/(j³ T(x,j−1) T(x,j)), from scratch.

## Lemma 1 (contiguous relation)
For x, y ≥ 1, with K = (x+y)(x²+xy+y²):

    x³ T(x−1,y−1) + y³ T(x,y) = K · T(x,y−1).

*Proof.* Let t(a,b,j) be the summand of T(a,b), and let F(j) = x³t(x−1,y−1,j) + y³t(x,y,j) − K·t(x,y−1,j). Define

    G(j) = −2(x+y) j⁴ C(x+j,2j) C(2j,j)² (y−1+j)! / ( (2j)! (y−j)! (x+j) ),

with 1/(negative)! = 0. Then G(j+1) − G(j) = F(j) for all j ≥ 0. Written out, this says Q(j+1)ρ(j) − Q(j) = F(j)/t(x,y−1,j), where Q = G/t(x,y−1,·) = −2(x+y)j⁴/((y−j)(x+j)) and ρ is the term ratio of t(x,y−1,j). That is an identity of rational functions, found by Gosper's algorithm and checked symbolically. The boundary cases were also checked exactly for all x, y ≤ 11 and every j. Since G(0) = 0, and G(J) = 0 once J > x, summing over j gives Σ_j F(j) = 0. ∎

By the symmetry T(x,y) = T(y,x), Lemma 1 also gives y³T(x−1,y−1) + x³T(x,y) = K·T(x−1,y).

## Lemma 2 (row and column steps)
Define F(x,y) = H⁽³⁾_x + Σ_{j=1}^{y} 1/(j³ T(x,j−1) T(x,j)). Then for x ≥ 1 and y ≥ 0,

    F(x,y) − F(x−1,y) = 1/(x³ T(x−1,y) T(x,y)).

*Proof.* Induction on y. For y = 0 both sides equal 1/x³, since T(·,0) = 1.

For the inductive step, write a = T(x−1,y−1), b = T(x,y−1), c = T(x−1,y), d = T(x,y). The step is equivalent to

    a(y³b − x³c) + d(x³b − y³c) = 0.

Lemma 1 and its mirror give Kb = x³a + y³d and Kc = y³a + x³d. Hence y³b − x³c = (y⁶−x⁶)d/K and x³b − y³c = (x⁶−y⁶)a/K, and the two terms cancel. ∎

## Proof of the theorem
- **Row identity.** By Lemma 2, F(x,y) = H⁽³⁾_y + Σ_{i=1}^{x} 1/(i³T(i−1,y)T(i,y)), using F(0,y) = H⁽³⁾_y. For fixed x, as y → ∞ the finite sum tends to 0, because T(i,y) ≥ 1 + 2C(y+1,2) for i ≥ 1. Hence F(x,y) → ζ(3), which is Bala's row identity.
- **Diagonal step.** Combine one row step (by definition of F) with one column step (Lemma 2):

      F(x,y) − F(x−1,y−1) = 1/(y³T(x,y−1)T(x,y)) + 1/(x³T(x−1,y−1)T(x,y−1))
                           = (x³a + y³d)/(x³y³·a·b·d) = K/(x³y³ T(x−1,y−1) T(x,y)).

  The last step uses Lemma 1 (x³a + y³d = Kb).
- **Sum along the diagonal.** Put x = n and y = n+k. Then K = (2n+k)(3n²+3nk+k²). Summing n = 1..N gives F(N,N+k) = F(0,k) + (partial sum of Bala's series), and F(0,k) = H⁽³⁾_k.
- **Limit.** By the row identity, 0 ≤ ζ(3) − F(N,N+k) = Σ_{j>N+k} 1/(j³TT) ≤ Σ_{j>N+k} 1/j³, which tends to 0. ∎

## Checks
- `scripts/a143007_check.py`: Lemma 1, Lemma 2 and the diagonal steps are verified exactly for small x, y.
- `scripts/a143007_wz.py`: Gosper certificate search, and exact verification of the certificate including boundaries.
