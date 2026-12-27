# Three classical conditional results that follow from OpenAI's December 2026 claims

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

## Prior-art check

As of 27 Dec 2026, searches of Zenodo, arXiv and the web turned up no claim of any of the three corollaries.

Archived: DOI 10.5281/zenodo.25684961 (release snapshot-2026-12-27e).
