# A258900 and A258924: Kotesovec's constants for the generalized sines

**Bonus item.** A258900 is ranked 2206, outside the top 1000. Its sibling A258924 (the p = 5 case) is unranked and carries the same kind of conjecture.

**Status:** 1 of the items here already have complete Lean proofs or disproofs in the Open Math Agents repository, and are not counted as new results: A258924. Still new here: A258900.

**Prior art (Open Math Agents).** The Open Math Agents repository (github.com/open-math-agents; snapshot of 2 Dec 2026, 08:48 UTC, before this run started) contains complete Lean proofs or disproofs for A258924, in `proofs/oeis-aNNNNNN.lean` (`OMA.solution` or `OMA.disproof`). Those proofs predate this run. I missed them in my first prior-art check, which searched the proof filenames case-sensitively. The arguments and computations below are independent and agree with them.


Script: `scripts/top1000/check_a258900_a258924.py`.

## Statement

For p = 4 (A258900) and p = 5 (A258924), let S = S_p be the series reversion of

F(y) = ∫_0^y (1 − t^p)^{−1/p} dt, and write S(x) = Σ a(n) x^{pn+1}/(pn+1)!.

V. Kotesovec (Sep 2026) gave the growth rates and conjectured the constants:

- **A258900:** a(n) ~ −c·2^{14n}·n!⁴/(π^{4n}·n^{17/6}), with c = Γ(1/3)/(2^{8/3}·3^{1/6}·π^{13/6}).
- **A258924:** a(n) ~ −c·5^{10n}·sin(π/5)^{5n}·n!⁵/(π^{5n}·n^{13/4}), with c = Γ(1/4)/(2^{29/8}·(5−√5)^{1/8}·π^{11/4}).

## Proof (general p ≥ 3)

**1. Reduction to T.** Put C = (1 − S^p)^{1/p} and T = S/C. Formula (6) of the entries says T is the reversion of

G(T) = ∫_0^T dt/(1 + t^p).

Equivalently T′ = 1 + T^p, and S = T·(1 + T^p)^{−1/p}.

**2. Where S is singular.** Substitute u = t^p. Then G = (1/p)∫ u^{1/p−1} du/(1+u) is a Schwarz–Christoffel map with three vertices:

- angle π/p at G(0) = 0;
- angle 0 at the pole t = e^{iπ/p} (u = −1), a vertex at infinity;
- angle π(1 − 1/p) at G(∞) = K, where K = ∫_0^∞ dt/(1+t^p) = (π/p)/sin(π/p).

So G maps the sector 0 < arg t < π/p conformally onto the half-strip {s + λe^{iπ/p} : 0 < s < K, λ > 0}. By reflection and the symmetry T(ωx) = ωT(x), with ω = e^{2πi/p}, the following hold:

- T is analytic in |x| < K.
- T is analytic on the circle |x| = K except at the points Kω^j. The rest of the arc 0 < arg x < π/p lies inside the half-strip, because Im(e^{−iπ/p}(Ke^{iφ} − K)) > 0 for 0 < φ < π/p.
- T extends analytically to a Δ-domain at each Kω^j, since the interior angle there is 2π − 2π/p > π.

S is singular only where T = ∞. Where 1 + T^p = 0, the integrand of G has a pole, so G(T) → ∞ there, and these points cannot occur at finite x.

**3. Local expansion.** Put w = 1/T. Then

K − x = ∫_0^w s^{p−2} ds/(1 + s^p) = w^{p−1}/(p−1) + O(w^{2p−1}),

and S = (1 + w^p)^{−1/p}. Hence

S = 1 − (1/p)·((p−1)(K−x))^{p/(p−1)} + O((K−x)^{2p/(p−1)}),

a convergent Puiseux expansion in powers of (K−x)^{p/(p−1)}.

**4. Transfer.** Apply Flajolet–Sedgewick Thm VI.5 to the p conjugate singularities. Because S(ωx) = ωS(x), the contributions add up for m ≡ 1 (mod p), giving

[x^{pn+1}]S ~ −(p−1)^{p/(p−1)}·K^{p/(p−1)}·K^{−(pn+1)}·(pn+1)^{−(2p−1)/(p−1)}/Γ(−p/(p−1)).

Note that Γ(−p/(p−1)) > 0, so a(n) < 0 for large n.

**5. Stirling.** Multiplying by (pn+1)! and expanding with Stirling's formula gives

a(n) ~ −c_p·(p/K)^{pn}·n!^p·n^{−(2p−1)/(p−1) + 3/2 − p/2},

with

c_p = (p−1)^{p/(p−1)}·K^{1/(p−1)}·p^{−(2p−1)/(p−1)}·p·√(2πp)·(2π)^{−p/2}/Γ(−p/(p−1)).

**6. p = 4.**

- K = π/2^{3/2}, so (p/K)^{4n} = 2^{14n}/π^{4n}.
- The exponent of n is −17/6.
- Γ(−4/3) = (9/4)·Γ(2/3) and Γ(1/3)·Γ(2/3) = 2π/√3.

Together these give c_4 = Γ(1/3)/(2^{8/3}·3^{1/6}·π^{13/6}). ∎

**7. p = 5.**

- K = (π/5)/sin(π/5), with sin(π/5)² = (5−√5)/8.
- The exponent of n is −13/4.
- Γ(−5/4) = (16/5)·Γ(3/4) and Γ(1/4)·Γ(3/4) = π√2.

The powers of 5 cancel, and c_5 = Γ(1/4)/(2^{29/8}·(5−√5)^{1/8}·π^{11/4}). ∎

## Checks

- Exact series (via T′ = 1 + T^p and Miller recurrences) reproduce both data sequences: up to n = 45 for p = 4 and n = 36 for p = 5.
- The derived c_p agree with Kotesovec's closed forms to 40 digits.
- a(n)/(main term) equals 0.99520 at n = 45 for p = 4 and 0.99153 at n = 36 for p = 5, approaching 1 at rate O(1/n).
- The two-term local expansion of S matches high-precision values as x → K.
