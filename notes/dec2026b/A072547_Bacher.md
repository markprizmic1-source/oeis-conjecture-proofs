# A072547 and Bacher's variation of Pascal's triangle

**The entries.**

- **A072547** is the main diagonal T(n, n) of the array with T(a, 0) = T(0, a) = 1, 0, 1, 0, … (that is, [a even]) and T(a, b) = T(a − 1, b) + T(a, b − 1).
- The entry links R. Bacher, *Chebyshev polynomials, quadratic surds and a variation of Pascal's triangle* (arXiv:1509.09054). The link carries the editorial note "[It is only a conjecture that this is the same sequence. It would be nice to have a proof.]"
- Bacher (§4.3) defines a triangle l with l(i, 0) = (−1)^i, l(i, i) = 1 and l(i, j) = l(i − 1, j − 1) + l(i − 1, j). He notes that its central coefficients l(2n, n) = 1, 0, 2, 6, 22, 80, 296, 1106, … "coincide seemingly with A72547".

**Theorem.** l(2n, n) = T(n, n) = A072547(n + 1) for all n ≥ 0.

**Proof.**

1. **Same recurrence.** Put S(a, b) = l(a + b, b). Bacher's rule becomes S(a, b) = S(a, b − 1) + S(a − 1, b) for a, b ≥ 1, the same recurrence as T, with boundary values S(a, 0) = (−1)^a and S(0, b) = 1.
2. **The difference.** D = S − T satisfies the same recurrence, with boundary values D(a, 0) = (−1)^a − [a even] = −[a odd] and D(0, b) = 1 − [b even] = [b odd]. In particular D(0, 0) = 0.
3. **Antisymmetry.** The reflected array D′(a, b) = D(b, a) satisfies the same recurrence, with boundary values D′(a, 0) = [a odd] = −D(a, 0) and D′(0, b) = −[b odd] = −D(0, b). The boundary values determine the solution, so D′ = −D, that is, D(b, a) = −D(a, b).
4. **Conclusion.** Taking a = b gives D(n, n) = 0, so S(n, n) = l(2n, n) equals T(n, n). ∎

**Status: PROVED.** `scripts/dec2026b/A072547_Bacher.py` builds both arrays to n = 60. It checks Bacher's listed values and the entry's data, and checks the antisymmetry of D on the whole square.
