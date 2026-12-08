# Short results: A007412 (disproved), A145609 (index misprint)

## A007412: the noncubes are not the curves with trivial torsion

**Claim** (Artur Jasinski, 2010). "Seems to be numbers k for which the order of the torsion subgroup t of the elliptic curve y^2 = x^3 - k is t=1." A007412 is the sequence of noncubes.

**Status: DISPROVED.** Take k = 432, which is not a cube (432 = 2⁴·3³). The point P = (12, 36) lies on y² = x³ − 432, since 1728 − 432 = 1296 = 36². The tangent at P has slope 3·12²/(2·36) = 6. Doubling gives x(2P) = 6² − 2·12 = 12 and y(2P) = 6·(12 − 12) − 36 = −36. So 2P = −P, and P has order 3. Hence the torsion subgroup is not trivial, although 432 is a term of A007412.

**What is true.** The torsion of y² = x³ + D is classical (see Knapp, *Elliptic Curves*, Thm. 5.3, or Silverman, *The Arithmetic of Elliptic Curves*, Exercise 10.19). Take D sixth-power-free, which is no restriction, since y² = x³ − m⁶k is isomorphic to y² = x³ − k. Then the torsion is:

- Z/6 for D = 1;
- Z/3 for D = −432 or for D a square ≠ 1;
- Z/2 for D a cube ≠ 1;
- trivial otherwise.

For k > 0 this means: y² = x³ − k has trivial torsion if and only if k is neither a cube nor 432 times a sixth power. So the noncubes with non-trivial torsion are 432, 27648 = 432·2⁶, 314928 = 432·3⁶, ….

## A145609: H(2n), not H(2n+2)

**Claim.** "It appears that A145609(n)/A145610(n) = H(2*n+2)" (Groux Roland, 2011). Zak Seidov (2014) confirmed it with the same index: "Yes, A145609(n)/A145610(n) = H(2*n+2), as A_l(x) … at x=1 is just … H(l-1)".

**Correction.** With l = 2n + 1, Seidov's own argument gives H(l − 1) = H(2n). The data agree: a(1) = 3 and A145610(1) = 2 give H(2) = 3/2, while H(4) = 25/12. So the ratio is H(2n) for the entries' offset 1. The printed H(2n+2) would be right only with offset 0.

## Verification

The order-3 point is a two-line computation (above). `scripts/dec2026b/short_results_dec8f.py` repeats it and checks the A145609 and A145610 data against H(2n).
