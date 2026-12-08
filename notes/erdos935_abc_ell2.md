# Erdős Problem #935, part (i) for ℓ ≤ 2, assuming abc

Mark Vladimir Prizmic, 8 Dec 2026. **Conditional on the abc conjecture.** On 7 Dec 2026 Levent Alpöge announced a proof of abc (Lean statements released; proofs not yet). If that proof is released and checked, this becomes unconditional.

## The problem

Let Q₂(m) be the powerful part of m: the product of p^k over all p^k ‖ m with k ≥ 2.

- **Part (i)** asks: is it true that for every ε > 0 and ℓ ≥ 1, Q₂(n(n+1)⋯(n+ℓ)) < n^(2+ε) for all large n? Erdős (Er76d, p. 32) wrote that if this is true it seems very difficult to prove.
- **Part (ii)** asks whether, for ℓ ≥ 2, Q₂(n(n+1)⋯(n+ℓ))/n² has infinite lim sup. It is solved: van Doorn, also Aletheia [Fe26], via the Pell equation x² − 8y² = 1.
- **Part (iii)** asks whether Q₂(⋯)/n^(ℓ+1) → 0. It is noted in [Fe26] to follow from abc.

## Result

**Theorem (assuming abc).** For every ε > 0, Q₂(n(n+1)(n+2)) < n^(2+ε) for all sufficiently large n. Hence part (i) holds for ℓ = 1 and ℓ = 2.

Together with part (ii), the exponent 2 is sharp for ℓ = 2:
- lim sup Q₂(n(n+1)(n+2))/n² = ∞ (unconditional);
- Q₂(n(n+1)(n+2)) = n^(2+o(1)) at most (under abc).

## Proof

1. Let M = n(n+1)(n+2) and Q = Q₂(M). Every prime that divides M exactly once contributes p to M/Q. Therefore rad(M) = rad(Q) · (M/Q) ≤ Q^(1/2) · M/Q = M / Q^(1/2).
2. Use the identity n(n+2) + 1 = (n+1)². Take a = n(n+2), b = 1, c = (n+1)²; these are coprime and rad(abc) = rad(M).
3. abc with exponent 1 + δ gives (n+1)² ≤ K_δ · (M / Q^(1/2))^(1+δ) ≤ K_δ · (n+1)^(3(1+δ)) · Q^(−(1+δ)/2).
4. Hence Q^((1+δ)/2) ≤ K_δ (n+1)^(1+3δ), that is, Q ≤ K_δ' (n+1)^(2(1+3δ)/(1+δ)).
5. Given ε, choose δ small enough that 2(1+3δ)/(1+δ) < 2 + ε/2. Then Q < n^(2+ε) for large n.
6. For ℓ = 1: Q₂(n(n+1)) divides Q₂(n(n+1)(n+2)), because Q₂ is monotone under divisibility.

## Why the method stops at ℓ = 2

- The proof needs a three-term identity among the factors with c ≍ n². For consecutive integers this exists only for the arithmetic progression of length 3: the squares identity above.
- For ℓ = 3, the identity n(n+3) + 2 = (n+1)(n+2) gives only Q₂ ≤ n^(4+ε).
- Applying abc to pairs gives Q₂(n+i) · Q₂(n+j) ≤ n^(2+ε) for each pair i, j, and to triples in arithmetic progression gives a product bound of n^(2+ε) for those three. Combining these bounds yields only n^(3+ε) for four consecutive integers.
- Part (i) for ℓ ≥ 3 therefore seems to need more than abc, for example Vojta-type or n-conjecture inputs. Erdős's remark fits this.

## Status checked

- The erdosproblems.com page for #935 (as quoted in search results, Dec 2026) mentions abc only for part (iii).
- The formal-conjectures file `ErdosProblems/935.lean` does not mention abc.
- formal-conjectures PR #7650 says the abc remark is not formalized.
- No source found states part (i) for ℓ ≤ 2 under abc. The argument is short and standard, so it may be folklore; check the [Fe26] paper before claiming priority.

## Numerical check

For 10 ≤ n < 10⁶, Q₂(n(n+1)(n+2)) exceeds n² for 67 values of n. The largest exponent log Q₂ / log n is 2.73 at n = 48, then 2.63 at n = 9800 and 2.46 at n = 332928. The excess shrinks as n grows, as expected when the bound has a constant K: Q₂ ≤ K n^(2+ε).
