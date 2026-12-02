# Le Duy Phuc's closed forms for the constant c (algebraic generating functions): 20 conjectures proved

**Bonus item.** Ranks 1002–1370, outside the top 1000.

**Status:** Proved: 20 algebraic cases, plus 7 more (A212383, A200757, A187925, A082489, A229049, A075514, A246455) in the section at the end. In each case the conjectured closed form for c is an exact algebraic identity in the number field ℚ(ρ), where ρ = 1/d. The asymptotic form itself is also justified.

A-numbers: A200029, A200030, A200755, A216447, A218250, A023433, A101786, A122446, A198888, A198951, A198953, A199874, A200028, A200074, A200075, A200725, A216490, A216617, A218251, A101785.

Scripts:
- `scripts/top1000/check_ldp_constants.py`: verifier.
- `scripts/top1000/run_ldp_batch.py`: runs all 20 items.
- `scripts/top1000/run_ldp_branch.py`: branch check.

## The conjectures

Each entry has Kotesovec's asymptotic formula, a(n) ~ c·dⁿ/n^(3/2) or a(n) ~ c·dⁿ/(√π·n^(3/2)), with d and c given numerically. Le Duy Phuc (Nov 2026) conjectured closed forms for c in terms of d, "agreeing with N digits". These have the form c = √(Q(d)/(K·π)), c = √(Q(d))/K, or "c = r/√π (or r), where r is the positive root of S(r)".

## Method

Let P(x, y) = 0 be the equation of the generating function, with y = A(x).

**1. The singular point.** At the dominant singularity ρ = 1/d the point (ρ, τ) solves P = P_y = 0, and ρ is a root of the discriminant R(x) = Res_y(P, P_y). We take the irreducible factor m(x) of R that vanishes at ρ. The first subresultant of P and P_y gives τ as a rational function of ρ.

**2. The constant.** Near (ρ, τ),

P_x·(x − ρ) + ½·P_yy·(y − τ)² ≈ 0,

so y = τ − √(2ρP_x/P_yy)·√(1 − x/ρ) + O(1 − x/ρ). Since [xⁿ]√(1 − x/ρ) ~ −ρ^(−n) n^(−3/2)/(2√π), we get

c² · π = α (normalization c·dⁿ/n^(3/2)), or c² = α (normalization c·dⁿ/(√π·n^(3/2))), where α = ρ·P_x(ρ,τ) / (2·P_yy(ρ,τ)) ∈ ℚ(ρ).

**3. The exact identity.** The conjectured value of α is either Q(d)/K with d = 1/ρ, or a root r² of S. In each case we form the numerator of (α − conjectured value), or of S̃(α) with S(r) = S̃(r²), as a polynomial in x. We then reduce it modulo m(x). The remainder is **0** in all 20 cases, so the conjectured α is exactly a conjugate of the true one. The right conjugate is fixed by 90-digit numerical agreement, together with agreement with Kotesovec's decimal for c.

**4. The asymptotic form is legitimate.** Three facts give a(n) ~ c·dⁿ n^(−3/2) with this c:

- **The branch is singular at ρ.** The power-series branch, continued numerically from y(0) = 1 along [0, ρ), tends to the double root τ. At x = ρ(1 − 10⁻⁸) the distance is about 10⁻⁴, the square-root scale. So ρ is a square-root branch point of A.
- **No other singularity on |x| = ρ.**
  - For 19 of the 20 equations, every other root of R(x) and of lc_y(P), apart from x = 0 where A is analytic, has modulus larger than ρ.
  - For A218251 there is one smaller root, ξ = −0.20962. A has nonnegative coefficients, so by Pringsheim a singularity at |ξ| would force a singularity at +0.20962, which is not a candidate. Hence A is analytic at ξ, and ρ = 0.2373 is again the unique dominant singularity.
- **Transfer.** The transfer theorem then gives the asymptotic form, with the constant computed in step 2.

As a numerical cross-check, a(n)/(c·dⁿ n^(−3/2)) is 0.97–0.997 at n = 150 and 0.987–0.998 at n = 300, approaching 1 at the expected rate O(1/n).

## Results

