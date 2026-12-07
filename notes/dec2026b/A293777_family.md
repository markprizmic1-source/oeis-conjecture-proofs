# A293777, A293778, A340545: no centrally symmetric diagonal Latin squares of order n ≡ 2 (mod 4)

**Definition.** A diagonal Latin square L of order n (both diagonals are transversals) is centrally symmetric if there is a symbol map σ with L(n−1−i, n−1−j) = σ(L(i,j)) for all i, j (σ is then an involution).
**Claim (E. I. Vatutin et al.).** It seems that a(n) = 0 for n ≡ 2 (mod 4) in A293777 (normalized count), A293778 (total count) and A340545 (main classes).
**Status: PROVED** for all three.

## Proof
Let n = 2m with m odd, and ρ(i) = n−1−i (no fixed points).

*σ has no fixed symbol.* The main-diagonal cells (i,i) and (ρi,ρi) are distinct. If σ(s) = s and s sits at (i,i), it also sits at (ρi,ρi): two cells of the main diagonal with the same symbol, contradicting the diagonal property. So σ is a fixed-point-free involution and the symbols split into m pairs {s, σs}.

*Counting in the top-left quarter.* Let TL = rows 0..m−1 × columns 0..m−1 (and TR, BL, BR likewise); central symmetry maps TL ↔ BR and TR ↔ BL. Let x_s = #(cells of TL containing s). Each top row contains s once, so #(s in TR) = m − x_s; each left column contains s once, so #(s in BL) = m − x_s. Central symmetry gives #(σs in BL) = #(s in TR) = m − x_s, while the column count for σs gives #(σs in BL) = m − x_{σs}. Hence x_{σs} = x_s, and

  m² = |TL| = Σ_s x_s = 2·Σ_{pairs {s,σs}} x_s

is even, so m is even. This contradicts m odd. Hence no such square exists for n ≡ 2 (mod 4), and all three sequences vanish there. ∎

(The second step is the argument behind the known nonexistence of "strongly symmetric" Latin squares of order ≡ 2 mod 4, cf. R. J. R. Abel, Australas. J. Combin. 72 (2018) 306–328, which cites it as Lemma 2.4 of an earlier paper. The new observation needed for the OEIS claim is the first step: the diagonal property forces σ to be fixed-point-free, which reduces centrally symmetric diagonal squares to that case.)

Verification: `scripts/dec2026b/A293777_family.py` finds examples of orders 4 and 8 and confirms by exhaustive search that there are none of order 6.
