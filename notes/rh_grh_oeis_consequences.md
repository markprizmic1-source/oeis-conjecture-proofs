# OEIS entries settled by the proved Riemann Hypothesis and GRH for Dirichlet L-functions

Mark Vladimir Prizmic, 9 December 2026 (Bangkok; 8 December UTC).

**Input.** On 20 November 2026 L. Alpöge released a Lean 4 proof of the Riemann Hypothesis and of the Generalized Riemann
Hypothesis for Dirichlet L-functions (L. Alpöge, *Note on the Riemann Hypothesis*, <https://alpo.ge/remark.pdf>; formal proof
<https://github.com/leanprover-community/riemann-hypothesis>, certified by the Lean FRO and the Mathlib Initiative;
formal-conjectures marks `riemannHypothesis` and `generalized_riemann_hypothesis` solved). GRH for Dirichlet L-functions gives
RH for the Dedekind zeta function of every abelian number field, in particular every quadratic field.

Every result below is a published theorem conditional on RH or on GRH for Dirichlet L-functions, or a finite check. The
mathematics belongs to the authors cited. What is recorded here is which OEIS entries change, and three corrections found
on the way. Companion notes: [a000926_a025052_idoneal_complete.md](a000926_a025052_idoneal_complete.md) (A000926, A025052) and
[robin_rh_complete.md](robin_rh_complete.md) (A067698, A189686, A350299).

Finite checks were run on 8 December 2026 in Python (40-digit `mpmath` where floating point matters); the script is
[../scripts/rh_grh_oeis_checks.py](../scripts/rh_grh_oeis_checks.py).

## 1. Entries that become complete or exact