| A-number | equation | normalization | deg m(x) | d | identity exact |
|---|---|---|---|---|---|
| A200029 | `A = x^3*A + x^2*A^2 + x*A^3 + 1` | c·dⁿ/n^(3/2) | 9 | 7.406436316923 | yes |
| A200030 | `A = x^3*A - 2*x^2*A^2 + x*A^3 + 1` | c·dⁿ/n^(3/2) | 6 | 5.04628569865058 | yes |
| A200755 | `A = -x^2*A^2 + x*A^3 + 1` | c·dⁿ/n^(3/2) | 4 | 5.99115110767432 | yes |
| A216447 | `A = (x^2*A^2 + 1)*(x*A^2*(1 - x) + 1)` | c·dⁿ/n^(3/2) | 5 | 4.54477579258767 | yes |
| A218250 | `A = (x*A + 1)*(x^2*A + 1)^2` | c·dⁿ/n^(3/2) | 5 | 3.36196306129627 | yes |
| A023433 | `x^3*A^2 - (1-x+x^3+x^4)*A + 1 = 0` | c·dⁿ/n^(3/2) | 5 | 2.04235058983061 | yes |
| A101786 | `A = x*A/(-2*x^2*A^2 + 1) + 1` | c·dⁿ/(√π·n^(3/2)) | 4 | 3.90272705524048 | yes |
| A122446 | `A = 2*x^2*(A^2 - A) + x*A^2 + 1` | c·dⁿ/(√π·n^(3/2)) | 4 | 4.79753651416017 | yes |
| A198888 | `A = (x*A + 1)*(x^3*A^4 + 1)` | c·dⁿ/(√π·n^(3/2)) | 5 | 3.68636787804764 | yes |
| A198951 | `A = (x*A + 1)*(x^3*A^3 + 1)` | c·dⁿ/n^(3/2) | 3 | 3.2340760206097 | yes |
| A198953 | `A = (x*A + 1)*(x*A^3 + 1)` | c·dⁿ/(√π·n^(3/2)) | 5 | 10.5255382776611 | yes |
| A199874 | `A = (x*A^2 + 1)*(x^2*A^2 + 1)` | c·dⁿ/n^(3/2) | 5 | 5.28245622984336 | yes |
| A200028 | `A = x^3*A + 2*x^2*A^2 + x*A^3 + 1` | c·dⁿ/n^(3/2) | 6 | 7.91822991494346 | yes |
| A200074 | `A = (x*A^2 + 1)*(x^2*A + 1)` | c·dⁿ/n^(3/2) | 7 | 4.7705399854051 | yes |
| A200075 | `A = (x*A^2 + 1)*(x^2*A^3 + 1)` | c·dⁿ/(√π·n^(3/2)) | 4 | 5.89828930084514 | yes |
| A200725 | `A = (x^2 + 1)*(x*A^3 + 1)` | c·dⁿ/n^(3/2) | 7 | 7.15350295650572 | yes |
| A216490 | `A = x^3*A^5 + x*A^2 + 1` | c·dⁿ/n^(3/2) | 3 | 4.9527745920835 | yes |
| A216617 | `A = (x^2*A + 1)*(x*A^2*(1 - x) + 1)` | c·dⁿ/n^(3/2) | 6 | 3.87819070529141 | yes |
| A218251 | `A = (x*A + 1)^2*(x^3*A + 1)` | c·dⁿ/n^(3/2) | 7 | 4.21429839439676 | yes |
| A101785 | `A = x*A/(-x^2*A^2 + 1) + 1` | c·dⁿ/(√π·n^(3/2)) | 4 | 3.2287049510945 | yes |

## Suggested edits

In each entry, replace "Conjecture: in the asymptotic formula above, c = … (agrees with N digits)" with "In the asymptotic formula above, c = …", and cite this proof. At ρ = 1/d, the constant c² equals ρ·P_x/(2π·P_yy) at the double root of P(ρ, y); this is an exact identity in ℚ(d).

## Seven further cases (added in the same run)

The same type of conjecture (Le Duy Phuc, Nov 2026) is also proved for seven more entries.

**Two more algebraic generating functions** (`scripts/top1000/run_ldp_batch2.py`, same method as above):

