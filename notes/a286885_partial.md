# A286885 (Sun): 6n+1 = x² + 3y² + 54z². Partial results

> **Superseded (30 Nov 2026; updated 29 Dec 2026):** the conjecture is now proved: assuming GRH (30 Nov), and since 29 Dec using the Lean proofs of GRH for Dirichlet L-functions and of RH for elliptic curves over Q. See [`paper/a286885_ternary_grh.pdf`](../paper/a286885_ternary_grh.pdf). This note is kept for its record of the elementary approaches that fail.

**Status (29 Nov): not proved.** This note records verification to 10¹², the genus structure, an exact identity reducing the conjecture to a counting inequality, and an asymptotic (ineffective) result from the literature. It also explains why the elementary methods that worked for Sun's neighbouring forms fail here.

Conjecture (Z.-W. Sun, Aug 2 2017; [A286885](https://oeis.org/A286885)): every N = 6n+1 is of the form x² + 3y² + 54z² with x, y, z ∈ ℤ. As of 29 Nov 2026, no proof is linked from OEIS, none appears in the cited Wu–Sun or Hejda–Kala papers, and none is in lefttosolve2/open-math-agents.

Notation:
- f₁ = x² + 3y² + 54z², and r₁(N) is its number of representations.
- L = ⟨1,3,6⟩ = x² + 3y² + 6z², with count r_L(N).

## 1. Verification: true for all 6n+1 ≤ 10¹²
Method (`scripts/a286885/verify.c`, `verify_seg.c`):
1. Build a bitmap of all m ≡ 1 (mod 6) represented by x² + 3y².
2. For each N ≡ 1 (mod 6), find the least z ≥ 0 with N − 54z² in the bitmap.

Validation: the program agrees with brute force up to 2·10⁵. With 54 replaced by 150, a form that does fail, it reproduces exactly the 2,666 failures below 10⁵ found by brute force. The segmented and unsegmented versions agree up to 10⁹.

Results (29 Nov 2026, run on 2 cores):

| Range | N checked | Failures | Largest z needed |
|---|---|---|---|
| N ≤ 10¹¹ | 16,666,666,667 | 0 | 54 (N = 65,498,478,421) |
| 10¹¹ < N ≤ 10¹² | 150,000,000,000 | 0 | 64 (N = 660,645,905,851) |

The range [5.5·10¹¹, 10¹²] was checked twice, by independent runs. **Every 6n+1 ≤ 10¹² is represented, i.e. the conjecture holds for all n < 1.67·10¹¹.**

## 2. Genus structure
`scripts/a286885/structure.py` finds the genus as follows:
- It enumerates Minkowski-reduced ternary lattices of determinant 162 (36 isometry classes) and deduplicates them with PARI's `qfisom`.
- It compares local representation counts mod 3⁵ and 2⁶ with those of f₁.

The genus of f₁ has exactly **two classes**:
- f₁ = x² + 3y² + 54z², with |O(f₁)| = 8;
- f₂ = 3x² + 7y² − 6yz + 9z², with |O(f₂)| = 4.

The two classes are not distinguished on N ≡ 1 (mod 6). r₁(N) − r₂(N) is nonzero at squarefree N = 7, 31, 37, 43, … These are not of the form tm² with t dividing 6, so f₁ and f₂ lie in the **same spinor genus**. Hence θ_{f₁} − θ_{f₂} is a genuine (non-unary) cusp form of weight 3/2. In particular, f₁ is not regular on this progression.

## 3. An exact identity
**Lemma.** For N ≡ 1 (mod 3), r_L(N) = r₁(N) + 2r₂(N). Consequently:
- r₁(N) = (r_L(N) + 2(r₁(N) − r₂(N)))/3;
- the genus average equals r_gen(N) = (r₁/8 + r₂/4)/(3/8) = r_L(N)/3.

*Proof.* L has 13 sublattices of index 3, namely the kernels of nonzero ℓ ∈ (L/3L)^∨ up to scaling. The kernel of ℓ = (0,0,1), i.e. z ≡ 0, is isometric to f₁. The kernels of (1,0,±1), i.e. x ≡ ∓z, are both isometric to f₂ (checked with `qfisom`).

If Q(v) = N ≡ 1 (mod 3), then x ≢ 0 (mod 3). So either 3 | z, or z ≢ 0 and exactly one of x ≡ z, x ≡ −z holds. Conversely, every vector of norm N in either f₂-sublattice has z ≢ 0 (mod 3). ∎

(The identity is also checked numerically for all N ≡ 1 (mod 3) ≤ 30000.)

So **the conjecture is equivalent to r₂(N) < r_L(N)/2 for all N ≡ 1 (mod 6).** Equivalently: some representation of N by x² + 3y² + 6z² has 3 | z.

A second reformulation uses ℤ[√−2], a UFD in which 3 = (1+√−2)(1−√−2). Writing N = x² + 3M with M = y² + 2z², a representation with 3 | z exists for that x iff M is a norm from ℤ[√−2] and either M ≡ 1 (mod 3) or 9 | M. When 9 | M, multiplying by the norm-1 element (1+√−2)/(1−√−2) moves to a representation with 3 | y and 3 | z.

## 4. What is known asymptotically
Since N ≡ 1 (mod 6) is coprime to 2·3, it is primitively and locally represented by the genus. By **Duke–Schulze-Pillot** (Invent. Math. 99 (1990) 49–57), every sufficiently large such N is represented by f₁, because the genus has a single spinor genus. So the conjecture can fail for at most finitely many n.

The bound is ineffective. The classical source of ineffectivity is Siegel's lower bound for L(1, χ). GRH for Dirichlet L-functions is now a theorem (Alpöge, Nov 2026), so that step can be made effective. We do not attempt to compute an explicit threshold; with current explicit bounds for coefficients of weight-3/2 cusp forms it would be far beyond computation.

A complete proof along the lines of Ono–Soundararajan (Ramanujan's form x² + y² + 10z²) would need upper bounds for twisted GL(2) central values, i.e. GRH for L(s, F ⊗ χ_D), which is still open.

## 5. Why Sun's elementary method does not extend
- **Sun's trick.** Sun deduced x² + 3y² + 24z² from x² + 3y² + 6z² using a parity condition that forces z even.
- **No analogous mod-3 condition exists.** Mod 3 the form degenerates to x². Indeed N = 10 ≡ 1 (mod 3) is represented by x² + 3y² + 6z², but not by f₁. Any proof must use that N is odd.
- **No fixed ratio.** r₁(N)/r_{1,3,6}(N) and r₁(N)/r_{1,3,24}(N) are not constant on N ≡ 1 (mod 6), so there is no theta identity with Sun's proved forms.
- **Reflection paths.** We moved representations by integral reflections s_u of L. For all N ≡ 1 (mod 6) up to 20000, every representation with 3 ∤ z connects to one with 3 | z in at most 3 steps (using reflections with Q(u) ≤ 72). But the needed reflections include norms divisible by 5 and 7: with only 2- and 3-power norms, the representations (±4, ±1, ±1) of 25 are stuck. So there is no finite congruence-class certificate over a fixed reflection set.

Value: low (about 1–2/10). This is a status report on the problem, not a solution.
