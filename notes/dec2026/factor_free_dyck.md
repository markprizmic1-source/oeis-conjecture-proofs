# Factor-free Dyck words: Bala's generating-function conjectures

Mark Vladimir Prizmic, December 2026. Covers A274052, A274244, A274256 (slope k/2) and A274257, A274258, A274259 (slope k/3). The argument works for every slope β/α.

**Conjecture (Bala, 2020).** Let θ_n be the number of factor-free Dyck words (in Duchon's sense) of slope β/α and length mn, with m = α + β and gcd(α, β) = 1. Let F(t) = Σ θ_n tⁿ. Then

    [tⁿ] F(t)^{mn} = C(mn, αn)  for all n,

or equivalently F = (t / Rev(t·E(t)))^{1/m}, where E(t) = exp(Σ_{n≥1} C(mn, αn) tⁿ/n).

**Theorem.** The conjecture holds for every coprime pair (α, β).

## Proof
Let D(t) = Σ φ_n tⁿ, where φ_n counts all Dyck words of that slope and length.

1. **Bizley's formula:** log D(t) = Σ_{n≥1} C(mn, αn) tⁿ/(mn). So E = D^m.
2. **Duchon's identity** (Discrete Math. 225 (2000), eq. (1.2) as quoted by Birmajer–Gil–Weiner, Discrete Appl. Math. 244 (2018)):

       φ_n = [tⁿ] F(t)^{1+mn} / (1+mn).

   By Lagrange inversion this is equivalent to D(t) = F(u), where u = t·F(u)^m. Equivalently, u = t·D(t)^m, so D(t) = F(t·D(t)^m).
3. **The coefficient formula.** Write t = u·Φ(u) with Φ = D(t)^{−m} viewed as a series in u. By Lagrange–Bürmann,

       [tⁿ] F(t)^{mn} = (1/n) [u^{n−1}] (mn·D^{mn−1}·D′)·D^{−mn} = m·[u^{n−1}] (log D)′ = mn·[uⁿ] log D = C(mn, αn).

   The last step uses Bizley's formula.
4. **The reversion form.** Let y = Rev(t·D(t)^m), so t = y·D(y)^m. Then by step 2, F(t) = F(y·D(y)^m) = D(y). Hence F(t)^m = D(y)^m = t/y. ∎

**Check.** `scripts/factor_free_check.py` computes F from D(t) = F(t·D(t)^m). For all six sequences it reproduces the OEIS terms through n = 9 and confirms [tⁿ]F^{mn} = C(mn, αn).

**Remark.** The theorem is a short consequence of Duchon's and Bizley's classical results. The OEIS pages list the generating function as conjectural, apparently because the identity (1.2) was not linked there.
