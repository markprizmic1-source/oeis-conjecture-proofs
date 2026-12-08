# A341920 — simple strong triangulations of a pentagon: Bala's closed form

**Status:** proved (both of Peter Bala's conjectures, Feb 06 2022). The proof uses Tutte's census of strong triangulations (the formula in A341856 / A341917) and the substitution relation that A210664 records.

## Statement

Let a(n) be the number of simple strong triangulations of a fixed pentagon with n interior nodes. This is row m = 2 of A210664: strong means no interior edge joins two boundary nodes; simple means no separating 3-cycle. Then for n ≥ 1

  a(n) = 5(5n−3)·C(3n,n)/((n+1)(2n+1)(2n+3)),

and therefore a(n+1) = 3(3n+1)(3n+2)(5n+2)/(2(n+2)(2n+5)(5n−3)) · a(n).

## Ingredients

* g(x) = Σ_{k≥0} 2(4k+1)!/((3k+2)!(k+1)!) x^k (A000260): strong triangulations of a triangle, with the bare triangle counted at k = 0.
* B(x) = Σ_{n≥1} T(n) xⁿ, T(n) = 60(13n+9)(4n+5)!/((3n+9)!(n−1)!) (A341917): strong triangulations of the pentagon. This is column m = 2 of Tutte's census formula in A341856 (the script checks the two agree for n < 80).
* **Substitution.** Take a strong triangulation of the pentagon. Collapse the interior of each maximal separating triangle to a single face. The result is a simple strong triangulation, and every strong one arises uniquely from a simple one by filling each inner face with a strong triangulation of a triangle. A triangulated pentagon with n₀ interior nodes has 2n₀ + 3 inner faces. Hence

  B(x) = g(x)³ · A(x g(x)²), where A(X) = Σ a(n) Xⁿ.

  This is the relation stated by A. Howroyd in A210664 (g.f. of row m: h^{m+1} B(x h²) with 2 − h the g.f. of A000256). The script checks that it reproduces the listed terms of A341920.

## Proof

Put x = θ(1−θ)³ and use Lagrange inversion in the form [xⁿ]H(θ) = [θⁿ] H(θ)(1−4θ)(1−θ)^{−3n−1}.

1. g = (1−2θ)/(1−θ)³. Indeed, [xⁿ] of the right side is C(4n+3,n) − 6C(4n+2,n−1) + 8C(4n+1,n−2) = (4n+1)!/(n!(3n+3)!) · [(4n+3)(4n+2) − 6n(4n+2) + 8n(n−1)] = 6(4n+1)!/(n!(3n+3)!) = 2(4n+1)!/((3n+2)!(n+1)!).
2. B = θ(1 − 2θ − 4θ²)/(1−θ)⁹. Here [xⁿ] is \[θ^{n−1}](1 − 6θ + 4θ² + 16θ³)(1−θ)^{−3n−10}, that is C(4n+8,n−1) − 6C(4n+7,n−2) + 4C(4n+6,n−3) + 16C(4n+5,n−4). Over (4n+5)!/((n−1)!(3n+9)!) this is (4n+8)(4n+7)(4n+6) − 6(n−1)(4n+7)(4n+6) + 4(n−1)(n−2)(4n+6) + 16(n−1)(n−2)(n−3) = 60(13n+9). This gives T(n).
3. Hence X = x g² = θ(1−2θ)²/(1−θ)³ and A(X) = B/g³ = θ(1 − 2θ − 4θ²)/(1−2θ)³. Substituting θ = t/(1+t) gives

  X = t(1−t)²,  A = t(1 − 5t²)/(1−t)³.

4. Lagrange inversion for X = t(1−t)² reads [Xⁿ]H(t) = [tⁿ] H(t)(1−3t)(1−t)^{−2n−1}. So

  a(n) = \[t^{n−1}](1 − 3t − 5t² + 15t³)(1−t)^{−2n−4} = C(3n+2,n−1) − 3C(3n+1,n−2) − 5C(3n,n−3) + 15C(3n−1,n−4).

   Each term is C(3n,n)·n/((2n+1)(2n+2)(2n+3)) times, respectively, (3n+2)(3n+1), −3(3n+1)(n−1), −5(n−1)(n−2) and 5(n−1)(n−2)(n−3)/n. These add up to 10(5n−3)/n, so

  a(n) = 10(5n−3)·C(3n,n)/((2n+1)(2n+2)(2n+3)) = 5(5n−3)·C(3n,n)/((n+1)(2n+1)(2n+3)).

The ratio formula follows from C(3n+3,n+1)/C(3n,n) = 3(3n+1)(3n+2)/(2(n+1)(2n+1)). ∎

## Verification

`scripts/top1000/check_a341920.py` checks:

* that Tutte's census formula agrees with the A341917 formula;
* that the substitution reproduces the A341920 data;
* that the closed form holds for n < 40;
* the three binomial simplifications, symbolically (sympy) and directly for small n.

## References

* W. T. Tutte, A census of planar triangulations, Canad. J. Math. 14 (1962) 21–38.
* P. N. Rathie, A census of simple planar triangulations, J. Combin. Theory B 16 (1974) 134–138.
