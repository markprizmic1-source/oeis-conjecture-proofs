# A266489: divisibility conjectures for [x^n] A(x/A(x)^n) = 0

**Sequence.** A(x) = 1 + x + Σ_{n≥2} a(n) xⁿ is determined by [xⁿ] A(x/A(x)ⁿ) = 0 for n > 1.
Data: 1, 1, 2, 12, 132, 2180, 49098, …

**Conjectures (P. D. Hanna, 2016).**
- (C1) n divides a(n) for n ≥ 1. Equivalently, A268293 = a(n)/n is integral.
- (C2) a(n) is even for n ≥ 2.

**Status.** Both are proved below.
- C2 is new.
- C1 also has a complete OMA Lean proof (oeis-a268293.lean, @ivillar); the short paper proof here is independent.

## Proof

Expanding the composition,

  0 = [xⁿ] A(x/A(x)ⁿ) = Σ_{k=0}^{n} a(k)·[x^{n−k}] A(x)^{−nk}.

The k = 0 term vanishes and the k = n term is a(n). Hence

  (★)  a(n) = −Σ_{k=1}^{n−1} a(k)·[x^{n−k}] (A(x)^{−k})ⁿ.

By induction, every a(n) is an integer, and every A^{−k} lies in Z[[x]] with constant term 1.

**(C2).** Assume a(j) is even for 2 ≤ j < n. Then A ≡ 1 + x (mod 2, xⁿ), and in (★) only the k = 1 term survives mod 2:

  a(n) ≡ [x^{n−1}] (1+x)^{−n} = (−1)^{n−1}·C(2n−2, n−1) ≡ 0 (mod 2),

because the central binomial coefficient C(2m, m) is even for m ≥ 1. ∎

**(C1).** The key lemma: for G ∈ Z[[x]] with G(0) = 1, n = p^e·m and 0 ≤ v_p(r) ≤ e,

  v_p([x^r] G^{n}) ≥ e − v_p(r).

*Proof of the lemma.* First, G(x)^{p^j} ≡ G(x^p)^{p^{j−1}} (mod p^j); this follows from G(x)^p = G(x^p) + p·H and the binomial theorem. Hence G^{p^e m} ≡ G(x^p)^{p^{e−1}m} (mod p^e).
- If p ∤ r, the right side has no x^r term, so the coefficient is ≡ 0 (mod p^e).
- If p | r, the coefficient is ≡ [x^{r/p}] G^{p^{e−1}m}, and induction on e gives valuation ≥ (e−1) − v_p(r/p) = e − v_p(r).

Now use strong induction on n. Assume j | a(j) for all j < n. Fix p | n with e = v_p(n), and take a term k of (★) with v = v_p(k):
- If v < e, then v_p(n−k) = v, so the term has valuation ≥ v + (e − v) = e.
- If v ≥ e, the term already has valuation ≥ v_p(a(k)) ≥ v ≥ e.

So p^e | a(n) for every prime power p^e ‖ n, and n | a(n). ∎

The same argument shows n | a(n) for every integer sequence defined by a condition of this "[xⁿ] A(x/A(x)^n) = 0" type.

## Verification

`scripts/top1000/check_a266489.py` recomputes a(n) for n < 60 from (★) and checks both divisibilities. It also spot-checks the lemma for several (p, e, m).
