# A186433 — Bala's conjectural e.g.f. for the inverse of the "squares" triangle A186432: proved

**Status:** proved. The e.g.f. is the unique solution of the linear equation that says the matrix product is the identity.
**Check:** `scripts/top1000/check_a186433.py` (inverts the triangle for n <= 10 and compares with the e.g.f.).

## Claim (P. Bala)

Let R(n,u) = Sum_k A186433(n,k) u^k be the row polynomials of T^(-1), where T = A186432. The claim is

    Sum_{n>=0} R(n,u) z^(2n)/(2n)! = 1/2 + (1/2)(2 cosh(√u z) - 1)/(2 cosh z - 1).

## Proof

For the set of squares, n!_S = (2n)!/2 for n >= 1 and 0!_S = 1. So, for all n and k,

    T(n,k) = 2 C(2n,2k) - [k=0] - [k=n] + [n=0].

Write C = cosh z and C_u = cosh(√u z). Since Sum_{n,k} C(2n,2k) u^k z^(2n)/(2n)! = C · C_u, the identity T R = I is equivalent to Sum_k T(n,k) R(k,u) = u^n for all n. With R(u,z) := Sum_n R(n,u) z^(2n)/(2n)! and R(0,u) = 1, this reads

    2C · R - C - R + 1 = C_u.

Solving gives

    R = (C_u + C - 1)/(2C - 1) = 1/2 + (1/2)(2C_u - 1)/(2C - 1),

which is Bala's formula. Since T is lower unitriangular, R = T^(-1) is uniquely determined, so this is the e.g.f. of the inverse. QED.

## Remark

At u = 0 we get Sum R(n,0) z^(2n)/(2n)! = C/(2C - 1). This is the signed Glaisher H' column mentioned in the entry.
