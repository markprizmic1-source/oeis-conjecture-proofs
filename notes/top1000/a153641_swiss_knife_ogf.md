# A153641: Bala's conjectural o.g.f. for the Swiss-Knife polynomials

**Bonus item.** Rank 1130, outside the top 1000.

**Sequence.** A153641 lists the nonzero coefficients of Luschny's Swiss-Knife polynomials W_n(x). They are defined by the entry's Maple procedure; equivalently, Σ W_n(x)tⁿ/n! = e^{xt}·sech t. (The entry's Maple code uses this e.g.f., and so does Bala's Bernoulli-polynomial formula.)

**Conjecture (P. Bala, "checked up to O(t^13)").**

Σ_{n≥0} W_n(x)tⁿ = Σ_{k≥0} a_k Σ_{j=0}^{k} (−1)^j C(k, j)/(1 − (j + x)t), where a_k = 2^{−(k−1)/2}·cos((k+1)π/4).

Equivalently, W_n(x) = Σ_{k=0}^{n} a_k Σ_j (−1)^j C(k, j)(x + j)ⁿ.

**Status.** **Proved.** We also found an index slip in the entry's %F definition, described at the end.

## Proof

**Step 1: pass to the e.g.f.** The coefficient of tⁿ on the right is Σ_k a_k Σ_j (−1)^j C(k, j)(j + x)ⁿ. The terms with k > n vanish, because they are k-th differences of a polynomial of degree n. Taking the e.g.f. term by term, which is legitimate because (1 − e^t)^k = O(t^k), gives

e^{xt}·Σ_k a_k Σ_j (−1)^j C(k, j)e^{jt} = e^{xt}·G(1 − e^t), where G(u) = Σ a_k u^k.

**Step 2: sum G.** Write a_k = √2·Re(e^{iπ/4}w^k) with w = (1+i)/2, and note ww̄ = 1/2 and w + w̄ = 1. Summing the two geometric series gives

G(u) = (1 − u)/(1 − u + u²/2).

**Step 3: evaluate.** With u = 1 − e^t, the numerator is e^t and the denominator is (1 + e^{2t})/2, so G(1 − e^t) = 2e^t/(1 + e^{2t}) = sech t.

Hence the right-hand side has e.g.f. e^{xt}·sech t, which is the e.g.f. of the W_n. ∎

**Luschny's explicit definition.** The Maple procedure is W_n(x) = Σ_k Σ_v (−1)^v C(k, v)·chen(k)·(x + v + 1)ⁿ, where chen(k) = [4 ∤ k+1]·(−1)^{⌊(k+1)/4⌋}/2^{⌊k/2⌋}. Its coefficients have g.f. H(u) = (1 + u + u²/2)/(1 + u⁴/4). By the Sophie Germain factorization, e^t·H(1 − e^t) = 2e^t/(1 + e^{2t}) = sech t as well.

**Index slip in %F.** The %F line reads "c_k = frac((−1)^floor(k/4)/2^floor(k/2)) [4 not div k]". With that rule W_0(x) = 0 rather than 1. The Maple procedure's rule chen(k) above is the correct one.

## Check

`scripts/top1000/check_a153641.py` checks the following:
- a_k = [u^k]G for k < 60;
- the two identities G(1 − e^t) = sech t and e^t·H(1 − e^t) = sech t, as rational functions of e^t;
- that the definition, the conjectured formula and n![tⁿ] e^{xt} sech t agree for n < 16;
- the entry's data;
- that the printed %F rule fails.

## Suggested OEIS edits

- Change "Conjectural o.g.f." to "O.g.f." and add: equivalent to e.g.f. exp(x*t)*sech(t), since Sum a_k u^k = (1-u)/(1-u+u^2/2) and (1-u)/(1-u+u^2/2) at u = 1-e^t equals sech(t).
- Correct the c_k in the %F definition to match the Maple procedure.
