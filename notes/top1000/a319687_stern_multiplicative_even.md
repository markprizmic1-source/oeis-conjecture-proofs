# A319687: all terms are even

**Status:** Proved, as a two-line corollary of the parity rule for Stern's sequence. That rule is in A261179 (Karttunen, 2025) and in OMA's Lean proof `oeis-a318509.lean`.

Script: `scripts/top1000/check_a209863_a319687_a307107.py`.

## Statement

a(n) = A318509(n) − A002487(n). Here A002487 is Stern's diatomic sequence s, and A318509 is the completely multiplicative function with A318509(p) = s(p).

The comment says "All terms seem to be even."

## Proof

1. **Parity rule.** s(n) is even if and only if 3 | n. This follows by induction from s(2n) = s(n) and s(2n+1) = s(n) + s(n+1): the residues mod 2 run 0, 1, 1, 0, 1, 1, …. It is proved in Lean in OMA (`stern_par`).

2. Hence s(p) is odd for every prime p ≠ 3, while s(3) = 2.

3. A318509(n) = ∏ s(p)^(e_p) is therefore even exactly when 3 | n.

4. So A318509(n) ≡ s(n) (mod 2) for all n, and a(n) is even. ∎

**Remark.** The same argument gives v₂(A318509(n)) = v₃(n), the conditional statement in A318509 (also proved in OMA).

## Check

The script verifies the claim for n < 20000.
