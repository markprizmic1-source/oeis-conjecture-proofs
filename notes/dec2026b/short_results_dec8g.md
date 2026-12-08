# Eight short results: A072823, A047229, A070179, A065296, A328961, A291166, A069040, A182103

Each of these entries states a conjecture ("appears to be", "seems", "are all …?") with no proof on its page. We found none in open-math-agents (snapshot of 8 Dec 2026), the OEIS-Settled repository or a web search. All eight are true. One of them, A047229, needs a small correction to its statement: the range x ≥ 0 must be x ≥ 1. For A291166 the key lemma is a standard fact about Haar graphs; what is new is the translation to binary positions.

`scripts/dec2026b/short_results_dec8g.py` checks every statement against the entries' data and over wider ranges.

## A072823: numbers that are not the sum of two powers of 2

**Claim (Detlefs, 2014).** For k > 1, k is a term iff there are x > y with x OR y = k, x + y ≠ k and x < k.

The terms are 1 and the numbers with at least three 1's in binary. A power 2^a with a ≥ 1 equals 2^(a−1) + 2^(a−1), and a number with two 1's is a sum of two distinct powers.

Since x + y = (x OR y) + (x AND y), the condition x + y ≠ k says x AND y ≠ 0. Also x OR y = k makes x and y submasks of k.

- **Three or more 1's.** Let the 1's of k sit at positions b₁ < b₂ < b₃ < …. Take x = k − 2^b₁ and y = 2^b₁ + 2^b₂. Then x OR y = k, x AND y = 2^b₂ and x < k. Also x ≥ 2^b₃ + 2^b₂ > y.
- **k = 2^a + 2^b with a > b.** The proper submasks are 0, 2^b and 2^a. For x = 0 the AND is 0. For x = 2^a or 2^b, y must contain the other bit and share x's bit, so y = k > x.
- **k = 2^a.** The only proper submask is 0.

So for k > 1 the condition holds iff k has at least three 1's, that is, iff k is a term. The term k = 1 has no such pair, and the claim excludes it.

## A047229: numbers ≡ 0, 2, 3, 4 (mod 6)

**Claim (Cloitre, 2002).** These are the n such that n never divides 3^x − 2^x for x ≥ 0.

**Correction.** At x = 0, 3^0 − 2^0 = 0, which every n divides. So, read literally, no n qualifies. The intended range is x ≥ 1.

**Proof with x ≥ 1.** The terms are the n ≥ 0 with gcd(n, 6) > 1. We show these are exactly the n that divide no 3^x − 2^x with x ≥ 1.

- If 2 | n: 3^x − 2^x is odd for x ≥ 1.
- If 3 | n: 3^x − 2^x ≡ −2^x ≢ 0 (mod 3).
- If n = 0: 3^x − 2^x > 0 for x ≥ 1, and 0 divides only 0.
- If n ≥ 1 and gcd(n, 6) = 1: 2 is invertible mod n. Let x ≥ 1 be the multiplicative order of 3·2⁻¹ modulo n. Then n | 3^x − 2^x.

## A070179: primes for which 2 is a square but not a fourth power

**Claim (Detlefs, 2014).** These are the primes p with 4^((p−1)n/8) mod p = (p − 2)(n mod 2) + 1 for all n ≥ 1. That is, the powers 4^((p−1)n/8) mod p run p − 1, 1, p − 1, 1, …. The exponent must be an integer, so the claim implicitly requires p ≡ 1 (mod 8). Then it says exactly that 4^((p−1)/8) ≡ −1 (mod p).

**Proof.** We go through the primes by residue.

