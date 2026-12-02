# A325686 — Barker's conjectured g.f. and recurrence

**Status:** proved. Barker (May 2019) conjectured a g.f. and a recurrence of order 9; Cariboni confirmed them for n ≤ 5000.

## Closed form

a(n) counts ordered triples (x, y, z) of distinct positive integers with x + y + z = n, excluding those with x + y = z or x = y + z.

- **Distinct-part triples.** Partitions of n into 3 distinct parts correspond to partitions of n − 3 into exactly 3 parts (subtract 2, 1, 0). There are round((n−3)²/12) of these. Each gives 6 ordered triples.
- **x + y = z.** This forces z = n/2, so n is even. Then x + y = n/2 with x ≠ y. Such x and y are automatically different from z, which leaves n/2 − 1 − [4 | n] choices.
- **x = y + z.** By symmetry this gives the same count.
- **Both.** The two conditions together force y = 0, so they never hold together.

Hence

  a(n) = 6·round((n−3)²/12) − 2·[n even]·(n/2 − 1 − [4 | n])   (n ≥ 3).

## G.f.

The first piece has g.f. 6x³ · x³/((1−x)(1−x²)(1−x³)). The second has 2(x⁴/(1−x²)² − x⁴/(1−x⁴)). Their difference simplifies to

  2x⁶(1 + 3x + 3x² + 5x³)/((1 − x)³(1 + x)²(1 + x²)(1 + x + x²)),

which is Barker's g.f. The denominator expands to 1 − x² − x³ − x⁴ + x⁵ + x⁶ + x⁷ − x⁹, and the numerator has degree 9. So the recurrence a(n) = a(n−2) + a(n−3) + a(n−4) − a(n−5) − a(n−6) − a(n−7) + a(n−9) holds for n > 9. ∎

## Verification

`scripts/top1000/check_a325686.py` checks the following:

- brute-force counts against the closed form for n < 200;
- the data;
- exact equality of the two rational functions;
- the series of the g.f. up to n = 120.
