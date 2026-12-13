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

### Structured witness and the explicit bound (Case A)
Let chi be the quartic character mod p (even, since p = 1 mod 8), and let qa != qb be primes
with chi(qa), chi(qb) != 1. If n = qa*u with qa not dividing u, p - n = qb*v with qb not dividing v,
and chi(n) = 1, then n is a witness (a single factor qa, or qb, makes an integer a non-norm).

**Lemma (unconditional).** With T = (p-1)/(qa*qb) - 1 and
B(p) = (2/pi^2) sqrt(p) log p + (4/pi^2) sqrt(p) log log p + 1.5 sqrt(p)
(Pomerance's explicit Polya-Vinogradov bound for primitive even characters), if
T (1 - 1/qa - 1/qb) > 9 B(p) + 3, then a structured witness exists.
Proof: u runs over the progression u = u0 mod qb (u0 = p/qa mod qb) with qa*u < p, so it has at least T terms.
Detect chi(u) = conj(chi(qa)) with (1/4) sum_j conj(c)^j chi^j(u); chi, chi^2, chi^3 are primitive
and even, and each sum over the progression is an interval sum, so it is at most B(p).
This gives at least T/4 - 3B/4 terms. Remove u divisible by qa, and u with qb^2 | p - qa*u
(each is a sub-progression; count at most (T/q + 1)/4 + 3B/4). QED.

**GRH input (certified for Dirichlet L-functions).** For p >= 10^8:
- q1 < (1.17 log p - 6.36)^2 (Bach 1990, as stated in McGown, arXiv:1102.2043, Thm 3.1).
- q2 < 3 (log(p*q1))^2: apply Bach's least prime outside a proper subgroup, coprime to the modulus,
  with modulus p*q1 and H = {x : chi(x) = 1}.

Plugging in gives every p > 2.05e20 (script below; `p0` cell). **Problem: 2e20 is far too large to sieve.**

Sharpening routes:
(a) use the actual q1, q2: the lemma succeeds for (q1, q2) = (2, 3) once p > 3.4e6, (11, 13) once p > 9.9e7,
    and (29, 31) once p > 4.0e9. So above 1e10 only primes whose two smallest non-quartic-residue primes
    are both large can fail. Those p are quadratic residues of almost every small prime, which is a
    congruence condition (pseudosquare-type sieve);
(b) a sharper explicit Polya-Vinogradov bound (arXiv:1909.01052, constant about 1/4 of Pomerance's log term);
(c) explicit GRH bounds for the character sums themselves.

### Sieve to 10^10 (13 Dec 2026)
`scripts/quartic_qsieve.c` (C, structured witnesses only), run on 4 cores in 412 s:
all 113,758,759 primes p = 1 mod 8 with p <= 10^10 checked; **exceptions: 17, 41, 73, 89, 113 only**
(the same five as the Python full-search sieve to 10^7, which this program reproduces exactly).
Combined status of Case A: the only possible norm-Euclidean fields with prime conductor
p <= 10^10 are p = 17, 41, 73, 89, 113 (plus conductor 16). Gap still open: 10^10 < p < 2.05e20.

### GRH threshold 1.55e11 (McGown-type construction, 13 Dec 2026)
Assume GRH for the Dirichlet L-functions of conductor dividing 4*p*q1*q2 (claimed proved by Alpoge, Nov 2026).
Let p = 1 mod 8 be prime, chi the quartic character mod p, q1 < q2 the two smallest primes with chi(q) != 1.

**Construction.** Let r > 0 with (r, q1 q2) = 1 and chi(r) = chi(q2)^(-1).
- q1 >= 3: let k0 in [1, q1-1] with k0 = p (q2 r)^(-1) mod q1, and n0 = q2 r k0.
  Every k < q1 is a product of primes < q1, so chi(k) = 1, so chi(n0) = 1; q2 || n0; q1 | p - n0.
  If q1^2 divides p - n0, take the least prime m not dividing k0 (m < q1 when q1 >= 5; for q1 = 3, k0 = 2, use m = 4),
  k1 in [1, q1-1] with m k1 = k0 mod q1, n1 = q2 r m k1. Then m k1 != k0 and both are < q1^2, so they lie in
  different classes mod q1^2, and only one class makes q1^2 | p - n. So q1 || p - n for n = n0 or n1.
- q1 = 2: n = q2 r if q2 r = 3 mod 4; otherwise n = 3 q2 r (needs q2 >= 5; (q1,q2) = (2,3) is covered by the
  unconditional Polya-Vinogradov lemma for p > 3.4e6). Then 2 || p - n.
In every case n is a witness once n < p, and n <= m q1 q2 r <= 11 q1 q2 r (for q1 < 2310), 9 q2 r (q1 = 3), 3 q2 r (q1 = 2).

**GRH bounds** (p >= 10^10, L = log p):
- q1 < (1.17 L - 6.36)^2: Bach 1990, as stated in McGown, J. Theor. Nombres Bordeaux 24 (2012), Thm 3.1.
- q2 < 2.5 L^2: McGown Thm 3.2 (any non-principal even chi mod m >= 10^9).
- r < 22.5 L^2: McGown Thm 3.3 with l = 4. His proof (Lemmas 3.19-3.22, Prop 3.23) uses l only as the
  degree of K: chi^k primitive for k = 1..l-1 (true mod a prime p), sum over k of omega^(-k) = 0,
  K totally real with Delta = p^(l-1) = p^3 (true since p = 1 mod 8). His numerical steps were rechecked with
  l = 4: 0.82, 0.14, 2.27 l hold for x >= 3393, and the final step sqrt(x) <= 1.51 (l-1) log f needs log f >= 14.5.
**Result:** 11 q1 q2 r < p for all p > P0 = 1.55e11 (log P0 = 25.77); for log p >= 60 the crude bound
q1^2 q2 r < p is used. So, under GRH, no field of prime conductor p > 1.55e11 is norm-Euclidean.
**Sieve 10^10 < p <= 1.6e11 complete (13 Dec 2026):** 1,502,113,122 primes p = 1 mod 8 (four ranges:
390,750,376 + 376,473,825 + 369,690,132 + 365,198,789), exceptions: none (45 min on 4 cores, scripts/quartic_qsieve.c).
Since 1.6e11 > P0 = 1.55e11, under GRH Case A reduces to p in {17, 41, 73, 89, 113} plus conductor 16.

### The six surviving fields
- Conductor 16 (disc 2048): M(K) = 1/2, norm-Euclidean (Lezowski's euclid database, table_euc.db).
- Conductor 17 (disc 4913): M(K) = 1/4, norm-Euclidean (same database; our lower bound 1/4 agrees).
- Conductor 41 (disc 68921): **M(K) = 31/41, norm-Euclidean** (Lezowski's euclid 1.0, PARI 2.5.5, 37 s;
  8 critical points, all with denominator the prime above 41). Matches our lower bound exactly.
- Conductor 89 (disc 704969): **M(K) < 0.960313, norm-Euclidean** (euclid proved the bounds k < 5, 4.24, ..., 1.062, 0.960
  in turn; stopped once below 1). With our lower bound: 50/89 <= M(K) < 0.9604. Log: data/quartic_euclid/euclid_f89_direct.txt.
- Conductor 73 (disc 389017): **M(K) < 1, norm-Euclidean** (patched euclid, k = 1 test, 1784 s: "No problem, we will try
  with k < 1.000000"; units with embeddings ~198). Unpatched euclid did not finish in 5.5 h. Lower bound 36/73.
  Log: data/quartic_euclid/euclid_f73_fast.txt; patch: scripts/euclid_patch/.
- Conductors 41, 73, 89, 113: no non-Euclidean point with denominator of norm <= 4000
  (coset-covering certificate search; it does detect p = 97, 137, 193, 233). Exact m(xi) over all rational
  points with denominator norm <= 1500 gives the rigorous lower bounds
  M >= 31/41, 36/73, 50/89, 98/113, each attained at the ramified prime. These are probably the true minima,
  so all four are probably norm-Euclidean. **Proof still needed**: run Lezowski's euclid program (GPL, needs PARI 2.5).

## Case B: composite conductor
PARI enumeration of all real cyclic quartic fields with conductor <= 1500: 430 fields, 178 with h = 1.
The witness test eliminates 118. The 60 survivors all have quadratic subfield
k = Q(sqrt 5), Q(sqrt 2) or Q(sqrt 13) (so m = 5, 2 or 13 is too small for the lemma),
times one extra prime ramified only in K/k. These look like infinite families:
a relative (K/k) version of the Heilbronn argument is needed to show finiteness.

### Literature context for Cases A and B (found 13 Dec 2026)
- Heilbronn, "On Euclid's algorithm in cyclic fields", Canad. J. Math. 3 (1951), Theorem 1: for each degree k >= 4,
  only finitely many cyclic fields of degree k with prime-power discriminant are Euclidean (inexplicit).
  For k = 4 that is exactly Case A, so Case A finiteness is known; our contribution would be the explicit,
  complete list (as McGown and Lezowski-McGown did for prime degree).
- Heilbronn (same paper, last section; quoted in Lemmermeyer's "Euclidean Rings", arXiv:2608.23216)
  names the real quartic fields Q(sqrt(omega*p)), omega = (5+sqrt5)/2, disc 125 p^2, p = 3 mod 20, as a
  family in which E.A. "may possibly hold in an infinity of cases". That is our Case B family over Q(sqrt 5).
  **So Case B contains a 75-year-old open question of Heilbronn; a full classification is not a realistic target.**
- Genus theory explains the Case B shape: real cyclic quartic with h = 1 and composite conductor needs
  conductor p*r with p = 5 mod 8 totally ramified and r = 3 mod 4 (or 4, 8), or 2-power analogues.

## Plan
1. Case A: GRH bound for the quartic character (now certified: Alpoge's Dirichlet GRH),
   then extend the sieve to that bound; settle 16, 17, 41, 73, 89, 113 by Euclidean-minimum computation.
2. Case B: relative Heilbronn argument over k = Q(sqrt 2), Q(sqrt 5), Q(sqrt 13).
