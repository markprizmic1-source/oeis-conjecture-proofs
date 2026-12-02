# A249457, A249458: the curvature denominators are 7·3^n and 3·7^n

**Sequences.** A249457 and A249458 list the numerators of the curvatures of the chains of touching circles inscribed in the larger and smaller segments of a unit circle, cut by a chord of length √84/5. They rank 146 and 147 in the December 2026 ranking.

**Conjectures (in the entries).**
- The denominators of A249457 are A005032(n) = 7·3^n.
- The denominators of A249458 are A169634(n) = 3·7^n.

**Status.** Both are proved below.

**Source of the curvature formulas.** W. Lang proved closed forms for the curvatures in the comments of A249862 and A249864 (Nov 2014):

  C_n = 5(X(n) + 3^n)/(7·3^n)  (larger segment),  C′_n = 5(X′(n) + 7^n)/(3·7^n)  (smaller segment).

Here X = A249862 satisfies X(0) = 1, X(1) = 17, X(n) = 34X(n−1) − 9X(n−2), and X′ = A249864 satisfies X′(0) = 1, X′(1) = 13, X′(n) = 26X′(n−1) − 49X′(n−2). The entries also record that their numerators are 5(X(n) + 3^n) and 5(X′(n) + 7^n).

What remains is to show that these fractions are already in lowest terms.

## Proof

**Larger segment.** We must show that 3 and 7 do not divide X(n) + 3^n. (The factor 5 is coprime to 21.)
- **Mod 3.** For n ≥ 2, X(n) ≡ 34X(n−1) ≡ X(n−1). So X(n) ≡ X(1) = 17 ≡ 2 for n ≥ 1, and X(n) + 3^n ≡ 2 (mod 3). For n = 0 the denominator is 7 and the numerator is 10.
- **Mod 7.** The recurrence becomes X(n) ≡ 6X(n−1) − 2X(n−2). The sequence 3^n satisfies the same recurrence mod 7, because 6·3 − 2 = 16 ≡ 9 = 3². It also has the same initial values 1 and 3 ≡ 17. Hence X(n) ≡ 3^n and X(n) + 3^n ≡ 2·3^n ≢ 0 (mod 7).

So gcd(5(X(n) + 3^n), 7·3^n) = 1, and the reduced denominator of C_n is 7·3^n = A005032(n).

**Smaller segment.**
- **Mod 7.** For n ≥ 2, X′(n) ≡ 26X′(n−1) ≡ 5X′(n−1). So X′(n) ≡ 6·5^{n−1} ≢ 0 for n ≥ 1, while 7^n ≡ 0.
- **Mod 3.** X′(n) ≡ 2X′(n−1) − X′(n−2), so X′ is an arithmetic progression mod 3 starting 1, 13 ≡ 1. Hence X′(n) ≡ 1 and X′(n) + 7^n ≡ 2 (mod 3).
- **n = 0.** The fraction is 10/3.

So the reduced denominator of C′_n is 3·7^n = A169634(n). ∎

## Check

`scripts/top1000/check_a249457_a249458.py` checks the following:
- 5(X(n) + 3^n) and 5(X′(n) + 7^n) reproduce the OEIS numerators.
- The gcds are 1 for n < 400.
- The four congruences used above hold.

## Suggested OEIS edit

Replace "The denominators are conjectured to be A005032" with "The denominators are A005032". Add: "C(n) = 5*(A249862(n)+3^n)/(7*3^n) is reduced, since A249862(n) == 2 (mod 3) for n >= 1 and A249862(n) == 3^n (mod 7)." Make the analogous edit in A249458 with A169634: A249864(n) == 1 (mod 3), and A249864(n) == 6*5^(n-1) (mod 7) for n >= 1.