- **p = 2.** Both x² ≡ 2 and x⁴ ≡ 2 are solvable (x = 0), so 2 is not a term. Also (p − 1)/8 is not an integer.
- **Odd p.** By the second supplement to quadratic reciprocity, 2 is a square mod p iff p ≡ ±1 (mod 8).
  - If p ≡ 7 (mod 8), then gcd(4, p − 1) = 2, so the fourth powers mod p are exactly the squares. Then 2 is a fourth power, and p is not a term.
  - If p ≡ 1 (mod 8), then 2 is a fourth power iff 2^((p−1)/4) ≡ 1. Since 2 is a square, 2^((p−1)/2) ≡ 1, so 2^((p−1)/4) ≡ ±1. Hence p is a term iff 2^((p−1)/4) ≡ −1, that is, 4^((p−1)/8) ≡ −1. In that case 4^((p−1)n/8) ≡ (−1)ⁿ, which is Detlefs's pattern.

So both descriptions give the primes p ≡ 1 (mod 8) with 2^((p−1)/4) ≡ −1 (mod p).

## A065296: the n with A065295(n) = 1

A065295(n) counts the s with 0 < s < n and s^s ≡ s (mod n). For n ≥ 2, s = 1 always counts.

**Claim.** Every term is prime.

**Proof.** A065295(1) = 0, so it suffices to find a second solution s ≠ 1 for every composite n.

- **n = ab with gcd(a, b) = 1 and a, b > 1.** By the CRT, take 0 < s < n with s ≡ 0 (mod a) and s ≡ 1 (mod b). Then s ≠ 1, s^s ≡ 0 ≡ s (mod a) and s^s ≡ 1 ≡ s (mod b).
- **n = p^k with k ≥ 2.** Take s = 1 + p^(k−1), so 1 < s < n. Since 2(k − 1) ≥ k, the binomial theorem gives s^s ≡ 1 + s·p^(k−1) ≡ 1 + p^(k−1) = s (mod p^k).

## A328961: σ₀(n) − 3 = (Ω(n) − 1)·ω(n)

The entry writes omega for Ω = A001222 and nu for ω = A001221.

**Claim (Wiseman, 2019).** The terms are the n with prime signature {2, 2} or {2, 1, 1}.

**Proof.** Write n = Π_{i≤k} p_i^(e_i) and g(e) = Π(e_i + 1) − 3 − (Σe_i − 1)·k. We split by k.

- **k = 0 (n = 1).** g = −2.
- **k = 1.** g = (e + 1) − 3 − (e − 1) = −1.
- **k = 2.** g = (a + 1)(b + 1) − 3 − 2(a + b − 1) = (a − 1)(b − 1) − 1. This is 0 iff a = b = 2.
- **k ≥ 3.** Raising one exponent e_j by 1 changes g by Π_{i≠j}(e_i + 1) − k ≥ 2^(k−1) − k ≥ 1. So g is strictly increasing in each exponent.
  - For k = 3, g(1, 1, 1) = −1 and g(2, 1, 1) = 0. Every other triple is at least a permutation of (2, 1, 1) in each coordinate, and differs from it somewhere, so g > 0 there.
  - For k ≥ 4, g ≥ g(1, …, 1) = 2^k − 3 − k(k − 1). This is 1 at k = 4, and it increases by 2^k − 2k > 0 at each step.

## A291166: connected Haar graphs

For n with m binary digits, the Haar graph H(n) has vertices u_i and v_i for i ∈ Z/m. It has an edge u_i v_(i+j) for every i and every position j (0 ≤ j < m) of a 1 in n. (MathWorld counts positions from the leading digit. Counting from the other end replaces the set J of positions by m − 1 − J, which does not change the argument.)

**Claim (Wiseman, 2019).** H(n) is connected iff the 1-based positions of the 1's of n, read from the least significant digit, have gcd 1. Equivalently, A326674(n) = 1.

