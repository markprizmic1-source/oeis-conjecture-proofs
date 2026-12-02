# A089026: Ordowski's gcd conjecture, reduced to Wolstenholme-type coincidences

**Status:** partial, not counted.

**The conjecture** (Ordowski, 2019): for n > 3, a(n) = gcd(n, A007406(n−1)). Here A007406(m) is the numerator of H⁽²⁾_m = Σ_{k≤m} 1/k², so the claim is that this gcd is n for prime n and 1 for composite n.

**What is settled:**

- **Prime n:** this is Wolstenholme's theorem, since p divides the numerator of H⁽²⁾_{p−1} for p ≥ 5.
- **Composite n, reduction:** a prime p | n can divide the numerator only if p² | S_M. Here S_M = Σ_{j≤M} j⁻² (a p-adic unit sum), M = ⌊(n−1)/p^e⌋, and p^e ≤ n−1 < p^{e+1}.
- **Search:** for p < 4·10⁴ the only such pairs are (7, 3), (16843, 8421) and (16843, 16842). Note that 16843 is the first Wolstenholme prime.
- **Case e = 1:** none of these pairs gives a counterexample.
- **Direct check:** the conjecture holds for 4 ≤ n ≤ 2500 by exact computation.

**What is open:** the cases e ≥ 2, and primes p ≥ 4·10⁴.

Script: `scripts/top1000/check_a089026_partial.py` (original search: `a089026_search.py`).

## Reduction

Fix a prime p | n and let e be maximal with p^e ≤ n−1, so M < p.

- The terms k = p^e·j with j ≤ M contribute p^{−2e} S_M.
- Every other term has p-adic valuation at least −2(e−1).

So H⁽²⁾_{n−1} = p^{−2e}(S_M + p²R) with R p-integral. For p to divide the reduced numerator we need v_p(S_M + p²R) ≥ 2e + 1 ≥ 3, and in particular p² | S_M.

## The case e = 1

Here n must be (M+1)p. The terms with p ∤ k form M+1 full sets of nonzero residues, and Σ_{r=1}^{p−1} r⁻² ≡ 0 (mod p) for p ≥ 5. Hence p divides the numerator iff p³ | S_M.

The script finds p³ ∤ S_M for all three pairs, so n = 28, 141851746 and 283686649 are not counterexamples.
