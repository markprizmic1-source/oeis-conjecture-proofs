# A109143: the growth constant of the cube root of the E6 theta series

**Bonus item.** Rank 1029, outside the top 1000.

**Status:** Le Duy Phuc's conjecture for d is proved. The proof gives the constant c as well.

Script: `scripts/top1000/check_a109143.py`.

## Statement

A109143 is the cube root of Θ_{E6}(q) = 1 + 72q + 270q² + ⋯ (A004007). V. Kotesovec (2017) found numerically that

a(n) ~ −(−1)^n·c·d^n/n^{4/3}, with d = 68.19260413… and c = 0.24167978…

Le Duy Phuc (Nov 2026) conjectured d = exp((2π/√3)·Re F(3/2)/F(−1/2)), where F(z) = ₂F₁(1/3, 2/3; 1; z).

## Proof

Let a(q) = Σ q^{m²+mn+n²} and c(q)³ = 27q·∏(1−q^{3k})⁹/(1−q^k)³ be the Borweins' cubic theta functions. Put x = c³/a³.

**1. Θ_{E6} = a³ + 2c³.**

- Both sides lie in M_3(Γ₀(3), χ_{−3}), which has dimension 2.
- Their first two coefficients agree, which is enough by the Sturm bound.
- The script also checks 37 coefficients against A004007.

So Θ_{E6} = a³(1 + 2x).

**2. Exactly one orbit of zeros, and it is simple.**

- The valence formula for weight 3 on Γ₀(3) (index 4) gives a weighted zero count of 3·4/12 = 1. Characters do not affect this; replace f by a suitable power.
- Θ_{E6} does not vanish at the cusp ∞ (its constant term is 1).
- It does not vanish at the cusp 0 either. By Poisson summation, Θ_{E6}|S is a multiple of the dual-lattice theta series Θ_{E6*} = 1 + 54q^{2/3} + ⋯.
- So the zeros in H form one Γ₀(3)-orbit. That orbit is either a simple zero at a non-elliptic point or a triple zero at the elliptic point. The zero found in step 3 is not elliptic, so it is the whole orbit and it is simple.

**3. Locating the zero.** In the signature-3 theory, for 0 < x < 1,

- a = F(x), and
- q = exp(−(2π/√3)·F(1−x)/F(x)), i.e. τ = (i/√3)·F(1−x)/F(x).

See Borwein–Borwein–Garvan (1994) and Berndt–Bhargava–Garvan, *Trans. AMS* 347 (1995).

The ratio τ(x) is a quotient of solutions of the hypergeometric equation, with exponent differences 0, 0 and 1/3 at x = 0, 1 and ∞. By Schwarz's theorem it maps the upper half x-plane conformally onto the hyperbolic triangle with vertices:

- i∞ (x = 0),
- 0 (x = 1),
- the elliptic point ρ = ½ + i/(2√3) (x = ∞).

Its inverse is the Hauptmodul x(τ). The side x ∈ (−∞, 0) maps onto the geodesic from i∞ to ρ, which is the line Re τ = ½. The script confirms the branch: Im F(3/2 + i0)/F(−1/2) = √3/2 to 60 digits.

Along that side x is real and monotone, running from 0 to −∞. It therefore equals −½ exactly once, at

τ₀ = ½ + i·Re F(3/2)/(√3·F(−1/2)), with t₀ = Im τ₀ = 0.672005….

There Θ_{E6} = a³(1 + 2x) = 0, and

q₀ = e^{2πiτ₀} = −exp(−(2π/√3)·Re F(3/2)/F(−1/2)) = −1/d.

As a check, Θ_{E6}(q₀) vanishes to 80 digits when evaluated through the convergent product and Lambert-series formulas.

**4. q₀ is the zero of smallest modulus.** The Ford fundamental domain of Γ₀(3) is {|Re τ| ≤ ½, |τ ± 1/3| ≥ 1/3}. τ₀ lies in it and strictly outside both isometric circles: |τ₀ − 1/3|² = 0.479 > 1/9.

So |cτ₀ + d| > 1 for every γ ∈ Γ₀(3) with c ≠ 0, and therefore Im γτ₀ < Im τ₀. Every other zero of Θ_{E6}(q) in |q| < 1 thus has modulus strictly greater than |q₀|.

**5. Transfer.** Near q₀, write Θ_{E6} = (1 − q/q₀)·g(q). Here g is analytic and nonzero on a disk slightly larger than |q| ≤ |q₀|, and g(q₀) = −q₀·Θ′_{E6}(q₀). Singularity analysis of (1 − q/q₀)^{1/3}·g^{1/3} gives

a(n) ~ −(−1)^n·c·d^n/n^{4/3}, with d = 1/|q₀| as conjectured, and c = (Θ′_{E6}(q₀)/d)^{1/3}/|Γ(−1/3)| = 0.24167978217100005872417….

This c agrees with Kotesovec's value to all 25 digits computed. ∎

## Checks

- Θ_{E6} = a³ + 2c³ checked against A004007 (37 terms).
- The cube root reproduces all of A109143's data.
- d matches Kotesovec's 75-digit value.
- The branch identity, the zero at q₀ and its simplicity are confirmed numerically.
- τ₀ lies in the Ford domain.
- The ratios a(n+1)/a(n) drift toward −d: −66.65 at n = 58, consistent with an O(1/n) correction.
