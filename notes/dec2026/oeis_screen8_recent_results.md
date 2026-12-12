# OEIS entries affected by recent results (screen of 13 December 2026)

Mark Vladimir Prizmic, 13 December 2026.

OEIS entries whose comments still describe as open, conditional or conjectural something that a published or recently announced result settles, found by full-text search of the OEIS on 13 Dec 2026 and checked against our earlier queues. Each item says what settles it and how firm that is. None of these has been submitted to the OEIS yet (the account's three pending-edit slots are full).

**Status labels.** *Unconditional*: rests only on refereed or certified work. *Dirichlet GRH*: rests on GRH for Dirichlet L-functions, proved in Lean by Levent Alpöge (20 Nov 2026) and certified by the Lean FRO and the Mathlib Initiative (21 Nov 2026). *OpenAI claim*: rests on a result claimed in OpenAI's December 2026 release (github.com/openai/math, commit 0a7d702), which is a preprint and has not been refereed.

## 1. New result

**A003171 and A330165 are complete** (Dirichlet GRH). Full argument and script: [A003171_A330165_complete.md](A003171_A330165_complete.md).

## 2. Corrections from published work (unconditional)

- **A278837** says Chowla's conjecture (h(4n²+1) > 1 for prime 4n²+1 with n > 13) is open, citing Mollin (1996). It was proved by A. Biró, *Chowla's conjecture*, Acta Arith. 107 (2003), 179–194, doi:10.4064/aa107-2-5.
- **A308464** says Yokoi's conjecture might have one counterexample, which would also contradict GRH. It was proved unconditionally by A. Biró, *Yokoi's conjecture*, Acta Arith. 106 (2003), 85–104, doi:10.4064/aa106-1-6: Q(√(m²+4)), m²+4 squarefree, has class number 1 exactly for m = 1, 3, 5, 7, 13, 17.
- **A187773** (discriminants of norm-Euclidean complex cubic fields, 58 terms, keyword `full`) gives no reference for completeness. Bagger, Booker and Trudgian, *Determining norm-Euclidean complex cubic fields*, arXiv:2610.38073 (2026), prove that Cavallar and Lemmermeyer's list of 58 is complete.

## 3. Consequences of OpenAI's claimed results

- **A000931** (Padovan). Comment (Sondow–Zlobin): Zagier conjectured that a(n+3) is the dimension of the Q-span of the multiple zeta values of weight n. Terasoma and Deligne–Goncharov proved the upper bound. OpenAI claims the conjecture (`OAI.NumberTheory.Transcendence.MixedTate.ZagierMZV.zagier_conjecture`), so with that claim the dimension is exactly a(n+3).
- **A113788** (irreducible MZVs of weight n). Brown (2012) showed that motivic MZVs form a polynomial algebra with Hilbert series 1/(1 − x² − x³) and that the period map onto real MZVs is surjective. Zagier's dimension conjecture makes the dimensions equal, so the period map is an isomorphism and real MZVs form a polynomial algebra with a(n) generators in weight n, where ∏(1 − xⁿ)^(−a(n)) = 1/(1 − x² − x³); this matches the entry's Möbius/Perrin comment. OpenAI claim.
- **A270776** (smallest non-Wieferich prime to base n). Silverman, *Wieferich's criterion and the abc-conjecture*, J. Number Theory 30 (1988), 226–237: abc implies ≫ log x non-Wieferich primes ≤ x to every base a ≥ 2, so a(n) exists for every n. The entry cites only Broughan's stronger ABC-(k, ε) hypothesis. OpenAI claim (classical abc, `OAI.NumberTheory.ABC.abc`). Our Lean derivation (lean/non_wieferich) covers base 2 only.
- **A208242** (Nagell–Ljunggren perfect-power repunits). Bugeaud–Mignotte (Enseign. Math. 48 (2002), p. 148): abc implies finitely many solutions (their conjecture B). OpenAI claim.
- **A327248** (Walsh, simultaneous Pell equations): exponential growth under abc. OpenAI claim.
- **A238736** (balancing Wieferich primes): Dutta–Patel–Ray's bound uses abc over Q(√2). OpenAI's abc paper states that its height inequality gives abc over every fixed number field; the released Lean declarations (`OAI.NumberTheory.ABC.abc` and variants) are over Z only. So this rests on the paper's claim, not on the Lean release.
- **Schanuel constants** (Marques–Sondow; Cheng et al.): A073227 (e^e^e), A116186 and A116191 (i^i^i), A194348 (√2^√2^√2), A194554 and A194555 (i^e^π), A193178 ((1/2)^(1/2)^(1/2)^(1/2)), A220781 ((log 2)^(log 2)), A073365 (log log π). Each entry says the constant would be transcendental if (a weak form of) Schanuel's conjecture holds. OpenAI claims Schanuel's conjecture (`OAI.NumberTheory.Transcendence.schanuel`).
- **A367669** (cubic fields unramified outside the first n primes). The entry says Matschke found a(11) = 340618 assuming GRH. Matschke's data README (github.com/bmatschke/s-unit-equations, elliptic-curve-tables) marks GRH-conditional files with `*` and uses GRH for the class group computations of number fields, i.e. GRH for Dedekind zeta functions. That is the extended Riemann hypothesis, which OpenAI claims (`OAI.NumberTheory.ERH.extended_riemann_hypothesis`). Alpöge's Dirichlet GRH does not cover non-abelian fields.
- **A060748 a(8)**: same situation (GRH used only for PARI class groups of cubic fields); see the update in [../a060748_unconditional.md](../a060748_unconditional.md).

## 4. Checked and not settled

- A002071, A002072, A117581, A145604, A145606, A181471 (Lucas A. Brown): need the explicit bound c < rad(abc)²; OpenAI's effective abc constant is a 5-fold tower.
- A020999, A022495–A022498 (Broadhurst–Kreimer depth-graded counts): not implied by Zagier's dimension conjecture.
- A297063 (Galois cubic fields with a norm-Euclidean ideal class): complete to 10⁶ (Emmrich–Lyons); no bound covering all fields found. A185720 (norm-Euclidean cyclic cubic fields) was already settled unconditionally by Bagger, Booker, Kerr, McGown, Starichkova and Trudgian (arXiv:2507.05862) and the entry says so.
- Chebyshev-bias densities (A321857, A379731, A400012, A400013, A400017, A401958, A403157): computed assuming GRH and LI; GRH for Dirichlet L-functions is now certified, but LI is still open.

## 5. Second sweep (13 Dec): OpenAI's September 2026 results

All 199 papers listed in openai/math `lean/formalization.yaml` (commit 0a7d702) were matched against formal-conjectures (main 80b5e12), Tao's optimization-problems list and the OEIS. Most September results are already recorded in those places (formal-conjectures maintainers linked them in October; Weisstein updated A000241 on 27 Oct 2026). Still missing:

- **A030179** (quarter-squares squared) says it is "conjectured to be crossing number of complete bipartite graph K_{n,n}. Known to be true for n <= 7", and **A298368** (the triangle Z(k, n)) says the same for K_{k,n}. OpenAI claims Zarankiewicz's conjecture: preprint "The crossing number of complete bipartite graphs" (23 Sep 2026), Lean declaration `OAI.Zarankiewicz.mainTarget_proof`, whose statement is cr(K_{m,n}) = floor(m/2)·floor((m−1)/2)·floor(n/2)·floor((n−1)/2) for all m, n ≥ 1 (`axisPairs m * axisPairs n`). Not refereed.
- **A185271** (differences of norms of Gaussian primes) says that if it grows fast enough "the Gaussian moat-crossing problem is solved". OpenAI claims the Gaussian moat problem: preprint "Bounded-Step Walks on Gaussian Primes" (26 Sep 2026), Lean `OAI.GaussianMoat.fullMain`: no injective walk on Gaussian primes with steps of length ≤ D exists, for every D, and the components are finite of bounded size. Not refereed. (The Eisenstein and Z[√2] versions, A401602 and A402096, are different rings and are not covered.)
- **formal-conjectures `Wikipedia/SeymourSecondNeighborhoodConjecture.lean`** (added 9 Dec 2026, PR #5188) states the conjecture as `research open` with no mention of OpenAI. OpenAI's `OAI.SeymourSecondNeighborhood.exists_goodVertex` (preprint "A proof of Seymour's second-neighborhood conjecture", 23 Sep 2026) uses the same definitions of first and second out-neighbourhoods (`Finset.univ.filter (r v)` and `w ≠ v ∧ ¬ r v w ∧ ∃ u, r v u ∧ r u w`), so FC's statement is OpenAI's theorem with r := D.Adj. No competing PR found (GitHub search, 13 Dec).

## 6. Third sweep (13 Dec): idoneal / class-group family, Dirichlet GRH (certified)

These follow from GRH for quadratic Dirichlet L-functions (Alpöge, certified 21 Nov 2026), through Weinberger's Theorem 1 and the completeness of A000926 / A025052 / A003171:

- **A139826** (squarefree idoneal numbers, 37 terms): complete, as the squarefree part of A000926. The entry still says "If the generalized Riemann hypothesis holds, there are no further terms."
- **A055745** (squarefree numbers not of the form ab + bc + ca, 16 terms, "probably the list is complete"): complete, as the squarefree terms of A025052.
- **A140411** (Goswick et al.: squarefree numbers that are sums of at most two but not three positive squares, 9 terms, "conjectured complete"): its own comment reduces it to A000926; complete.
- **A330221** (fundamental -d with every prime below the Minkowski bound 2√d/π inert or ramified, 35 terms, keyword `more`): if -d satisfies the criterion, the class group is generated by classes of ramified primes, each of order ≤ 2, so -d has class group exponent ≤ 2 and hence d ≤ 5460. A scan of all fundamental -d with d ≤ 20000 ([`scripts/a330221_check.py`](../../scripts/a330221_check.py)) gives exactly the 35 known terms, the largest 1848. So the list is complete.

Possible larger item (hypothesis not yet checked): Lezowski–McGown (Math. Comp. 86 (2017), arXiv:1601.03433) classify norm-Euclidean cyclic quintic and septic fields and rule out degrees 19, 31, 37, 43, 47, 59, 67, 71, 73, 79, 97, assuming GRH. McGown's cubic paper says RH plus GRH for Dirichlet L-functions of cubic characters suffices; if the same holds here (cyclic fields of prime degree are abelian, so their Dedekind zeta functions are products of Dirichlet L-functions), these results are now unconditional. The fields left open in their Table 1.1 (degrees 11–89) would then be a finite list to decide.
