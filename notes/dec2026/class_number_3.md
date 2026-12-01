# Class number 3 discriminants: A328825 completed; A344409 conjecture 1 proved, conjecture 2 false

Mark Vladimir Prizmic, December 2026.

## Tool: class numbers of orders
Let D = f²d_K with d_K fundamental and χ = (d_K/·). Then

    h(D) = h(d_K) · f · Π_{p|f}(1 − χ(p)/p) / [O_K* : O_f*],

where h is the wide (ideal) class number of the order of discriminant D (Cox, *Primes of the form x²+ny²*, Thm 7.24; Neukirch I.12.12).

The same formula applies relatively: if O' ⊂ O has index p, then h(O') = h(O)·p(1 − χ_O(p)/p)/[O*:O'*]. Here χ_O(p) = χ(p) if p ∤ cond(O), and 0 otherwise. The unit index [O*:O'*] divides the order of (O/pO)*/(ℤ/pℤ)*, which is

- p+1 if p is inert,
- p−1 if p is split,
- p if p | disc(O).

## A328825 (negative discriminants, class group C₃): the list is complete
**Theorem.** The 25 listed terms are all negative discriminants of class number 3.

*Proof.* Since 1 − χ(p)/p ≥ 1 − 1/p, the formula gives h(D) ≥ h(d_K)·φ(f)/u, where u ≤ 3. So h(D) = 3 forces:

- h(d_K) ∈ {1, 3}, because h(d_K) divides h(D) by surjectivity of Cl(D) → Cl(d_K);
- φ(f) ≤ 9, hence f ≤ 30.

The imaginary quadratic fields with h = 1 are known completely (Heegner–Baker–Stark), and so are those with h = 3 (Oesterlé 1985, via Goldfeld–Gross–Zagier; also Watkins 2004).

Running through all f ≤ 30 for these 9 + 16 fields gives exactly 25 discriminants (`c3_derive.py`). The non-fundamental ones are

- 4·{11, 19, 23, 31, 43, 67, 163} = 44, 76, 92, 124, 172, 268, 652,
- 108 = 6²·3,
- 243 = 9²·3.

These match the data. As an independent check, a PARI brute force over |D| ≤ 10⁶ (`c3.gp`) also finds exactly these 25. ∎

This also explains the entry's observations. The even terms are 4|d_K| with |d_K| ≡ 3 (mod 4), plus 108, so they are all ≡ 12 (mod 16). And k/4 is either a term (k/4 = 23 or 31) or a class-number-1 discriminant (A133675).

## A344409 (positive discriminants of orders, class number 3)

**Conjecture 1 — PROVED.**

*(a) If k ≡ 4 (mod 16) is a term, then k/4 is a term or lies in A133315.* Write k = 4D' with D' ≡ 1 (mod 4), so 2 ∤ disc(O_{D'}). Two cases:

- D' ≡ 1 (mod 8), so 2 splits. The unit index divides 1, so h(k) = h(D')·2(1 − 1/2) = h(D'). Hence h(D') = 3.
- D' ≡ 5 (mod 8), so 2 is inert. Then h(k) = 3h(D')/ι with ι | 3. So h(D') = 1 (when ι = 1) or h(D') = 3 (when ι = 3).

*(b) If k ≡ 0 (mod 16) is a term, then k/4 is a term.* Here D' = k/4 ≡ 0 (mod 4), so 2 | disc(O_{D'}). The local factor is 2 and ι | 2, so h(k) = 2h(D')/ι. Since h(k) = 3 is odd, ι = 2 and h(D') = 3. ∎

This was checked against the b-files: no violations among the 10001 terms.

**Conjecture 2 ("k ∈ A006832 iff k/4 is not a term") — FALSE.** Smallest counterexample: k = 1332 = 3²·148.

- 1332 is a term: h(1332) = 3 in PARI's quadclassunit.
- 1332/4 = 333 is not a term: h(333) = 1.
- 1332 is not the discriminant of a totally real cubic field. It is absent from the A006832 b-file, which is complete up to 199768.

The reason: Cl(1332) → Cl(148) is a surjection between groups of order 3, hence an isomorphism. So the unique cubic ring class field of 1332 is already that of 148, and the corresponding cubic field has discriminant 148.

Up to 199768 there are 336 such counterexamples; 1332, 2061, 2313, 3636, 5076, … all come from an odd square factor m², m ∈ {3, 7, 9, …}.

**Corrected statement (proved).** A term k lies in A006832 iff k/m² is not a term for every m > 1. *Proof.* By Hasse's correspondence (Hasse 1930; Cohen, *Advanced Topics in Computational Number Theory*, §5.4 and §8.4), cubic fields of discriminant D correspond to *primitive* cubic characters of the ring class group Cl(D), i.e. characters not factoring through Cl(D/m²) for any m > 1. When Cl(k) ≅ C₃, its single cubic character factors through Cl(k/m²) exactly when h(k/m²) = 3, because the induced map is surjective. ∎

The corrected statement has no exceptions in the b-files: 0 violations up to 199768.

Scripts: `c3_derive.py`, `c3.gp`, `chk.gp`, plus the b-file checks in this note's commands.
