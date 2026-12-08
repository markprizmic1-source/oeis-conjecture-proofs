# Two disproofs: A296205 (with A307370) and A115772 (with A178891), and A115774 ⊆ A115772

`scripts/dec2026b/short_results_dec8h.py` checks everything below.

## A296205: Wiseman's characterization fails at 810000

**The entry.** A296205 lists the k with Π_{d | k², gcd(d, k²/d) prime} gcd(d, k²/d) = k².

**The conjecture (Wiseman, 2019).** Except for a(1) = 1, the terms "appear to be" the cubefree numbers with exactly two distinct prime factors. The same claim appears in A307370's comment, "The Heinz numbers of these partitions appear to be given by A296205": the Heinz numbers of partitions with two distinct parts, none repeated more than twice, are exactly those numbers.

**Counterexample: k = 810000 = 30⁴ = 2⁴·3⁴·5⁴.**

- Here k² = 2⁸3⁸5⁸.
- A divisor d = 2^a 3^b 5^c has gcd(d, k²/d) prime exactly when one exponent is 1 or 7 and the other two are 0 or 8.
- For each prime p ∈ {2, 3, 5} there are 2·2·2 = 8 such divisors, each with gcd p.
- So the product is 2⁸3⁸5⁸ = k², and 810000 is a term. It has three distinct prime factors and is not cubefree.
- Its Heinz partition 1⁴2⁴3⁴ has three distinct parts, so A307370's comment fails at the same number.

The entry’s b-file (10000 terms, up to 31874) stops long before 810000.

**The true statement.** The terms are:

- 1;
- the numbers p^a q^b with p ≠ q primes and a, b ∈ {1, 2} (Wiseman's set);
- the numbers (p₁p₂⋯p_w)^(2^(w−1)) with w ≥ 3 distinct primes.

The smallest terms of the third kind are 30⁴ = 810000, 42⁴, 66⁴, 70⁴, … and, for w = 4, 210⁸.

**Proof.** Write n = Π_{i≤w} p_i^(E_i) and d = Π p_i^(f_i) with 0 ≤ f_i ≤ E_i. Then gcd(d, n/d) = Π p_i^(min(f_i, E_i − f_i)).

1. This gcd is prime iff exactly one index i has min(f_i, E_i − f_i) = 1 and every other index has f_j ∈ {0, E_j}.
2. For the special index i, the number of choices of f_i is c(E_i), where c(1) = 0, c(2) = 1 (f = 1), and c(E) = 2 for E ≥ 3 (f = 1 or E − 1).
3. Each other index has 2 choices. Hence

   A295666(n) = Π_{d|n, gcd prime} gcd(d, n/d) = Π_i p_i^(c(E_i)·2^(w−1)).

For n = k² with k = Π p_i^(e_i), we have E_i = 2e_i ≥ 2. So k is a term iff c(2e_i)·2^(w−1) = 2e_i for every i:

- **w = 0 (k = 1):** the product is empty, so it equals 1 = k².
- **w = 1:** c(2e) = 2e is impossible (c(2) = 1, and c = 2 for e ≥ 2).
- **w = 2:** we need c(2e_i) = e_i, which holds iff e_i ∈ {1, 2}.
- **w ≥ 3:** e_i = c(2e_i)·2^(w−2) ≥ 2, so c = 2 and e_i = 2^(w−1).

**Two consequences.**

- The entry's own remark that A006881 (pq), A054753 (pq²) and A085986 (p²q²) "seem to be subsequences" is true.
- The same formula with general exponents shows that every fixed point of A295666 (the terms of A296204) is a square: all E_i must be even. So the formula a(n) = A000196(A296204(n)) is valid.

**Status: DISPROVED** (A296205's conjecture and A307370's comment).

## A115772: Detlefs's "x OR 4x" fails at 325

**The entry.** A115772 lists the i with 13·i = A048720(21, i), the carryless (GF(2)[X]) product of 21 and i.

**Detlefs's claim (2010).** The terms "appear to be the set of all n that can be expressed as x OR 4x". A178891, which lists n OR 4n, asks: "Perhaps this is a rearrangement of A115772?"

**Counterexample: 325 = 65 OR 260 = 101000101₂.**

- 13·325 = 4225, but 21 ⊗ 325 = 4097, so 325 is not a term.
- The entry's data run to 351 and indeed skip 325.
- So A178891 is not a rearrangement of A115772: A178891(65) = 325. Moreover A178891 repeats values, for example A178891(17) = A178891(21) = 85.

**What is true.**

- **Every term of A115772 is of the form x OR 4x.** So only Detlefs's converse fails.
- **A115774 ⊆ A115772.** A115774 lists the i with 15·i = 23 ⊗ i. This answers the question "Subset of A115772 ?" in A115774 and "Superset of A115774 ?" in A115772.

**Proof (finite automata).** Read the binary digits of i from the least significant end.

- **The carry automaton.** Bit t of k·i is determined by the last few digits of i and the carry; the carry is bounded by the number of 1's of k. Bit t of m ⊗ i is the XOR of the same digits. So {i : k·i = m ⊗ i} is accepted by a finite automaton whose state is the last D − 1 digits together with the carry, where D is the larger of the bit lengths of k and m. The automaton rejects as soon as the two bits differ, and it accepts when zero padding returns it to the start state.
- **The x OR 4x automaton.** A number n is x OR 4x for some x iff every 1 of n at position b has a 1 at position b − 2 or b + 2. If so, take x to be the 1's of n whose position + 2 is also a 1. Checking this needs only the last four digits.
- **The inclusions.** An inclusion between two such languages holds iff no reachable state of the product automaton is accepting for the first and non-accepting for the second. The products have 24 states (A115772 against x OR 4x) and 14 states (A115774 against A115772), and neither has such a state. The reverse product (x OR 4x against A115772) does have one, and the shortest witness is 325.

The script builds the three automata, checks them against brute force for i < 2¹⁴, and runs the three product searches.

**Status: DISPROVED** (Detlefs's characterization and the rearrangement question). The inclusion A115774 ⊆ A115772 is **PROVED**.
