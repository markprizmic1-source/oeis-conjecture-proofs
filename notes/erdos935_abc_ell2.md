# Erdős Problems #935 and #367 under abc (synthesis, with a Lean proof for ℓ ≤ 2)

Mark Vladimir Prizmic, 8 Dec 2026 (revised the same day).

> **Priority correction (8 Dec 2026).** The main deduction is **not new**. On 10 June 2026 S. Hughes recorded in the Erdős #367 forum thread that under abc, ∏_{n≤m<n+k} B₂(m) ≪ n^(2+ε) for every fixed k, via the Granville–Langevin radical bound applied to ∏(x+i). The site states that #367 is equivalent, up to constants, to #935. Earlier versions of this note said no prior record existed; that was wrong. What this repository adds: the synthesis for both problems and their r-full variants, the elementary ℓ ≤ 2 proof with an explicit threshold, and a machine-checked Lean proof of #935(i) for ℓ ≤ 2 from Alpöge's exact abc statement. The paper is [`paper/erdos935_abc.pdf`](../paper/erdos935_abc.pdf). **Conditional on the abc conjecture.** On 7 Dec 2026 Levent Alpöge announced a proof of abc; the Lean statements are released, the proofs not yet. If that proof is released and checked, this becomes unconditional.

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

## Numerical check (ℓ = 2)

For 10 ≤ n < 10⁶, Q₂(n(n+1)(n+2)) exceeds n² for 67 values of n. The largest exponent log Q₂ / log n is 2.73 at n = 48, then 2.63 at n = 9800 and 2.46 at n = 332928. The excess shrinks as n grows, consistent with a bound K·n^(2+ε).

## Prior work checked (8 Dec 2026)

- **S. Hughes, #367 forum thread, 10 June 2026:** records the abc bound for ∏ B₂(m) via Granville–Langevin. This is the same argument, so priority belongs there.
- [Fe26] (arXiv:2601.22401, §4.2): abc implies question (iii).
- erdosproblems.com/935: mentions abc only for (iii). The page notes that #367 is equivalent to #935 up to constants.
- van Doorn (#367 thread, 20 Nov 2025, verified by Tao, formalized by Alexeev): the second question of #367 is false for k ≥ 3, which also answers #935(ii).

## Formalization plan (race)

1. **ℓ ≤ 2: DONE** (8 Dec 2026). See [`lean/erdos935/Erdos935.lean`](../lean/erdos935/Erdos935.lean), theorem `erdos_935_parts_i_of_abc_le_two`. The hypothesis is Alpöge's statement verbatim and the conclusion is formal-conjectures' `parts.i` for ℓ ≤ 2. No sorry; standard axioms only.
2. **All ℓ:** formalize Langevin's theorem for polynomials with rational roots. The Belyi map for rational points is explicit; this is the main work, roughly days. Then the four lines above.
3. On the abc release, replace the hypothesis with Alpöge's theorem and post to the erdosproblems forum (#935) and formal-conjectures.
