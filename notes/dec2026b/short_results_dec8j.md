# A249434, A249428 and A249151: the numbers p − 1

Let P(k) = Π_{j=0}^{k} C(k, j) be the product of row k of Pascal's triangle. A249151(k) is the largest m with m! | P(k). Two related entries record "seems"/"conjectured" claims about A006093, the numbers p − 1 with p prime:

- **A249434** (the k with k! | P(k)) lists "Subsequences: A006093 (conjectured)", and comments that "it seems that A006093 gives all those k for which A249151(k) = k". A249151 itself carries the same comment.
- **A249428** (the n with A249151(2n+1) = n) lists "A006093 (seems to be a subsequence)".

We prove both subsequence claims. For the "all those k" claim we prove one direction and part of the other, and check the rest of the other direction up to 2·10⁶. `scripts/dec2026b/short_results_dec8j.py` checks everything here.

## Kummer's formula for P(k)

By Kummer, v_q(C(k, j)) is the number of carries when j and k − j are added in base q. Equivalently, it is the number of i ≥ 1 with (j mod q^i) > (k mod q^i). Sum over j and write r_i = k mod q^i. Each complete block of q^i consecutive values of j has q^i − 1 − r_i residues above r_i. The last, partial block has residues 0, …, r_i only, none above r_i. So

  v_q(P(k)) = Σ_{i≥1} ⌊k/q^i⌋·(q^i − 1 − r_i).

Compare this with v_q(k!) = Σ_{i≥1} ⌊k/q^i⌋. The factor q^i − 1 − r_i is 0 exactly when q^i | k + 1, and it is at least 1 otherwise. Hence:

**Lemma.** If q ∤ k + 1, then v_q(P(k)) ≥ v_q(k!).

## A006093 ⊆ A249434, and A249151(p − 1) = p − 1

Let k = p − 1 with p prime. Every prime q ≤ k satisfies q ∤ p, so the lemma gives k! | P(k). Moreover p ∤ P(p − 1), because every C(p − 1, j) is prime to p, so p! ∤ P(p − 1). Hence A249151(p − 1) = p − 1.

## A006093 ⊆ A249428: A249151(2p − 1) = p − 1

Let k = 2p − 1 with p prime. The case p = 2 is in the data (A249151(3) = 1), so take p odd.

- **p! does not divide P(k).** For q = p we have r₁ = p − 1, so the i = 1 term vanishes, and p² > k. Hence v_p(P(k)) = 0.
- **(p − 1)! divides P(k).**
  - Odd primes q < p do not divide k + 1 = 2p. So v_q(P(k)) ≥ v_q(k!) ≥ v_q((p − 1)!).
  - For q = 2, the i = 1 term vanishes, and for i ≥ 2 the factors are at least 1 because 4 ∤ 2p. Also ⌊(2p − 1)/2^i⌋ = ⌊(p − 1)/2^(i−1)⌋. So v₂(P(k)) ≥ Σ_{i≥2} ⌊(p − 1)/2^(i−1)⌋ = v₂((p − 1)!).

So A249151(2p − 1) = p − 1, that is, p − 1 ∈ A249428. (The entry's own remark that A249428 also contains 11 is consistent: 11 + 1 = 12 is not prime.)

## The converse for A249151 (partial)

The claim is that A249151(k) = k only for k = p − 1. Write n = k + 1 = q^e·u with q ∤ u.

- Let U_q = u(q^e − 1)/(q − 1) and R_q = Σ_{i>e} ⌊n/q^i⌋·(q^i − 1 − (n mod q^i)).
- In the formula for v_q(P(k)), the terms with i ≤ e vanish. For i > e we have r_i = (n mod q^i) − 1 and ⌊k/q^i⌋ = ⌊n/q^i⌋. So v_q(P(k)) = R_q + Σ_{i>e} ⌊n/q^i⌋.
- Also v_q(k!) = Σ_{i≤e} (n/q^i − 1) + Σ_{i>e} ⌊n/q^i⌋ = U_q − e + Σ_{i>e} ⌊n/q^i⌋.
- Hence v_q(P(k)) − v_q(k!) = R_q − U_q + e.
- For primes q ∤ n there is nothing to check, by the lemma.
- So A249151(k) ≥ k iff R_q ≥ U_q − e for every q | n, and A249151(k) ≥ k + 1 iff R_q ≥ U_q for every q | n.

So a composite n = k + 1 gives a fixed point exactly when R_q ≥ U_q − e for every prime q | n and R_q ≤ U_q − 1 for at least one of them. Two cases are ruled out by hand:

- **n = q^e with e ≥ 2.** Then R_q = 0 < U_q − e, so k! ∤ P(k).
- **n has a prime factor q with q² > n, and n ≠ q.** Then e = 1, R_q = 0 and U_q − e = u − 1 ≥ 1, so again k! ∤ P(k).

A search over all composite n ≤ 2·10⁶ finds no other fixed point. So the converse holds for k < 2·10⁶, but we have no proof in general.

**Status.** PROVED: A249434's "A006093 (conjectured)" and A249428's "A006093 (seems to be a subsequence)". PARTIAL: "A006093 gives all k with A249151(k) = k" (one direction proved; the converse proved for prime-power n and for n with a large prime factor, and checked for k < 2·10⁶).
