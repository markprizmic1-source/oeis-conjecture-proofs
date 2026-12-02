# A063019 — Scambler's interpretation (Dyck paths whose ascents have length ≡ 0 or 1 mod 4): proved

**Status:** proved.
- Mathar's recurrence in this entry was already settled by R. Israel (true for n >= 5, false at n = 4).
- Arndt's sum was proved by L.-H. Su.
- Scambler's "Apparently" claim was the remaining open statement. It is proved here.

**Check:** `scripts/top1000/check_batch6.py` (DP over Dyck paths, n <= 17).

**Claim (D. Scambler, May 09 2012).** For n > 0, a(n) is the number of Dyck (n-1)-paths in which every ascent has length ≡ 0 or 1 (mod 4).

**Proof.** Let S be a set of allowed ascent lengths and F the g.f. of Dyck paths whose ascents all have length in S. A nonempty such path factors uniquely as

    U^k D R_1 D R_2 ... D R_k,

where k ∈ S is the length of the first ascent and each R_i is an arbitrary such path. Every R_i starts right after a D and ends right before a D, so its ascents are maximal runs of U's. Hence F = 1 + f(xF), with f(z) = Sum_{k ∈ S} z^k.

For S = {k >= 1 : k ≡ 0, 1 (mod 4)} we get f(z) = (z + z^4)/(1 - z^4). Put G = xF. Then

    G = x(1 + f(G)) = x(1 + G)/(1 - G^4),   that is,   x = G - G^2 + G^3 - G^4.

So G is the compositional inverse of y - y^2 + y^3 - y^4, which is the g.f. of A063019. Therefore a(n) = [x^n] xF = [x^(n-1)] F. QED.