| A-number | equation | normalization | deg m(x) | d | identity exact |
|---|---|---|---|---|---|
| A212383 | `A = 1 + x*A/(1 - (x*A)^3)` | c·dⁿ/n^(3/2) | 6 | 2.91702044975530 | yes |
| A200757 | `F = x + (x+F)^2/(1-x-F) - F^2/(1-F)`, F(0) = 0 | c·dⁿ/n^(3/2) | 3 | 8.22469154097786 | yes |

For both, ρ is the unique potential singularity of minimal modulus (next modulus 0.508 and 1.930), and the series branch tends to τ.

**Central coefficients, A187925** (a(n) = [xⁿ](1+x+x²+x³+x⁴)ⁿ ~ c·dⁿ/√n; `scripts/top1000/check_a187925.py`).

- The large-powers saddle point is x₀ > 0 with xF′ = F, i.e. 3x⁴ + 2x³ + x² − 1 = 0, and d = F(x₀)/x₀.
- Since h″(x₀) = F″/F, we get c² = F(x₀)/(2π·x₀²·F″(x₀)).
- The conjecture, c² = (3834d³ − 2413d² − 3975d + 66075)/(635800π), holds exactly in ℚ(x₀): the remainder is 0.
- F has nonnegative coefficients and is aperiodic, so the saddle is the unique dominant one.

**Single binomial sums: A082489, A229049, A075514** (`scripts/top1000/check_ldp_binomial_sums.py`).

Write a(n) = Σ_k T(n,k) with T a product of factorials Γ(αn + βk + γ + 1)^ε, and A = α + βκ. Stirling's formula and Laplace's method at the interior maximum κ₀ give:

- the saddle equation ∏ A^(εβ) = 1;
- d = ∏ A^(εα);
- a(n) ~ dⁿ · n^(s+1/2) · g(κ₀) · √(2π/|φ″(κ₀)|), where φ = Σ εA·log A, g = (2π)^(Σε/2) ∏ A^(ε(γ+1/2)), and s = Σ ε(γ + 1/2).

In each case the n-exponent agrees with the entry, φ″(κ₀) < 0, and the conjectured c is exact in ℚ(κ₀):

| A-number | T(n,k) | n-exponent | deg κ₀ | conjecture | exact |
|---|---|---|---|---|---|
| A082489 | ∏_{j=0..4} C(n+jk, k) | −2 | 5 | c = √((−72d⁴ + 225344d³ + 49360d² + 561d − 193)/π⁴)/100 | yes |
| A229049 | ∏_{j=0..5} C(n+jk, k) | −5/2 | 6 | c = r/π^(5/2), with r the positive root of the degree-12 polynomial | yes |
| A075514 | C(n,k)·C(n+k,k+1)²·C(n+k,k) | −3/2 | 4 | c = √((1288d³ − 90921d² − 64619d − 10453)/(421572π³)) | yes |

As a numerical check, a(400)/(c·d⁴⁰⁰/400²) = 0.99900 for A082489.

**A double sum, A246455** (`scripts/top1000/check_a246455.py`).

Here a(n) = Σ_{k,j} M² 2^j with M = (n−k)!/(k!·j!·(n−2k−j)!). Use the two-dimensional Laplace method with κ = k/n, λ = j/n and μ = 1 − 2κ − λ.

- **Saddle equations:** μ² = κ(1−κ) and μ = λ/√2. These have an exact radical solution with 0 < κ < 1/2.
- **Growth constant:** d = ((1−κ)/μ)², a root of d⁴ − 10d³ + 19d² − 10d + 1.
- **Constant:** a(n) ~ dⁿ·G/(2πn·√det(−H)), where G = (1−κ)/(κλμ) and H is the Hessian of φ, which is negative definite at the saddle.

The conjecture c = √(d³ − 5d² + d)/(8π) is G²/det(−H) = (d³ − 5d² + d)/16. The minimal polynomial of the difference is z, so the difference is exactly 0.

Checks: a grid search confirms that the saddle is the global maximum. The ratio a(n)/(c·dⁿ/n) is 0.99810 at n = 100 and 0.99904 at n = 200.

**Not done.** One case of this family remains: A243412, for which no algebraic equation is stated in the entry.
