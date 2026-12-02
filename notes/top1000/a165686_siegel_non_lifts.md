# A165686: Barker's generating function for genus-2 Siegel cusp forms that are not Saito–Kurokawa lifts

**Status:** Proved. C. Barker's conjectured g.f. (2013) follows from three classical results: Igusa's structure theorem, surjectivity of the Siegel Φ-operator, and the dimension of the Maass space. Given those, the claim is an exact identity of rational functions.

Script: `scripts/top1000/check_a165686.py`.

## Statement

The entry defines a(k), for k > 1, as the number of Siegel cusp forms of genus 2 and weight 2k that are not Saito–Kurokawa lifts:

a(k) = dim S_{2k}(Γ₂) − dim S_{4k−2}(SL₂(ℤ)) = A165684(k) − A008615(2k−5).

Barker conjectured that

Σ_{k≥1} a(k)·x^k = −x^{10}·(x⁷ + x⁶ − x² − x − 1) / ((1−x²)(1−x³)(1−x⁵)(1−x⁶)).

## Proof

1. **Igusa (1962).** The even-weight Siegel modular forms for Γ₂ = Sp₄(ℤ) form the polynomial ring ℂ[ψ₄, ψ₆, χ₁₀, χ₁₂] in four algebraically independent generators. Hence

   Σ_k dim M_{2k}(Γ₂)·x^k = 1/((1−x²)(1−x³)(1−x⁵)(1−x⁶)).

2. **Siegel Φ-operator.** Φ maps M_{2k}(Γ₂) onto M_{2k}(SL₂(ℤ)): it sends ψ₄ to E₄ and ψ₆ to E₆, which generate the even-weight elliptic modular forms. Its kernel is S_{2k}(Γ₂). Since Σ_k dim M_{2k}(SL₂)·x^k = 1/((1−x²)(1−x³)),

   Σ_k dim S_{2k}(Γ₂)·x^k = −x⁵·(x⁶ − x − 1)/((1−x²)(1−x³)(1−x⁵)(1−x⁶)).

   This is the g.f. listed in A165684.

3. **Saito–Kurokawa lifts.** By Maass, Andrianov, Zagier and Kohnen, the Maass space inside S_{2k}(Γ₂) is isomorphic to S_{4k−2}(SL₂(ℤ)). The elliptic cusp forms have Σ_m dim S_{2m}(SL₂)·y^m = y⁶/((1−y²)(1−y³)). Taking the odd-index part and substituting y² = x gives Σ_k dim S_{4k−2}(SL₂)·x^k as a rational function. Its coefficients are A008615(2k−5).

4. **Subtraction.** Subtracting step 3 from step 2 gives exactly Barker's rational function. The script checks this as an exact identity of rational functions. ∎

## Checks

- The series reproduces all 29 terms of the data.
- It agrees with the formula A165684(k) − A008615(2k−5) for k < 60.
- The elliptic dimension series agrees with A008615 for weights below 160.
