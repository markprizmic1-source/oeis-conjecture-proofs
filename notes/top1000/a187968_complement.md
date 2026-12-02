# A187968: "complement (conjectured) of A098021" holds by the current definitions

**Bonus item.** Rank 1066, outside the top 1000.

**Sequences.**
- A187967(n) = ⌊(n+2)r⌋ − ⌊nr⌋ − ⌊2r⌋ with r = √2, n ≥ 1.
- A187968 lists the positions of 1 in A187967. Its name says "complement (conjectured) of A098021".
- A098021 is now *defined*, after N. J. A. Sloane's 2016 edit using C. Kimberling's definition, as "Positions of 0's in the zero-one sequence [n*r+2*r]-[n*r]-[2*r], where r=sqrt(2)".

**Status.** **Proved**, trivially.

## Proof

**A187967 takes only the values 0 and 1.** Write ⌊(n+2)r⌋ − ⌊nr⌋ − ⌊2r⌋ = ⌊{nr} + {2r}⌋, where {·} is the fractional part. Both fractional parts are in [0, 1), so their sum is in [0, 2), and the floor is 0 or 1.

**The two lists are complementary.** A187968 and A098021 are the positions of 1 and of 0 in this same sequence, both indexed from n = 1. Hence they partition the positive integers. ∎

## Check

`scripts/top1000/check_a187968.py` checks two things:
- A187967 takes only the values 0 and 1, for n < 10⁴;
- the positions of 1 and of 0 reproduce both entries' data, and also Greubel's formula A098021(n) = 3n + 2⌊n√2⌋.

## Suggested OEIS edit

Remove "(conjectured)" from A187968's name.
