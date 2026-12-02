# A285353 and A285354: positions of 0 and 1 in A285351, where A285351(n) = 2n + 1 − A285346(n)

**Bonus item.** These are unranked companion entries.

**Status:**

- **A285353: proved.** The conjecture is 3n − 2 − a(n) ∈ {0,1}.
- **A285354: corrected.** The conjecture as stated, 3n/2 + 1/2 − a(n) ∈ {0, 1/2, 1}, is false already at n = 2. With +1 in place of +1/2 it is true.

Script: `scripts/top1000/check_a285353_a285354.py`.

## Structure of A285351

Let w = A285345 be the fixed point, starting with 1, of s: 0 → 10, 1 → 1100. Each image s(c) has even length and contains equally many 0's and 1's. So the blocks s(w_i) of w = s(w) start at odd positions, and the prefix before each block contains exactly half 0's.

Read off where the 0's of each block sit, using A285351(n) = 2n + 1 − (position of the n-th 0):

- a block 10 contributes the value 1;
- a block 1100 contributes the values 0, 1.

Hence **A285351 = τ(w) with τ: 0 → 1, 1 → 01.** This is a decorated fixed point. The script checks the identity on 2·10⁵ terms against the definition, and against the OEIS data.

For decorated fixed points, the discrepancy machinery of the Kimberling batches gives exact ranges. Here the second eigenvalue of s is 0, so the analysis is exact after one level. The letter frequencies in τ(w) are 1/3 for 0 and 2/3 for 1.

## Results

| A-number | conjecture | exact set of values | verdict |
|---|---|---|---|
| A285353 (positions of 0) | 3n − 2 − a(n) ∈ {0,1} | 3n − a(n) ∈ {2, 3} | proved |
| A285354 (positions of 1) | 3n/2 + 1/2 − a(n) ∈ {0, 1/2, 1} | 3n/2 − a(n) ∈ {−1, −1/2, 0} | false as stated, e.g. n = 2, a(2) = 4 gives −1/2; true with +1: 3n/2 + 1 − a(n) ∈ {0, 1/2, 1} |
