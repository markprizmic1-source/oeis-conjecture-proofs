# A122835 — Reshetnikov's conjectured closed form

**Status:** proved. Below we also prove the recurrence in %F, which the entry states without proof.

## The recurrence

Let T be a topology on an n-set X (n ≥ 1) in which any two open sets are comparable or disjoint. Consider the maximal open sets ≠ X. Two distinct ones, U and V, cannot be comparable, so they are disjoint. Then U ∪ V is open and strictly contains U, so U ∪ V = X. Hence there is either one maximal proper open set or exactly two, and the two would be complementary.

- **One maximal proper open set M** (M = ∅ allowed). Every open set other than X lies in M, so T = T|_M ∪ {X}, where T|_M is a topology of the same kind on M. Conversely, any such topology on M ⊊ X gives one on X. This case contributes Σ_{k=1..n} C(n,k) a(n−k).
- **Two, U and V = X∖U.** Suppose some open A has ∅ ≠ A ⊊ U. Then A ∪ V is open. It is neither comparable with U nor disjoint from it, which is impossible. The same holds for V, so T = {∅, U, V, X}. This case contributes 2^{n−1} − 1.

So a(n) = 2^{n−1} − 1 + Σ_{k=1..n} C(n,k) a(n−k), with a(0) = 1. ∎

## Closed form

Write A(x) for the e.g.f. The recurrence gives (2 − e^x)A − 1 = (e^{2x} − 1)/2 − (e^x − 1). Hence A = (e^{2x} − 2e^x + 3)/(2(2 − e^x)) = (3/4)/(1 − e^x/2) − e^x/2, which is Somos's e.g.f. Since 1/(1 − e^x/2) = Σ_{m≥0} e^{mx}/2^m, for n ≥ 1

  a(n) = (3/4)·Li_{−n}(1/2) − 1/2.

**Reshetnikov's form** is 3·2^{n−3}(Φ(1/4, −n, 1/2) + 2Li_{−n}(1/4)) − 1/2. To see it agrees, split j ≥ 1 by parity:

  2^n(Φ(1/4, −n, 1/2) + 2Li_{−n}(1/4)) = Σ_{m≥0} (2m+1)^n/4^m + 2Σ_{m≥1} (2m)^n/4^m = 2Σ_{j≥1} j^n/2^j = 2Li_{−n}(1/2).

Hence 3·2^{n−3}(…) = (3/4)Li_{−n}(1/2), and the conjectured formula equals a(n) for all n ≥ 1. ∎

## Verification

`scripts/top1000/check_a122835.py` checks the following:

- brute-force enumeration of these topologies for n ≤ 5;
- the recurrence against the data for n ≤ 11;
- both closed forms (mpmath, 40 digits) for n ≤ 11.
