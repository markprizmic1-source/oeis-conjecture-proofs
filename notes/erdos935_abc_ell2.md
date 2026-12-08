# Erdős Problems #935 and #367 under abc (synthesis, with Lean proofs of #935(i) for ℓ ≤ 2 and #935(iii) for every ℓ ≥ 2)

Mark Vladimir Prizmic, 8 Dec 2026 (revised the same day).

> **Priority (8 Dec 2026).** The deduction below was obtained independently; we later found that S. Hughes had recorded the same radical-bound argument for the equivalent Problem #367 (#367 forum thread, 10 June 2026). Earlier versions of this note, written before we knew of his post, said no prior record existed. What is ours: the explicit statement for #935 (all three questions) and for its Q_r variants, the elementary ℓ ≤ 2 proof with an explicit threshold, the observation that abc for the single family of triples n(n+2) + 1 = (n+1)² already gives #935(iii) for every ℓ ≥ 2, and machine-checked Lean proofs from Alpöge's exact abc statement of #935(i) for ℓ ≤ 2 and of #935(iii) for every ℓ ≥ 2 (plus #367(i) for k ≤ 3; see [`erdos367_abc.md`](erdos367_abc.md)). The paper is [`paper/erdos935_abc.pdf`](../paper/erdos935_abc.pdf).

## The problem

Let Q₂(m) be the powerful part of m: the product of p^k over all p^k ‖ m with k ≥ 2.

- **Part (i):** for every ε > 0 and ℓ ≥ 1, is Q₂(n(n+1)⋯(n+ℓ)) < n^(2+ε) for all large n? Erdős (Er76d, p. 32) wrote that if this is true it seems very difficult to prove.
- **Part (ii):** for ℓ ≥ 2, is lim sup Q₂(⋯)/n² = ∞? **Solved**: van Doorn, also Aletheia [Fe26], via the Pell equation x² − 8y² = 1.
- **Part (iii):** for ℓ ≥ 2, does Q₂(⋯)/n^(ℓ+1) → 0? [Fe26] notes that abc implies yes. Part (iii) also follows from part (i), since 2 + ε < ℓ + 1.

## Result

**Theorem (assuming abc).** For every ℓ ≥ 1 and ε > 0, Q₂(n(n+1)⋯(n+ℓ)) < n^(2+ε) for all sufficiently large n.

Combined with part (ii) and [Fe26], abc answers all three parts of #935. Part (ii) also shows that the exponent 2 cannot be lowered.

## Proof

1. **Langevin's theorem (consequence of abc).** If abc holds, then for every f ∈ ℤ[x] of degree d ≥ 1 without repeated roots, rad(f(n)) ≫_{f,ε} |n|^(d−1−ε). Sources: Langevin (C. R. Acad. Sci. Paris, 1993), via Belyi's theorem as in Elkies, *ABC implies Mordell* (IMRN 1991); Granville, *ABC allows us to count squarefrees* (IMRN 1998), Theorem 5.
2. Apply it to f(x) = x(x+1)⋯(x+ℓ), which has degree d = ℓ + 1 and distinct roots. This gives rad(M) ≫ n^(ℓ−ε) for M = n(n+1)⋯(n+ℓ).
3. Let Q = Q₂(M). Every prime dividing M exactly once contributes p to M/Q. Therefore rad(M) = rad(Q)·(M/Q) ≤ Q^(1/2)·M/Q = M/Q^(1/2).
4. Hence Q^(1/2) ≤ M / rad(M) ≪ n^(ℓ+1) / n^(ℓ−ε) = n^(1+ε), so Q ≪ n^(2+2ε). Replace ε by ε/3 to absorb the constant.

### Elementary proof for ℓ ≤ 2

This case needs only abc itself, not Belyi's theorem. It is useful for a first Lean formalization.