**Lemma (standard).** The Haar graph with connection set J ⊆ Z/m is connected iff J − J generates Z/m. (See Lemma 1(i) of Estélyi and Pisanski, *Which Haar graphs are Cayley graphs?*, Electron. J. Combin. 23(3) (2016), #P3.10, who credit Du and Xu, 2000.)

The proof is short. A two-step walk u_i → v_(i+j) → u_(i+j−j′) moves the index by an element of J − J. Every v_t has a neighbour u_(t−j). So the component of u_0 contains all vertices iff the subgroup generated by J − J is all of Z/m.

**Proof of the claim.** By the lemma, H(n) is connected iff d = gcd(m, J − J) is 1. The leading digit has position m − 1 ∈ J, so the differences include (m − 1) − j for every j ∈ J. Every difference j − j′ is an integer combination of these. Let P = J + 1 be the set of 1-based positions, so m ∈ P. Then d = gcd(m, {m − p : p ∈ P}) = gcd(P). Reversing the digit order replaces J − J by −(J − J), so d does not change.

## A069040: the k dividing the numerator of B(2k)

**Claim (Rui Ferreira, Aug 2026).** k is a term iff Σ_{j=1}^{2k} j^(2k) ≡ k² (mod 2k).

The entry already notes that k is a term iff no prime p | k has (p − 1) | 2k. This follows from von Staudt–Clausen and Sylvester–Lipschitz. We show that the congruence is equivalent to the same condition.

**Lemma.** Let S_m(q) = Σ_{i=1}^{q} i^m.

- (a) For an odd prime p, a ≥ 1 and m ≥ 1: S_m(p^a) ≡ −p^(a−1) (mod p^a) if (p − 1) | m, and S_m(p^a) ≡ 0 (mod p^a) otherwise.
- (b) For a ≥ 1 and even m ≥ 2: S_m(2^a) ≡ 2^(a−1) (mod 2^a).

*Proof of the lemma.* Sum over a full period of residues, i = 0, …, p^a − 1; the term i = p^a agrees with i = 0 mod p^a because m ≥ 1.

1. For a ≥ 2 write i = r + t·p^(a−1), with 0 ≤ r < p^(a−1) and 0 ≤ t < p.
2. Since 2(a − 1) ≥ a, (r + t·p^(a−1))^m ≡ r^m + m·t·r^(m−1)·p^(a−1) (mod p^a).
3. Summed over t, the second term carries the factor Σt = p(p − 1)/2. For odd p this factor is divisible by p. For p = 2 the term is m·r^(m−1)·2^(a−1), which is 0 mod 2^a because m is even.
4. Hence S_m(p^a) ≡ p·S_m(p^(a−1)) (mod p^a), and by induction S_m(p^a) ≡ p^(a−1)·S_m(p) (mod p^a).
5. For odd p, S_m(p) ≡ −1 (mod p) if (p − 1) | m and 0 otherwise. For p = 2, S_m(2) = 1 + 2^m ≡ 1 (mod 2).

*Proof of the claim.* Let N = 2k and m = 2k, and let p^a ∥ N. The values j^m mod p^a have period p^a in j, so S_m(N) ≡ (N/p^a)·S_m(p^a) (mod p^a).

- **Odd p dividing k.** By (a), S_m(N) ≡ −(N/p^a)·p^(a−1), which is not 0 mod p^a, if (p − 1) | 2k, and S_m(N) ≡ 0 otherwise. Also k² ≡ 0 (mod p^a). So the congruence holds mod p^a iff (p − 1) ∤ 2k.
- **p = 2, k odd (a = 1).** S_m(N) ≡ k·S_m(2) ≡ 1 ≡ k² (mod 2).
- **p = 2, k even (a ≥ 2).** By (b), S_m(N) ≡ (N/2^a)·2^(a−1), which is not 0 mod 2^a, while 2^a | k². So the congruence holds mod 2^a iff k is odd. This is again "no prime p | k with (p − 1) | 2k" at p = 2, since (2 − 1) | 2k always.

By the CRT, Σ_{j≤2k} j^(2k) ≡ k² (mod 2k) iff no prime p | k has (p − 1) | 2k, that is, iff k is a term. ∎

## A182103: ∫₀^∞ e^(−x)·Φ_n(x) dx

Write Φ_n(x) = Σ c_j x^j. Since ∫₀^∞ e^(−x) x^j dx = j!, a(n) = Σ_j c_j·j!.

**Claim (Taylor, 2012).** a(n) > 0 for n > 1. The entry says the terms "appear to be all positive integers for n > 1"; they are integers trivially.

**Lemma.** For n ≥ 2 and every j, |c_j| ≤ p(j), the number of partitions of j.

*Proof.* For n ≥ 2, Φ_n(x) = Π_{d|n} (1 − x^d)^μ(n/d). Modulo x^(j+1) only the factors with d ≤ j matter. Each of them is 1, 1 − x^d or 1/(1 − x^d). In absolute value, each is dominated coefficient by coefficient by 1/(1 − x^d). So |c_j| ≤ [x^j] Π_{d≤j} 1/(1 − x^d) = p(j).

**Proof of the claim.** Let N = φ(n).

1. For n ≥ 2, Φ_n is palindromic and monic of degree N. So |c_j| = |c_(N−j)| ≤ p(min(j, N − j)) and c_N = 1.
2. Hence a(n) ≥ N! − B(N), where B(N) = Σ_{j=0}^{N−1} p(min(j, N − j))·j!.
3. B(N) < N! for every N ≥ 3. For 3 ≤ N ≤ 11 this is a direct computation; the script checks it up to N = 199. For N ≥ 12, put h = ⌊N/2⌋ and use p(i) ≤ 2^(i−1) for i ≥ 1. There are two groups of terms:
   - **Terms with j ≥ N/2, written i = N − j ≤ h.** Each of the i − 1 factors N − 1, …, N − i + 1 exceeds N/2, so (N − i)! ≤ (N − 1)!·(2/N)^(i−1). Hence Σ_{i=1}^{h} p(i)(N − i)! ≤ (N − 1)!·Σ_{i≥1} (4/N)^(i−1) = (N − 1)!·N/(N − 4).
   - **Terms with j < N/2, so j ≤ h.** These add at most Σ_{j≤h} 2^j·j! ≤ (h + 1)·2^h·h!. Also (N − 1)!/h! ≥ h^(N−1−h) ≥ h^(h−1). So these terms add at most (h + 1)·h·(2/h)^h·(N − 1)!, which is at most 0.058·(N − 1)! for h ≥ 6.

   So B(N) ≤ (N/(N − 4) + 0.058)·(N − 1)! ≤ 1.56·(N − 1)! < N!.
4. φ(n) ≤ 2 only for n ∈ {1, 2, 3, 4, 6}, where a(n) = 0, 2, 4, 3, 2. Every other n has φ(n) ≥ 4, so a(n) ≥ N! − B(N) > 0 by step 3.

Hence a(n) > 0 for every n > 1. The same bound gives a(n)/φ(n)! → 1. For prime p, a(p) = Σ_{j<p} j!, the left factorial A003422(p), as the entry notes.

## Verification

`scripts/dec2026b/short_results_dec8g.py` (about 10 seconds) checks the following:

- **A072823:** Detlefs's condition by brute force for k < 2¹¹.
- **A047229:** the corrected statement for n ≤ 3000.
- **A070179:** the two descriptions for p < 2·10⁵, and Detlefs's pattern for the listed terms.
- **A065296:** A065295 recomputed over the data range, and the explicit second solution for every composite n ≤ 20000.
- **A328961:** the criterion for n ≤ 10⁵.
- **A291166:** Haar-graph connectivity by union–find in both digit orders, against the gcd criterion, for n < 2¹².
- **A069040:** the numerators of B(2k) over the data range, the congruence against the prime criterion for k ≤ 1500, and both parts of the lemma.
- **A182103:** a(n) for n ≤ 300 against the data, the coefficient bound, B(N) < N! for 3 ≤ N < 200, p(i) ≤ 2^(i−1), and the constant 0.058.

All eight statements match the entries' data.
