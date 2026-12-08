# A353076 is finite: all 884 terms

Mark Vladimir Prizmic, 9 December 2026 (Bangkok; 8 December UTC).

[A353076](https://oeis.org/A353076): odd numbers k with σ(k) > (e^γ/2)·k·log log k.

**Result.** A353076 has exactly 884 terms. The largest is

a(884) = 277093800961598968947975375 = 3⁴·5³·7²·11·13·17·…·61 = A110464(23).

The complete list is [b353076_complete.txt](b353076_complete.txt) (OEIS b-file format; sha256 f931214f15ad05e7dd71eba0422753e96de6358ca87b3fb094c1c8ba5d182aa3).

## Why the sequence is finite

Washington and Yang (L. C. Washington and A. Yang, *Analogues of the Robin–Lagarias criteria for the Riemann hypothesis*, Int. J. Number Theory 17 (2021), 843–870, [arXiv:2008.04787](https://arxiv.org/abs/2008.04787)) proved that the Riemann hypothesis is equivalent to

σ(n) < (e^γ/2)·n·log log n for every odd n ≥ N = 3⁴·5³·7²·11·13·…·67 = 18565284664427130919514350125 (= A110464(24)).

The Riemann hypothesis is now a theorem: L. Alpöge released a Lean 4 proof on 20 November 2026 (*Note on the Riemann Hypothesis*, <https://alpo.ge/remark.pdf>; formal proof <https://github.com/leanprover-community/riemann-hypothesis>, certified by the Lean FRO and the Mathlib Initiative). So every term of A353076 is below N, and the list is complete once every odd k < N has been decided.

## How every odd k < N was decided

Script: [../scripts/a353076_complete.py](../scripts/a353076_complete.py) (sha256 3f76b957b7ca0f1d75c52b85a56b0d4c9eecee575df3053be64363e77246cfa4). It ran on 9 December 2026 in Python 3 (standard library; numpy only for the brute-force check), 52 s in total.

- **Search.** Depth-first over k = p₁^a₁·…·p_r^a_r with odd primes p₁ < … < p_r. At a node m whose primes are all below P[j], each descendant is m·r with r built from primes ≥ P[j]. If r has s distinct primes, then σ(k)/k ≤ σ(m)/m·∏_{i<s} P[j+i]/(P[j+i]−1) and k ≥ m·∏_{i<s} P[j+i], since x/(x−1) decreases and the i-th smallest prime of r is at least P[j+i]. The threshold (e^γ/2) log log k increases with k, so a branch is dropped only if, for every s with m·∏_{i<s} P[j+i] < N, the first bound is at most the threshold at the second. The same bound, with the factor q/(q−1) for the current prime q, stops the loop over exponents. Both tests are monotone, so each loop ends at its first failure.
- **Precision.** The tests use floating point with a relative margin of 10⁻⁹ in favour of keeping a branch. Each candidate is then decided exactly: σ(k)/k as a fraction against the threshold computed to 80 significant digits. The closest case is k = 69619524975, with σ(k)/k minus the threshold equal to 6.74·10⁻⁵, so there is no near-tie.
- **Size.** The search visits 1951 nodes and never uses a prime above 67.

## Checks

- Brute force over every odd k < 10⁷ (a divisor-sum sieve) gives the same 318 terms.
- The 470-term b-file of A353076 (Amiram Eldar; terms up to 4059320265) is reproduced exactly.
- A second, cruder pruning rule bounds with all new primes that fit at once, against the threshold at the smallest size. It visits 3,626,812 nodes, uses primes up to 211, and gives the same 884 terms.
- N itself is not a term: σ(N)/N minus the threshold is −3.4·10⁻⁴, as the Washington–Yang equivalence requires.
- The entry's comment says that the first 23 oddly colossally abundant numbers (A110464) are terms. All 23 are in the list, A110464(24) = N is not, and a(884) = A110464(23).

## Credit

That the sequence is finite is Washington and Yang's theorem combined with Alpöge's proof of the Riemann hypothesis. The search and the complete list are new: the OEIS entry, as of 8 December 2026, lists 470 terms, has no `fini` or `full` keyword, and does not mention Alpöge.

## Proposed OEIS edit

This needs a free edit slot and Mark's OK on the exact text. It adds the keywords `fini` and `full`, replaces the b-file with [b353076_complete.txt](b353076_complete.txt), and adds this comment:

```
The Riemann hypothesis is now a theorem (L. Alpöge, Nov 2026, with a Lean proof certified by the Lean FRO and the Mathlib Initiative), so by the theorem of Washington and Yang every term is less than A110464(24) = 18565284664427130919514350125. A search over all odd numbers below that bound shows that this sequence has exactly 884 terms, the largest being a(884) = A110464(23) = 277093800961598968947975375. - _Mark Vladimir Prizmic_, Dec 09 2026
```

The LINKS line would point to this note and the script.
