# A049997: Sun's conjecture on F(m)F(n) perfect powers is a 2007 theorem

Z.-W. Sun (OEIS A049997, Jan 2 2025; also MathOverflow Q485037) conjectured that F(m)F(n) with 2 < m < n is a perfect power only for (m, n) = (3, 6), and checked this for n ≤ 900. The statement is still listed as open in lefttosolve2/open-math-agents (`statements/oeis-a049997.lean`, as of 29 Nov 2026).

**This was already proved, and is not new.** Y. Bugeaud, F. Luca, M. Mignotte and S. Siksek, *Perfect powers from products of terms in Lucas sequences*, J. reine angew. Math. 611 (2007), 109–129 (doi:10.1515/CRELLE.2007.075), Theorem 3. They show that the only solutions of F_m F_n = y^p in integers 2 ≤ m < n and p ≥ 2 are F_2F_6 = 8, F_3F_6 = 16 and F_2F_12 = 144. The case p = 2 goes back to Cohn and Ribenboim.

Restricting to 2 < m < n leaves only F_3 F_6 = 2·8 = 16 = 2^4. Any perfect power y^k with k ≥ 2 is a p-th power for some prime p dividing k, so the theorem covers every perfect power. This is exactly Sun's conjecture. ∎
