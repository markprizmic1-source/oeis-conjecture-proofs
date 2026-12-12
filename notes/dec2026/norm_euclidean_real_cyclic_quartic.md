# Norm-Euclidean real cyclic quartic fields: first results (13 Dec 2026)

Author: Mark Vladimir Prizmic. Working notes; not refereed.

## Status of the problem
- Real quadratic: classified (classical).
- Complex cyclic quartic: exactly Q(zeta_5) and the quartic subfield of Q(zeta_13) (van der Linden; Lemmermeyer, arXiv:1108.6215).
- Cyclic cubic: classified (Bagger, Booker, Kerr, McGown, Starichkova, Trudgian, arXiv:2507.05862).
- Prime degree 5, 7, ...: GRH lists (McGown; Lezowski-McGown, arXiv:1601.03433).
- **Real cyclic quartic: no classification found in the literature (search 13 Dec 2026).**

## Elimination lemma (Heilbronn-type)
Let K be real cyclic quartic, and let m be the product of the rational primes that are
totally ramified in K (exactly the primes ramified in the quadratic subfield k).
The ideal M = prod of the primes above them is Galois-stable with O_K/M = Z/m and N(M) = m.
If h(K) = 1, write M = (beta). For an integer a coprime to m and any eta in O_K,
gamma = a - eta*beta satisfies gamma = a mod M, so N(gamma) = a^4 mod m.
If K is norm-Euclidean, some such gamma has |N(gamma)| < m.
**Witness:** a residue r = a^4 mod m such that no integral-ideal norm n < m, coprime to m,
has n = r or n = -r mod m. A witness proves K is not norm-Euclidean.
Ideal norms coprime to the conductor: a prime q may appear to any power if q splits completely,
to an even power if q splits into two degree-2 primes, to a multiple-of-4 power if q is inert.

## Case A: prime conductor p (K = quartic subfield of Q(zeta_p), p = 1 mod 8)
Script `scripts/quartic_witness_prime.py`, all 165,976 primes p = 1 mod 8 below 10^7:
**only p = 17, 41, 73, 89, 113 survive.** Largest witness needed: 1343.
All five have h = 1 (PARI bnfinit, certified flag). Conductor 16 (Q(zeta_16)^+) also survives, h = 1.

## Case B: composite conductor
PARI enumeration of all real cyclic quartic fields with conductor <= 1500: 430 fields, 178 with h = 1.
The witness test eliminates 118. The 60 survivors all have quadratic subfield
k = Q(sqrt 5), Q(sqrt 2) or Q(sqrt 13) (so m = 5, 2 or 13 is too small for the lemma),
times one extra prime ramified only in K/k. These look like infinite families:
a relative (K/k) version of the Heilbronn argument is needed to show finiteness.

## Plan
1. Case A: GRH bound for the quartic character (now certified: Alpoge's Dirichlet GRH),
   then extend the sieve to that bound; settle 16, 17, 41, 73, 89, 113 by Euclidean-minimum computation.
2. Case B: relative Heilbronn argument over k = Q(sqrt 2), Q(sqrt 5), Q(sqrt 13).
