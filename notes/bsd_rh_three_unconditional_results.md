# Six classical conditional results that follow from OpenAI's December 2026 claims

*Mark Vladimir Prizmic, 27 December 2026*

> **Status.** Every result here assumes theorems that OpenAI claimed in December 2026 preprints that have not been refereed. "Unconditional" below means "conditional only on those claims". Where a certificate was not re-run by us, this is stated.

Inputs are claims of OpenAI's 19 December 2026 release (github.com/openai/math, history.md), taken as true and not yet refereed:

- **(RH)** the Riemann hypothesis for L(E, s) for every elliptic curve E/Q;
- **(BSD-r)** rank E(Q) = ord_{s=1} L(E, s) for every E/Q;
- **(Ш)** finiteness of Ш(A/K) for every abelian variety A over a number field K.

The first two are formalized in Lean (Comparator challenges `EllipticCurveRiemannHypothesis` and `BSDRank`; Sutherland reported 48/48 checks passing on 20 Dec 2026).

## 1. Ranks are O(log N / log log N)

Mestre (*Formules explicites et minorations de conducteurs de variétés algébriques*, Compositio Math. 58 (1986)) proved, assuming RH for L(E, s), that the analytic rank satisfies

  r_an(E) ≪ log N_E / log log N_E,

with an explicit constant. Later refinements give (1/2 + o(1)). By (RH) and (BSD-r):

**Corollary 1.** For every E/Q of conductor N ≥ 3, rank E(Q) ≪ log N / log log N, unconditionally.

Before this, the best unconditional bound came from 2-descent and was only O(log N).

## 2. High rank is superexponentially rare

Heath-Brown (*The average analytic rank of elliptic curves*, Duke Math. J. 122 (2004); arXiv:math/0305114) proved, assuming only RH for the L-functions of elliptic curves, that the proportion of E/Q (ordered by naive height) with analytic rank ≥ R decreases faster than exponentially in R. By (RH) and (BSD-r):

**Corollary 2.** Ordered by height, the proportion of elliptic curves over Q with Mordell–Weil rank ≥ R decays faster than any exponential in R, unconditionally.

Bhargava–Shankar's unconditional Selmer averages give only exponential decay. Heath-Brown's other result, average analytic rank ≤ 2, now becomes average rank ≤ 2. That is weaker than Bhargava–Shankar's unconditional 0.885, so it adds nothing.

## 3. Nonsquare Tate–Shafarevich groups are common

Poonen–Stoll (*The Cassels–Tate pairing on polarized abelian varieties*, Ann. of Math. 150 (1999); arXiv:math/9911267) proved that a positive proportion of hyperelliptic curves of even genus g ≥ 2 over Q have a Jacobian J whose #Ш(J) is not a square, provided Ш(J) is finite. They give about 13% for genus 2. By (Ш):

**Corollary 3.** A positive proportion of genus-2 (indeed, of all even-genus hyperelliptic) curves over Q have a Jacobian with finite Tate–Shafarevich group of non-square order, unconditionally.

Before this, nonsquare Ш was known only for individual examples, e.g. Stein's abelian varieties with #Ш = p·n².

## 4. Explicit Sato–Tate for semistable curves

Rouse–Thorner (*The explicit Sato–Tate conjecture and densities pertaining to Lehmer-type questions*, Trans. AMS 369 (2017); arXiv:1305.5283), Theorem 1.2, concerns a non-CM newform f of squarefree level N and even weight k ≥ 2 satisfying their Conjecture 1.1. For x ≥ 2 and every interval I = [α, β] ⊂ [0, π], with q(f) = N(k − 1),

  |π_{f,I}(x) − μ_ST(I) Li(x)| ≤ 3.33 x^{3/4} − 3 x^{3/4} log log x / log x + 202 x^{3/4} log q(f) / log x.

Conjecture 1.1 asks the following for every n ≥ 0. The proof uses n ≤ 2.41 x^{1/4}/log x.

- (a) conductor N^n;
- (b) the expected gamma factor;
- (c) the expected Euler factor at p | N;
- (d) a functional equation;
- (e) entireness;
- (f) RH for L(s, Sym^n f).

For f attached to a semistable non-CM elliptic curve E/Q (k = 2, N squarefree):