| Entry | Change | Why |
|---|---|---|
| [A003644](https://oeis.org/A003644) discriminants of imaginary quadratic fields with one class per genus | the 65 listed discriminants are all of them; "known" can be dropped from the name | Weinberger (Acta Arith. 22 (1973)) under GRH for the real quadratic characters; that hypothesis is now a theorem. Check: the fundamental discriminants −d, d ≤ 60000, with h(−d) = 2^(t−1) are exactly the 65 listed (reduced-form count). |
| [A139826](https://oeis.org/A139826) squarefree idoneal numbers | complete, 37 terms (add `full`, drop `hard`) | subset of A000926, which is complete; the 37 terms are exactly the squarefree members of the 65. |
| [A140411](https://oeis.org/A140411) squarefree sums of at most two positive squares that are not sums of three positive squares | complete; "Conjectured" can be dropped from the name | Goswick, Kiss, Moussong and Simányi (arXiv:0806.3943, §6) show every such number is idoneal and that their Conjecture 1.9 holds if Euler's list is complete; it is. Check: among the 37 squarefree idoneal numbers exactly 1, 2, 5, 10, 13, 37, 58, 85, 130 qualify (also the only ones ≤ 10⁵). |
| [A025051](https://oeis.org/A025051) numbers of the form ij + jk + ki | a(n) = n + 18 for n > 444, unconditionally | complement of A025052, which is complete (Borwein–Choi 2000 conditionally on GRH; unconditional now, see the idoneal note). a(444) = 461. |
| [A306348](https://oeis.org/A306348) k with exp(H_k) log(H_k) ≤ σ(k) | complete: 1, 2, 3, 4, 6, 12, 24, 60 (add `fini`, `full`, drop `more`) | for k > 5040, Robin (RH) gives σ(k) < e^γ k log log k, and Lagarias (Amer. Math. Monthly 109 (2002), Lemma 3.1) gives e^γ k log log k ≤ exp(H_k) log(H_k) for k ≥ 3; 61 ≤ k ≤ 10⁶ checked directly (smallest relative margin 0.0019, at k = 120). |
| [A091901](https://oeis.org/A091901) n with σ(n) < e^γ n log log n | a(n) = n + 28 for n ≥ 5013 (see §3) | complement in n ≥ 3 of A067698, which is complete (27 terms, last 5040) by Robin's theorem. |
| [A308420](https://oeis.org/A308420) class number one real quadratic fields of extended Richaud–Degert type | complete, 43 terms (add `full`) | Mollin–Williams (1988–1990) and Louboutin (Canad. J. Math. 42 (1990)): complete apart from at most one field, excluded under the Riemann hypothesis for the Dedekind zeta functions of real quadratic fields (ζ times a quadratic Dirichlet L-function). **Check the exact hypothesis in Mollin–Williams before submitting.** |
| [A034793](https://oeis.org/A034793) | a(n) = (n − 3)² for all n ≥ 7, unconditionally | M. Aiyash's comment of 23 Nov 2026 proves this from GRH for Dirichlet L-functions via Bach's explicit bound (Math. Comp. 55 (1990), Thm 3); that hypothesis is now a theorem. Credit Aiyash and Greathouse. |

## 2. Statements in OEIS entries that are now theorems

- **[A091886](https://oeis.org/A091886), Ramanujan's prime-counting inequality** π(x)² < (ex/log x) π(x/e): Dudek and Platt (Exp. Math. 24 (2015)) proved on RH that 38,358,837,682 is the largest integer counterexample. Now unconditional. (Unconditional work had covered x ≤ e^103 and x ≥ e^3158.442; a preprint of 20 Oct 2026 on preprints.org claims to close the gap without RH.)
- **[A060199](https://oeis.org/A060199), primes between consecutive cubes:** Caldwell and Cheng (J. Integer Seq. 8 (2005), Art. 05.4.1) proved on RH that there is a prime between x³ and (x+1)³ for every x ≥ 0.26. So a(n) ≥ 1 for every n ≥ 1. The unconditional thresholds in the entry (Dudek; Cully-Hugill; Mossinghoff–Trudgian–Yang; Aiyash) are superseded.
- **Robin, Lagarias and Nicolas criteria** (each entry already states the RH-equivalent; the statement is now true): [A058209](https://oeis.org/A058209) and [A058210](https://oeis.org/A058210) (positive for n ≥ 5041), [A279702](https://oeis.org/A279702) (only the first eight terms are negative), [A057641](https://oeis.org/A057641) and [A207709](https://oeis.org/A207709) (Lagarias: nonnegative / positive), [A218245](https://oeis.org/A218245) (Nicolas: a(n) = 0 for n > 6), [A216868](https://oeis.org/A216868) (Nicolas: all terms positive), [A279291](https://oeis.org/A279291) (no term exceeds 4), [A353076](https://oeis.org/A353076) (Washington–Yang: every term is below 18565284664427130919514350125, so the sequence is finite; the complete list, 884 terms ending with a(884) = A110464(23) = 277093800961598968947975375, is in [a353076_complete.md](a353076_complete.md)).
- **Explicit bounds that held "on RH" or "on GRH":** [A000720](https://oeis.org/A000720) and [A003418](https://oeis.org/A003418) (Schoenfeld 1976), [A002321](https://oeis.org/A002321) (Soundararajan), [A053760](https://oeis.org/A053760) (least quadratic nonresidue ≪ log² p; Bach: < 2 log² p), [A034693](https://oeis.org/A034693), [A034694](https://oeis.org/A034694), [A066674](https://oeis.org/A066674) (Heath-Brown; Bach–Sorenson), [A006945](https://oeis.org/A006945) and [A014233](https://oeis.org/A014233) (Bach), [A359301](https://oeis.org/A359301) (Green).

**Formal consequence (Lean).** The Density Hypothesis for ζ, `DensityHypothesis.density_hypothesis_zeta_zeros` in formal-conjectures (recorded as open), follows from Mathlib's `RiemannHypothesis`. The Lean proof, with an unconditional zero count N(1/2, T) = O(T log T) via Jensen's inequality, is [../lean/density_hypothesis](../lean/density_hypothesis).

## 3. Corrections found while checking (independent of Alpöge)

- **[A211385](https://oeis.org/A211385) is complete unconditionally.** The comment "30 is the last term if and only if the Riemann hypothesis is true" is not right: Solé and Planat (J. Comb. Number Theory 3 (2011); arXiv:1011.1825) prove without any hypothesis that Ψ(n)/(n log log n) < e^γ for n ≥ 31. So the terms are 2, 3, 4, 5, 6, 8, 10, 12, 18, 30 (checked to 10⁶); add `fini`, `full`.
- **[A001615](https://oeis.org/A001615):** the comment "The Riemann Hypothesis is true if and only if a(n)/n − e^gamma*log(log(n)) < 0 for any n > 30" has the same problem: the inequality is unconditional (Solé–Planat, Cor. 2). Their RH criterion is the primorial one, Ψ(N_n)/(N_n log log N_n) > e^γ/ζ(2) for n ≥ 3.
- **[A091901](https://oeis.org/A091901):** the formula "a(n) = n + 27 for n > 5039, if and only if the Riemann Hypothesis is true" is off by one. A067698 has 26 terms ≥ 3, so 5012 integers in [3, 5040] are terms and a(n) = n + 28 for n ≥ 5013 (checked to 20000).

## 4. Already unconditional before Alpöge (no change)

[A185720](https://oeis.org/A185720) (McGown's GRH classification of norm-Euclidean cyclic cubic fields; settled unconditionally by Bagger, Booker, Kerr, McGown, Starichkova and Trudgian, arXiv:2507.05862), [A050950](https://oeis.org/A050950) (Lachaud under GRH; Jun–Lee 2010 without), [A347300](https://oeis.org/A347300) (Chowla's conjecture; Biró 2003).

## 5. Not covered by the November proof

GRH for L-functions of modular forms or elliptic curves (A003585 Ramanujan's form x² + y² + 10z²; A060748 small terms), GRH for non-abelian fields (Artin-type entries A001122, A001913, A019334, …; A367669), and the linear-independence hypothesis behind Chebyshev-bias densities. The Artin entries follow from Alpöge's announced ERH statement (7 Dec, proof not public) via Hooley; see [../lean/erh_bridge](../lean/erh_bridge).
