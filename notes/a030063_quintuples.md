# A030063: there is no Diophantine quintuple

[A030063](https://oeis.org/A030063) concerns Fermat's Diophantine m-tuples: sets of distinct positive integers in which 1 plus the product of any two elements is a perfect square. The associated conjecture says there is no such set with five elements. It is formalized, and still listed as open, in [lefttosolve2/open-math-agents](https://github.com/lefttosolve2/open-math-agents) (`statements/oeis-a030063.lean`, as of 29 Nov 2026).

**This is a known theorem, not new work.** B. He, A. Togbé and V. Ziegler, *There is no Diophantine quintuple*, Trans. Amer. Math. Soc. 371 (2019), 6665–6709 (arXiv:1610.04020), proved exactly this. Their statement covers sets of five distinct positive integers {a, b, c, d, e} such that xy + 1 is a square for all distinct x, y in the set. That is word for word the open statement: `s.card = 5`, all elements positive, and `IsSquare (x*y + 1)` for x ≠ y.

Background:
- Dujella (J. reine angew. Math. 566 (2004)) proved there are only finitely many Diophantine quintuples.
- He–Togbé–Ziegler finished the problem by showing none exist.
- The statement can be closed by citation. A Lean proof would require formalizing their paper, which is out of reach for now.
