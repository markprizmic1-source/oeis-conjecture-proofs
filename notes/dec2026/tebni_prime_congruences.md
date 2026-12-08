# Prime-index congruence conjectures (mostly from M. Tebni): A364822, A355407, A355414, A355257, A345652, A350759, A372239, A372420, A372611

## A364822: a(p) ≡ 2 mod p for odd primes p
**Definition.** The e.g.f. is cosh(x)/(1 − 2·sinh(x)).

**Proof.** With t = eˣ − 1, the e.g.f. equals F(t) = (1 + t + t²/2)/(1 − t − t²), whose coefficients are p-integral for odd p. So a(n) = Σ_m f_m·m!·S₂(n, m).

By Fermat, m!·S₂(p, m) = Σ_j (−1)^{m−j}·C(m, j)·j^p ≡ m!·S₂(1, m) = [m = 1] (mod p) for m < p. For m ≥ p we have m! ≡ 0 mod p. So a(p) ≡ f₁ = a(1) = 2. ∎

In general, every e.g.f. F(eˣ − 1) with p-integral coefficients satisfies a(p) ≡ a(1) mod p.

## A355407, A355414, A355257 (and A355372): a(p) ≡ −1 mod p
**Definition.** The e.g.f. is log((1−x)/(1−2x))·(1−x)^{−c}, with c = 3, 4, 5 for A355372, A355407, A355414, and c = n for column n of A355257.

**Proof.** We have log((1−x)/(1−2x)) = Σ_{j≥1} (2^j − 1)x^j/j, so

  a(p) = p!·Σ_{j=1}^{p} ((2^j − 1)/j)·\[x^{p−j}](1−x)^{−c}.

For j < p, p!/j ≡ 0 mod p. The term j = p is (p−1)!·(2^p − 1) ≡ (−1)(2 − 1) = −1 by Wilson's and Fermat's theorems. This works for every c, including c = 0. ∎

A355372 itself was already proved by S. Fried (2025); A355407, A355414 and A355257 follow by the same one-line argument.

## A345652: a(p)² ≡ 1 mod p
In fact a(p) ≡ −1 mod p for odd p, and a(2) = −1.

**Definition.** The e.g.f. is exp(H), with H = (1+x)e^{−x} − 1. Its Hurwitz coefficients are h_n = (−1)ⁿ(1 − n) for n ≥ 1, so h₁ = 0.

**Proof.** We have a(p) = Σ over set partitions of [p] of Π_B h_{|B|}. Rotation by the cyclic group C_p preserves these weights. Non-fixed orbits have size p, so they contribute 0 mod p. The only fixed partitions are the single block and the partition into singletons, so

  a(p) ≡ h_p + h₁^p = (−1)^p(1 − p) ≡ −1 mod p. ∎

Hasler's stronger conjecture says that for n > 1, a(n) ≡ −1 mod n iff n is prime or n = 6. Its "if" direction (n prime) follows; the converse is open.

## A350759: a(p) + a(p+1) ≡ 2 mod p, and a(p+1) ≡ 1 mod p
**Definition.** A350759 is the signed Stirling-1 transform of A345652. Its e.g.f. is exp(x − (1+x)·log(1+x)), and the exponent has Hurwitz coefficients h₁ = 0 and h_n = −(−1)ⁿ(n−2)! for n ≥ 2.

**Proof.**
- **a(p).** The same C_p argument gives a(p) ≡ h_p = (p−2)! ≡ 1 mod p, by Wilson.
- **a(p+1).** Let C_p rotate p of the p+1 points and fix the last one. The fixed partitions are:
  - the whole set: weight h_{p+1};
  - {the p points} together with {the last point}: weight h_p·h₁;
  - all singletons: weight h₁^{p+1}.

  So a(p+1) ≡ h_{p+1} = −(p−1)! ≡ 1 mod p.

Adding, a(p) + a(p+1) − 2 ≡ 0 mod p. ∎

The second conjecture, a(p+1) ≡ 1 mod p(p+1), is proved here only mod p. Numerically a(n) ≡ 1 mod n for every 2 ≤ n ≤ 40, which would give the mod-(p+1) part. That general statement is not proved.

## A372239, A372420, A372611
**Definition.** The g.f. is (1 + cx)/((1 − 2x)√(1 − 4x)), with c = 2, 1, 3. So a(n) = g(n) + c·g(n−1), where g(n) = Σ_{k≤n} C(2k, k)·2^{n−k}.

**Proof.** Let p be an odd prime and m = (p−1)/2.
- For k < p, C(2k, k) = (−4)^k·C(−1/2, k) ≡ (−4)^k·C(m, k) mod p, since −1/2 ≡ m mod p.
- For m < k < p, C(2k, k) ≡ 0 mod p, since p divides (2k)! but not k!².
- C(2p, p) ≡ 2 mod p.

Therefore g(p) ≡ 2^p(1 − 2)^m + 2 ≡ 2(−1)^m + 2 and g(p−1) ≡ 2^{p−1}(−1)^m ≡ (−1)^m. This gives:
- for p ≡ 1 mod 4: a(p) ≡ 4 + c;
- for p ≡ 3 mod 4: a(p) ≡ −c.

These are exactly the two conjectures in each of the three entries. ∎

**Checks.** All statements were verified numerically for primes below 60 (A364822 below 40, A372xxx below 300).
