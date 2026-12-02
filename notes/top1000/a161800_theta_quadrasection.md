# A161800: the vanishing quadrasections and the theta quotient

**Bonus item.** Rank 1055, outside the top 1000.

**Sequence.** A161800 has g.f. A(q) = exp(Σ_{n≥1} A002129(n)·2·A006519(n)·qⁿ/n). Here:
- Σ A002129(n)qⁿ/n = log ψ(q), with ψ(q) = Σ q^{n(n+1)/2};
- 2·A006519(n) = 2^{v₂(n)+1}.

**Conjectures (P. D. Hanna, "conjectures needing proof").**
1. a(n) = 0 for n ≡ 2, 3 (mod 4).
2. Write A(q) = Q₀(q⁴) + q·Q₁(q⁴). Then Q₁(q)/Q₀(q) is the expansion of √k/q^{1/4} = θ₂(q)/(q^{1/4}θ₃(q)), which is A127392.

**Status.** **Proved.**

## Proof

**Notation.** φ(q) = Σ_{n∈Z} q^{n²} and f_k = (q^k; q^k)_∞. The standard eta-quotients (from the Jacobi triple product) are:
- ψ(q) = f₂²/f₁;
- ψ(−q) = f₁f₄/f₂;
- φ(q) = f₂⁵/(f₁²f₄²);
- φ(−q) = f₁²/f₂.

They give, each in one line, the classical identities (Berndt, *Ramanujan's Notebooks III*, Ch. 16, Entry 25):
- (I1) φ(q)ψ(q²) = ψ(q)²;
- (I2) φ(q)φ(−q) = φ(−q²)²;
- (I3) ψ(q)ψ(−q) = ψ(q²)φ(−q²);
- (I4) φ(q) = φ(q⁴) + 2qψ(q⁸), obtained by splitting n² by the parity of n.

**Step 1: a product formula.** Write 2^{v₂(n)+1} = 2 + Σ_{1≤k≤v₂(n)} 2^k. Then

log A = 2 log ψ(q) + Σ_{k≥1} Σ_{ζ^{2^k}=1} log ψ(ζq).

So A(q) = ψ(q)²·Π_{k≥1} N_k(q), where N_k(q) = Π_{ζ^{2^k}=1} ψ(ζq).

**Step 2: the factors N_k.** By (I3), N₁ = ψ(q)ψ(−q) = ψ(q²)φ(−q²). Since N_{k+1}(q) = N_k(q)·N_k(ζq) with ζ^{2^k} = −1, identities (I3) and (I2) give by induction

N_k = ψ(q^{2^k})·φ(−q^{2^k})^{2^k − 1}.

In particular N_k is a series in q⁴ for k ≥ 2.

**Step 3: A/φ is a series in q⁴.**
- By (I1), ψ(q)²/φ(q) = ψ(q²), so A(q)/φ(q) = ψ(q²)²·φ(−q²)·Π_{k≥2} N_k.
- Put Q = q². By (I1) and (I2), ψ(Q)²φ(−Q) = φ(Q)φ(−Q)ψ(Q²) = φ(−Q²)²ψ(Q²).
- Hence A(q) = φ(q)·R(q⁴), with R(q) = φ(−q)²ψ(q)·Π_{k≥2} N_k(q^{1/4}) ∈ Z[[q]].

**Step 4: the conjectures.** By (I4),

A(q) = φ(q⁴)R(q⁴) + 2qψ(q⁸)R(q⁴).

- No exponents ≡ 2, 3 (mod 4) occur, which is Conjecture 1.
- Q₀ = φ·R and Q₁ = 2ψ(q²)·R, so Q₁/Q₀ = 2ψ(q²)/φ(q). Since θ₂(q) = 2q^{1/4}ψ(q²) and θ₃ = φ, this is θ₂/(q^{1/4}θ₃), which is Conjecture 2. ∎

## Check

`scripts/top1000/check_a161800.py` checks, in exact arithmetic to order q⁴⁰⁰:
- the definition and the entry's data;
- the product formula;
- (I1)–(I4);
- both conjectures.

## Suggested OEIS edit

Remove "[The above statements are conjectures needing proof.]". Add: "A(q) = phi(q)*R(q^4) where A(q) = psi(q)^2 * Prod_{k>=1} psi(q^(2^k))*phi(-q^(2^k))^(2^k-1); proof via Ramanujan's identities (see link)."
