# Quick "it appears" proofs: A143621, A098441, A002378, A328881

Prior art: none of these is in open-math-agents (2 Dec 07:52 UTC), and none has a proof on OEIS.

**A143621.** The claim is that (−1)^{C(n, 2^r)} is periodic with period 2^{r+1}: a block of 2^r plus signs followed by 2^r minus signs. By Lucas' theorem, C(n, 2^r) ≡ bit_r(n) (mod 2), so (−1)^{C(n, 2^r)} = (−1)^{bit_r(n)}, which has exactly that block structure. ∎

**A098441.** The claim is that a(n) = [xⁿ](x² + x + 16)ⁿ. For any a, b, c,

  Σ_n [xⁿ](a + bx + cx²)ⁿ tⁿ = 1/√(1 − 2bt + (b² − 4ac)t²),

which follows by Lagrange inversion: the sum equals 1/(1 − tφ′(w)) with w = tφ(w), where φ(w) = a + bw + cw². With a = 16, b = c = 1, we have b² − 4ac = −63. ∎ (Equivalently, a(n) = Σ_k C(n,k)C(n−k,k)·16^k; checked against the data.)

**A002378 (Peralta).** The claim is that the positive integers n for which x⌊x⌋ = n has no real solution are exactly the pronic numbers m(m+1).
- For ⌊x⌋ = m ≥ 1, the map x ↦ x⌊x⌋ = mx covers [m², m² + m).
- For ⌊x⌋ = −m ≤ −1, it covers (m² − m, m²].
- For 0 ≤ x < 1 the value is 0.

So the positive values attained are the union over m ≥ 1 of the open intervals (m(m−1), m(m+1)). The only positive integers missed are the endpoints m(m+1). ∎

**A328881.** The claim is that odd terms are never divisible by 5. Solving the recurrence gives 9a(n) = 2ⁿ + h(n mod 6), with h = (8, −2, 5, −8, 2, −5).
- For n ≥ 1, a(n) is odd iff h is odd, i.e. n ≡ 2 or 5 (mod 6). Then h = ±5, and 9a(n) ≡ 2ⁿ ≢ 0 (mod 5).
- a(0) = 1.

So no odd term is divisible by 5. ∎ (Checked for n < 400.)

**A377535 (Kreweras-style count).** a(n) = Σ_k (−1)^{n−k}C(n,k)(k+1)^k is the n-th forward difference of x^{x−1} at x = 1. The claim is that a(n) counts partial functions f on [n] whose domain together with their image covers [n].

**Proof.** By inclusion–exclusion over the set S of uncovered points: the partial functions avoiding S are exactly the partial functions on [n]∖S with values in [n]∖S. There are (m+1)^m of these, where m = n − |S|. So the count is Σ_S (−1)^{|S|}(n−|S|+1)^{n−|S|}, which equals a(n). ∎ (Brute force agrees for n ≤ 5.)
