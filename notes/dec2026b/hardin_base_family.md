# Hardin's cross-base relations for words with bounded adjacent differences (380 entries)

## Claims

In December 2006 R. H. Hardin added a large family of entries counting words over {0, …, b−1} ("base b") whose adjacent letters differ by at most d. Each of them carries an "[Empirical]" comment relating the counts for neighbouring bases. Write a(base, n) for the n-th term of the entry with that base (and the same d). There are three kinds.

**Path words (131 entries).** "Number of base b n-digit numbers with adjacent digits differing by d or less" (leading zeros allowed; four entries are worded as strings over a b-symbol alphabet, n-tuples, arrays in [1..b]ⁿ, or keys with n cuts). The comment reads, for example in A126544 (b = 23, d = 5):

> a(base,n)=a(base-1,n)+11^(n-1) for base>=5n-4; a(base,n)=a(base-1,n)+11^(n-1)-2 when base=5n-5

In general: a(base, n) = a(base−1, n) + (2d+1)^(n−1) for base ≥ dn − (d−1), and a(base, n) = a(base−1, n) + (2d+1)^(n−1) − 2 when base = dn − d. The entries are A002714, A126358, A126362–A126386, A126395–A126419, A126473–A126479, A126481–A126484 and A126486–A126553, with d = 1, …, 5; the d = 1 entries write "base ≥ n" and "base = n − 1".

**Circular words (231 entries).** "Number of base b circular n-digit numbers with adjacent digits differing by d or less", where the last digit also counts as adjacent to the first. The comment reads

> a(base,n)=a(base-1,n)+F(d) for base>=d.int(n/2)+1 and F(d) is the largest coefficient in (1+x+...+x^(2d))^n

in 120 entries (A125370–A125489, d = 5, …, 9). In 111 entries (d = 1, 2, 3, 4) F(d) is written as A002426(n+1), A005191(n+1), A025012(n+1) or A025014(n+1), for example in A124709 (b = 16, d = 1): "a(base,n)=a(base-1,n)+A002426(n+1) for base>=1.int(n/2)+1".

**n × n arrays (18 entries).** "Number of n X n arrays with entries in 1..b in which adjacent entries differ by d or less" (A125530–A125547). The comment, with diff = d, reads

> a(base+1,n,diff)=a(base,n,diff)+F(n,diff) for base>=2.diff.(n-1) and F(n,diff)= (n=2, A063496(diff+1)) (n=3, A068744(diff+1)) (n=4, A068745(diff+1)) (n=5, A068746(diff+1)) (n=6, A068747(diff+1))

**Prior work.** Colin Barker added conjectured g.f.s to many of these entries in 2017. Proofs of those g.f.s for single bases exist: open-math-agents has Lean proofs for 28 entries of the family, and Perez Fontelles and Moulinier's OEIS-Settled repository has 25. They concern one base at a time, not the comparison between bases. For d = 1, Knopfmacher et al. give a closed form for the circular counts (cited in A124696). We found no proof of the cross-base relations. The OEIS wiki has a page on the circular family, which we could not open from here.

## Status: PROVED (all 380 entries)

All three relations follow from one lemma. They hold as stated in the 251 path and F(d) entries. In the other 129 the printed index of the referenced sequence is one too high, and A124696 also has a garbled condition; the corrected statements are proved.

## The shape lemma

Let G be a connected graph with vertex set V, let d ≥ 0, and let N(b) be the number of maps x: V → {0, …, b−1} with |x(u) − x(v)| ≤ d for every edge uv. Call two such maps (with values in ℤ) equivalent if they differ by a constant; a class is a *shape*, and its *range* is max x − min x.

**Lemma.** For b ≥ 1, N(b) − N(b−1) is the number of shapes of range at most b − 1.

*Proof.* The maps counted by N(b) but not by N(b−1) are those that take the value b − 1. Such a map is the translate of its shape whose maximum is b − 1. Conversely, a shape of range r ≤ b − 1 has exactly one translate with maximum b − 1, and its values lie in [b−1−r, b−1] ⊆ [0, b−1]. ∎

The range of a shape is at most d·diam(G), since values change by at most d along each edge of a shortest path. So for b − 1 ≥ d·diam(G) the difference N(b) − N(b−1) is the total number S(G, d) of shapes. Here we take:

- the path Pₙ (n-digit numbers), diameter n − 1;
- the cycle Cₙ (circular numbers), diameter ⌊n/2⌋;
- the n × n grid, diameter 2(n − 1).