1. Use n(n+2) + 1 = (n+1)², with a = n(n+2), b = 1, c = (n+1)². These are coprime and rad(abc) = rad(n(n+1)(n+2)).
2. abc with exponent 1 + δ gives (n+1)² ≤ K_δ (M / Q^(1/2))^(1+δ) with M ≤ (n+1)³.
3. Hence Q ≤ K' (n+1)^(2(1+3δ)/(1+δ)), and the exponent tends to 2 as δ → 0.
4. ℓ = 1 follows because Q₂(n(n+1)) divides Q₂(n(n+1)(n+2)).

### Part (iii) for every ℓ ≥ 2 from the case ℓ = 2

Part (iii) does not need Langevin's theorem.

1. For a, b ≥ 1, Q₂(ab) ≤ Q₂(a)·b·gcd(a, b). Check this prime by prime, with α = v_p(a) and β = v_p(b). If α ≥ 2, the left side has p^(α+β) ≤ p^α·p^β. If α ≤ 1 and α + β ≥ 2, then β ≥ α and p^(α+β) ≤ p^β·p^min(α,β). Otherwise the left side has 1.
2. gcd(n(n+1)⋯(n+j−1), n+j) ≤ ∏_{i<j} gcd(n+i, n+j) ≤ j^j, since gcd(n+i, n+j) divides j − i.
3. By induction, Q₂(n⋯(n+ℓ)) ≤ Q₂(n(n+1)(n+2)) · ∏_{j=3}^{ℓ} (n+j)·j^j ≪ n^(2+η)·n^(ℓ−2) = n^(ℓ+η).
4. Here η = 4δ/(1+δ) < 1 as soon as abc holds with some exponent 1 + δ, δ < 1/3, for the triples n(n+2) + 1 = (n+1)². So Q₂(n⋯(n+ℓ))/n^(ℓ+1) → 0.

Formalized: [`lean/erdos935/Erdos935iii.lean`](../lean/erdos935/Erdos935iii.lean), theorem `erdos_935_parts_iii_of_abc`. Its conclusion is formal-conjectures' `erdos_935.parts.iii` word for word, for every ℓ ≥ 2. No sorry; standard axioms only.

## Numerical check (ℓ = 2)

The paper has a table up to 10⁷ for ℓ = 1, 2, 3. For 10 ≤ n < 10⁶, Q₂(n(n+1)(n+2)) exceeds n² for 67 values of n. The largest exponent log Q₂ / log n is 2.73 at n = 48, then 2.63 at n = 9800 and 2.46 at n = 332928. The excess shrinks as n grows, consistent with a bound K·n^(2+ε).

## Prior work checked (8 Dec 2026)

- **S. Hughes, #367 forum thread, 10 June 2026:** records the abc bound for ∏ B₂(m) via Granville–Langevin. This is the same radical-bound argument, recorded for the equivalent #367 before we found it independently, and it is credited as such.
- [Fe26] (arXiv:2601.22401, §4.2): abc implies question (iii).
- erdosproblems.com/935: mentions abc only for (iii). The page notes that #367 is equivalent to #935 up to constants.
- van Doorn (#367 thread, 20 Nov 2025, verified by Tao, formalized by Alexeev): the second question of #367 is false for k ≥ 3, which also answers #935(ii).

## Formalization plan (race)

1. **Part (iii), every ℓ ≥ 2: DONE** (8 Dec 2026). See [`lean/erdos935/Erdos935iii.lean`](../lean/erdos935/Erdos935iii.lean).
1. **Part (i), ℓ ≤ 2: DONE** (8 Dec 2026). See [`lean/erdos935/Erdos935.lean`](../lean/erdos935/Erdos935.lean), theorem `erdos_935_parts_i_of_abc_le_two`. The hypothesis is Alpöge's statement verbatim and the conclusion is formal-conjectures' `parts.i` for ℓ ≤ 2. No sorry; standard axioms only.
2. **Part (i) for all ℓ, and #367(i) for all k:** formalize Langevin's theorem for polynomials with rational roots. The Belyi map for rational points is explicit; this is the main work, roughly days. Then the four lines above.
3. On the abc release, replace the hypothesis with Alpöge's theorem and post to the erdosproblems forum (#935) and formal-conjectures.
