# The exp(x·H(x)) lemma: A251569 (proved), with a second proof of A251568

Prior art: A251569 is not in open-math-agents (2 Dec 07:52 UTC) and has no proof on OEIS.

**Lemma.** Let H ∈ Z[[x]] with H(0) = 1, and let a(n) = n!·[xⁿ] exp(x·H(x)). Then a(n) ≡ 1 (mod n(n−1)) for every n ≥ 2.

**Proof.** Expanding the exponential,

  a(n) = Σ_{j=0}^{n} (n!/j!)·[x^{n−j}] H(x)^j.

- The term j = n is [x⁰]Hⁿ = 1.
- The term j = n − 1 is n·[x¹]H^{n−1} = n(n−1)·h₁, where h₁ = [x¹]H.
- For j ≤ n − 2, the factor n!/j! = n(n−1)⋯(j+1) contains both n and n − 1, and [x^{n−j}]H^j is an integer.

So every term except j = n is divisible by n(n−1). ∎

**Corollaries (Bala's "it appears" claims).**
- **A251569:** e.g.f. exp(x·G), with G = 1 + xG³ (ternary trees). Hence n(n−1) | a(n) − 1. (Checked for n < 200.)
- **A251568:** e.g.f. exp(x·C²), with C the Catalan g.f. Same conclusion. This gives a second proof of the result in A251568_A273845.md.

**Does not cover A193281 or A246689.** Their e.g.f.s have the form exp(x·K(x)) with K ∉ Z[[x]] (the coefficients 1/k come from −log(1 − x^m)). Those claims remain open here.