- **(a)–(e).** Newton–Thorne (*Symmetric power functoriality for holomorphic modular forms* I, II; Publ. IHÉS 2021) prove Sym^n f automorphic, cuspidal on GL_{n+1}, for every n, compatibly with local Langlands at every place.
  - At p ‖ N the local component is an unramified quadratic twist of Steinberg. Its n-th symmetric power is the corresponding twist of Steinberg on GL_{n+1}, which gives conductor p^n and the Euler factor in (c).
  - (b) comes from the archimedean component.
  - (d) and (e) are Godement–Jacquet for cuspidal representations. The case n = 0 is ζ itself.
- **(f)** is claimed in OpenAI's 19 Dec 2026 paper *The Riemann hypothesis for elliptic curves over Q and their symmetric powers*.

**Corollary 4.** For every semistable non-CM elliptic curve E/Q of conductor N, every interval I ⊂ [0, π] and every x ≥ 2, the displayed bound holds with k = 2. In particular, for log x ≥ N^{68}, the error is at most 3.33 x^{3/4}.

Rouse–Thorner's Lehmer-type results for τ(n) need RH for the symmetric powers of Δ, which OpenAI does not claim. They are not covered.

## 5. Goldfeld's conjecture fails over number fields

Dokchitser–Dokchitser (*Elliptic curves with all quadratic twists of positive rank*, Acta Arith. 137 (2009); arXiv:0802.4027) call E/K *lawful evil* when w(E/K) = −1 but w(E/L) = +1 for every quadratic extension L/K. These root-number statements are unconditional. Since w(E/L) = w(E/K)·w(E^d/K) for L = K(√d), every quadratic twist E^d/K then has root number −1.

Their examples are:
- 121C1 over Q(ζ₃, ∛(11m)) or Q(⁶√(−11m)), for m > 0 coprime to 11;
- 1849C1 over the sextic subfield of Q(ζ₄₃);
- 49A1 over Q(i).

Dokchitser–Dokchitser (*Root numbers and parity of ranks of elliptic curves*, J. reine angew. Math. 658 (2011); arXiv:0906.1815) prove that finiteness of Ш implies the parity conjecture for all elliptic curves over number fields. OpenAI's 19 Dec 2026 paper claims finiteness of Ш for every abelian variety over a number field.

**Corollary 5.** For each curve above, every quadratic twist E^d/K has odd, hence positive, Mordell–Weil rank. So the natural analogue of Goldfeld's conjecture (half of the twists have rank 0) is false over these number fields.

Numerical check (PARI): w(121C1/K) = −1 for K = Q(ζ₃, ∛11), and all 30 random quadratic twists E^d/K have w = −1. As a control, 11a1 over the same K gives a mix of signs (16 of 30 twists with −1).

## 6. Lang–Trotter upper bounds

Zywina (*Bounds for the Lang–Trotter conjectures*, arXiv:1508.07682) proves, assuming GRH for the Dedekind zeta function of every number field, the following for non-CM E/Q:

- **Theorem 1.2.** P_{E,a}(x) = #{p ≤ x : a_p(E) = a} ≪_E x^{4/5}/(log x)^{3/5}, and P_{E,0}(x) ≪_E x^{3/4}/(log x)^{1/2}.
- **Theorem 1.3(i).** For an imaginary quadratic k, the number of p ≤ x with Frobenius field k is ≪_E h_k^{−3/5} x^{4/5}/(log x)^{3/5} + x^{1/2}(log x)³.

His Section 2 uses Artin holomorphy only for abelian extensions, where it is known. OpenAI's 11 Dec 2026 preprint *The extended Riemann hypothesis for Dedekind zeta functions* claims exactly this GRH.

**Corollary 6.** Under OpenAI's ERH claim, Zywina's Theorems 1.2 and 1.3(i) hold with no further hypothesis. These improve the previously best GRH bounds of Murty–Murty–Saradha and Cojocaru–David by log factors.

This item uses OpenAI's 11–12 December release rather than the December 19–25 BSD release.

## Prior-art check

As of 27 Dec 2026, searches of Zenodo, arXiv and the web turned up no claim of any of these corollaries.

Archived: DOI 10.5281/zenodo.25684961 (snapshot-2026-12-27e, items 1–3); items 4–6 in DOI 10.5281/zenodo.25685397 (snapshot-2026-12-27f).
