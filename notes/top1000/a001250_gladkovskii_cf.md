# A001250 — S. N. Gladkovskii's conjectural continued fraction (Nov 19 2013)

**Status:** corrected. As printed, the conjecture refers to an undefined Q(k+1), and it is off by one in the offset. Reading Q as T, the continued fraction equals Σ_{n≥0} a(n+1)xⁿ rather than Σ a(n)xⁿ. That corrected statement is proved below.

## Statement

The entry reads: "G.f.: conjecture: 2*T(0)/(1-x) - 1, where T(k) = 1 - x^2*(k+1)*(k+2)/(x^2*(k+1)*(k+2) - 2*(1-x*(k+1))*(1-x*(k+2))/Q(k+1))". With Q = T:

**Theorem.** 2T(0)/(1−x) − 1 = Σ_{n≥0} a(n+1) xⁿ = 1 + 2x + 4x² + 10x³ + 32x⁴ + ⋯. Hence the g.f. of A001250 is 1 + x(2T(0)/(1−x) − 1).

The printed form, read as Σ a(n)xⁿ, already fails at x¹ (2 instead of 1).

## Proof

Let E_n = A000111(n) be the zigzag numbers and Z(x) = Σ_{n≥0} E_{n+1}xⁿ. Since a(1) = 1 and a(n) = 2E_n for n ≥ 2, Σ_{n≥0} a(n+1)xⁿ = 2Z(x) − 1. So we must show Z = T(0)/(1−x).

**Step 1 (J-fraction).** Z(x) = 1/(1 − x − 1·x²/(1 − 2x − 3x²/(1 − 3x − 6x²/(1 − ⋯)))), i.e. bₙ = n+1 and λₙ = n(n+1)/2.

* The e.g.f. of E_{n+1} is (tan z + sec z)′ = 1/(1 − sin z).
* Take the Meixner–Pollaczek polynomials with λ = 1 and φ = π/4 (Koekoek–Lesky–Swarttouw §9.7). They are orthogonal for the positive weight e^{−πx/2}|Γ(1+ix)|² = πx e^{−πx/2}/sinh(πx). Their monic recurrence is x pₙ = p_{n+1} − (n+1)pₙ + ½n(n+1) p_{n−1}.
* By the standard transform ∫_ℝ e^{ax} x/sinh(πx) dx = ½ sec²(a/2) (|a| < π) with a = z − π/2, the normalized moments have e.g.f. 1/(2cos²(z/2 − π/4)) = 1/(1 + sin z).
* Reflecting x ↦ −x turns the recurrence into bₙ = n+1, λₙ = n(n+1)/2, and the moments into E_{n+1}. By the moment–J-fraction correspondence (Flajolet 1980), Step 1 follows.

**Step 2 (rewriting).** Let J_k = 1/(1 − (k+1)x − λ_{k+1}x² J_{k+1}) be the tails, so Z = J₀, and put T_k = (1 − (k+1)x) J_k. Dividing numerator and denominator by 1 − (k+1)x and using J_{k+1} = T_{k+1}/(1 − (k+2)x),

  T_k = 1/(1 − ρ_k T_{k+1}),  ρ_k = (k+1)(k+2)x²/(2(1−(k+1)x)(1−(k+2)x)).

With u = x²(k+1)(k+2) and v = 2(1−x(k+1))(1−x(k+2)) we have 1 − u/(u − v/T′) = v/(v − uT′) = 1/(1 − (u/v)T′). So T_k satisfies Gladkovskii's recursion exactly. Since ρ_k = O(x²), the recursion fixes T₀ as a formal power series. Therefore T(0) = T₀ = (1 − x)Z, and 2T(0)/(1−x) − 1 = 2Z − 1 = Σ a(n+1)xⁿ. ∎

## Verification

`scripts/top1000/check_a001250.py` checks:

* the continued fraction (Q = T) against Σ a(n+1)xⁿ for 40 terms, and that the printed offset fails;
* the J-fraction of Z for 19 levels;
* the e.g.f. 1/(1 − sin z);
* numerically, the Meixner–Pollaczek moments.

## References

* R. Koekoek, P. A. Lesky, R. F. Swarttouw, *Hypergeometric Orthogonal Polynomials and Their q-Analogues*, Springer 2010, §9.7.
* P. Flajolet, Combinatorial aspects of continued fractions, Discrete Math. 32 (1980) 125–161.