## The three relations

**Path words.** A shape is determined by its n − 1 steps x(i+1) − x(i) ∈ [−d, d], so S(Pₙ, d) = (2d+1)^(n−1). The condition base ≥ dn − (d−1) is b − 1 ≥ d(n−1) = d·diam, so a(base, n) = a(base−1, n) + (2d+1)^(n−1).

At base = d(n−1), the shapes of range exactly d(n−1) are missing. A path shape has range d(n−1) only if all n − 1 steps equal +d or all equal −d. These are two shapes (n ≥ 2, d ≥ 1), so the difference is (2d+1)^(n−1) − 2. Both of Hardin's statements hold, for all n ≥ 1 (the second for n ≥ 2).

**Circular words.** A shape is a sequence of n steps in [−d, d] with sum 0. So

  S(Cₙ, d) = \[x⁰](x^(−d) + … + x^d)ⁿ,

the central coefficient of (1 + x + … + x^(2d))ⁿ. This is also its largest coefficient, since the coefficients are symmetric and unimodal. The condition base ≥ d·int(n/2) + 1 is b − 1 ≥ d⌊n/2⌋ = d·diam, so a(base, n) = a(base−1, n) + F(d) for all n ≥ 1. At n = 0 every count is 1, so the comment is meant for n ≥ 1.

**The index in the d = 1, …, 4 entries.** A002426, A005191, A025012 and A025014 are the central trinomial, pentanomial, heptanomial and "nonomial" coefficients, all with offset 0. So F(d) = A002426(n) for d = 1, and similarly for the others. The printed A002426(n+1) is off by one: at n = 1 the increment is 1 = A002426(1), while A002426(2) = 3. It would be right if those sequences had offset 1. This affects 110 entries besides A124696: A124697–A124719, A124726, A124783, A124784, A124799, A124803, A124804, A124807, A124828, A124843, A124851, A124852, A124857, A124858, A124864, A124892–A124894, A124898, A124935, A124947–A124958, A124994, A124998, A124999, A125316–A125326 and A125328–A125369.

**A124696.** The comment reads "a(base,n) = a(base-1,n) + A002426(n+1) for base = 1..floor(n/2)+1". This looks like Hardin's "1.int(n/2)+1" (that is, 1·int(n/2) + 1) misread as a range. As printed it is false below the threshold: for n = 4, a(2, 4) − a(1, 4) = 16 − 1 = 15, not 19. The proved form is a(base, n) = a(base−1, n) + A002426(n) for base ≥ ⌊n/2⌋ + 1.

**n × n arrays.** With b = base + 1 values, the condition base ≥ 2·diff·(n−1) is b − 1 ≥ d·diam, so the increment is S(grid, d), the number of n × n arrays over ℤ with adjacent differences at most d, up to a constant.

- n = 2: the 2 × 2 grid is the 4-cycle, so S = \[x⁰](x^(−d) + … + x^d)⁴ = Σ_{|t|≤2d} (2d+1−|t|)² = (2d+1)(8d² + 8d + 3)/3. This is A063496(d+1), since A063496(m) = (2m−1)(8m²−8m+3)/3 with offset 1. The printed index is correct.
- n = 3, …, 6: A068744, …, A068747 are defined as exactly these shape counts ("counting arrays differing by a constant as one"), with offset 0. So F(n, diff) = A068744(diff), …, not A068744(diff+1). For example, for n = 3 and diff = 1 the increment is 1665 = A068744(1), while A068744(2) = 87825.

## A misprinted offset

A126404 (base 17, d = 2) has offset 1, but its terms 1, 17, 79, … are the counts for n = 0, 1, 2, …, like those of its neighbours with offset 0.

## Verification

`scripts/dec2026b/hardin_base_family.py` holds all 380 entries with their parameters, first terms and parsed comments. It checks:

1. the definitions reproduce every entry's data (transfer-matrix counts);
2. the shape lemma directly, by enumerating shapes, in 254 small cases of all three kinds;
3. the totals (2d+1)^(n−1) and the central coefficient, and the "−2" exception;
4. that every comment's parameters are the ones the lemma gives;
5. that the referenced sequences are the central coefficients with offset 0, and that A063496(diff+1) and A068744(diff) count the 2 × 2 and 3 × 3 shapes;
6. the failure of A124696's printed condition;
7. the relations numerically, around their thresholds.
