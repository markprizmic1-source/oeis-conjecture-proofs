# A379725: Ordowski-type formula for A023900(n·A000396(n)) holds whenever the n-th perfect number is even

**Status:** partial, not counted.

- **Proved here:** the conjecture holds for every n for which A000396(n) is even. In particular it holds for all n ≤ 17 unconditionally, because odd perfect numbers exceed 10^1500 (Ochem–Rao 2012). It holds for all n if there is no odd perfect number.
- **Conditional:** if an odd perfect number ever sat at an even index of A000396, the conjecture would fail there.

Script: `scripts/top1000/check_a379725_partial.py`.

## Statement

a(n) = f(n·P_n), where f = A023900, f(m) = ∏_{p|m} (1 − p), and P_n = A000396(n). The conjecture is

  a(n) = (−1)^{n+1} f(n) f(P_n).

## Proof

**A factorization.** f depends only on the set of prime factors of its argument, so

  f(ab) = f(a)·f(b) / f(rad gcd(a, b)).

**Even P_n.** Write P_n = 2^{p−1}·M with M = 2^p − 1 prime. Its prime factors are 2 and M. Moreover M > n, since M is at least the n-th prime, so M ∤ n. So rad gcd(n, P_n) is 2 if n is even and 1 if n is odd, with f(2) = −1. This gives f(nP_n) = (−1)^{n+1} f(n) f(P_n). ∎

**Odd P_n (hypothetical).** Then gcd(n, P_n) is odd. Each odd prime p gives |1 − p| ≥ 2, so f(rad gcd) is never −1, and it equals 1 only when gcd(n, P_n) = 1. So the formula would fail for every even n, and for odd n it would hold exactly when gcd(n, P_n) = 1.

**Unconditional range.** The first 17 even perfect numbers are below 10^1500; the 17th Mersenne exponent is 2281. Any odd perfect number is larger, so P_1, …, P_17 are even.

The script checks the data and the identity for n ≤ 10.
