# A139544: forms x² + nxy + y² and x² + my² representing the same primes

**Sequence.** A139544 lists the numbers that are not a difference of two squares of positive integers: 1, 2, 4, and every m ≡ 2 (mod 4).

**Conjecture.** These numbers do not occur in A139491, the m for which some form x² + nxy + y² represents exactly the same primes as x² + my². This is stated formally as OMA oeis-a139544.lean (no proof there yet):

> If n, m ≥ 1 and Q₁ = x² + nxy + y², Q₂ = x² + my² represent the same primes, then m = u² − v² for some u > v ≥ 1.

**Status.** Proved below.

## Tools

- **(T1) Dirichlet.** There are infinitely many primes in every coprime residue class.
- **(T2) Necessary condition.** If an odd prime p ∤ D is represented by a form of discriminant D, then the Kronecker symbol (D/p) = 1.
- **(T3) Weber–Meyer.** Let f be a primitive binary quadratic form with non-square discriminant. If f represents an integer ≡ a (mod M) that is coprime to M, then f represents infinitely many primes ≡ a (mod M).

  This is the statement that every (narrow) ray class of the order contains infinitely many prime ideals of degree 1: norms of ideals in the same ray class mod M agree mod M.

The numbers that are not u² − v² with u > v ≥ 1 are exactly 1, 4, and all m ≡ 2 (mod 4). So it suffices to show that these m never satisfy SamePrimes(n, m). Write D₁ = n² − 4. It is a square only for n = 2, and in that case Q₁ = (x+y)² represents no primes. So assume n ≠ 2.

## Proof

**Two residue facts about Q₁.** Write Q₁ = X² − kY² with X = x + (n/2)y and k = (n/2)² − 1 (n even).
- If n ≡ 2 (mod 4), then k ≡ 0 (mod 8), so every odd prime represented is ≡ X² ≡ 1 (mod 8).
- If n ≡ 0 (mod 4), then k ≡ 3 (mod 4), so X² − kY² ≡ X² + Y² (mod 4), and every odd prime represented is ≡ 1 (mod 4).

**Case m ∈ {1, 4}.** By Fermat, Q₂ represents every prime p ≡ 1 (mod 4).

The character (D₁/·) is non-trivial on the classes ≡ 1 (mod 4) modulo 4|D₁|. Otherwise it would equal 1 or χ₋₄, forcing D₁ = □ or −4□, which is impossible for n ≠ 2.

By (T1), choose a prime p ≡ 1 (mod 4) with p ∤ D₁ and (D₁/p) = −1. Then Q₂ represents p but, by (T2), Q₁ does not.

**Case m ≡ 2 (mod 4).** Let p be an odd prime represented by Q₂. Then x is odd, and:
- y even gives p ≡ 1 (mod 8);
- y odd gives p ≡ 1 + m ≡ 3 or 7 (mod 8).

In particular Q₂ represents no prime ≡ 5 (mod 8).

- **n even.** Q₂(1,1) = 1 + m is odd and ≡ 3 (mod 4). By (T3), Q₂ represents a prime p ≡ 1 + m (mod 8), hence p ≡ 3 (mod 4). By the residue facts, Q₁ represents only odd primes ≡ 1 (mod 4).
- **n odd.** For odd t, Q₁(1, 4t) = 1 + 4nt + 16t² ≡ 5 (mod 8). By (T3) with M = 8, Q₁ represents infinitely many primes ≡ 5 (mod 8), and Q₂ represents none of them.

  Q₁ is primitive, and D₁ is non-square for odd n. For n = 1 the form is positive definite, and (T3) still applies.

In every case the two forms represent different sets of primes. ∎

## Verification

`scripts/top1000/check_a139544.py` checks:
- the mod-8 and mod-4 residue facts by brute force;
- that for every n ≤ 60 and every excluded m ≤ 400, an explicit distinguishing prime below 20000 exists. Only exact criteria are used: an explicit representation, or the Kronecker obstruction (T2);
- that all listed terms of A139491 are differences of two positive squares.
