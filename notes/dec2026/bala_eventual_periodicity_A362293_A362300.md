# A362293 and A362300: eventual periodicity modulo every k (proved), and the "period a multiple of k" claim (false)

These are companions to A277614 (see A277614.md). Prior art: not in open-math-agents (2 Dec 07:52 UTC), and no proof on OEIS.

## Formulas
- A362300: a(n) = n!·[xⁿ] exp(x + n·x³/3) = Σ_k C(n, 3k)·g_k·n^k, where g_k = (3k)!/(k!·3^k) = Π_{i<k}(3i+1)(3i+2).
- A362293: let u = (−W(−x³))^{1/3}. Then u = x·exp(u³/3), and Lagrange inversion gives a(n) = (n−1)!·[u^{n−1}] exp(u + n·u³/3) = Σ_k C(n−1, 3k)·g_k·n^k for n ≥ 1.

Both formulas match all OEIS terms.

## Theorem
Both sequences are eventually periodic modulo every positive integer k.

**Proof.** By the Chinese remainder theorem it suffices to treat prime powers p^e.

*p ≠ 3.* g_k contains every integer below 3k that is prime to 3, so v_p(g_k) → ∞. Only finitely many k contribute mod p^e. Each surviving term C(n, 3k)·n^k (or C(n−1, 3k)·n^k) is periodic in n mod p^e. So the sequence is purely periodic.

*p = 3 and 3 | n.* n^k ≡ 0 (mod 3^e) for k ≥ e, so only finitely many k contribute and the sequence is periodic on this class.

*p = 3 and 3 ∤ n.* Write n = 3M + r. Among the 3k consecutive integers in (n)_{3k}, exactly k are multiples of 3, namely 3M, 3(M−1), …, 3(M−k+1). So each term becomes

  C(M, k)·Π_{i<k} F_n(i),

where F_n(i) is n times the two non-multiples of 3 in the i-th block of three. This F_n is a polynomial in i, and F_n(0) =: U is a 3-adic unit. Write F_n(i) = U(1 + 3G(i)). Then mod 3^e:
- Π_{i<k}(1 + 3G(i)) ≡ Σ_{j<e} 3^j·e_j(G(0), …, G(k−1)), and each e_j(…) is an integer-valued polynomial in k.
- U^k·C(k, l) and similar factors are handled by the identity Σ_k C(M, k)·U^k·C(k, i) = C(M, i)·U^i·(1 + U)^{M−i}.
- (1 + U)^{M−i} is either eventually 0 (when 3 | 1 + U) or periodic in M (when 1 + U is a unit). C(M, i) mod 3^e is periodic in M.
- All the coefficients depend on n only through polynomials and unit powers, which are periodic mod 3^e.

The case A362293 is identical, with the falling factorial taken over n − 1. ∎

The same lemma also handles A277614, where the factor is (1+U)^{M−i} with U ≡ 1 (mod 2). There it even gives eventual vanishing mod 2^e on odd n.

## The "period a multiple of k" part is false
Bala's comment says the period is a multiple of k. Observed (period, preperiod) pairs:

| modulus | A362300 | A362293 |
|---|---|---|
| 2 | (1, 0): constant ≡ 1 | (1, 0) |
| 4 | (4, 0) | (1, 0) |
| 8 | (8, 0) | (1, 0) |
| 3 | (6, 2) | (6, 2) |
| 9 | (18, 5) | (18, 2) |
| 27 | (54, 11) | (54, 11) |
| 5, 7 | (5, 0), (7, 0) | (5, 0), (7, 0) |

So the multiple-of-k statement fails for k = 2 (both sequences) and for k = 4 and 8 (A362293). For example, A362300 is identically odd, since only the k = 0 term survives mod 2.
