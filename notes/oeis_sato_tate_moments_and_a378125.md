# Sato–Tate moment sequences (A138349, A138356, A138540, A138549, A138551), under OpenAI's December 2026 claims; and A378125 (already unconditional)

*Mark Vladimir Prizmic, 27 December 2026*

> **Status.** Section 1 is conditional on theorems that OpenAI claimed in December 2026 preprints that have not been refereed (github.com/openai/math, history.md).

## 1. Sato–Tate moment sequences for genus 2 and 3

Sutherland's entries describe moments of random matrices:

| Entry | Moments of | Group |
|---|---|---|
| A138349 | tr(A) | USp(4) |
| A138356 | the t² coefficient of det(tI − A) | USp(4) |
| A138540 | tr(A) | USp(6) |
| A138549 | the t² coefficient | USp(6) |
| A138551 | the t³ coefficient | USp(6) |

Each entry says that, "under a generalized Sato–Tate conjecture", these are the moments of the corresponding normalized Frobenius statistics (a_p/√p, or the coefficients of L_p(T/√p)) of almost all genus 2 or genus 3 curves over Q.

OpenAI's 25 December 2026 paper *The Birch and Swinnerton-Dyer conjecture for abelian varieties over number fields* states Sato–Tate for every abelian variety over a number field (Theorem "Sato–Tate"; Lean challenge `SatoTate`). Normalized Frobenius classes are then equidistributed with respect to Haar measure on the Sato–Tate group.

For a curve whose Jacobian has Sato–Tate group USp(2g) (the generic case, g = 2, 3), the n-th moment of each statistic is therefore the n-th moment of the same function on USp(2g). That is exactly what these entries list.

The "almost all" in the entries is the generic-group condition. Curves with smaller Sato–Tate groups (e.g. CM or extra endomorphisms) have different moments.

**Draft %C lines (one per entry; submit when OEIS draft slots free up):**

> The generalized Sato–Tate conjecture for abelian varieties over number fields, hence the statement above for every curve whose Jacobian has Sato–Tate group USp(4) [resp. USp(6)], is claimed in a preprint by OpenAI (Dec 25 2026, not yet refereed). - _Mark Vladimir Prizmic_, Dec 27 2026

## 2. A378125

The entry studies E_m: −4x³ + ((m + 1)² + 8)x² − 2(m + 3)x + 1 − y² = 0. It notes that for integers m > 0 or m < −1 there is a point of infinite order (Somos-4). It adds: "If we assume the Birch and Swinnerton-Dyer conjecture to be true, then we expect the associated L-function L(E, s) to be zero at s = 1 for such m."

**This needs no new theorem.** By Kolyvagin (1989) together with the modularity of every E/Q (Wiles, Breuil–Conrad–Diamond–Taylor 2001), L(E, 1) ≠ 0 implies rank E(Q) = 0. Hence a point of infinite order forces L(E_m, 1) = 0, unconditionally. The entry's "if we assume BSD" is unnecessary, and OpenAI's claims are not needed for this.

(OpenAI's claimed rank equality adds only that ord_{s=1} L(E_m, s) equals the exact rank.)

**Draft %C line:**

> L(E, 1) = 0 unconditionally for every integer m > 0 or m < -1: E has a point of infinite order, and by Kolyvagin's theorem together with modularity, L(E, 1) != 0 would force rank 0. - _Mark Vladimir Prizmic_, Dec 27 2026
