# Three short proofs: A000275, A180048, A230059

Mark Vladimir Prizmic, December 2026.

## A000275: Bala's formula 1 = Σ_{n≥0} a(n) xⁿ Σ_{k≥0} C(n+k,k)² (−x)^k
Here Σ a(n) xⁿ/n!² = 1/J₀(2√x), and J₀(2√x) = Σ_k (−1)^k x^k/k!².

The coefficient of x^N on the right-hand side is

    Σ_{n+k=N} a(n) C(N,k)² (−1)^k = N!² Σ_{n+k=N} (a(n)/n!²)·((−1)^k/k!²) = N!² [x^N] (J₀(2√x)⁻¹ · J₀(2√x)) = δ_{N,0}. ∎

(The identity is just the binomial-convolution form of 1/J₀ · J₀ = 1.)

## A180048: p(n) = w·p(n−1) + n·p(n−2)
Let A_n/B_n be the n-th convergent of 1/(w + 2/(w + 3/(w + ⋯))), whose partial numerators are a_n = n and partial denominators are w.

- **Recurrence.** The Wallis–Euler recurrences give B_n = w·B_{n−1} + n·B_{n−2}, with B₀ = 1 and B₁ = w.
- **Coprimality.** The determinant formula A_n B_{n−1} − A_{n−1} B_n = (−1)^{n−1} a₁⋯a_n = ±n! is a nonzero constant. So any common factor of A_n and B_n in Q[w] divides a constant, and A_n, B_n are coprime.
- **Conclusion.** B_n is monic, so it is the reduced (monic) denominator of the n-th convergent, and the triangle's rows satisfy p(n) = w·p(n−1) + n·p(n−2). This also gives Deléham's T(n,k) = T(n−1,k−1) + n·T(n−2,k). ∎

## A230059: a(n) = ⌊((n−1)² − 1)/12⌋ for n > 1, and g.f. x⁵(1+x−x²)/((1−x)(1−x²)(1−x³))
The sequence is *defined* as the Broadhurst–Kreimer prediction: D_{w,3} with w = 2n+1, where

    Π_{w,d} (1 − x^w y^d)^{D_{w,d}} = 1 − A·y + B·y² − B·y⁴,
    A = x³/(1−x²),  B = x¹²/((1−x⁴)(1−x⁶)).

So the two "conjectural" formulas are claims about this definition, and they can be proved.

1. Take −log of both sides and compare y³ coefficients. With u = Ay − By² + By⁴, the y³ part of u + u²/2 + u³/3 is A³/3 − AB. On the product side, the y³ part is Σ_w D_{w,3} x^w + (1/3)Σ_w D_{w,1} x^{3w}.
2. The y¹ coefficient gives Σ_w D_{w,1} x^w = A.
3. Hence Σ_w D_{w,3} x^w = A³/3 − AB − A(x³)/3 = x¹¹(1+x²−x⁴)/((1−x²)(1−x⁴)(1−x⁶)), after cancellation.
4. Every exponent is odd. Substituting x² = t and dividing by x gives Σ a(n) tⁿ = t⁵(1+t−t²)/((1−t)(1−t²)(1−t³)), which is the conjectured g.f.
5. The coefficients form a quasi-polynomial of degree 2 and period 6, and so does ⌊((n−1)²−1)/12⌋. Two such quasi-polynomials that agree at 3 consecutive values of n in each residue class mod 6 agree everywhere. The two sides agree for n = 1..38 (`scripts/a230059.py`). ∎

Mathar's question there (whether A230059 = A340445) is a separate matter and is not addressed here.
