# OEIS entries affected by Alpöge's announced statements: comment texts, with Lean-checked derivations

Mark Vladimir Prizmic, 9 December 2026 (Bangkok; 8 December UTC).

On 7–8 December 2026 L. Alpöge announced proofs of several conjectures in Diophantine geometry and released their statements, without proofs, as Lean files: <https://alpo.ge/statements_only.tar.gz>. Each comment below records what one of those statements implies for one OEIS entry. Where the implication is not a two-line deduction it is checked in Lean in this repository, and where it is classical the comment credits the authors. The comments are conditional on Alpöge's statements, whose proofs had not been released on this date. These are the texts for submission to the OEIS; they are published here first.

Paper: M. V. Prizmic, *Diophantine consequences of Alpöge's announced statements, with Lean derivations*, version 2, Zenodo, [doi:10.5281/zenodo.24983435](https://doi.org/10.5281/zenodo.24983435) (all versions: [10.5281/zenodo.24982465](https://doi.org/10.5281/zenodo.24982465)).

Alpöge's statements used (released files, with sha256):

- `AbcInequalityRationals` (3272d992967acfe7799c9d401e6b77ae1fe6ff5dc43827cfd61ddfb9d7e8f1af): for every n ≥ 0 and coprime positive integers a + b = c, c ≤ tower₃(12n+90) · rad(abc)^(1+1/(n+1)), where tower₃(m) = 2^2^2^m. Since 1/(n+1) can be as small as wanted, this implies the abc conjecture.
- `ExtendedRiemannHypothesis` (babfb014ca22748a77c0146d93eb6f8bcc41b66f978052f0078a31bb8d8c477f): for every number field F there is an entire function Z with Z(s) = (s − 1)·ζ_F(s) for Re s > 1 whose zeros with Re s > 0 all have real part 1/2. (Alpöge's certified proof of 20 November 2026 covers only Dirichlet L-functions, hence only abelian fields; this statement covers all number fields and is among the announced ones.)
- `FourTermEquation` (d3f2dd28ba65e089b505f5f7b7d706464e4b41dcfa8828cb2b170cd33820ca2e), statement `OffLines`: a height bound for c₁x₁^N + c₂x₂^N + c₃x₃^N + c₄x₄^N = 0 over number fields, N ≥ 7, N ≠ 8, when no two terms cancel. Over ℚ with all cᵢ = ±1 it gives N·log max|xᵢ| ≤ ack(13,30) for primitive integer solutions (paper, Lemma 11 and Theorem 13).

| Entry | What the comment records | Lean |
|---|---|---|
| A214618 | finite; every term ≤ T^1764, T = 2^2^2^582 (Fermat–Catalan) | [lean/fermat_catalan](../lean/fermat_catalan) |
| A078933 | for every e < 1/2 only finitely many x with 0 < \|x³ − y²\| < x^e (weak Hall) | [lean/weak_hall](../lean/weak_hall) |
| A046881 | a(n) does not exist once n·log 2 > ack(13,30); finitely many primitive solutions for n ≥ 7, n ≠ 8 | [lean/four_term](../lean/four_term) |
| A374418 | a(n) = −1 once n·log 2 > ack(13,30) | [lean/four_term](../lean/four_term) |
| A347773 | T(n,3) = 0 once n·log 2 > ack(13,30) (Euler, three terms) | [lean/four_term](../lean/four_term) |
| A001220 | Silverman, Graves–Murty, Chen–Ding, Ding become consequences of Alpöge's inequality | [lean/non_wieferich](../lean/non_wieferich) |
| A002064, A050914, A135518 | Grantham–Graves (abc with ε = 1/6) is the case n = 5 | — |
| A076427, A189117 | every term finite (Pillai's conjecture) | [lean/pillai](../lean/pillai) |
| A147306, A147639, A147641 | finite | — |
| A232802 | x! + n = y² has finitely many solutions for every n ≥ 1 | [lean/brocard](../lean/brocard) |
| A321883 | cofinite (Brocard's equation has finitely many solutions) | [lean/brocard](../lean/brocard) |
| A305237 | the three Pillai-type equations in its comment have finitely many solutions | [lean/pillai](../lean/pillai) |
| A002583 | a(n)/n → ∞ (Erdős's question for n! + 1, a variant of Erdős #977) | [lean/erdos977](../lean/erdos977) |
| A001122, A019334, A001913 | Artin's conjecture for 2, 3 and 10: infinite, with density Artin's constant A005596 in the primes (Hooley 1967 under ERH) | [lean/erh_bridge](../lean/erh_bridge) |

LINKS lines (for each entry):

```
L. Alpöge, <a href="https://alpo.ge/statements_only.tar.gz">Lean statements of announced theorems (proofs not yet released)</a>, Dec 2026.
Mark Vladimir Prizmic, <a href="https://doi.org/10.5281/zenodo.24983435">Diophantine consequences of Alpöge's announced statements, with Lean derivations</a>, Zenodo, 2026.
```

Each comment is signed `- _Mark Vladimir Prizmic_, Dec 09 2026`.

For A002583, A001122, A019334 and A001913 (added 9 December 2026), the second LINKS line points to the Lean folder until version 3 of the paper, which contains them, is on Zenodo:

```
Mark Vladimir Prizmic, <a href="https://github.com/markprizmic1-source/oeis-conjecture-proofs/tree/main/lean/erdos977">Lean derivation of P(n!+1)/n -> infinity from Alpöge's abc statement</a>, 2026.
Mark Vladimir Prizmic, <a href="https://github.com/markprizmic1-source/oeis-conjecture-proofs/tree/main/lean/erh_bridge">Lean derivation of Hooley's hypothesis from Alpöge's ERH statement</a>, 2026.
```

---

## A214618

```
L. Alpöge announced in Dec 2026 a proof of the explicit abc inequality c <= tower_3(12n+90)*rad(abc)^(1+1/(n+1)) for coprime positive integers a + b = c and every n >= 0, where tower_3(m) = 2^2^2^m, and released its Lean statement. This inequality implies that this sequence is finite and that every term is at most T^1764, where T = 2^2^2^582: if x^p + y^q = z^r with x, y, z coprime and 1/p + 1/q + 1/r < 1, then 1/p + 1/q + 1/r <= 41/42, so rad(x^p*y^q*z^r) <= xyz <= (z^r)^(41/42), and the inequality with n = 41 gives z^r <= T*(z^r)^(1763/1764). A Lean derivation from Alpöge's statement of the Fermat-Catalan conjecture, as stated in the formal-conjectures repository, is in the Prizmic link.
```

## A078933

```
L. Alpöge announced in Dec 2026 a proof of the explicit abc inequality c <= tower_3(12n+90)*rad(abc)^(1+1/(n+1)) for coprime positive integers a + b = c and every n >= 0, and released its Lean statement. This inequality implies the reformulated Hall conjecture in the comment above: for every e < 1/2 there is K_e > 0 with |x^3 - y^2| > K_e*x^e whenever x^3 != y^2 (Lean-checked for all integers x, y in the Prizmic link). So for every e < 1/2 only finitely many x satisfy 0 < |x^3 - y^2| < x^e, while Danilov's family (A200216) gives infinitely many x with 0 < |x^3 - y^2| < sqrt(x).
```

## A046881

```
L. Alpöge announced in Dec 2026 a proof of a theorem on equations c_1*x_1^N + c_2*x_2^N + c_3*x_3^N + c_4*x_4^N = 0 (Lean statement FourTermEquation, OffLines; proof not yet released). Over the rationals with all c_i = +-1 it gives N*log(max|x_i|) <= ack(13,30) for every primitive integer solution with N >= 7, N != 8 in which no two terms c_i*x_i^N cancel (ack is the Ackermann function). Hence, for each n >= 7 with n != 8, x^n + y^n = z^n + w^n has only finitely many solutions in positive integers with gcd(x,y,z,w) = 1 and {x,y} != {z,w}, and none at all once n*log(2) > ack(13,30), so a(n) does not exist for those n. The cases n = 5, 6, 8 are not covered. Lean derivation in the Prizmic link.
```

## A374418

```
If L. Alpöge's announced four-term theorem (Lean statement FourTermEquation, OffLines; proof not yet released) holds, then no positive integer is a sum of two positive n-th powers in two different ways once n*log(2) > ack(13,30), where ack is the Ackermann function; so a(n) = -1 for all such n. Lean derivation in the Prizmic link.
```

## A347773

```
L. Alpöge announced in Dec 2026 a proof of a theorem on equations c_1*x_1^N + c_2*x_2^N + c_3*x_3^N + c_4*x_4^N = 0 (Lean statement FourTermEquation, OffLines; proof not yet released). It implies that for each n >= 7, n != 8, x^n + y^n + z^n = w^n has only finitely many solutions in positive integers with gcd 1, and none at all once n*log(2) > ack(13,30) (ack is the Ackermann function). So T(n,3) = 0 for all such n: the three-term case of Euler's sum of powers conjecture for those n. The cases n = 5, 6, 8 are not covered. Lean derivation in the Prizmic link.
```

## A001220

```
L. Alpöge announced in Dec 2026 a proof of the explicit abc inequality c <= tower_3(12n+90)*rad(abc)^(1+1/(n+1)) for coprime positive integers a + b = c and every n >= 0, and released its Lean statement. It implies the abc conjecture, hence the theorems of Silverman and of Graves and Murty above, and their improvements by Chen and Ding (2017) and Ding (2019). In particular infinitely many primes are not in this sequence; a Lean derivation of this from Alpöge's statement, using the formal-conjectures definition of Wieferich primes, is in the Prizmic link.
```

Extra LINKS: `Y.-G. Chen and Y. Ding, Non-Wieferich primes in arithmetic progressions, Proc. Amer. Math. Soc. 145 (2017), 1833-1836.` and `Yuchen Ding, <a href="https://doi.org/10.1016/j.crma.2019.05.007">Non-Wieferich primes under the abc conjecture</a>, C. R. Math. Acad. Sci. Paris 357 (2019), 483-486.`

## A002064, A050914, A135518 (same text on each; all three already link Grantham–Graves, arXiv:2009.04052)

```
L. Alpöge announced in Dec 2026 a proof of the explicit abc inequality c <= tower_3(12n+90)*rad(abc)^(1+1/(n+1)) for coprime positive integers a + b = c and every n >= 0, and released its Lean statement. With n = 5 this is the abc conjecture with epsilon = 1/6, which Grantham and Graves (see link) showed implies that only finitely many s-Cullen numbers n*s^n + 1 (s >= 2, n >= 3) are repunits with at least three digits in some base b >= 2, apart from two known infinite families.
```

## A076427

```
L. Alpöge announced in Dec 2026 a proof of the explicit abc inequality c <= tower_3(12n+90)*rad(abc)^(1+1/(n+1)) for coprime positive integers a + b = c and every n >= 0, and released its Lean statement. It implies Pillai's conjecture as stated in the formal-conjectures repository: for fixed A, B, C >= 1, A*u^s - B*v^t = C has only finitely many solutions with u, v, s, t >= 2 and (s,t) != (2,2) (Lean-checked, with an explicit bound, in the Prizmic link). Taking A = B = 1 and C = n, and noting that u^2 - v^2 = n has only finitely many solutions (factor it) and that v^t = 1 allows only u^s = n + 1, for each n there are only finitely many pairs of perfect powers with difference n: every term of this sequence is finite.
```

## A189117

```
L. Alpöge announced in Dec 2026 a proof of the explicit abc inequality c <= tower_3(12n+90)*rad(abc)^(1+1/(n+1)) for coprime positive integers a + b = c and every n >= 0, and released its Lean statement. It implies Pillai's conjecture as stated in the formal-conjectures repository: for fixed A, B, C >= 1, A*u^s - B*v^t = C has only finitely many solutions with u, v, s, t >= 2 and (s,t) != (2,2) (Lean-checked in the Prizmic link). Taking A = B = 1 and C = n, and noting that u^2 - v^2 = n has only finitely many solutions (factor it), for each n there are only finitely many pairs of perfect powers differing by n, so a(n) is finite for every n, as Pillai conjectured.
```

## A147639

```
L. Alpöge announced in Dec 2026 a proof of the explicit abc inequality c <= tower_3(12n+90)*rad(abc)^(1+1/(n+1)) for coprime positive integers a + b = c and every n >= 0, and released its Lean statement. It implies that this sequence is finite. The record C = 128 = 3 + 125 has merit L_0 = log(128)/log(30) = 1.4265..., and every later record has merit L > L_0, i.e., rad(A*B*C) < C^(1/L_0). Choosing n with 1 + 1/(n+1) < L_0, the inequality gives C <= K*C^((1+1/(n+1))/L_0) with K = tower_3(12n+90), so C is bounded and only finitely many records follow.
```

## A147306

```
L. Alpöge announced in Dec 2026 a proof of the explicit abc inequality c <= tower_3(12n+90)*rad(abc)^(1+1/(n+1)) for coprime positive integers a + b = c and every n >= 0, and released its Lean statement. It implies that this sequence is finite. The record C = 2304 = 1 + 2303 (2303 = 7^2*47) has merit L_0 = log(2304)/log(1974) = 1.0203..., and every later record has merit L > L_0, i.e., rad(A*B*C) < C^(1/L_0). Choosing n with 1 + 1/(n+1) < L_0, the inequality gives C <= K*C^((1+1/(n+1))/L_0) with K = tower_3(12n+90), so C is bounded and only finitely many records follow.
```

## A147641

```
L. Alpöge announced in Dec 2026 a proof of the explicit abc inequality c <= tower_3(12n+90)*rad(abc)^(1+1/(n+1)) for coprime positive integers a + b = c and every n >= 0, and released its Lean statement. It implies that this sequence is finite. The record C = 23^3 = 12167 = 162 + 12005 has merit L_0 = 1.1089... (see A147642), and every later record has merit L > L_0, i.e., rad(A*B*C) < C^(1/L_0). Choosing n with 1 + 1/(n+1) < L_0, the inequality gives C <= K*C^((1+1/(n+1))/L_0) with K = tower_3(12n+90), so C is bounded and only finitely many records follow.
```

## A232802

```
L. Alpöge announced in Dec 2026 a proof of the explicit abc inequality c <= tower_3(12n+90)*rad(abc)^(1+1/(n+1)) for coprime positive integers a + b = c and every n >= 0, and released its Lean statement. It implies that for every n >= 1 the equation x! + n = y^2 has only finitely many solutions: with index 1 and K = tower_3(102) it gives x! < K^4*n^6*4096^x (Lean-checked in the Prizmic link). For non-square n this is Dabrowski's unconditional theorem (1996); for square n, Dabrowski deduced it from a weak form of the abc conjecture, which Alpöge's inequality implies. This does not show that x <= 11 suffices.
```

## A321883

```
L. Alpöge announced in Dec 2026 a proof of the explicit abc inequality c <= tower_3(12n+90)*rad(abc)^(1+1/(n+1)) for coprime positive integers a + b = c and every n >= 0, and released its Lean statement. It implies that this sequence is cofinite: Brocard's equation n! + 1 = m^2 has only finitely many solutions. Indeed rad(n!) <= 4^n, and the inequality with index 1 applied to 1 + n! = m^2 gives m^2 <= K*(4^n*m)^(3/2) with K = tower_3(102), hence n! < m^2 <= K^4*4096^n, which fails for large n (Lean-checked in the Prizmic link). This does not decide whether n = 4, 5, 7 are the only solutions.
```

## A305237

```
L. Alpöge announced in Dec 2026 a proof of the explicit abc inequality c <= tower_3(12n+90)*rad(abc)^(1+1/(n+1)) for coprime positive integers a + b = c and every n >= 0, and released its Lean statement. It implies the case of Pillai's conjecture used in the comment above: for fixed A, B, C >= 1, A*u^s - B*v^t = C has only finitely many solutions with u, v, s, t >= 2 and (s,t) != (2,2) (Lean-checked in the Prizmic link). Each of the three equations is of this form with (A,B,C) = (1,1,2), (1,2,1) or (2,1,1) and u, v in {3, p}, and the exponents a = b = 2 give no solution with p an odd prime, so each equation has only finitely many solutions with a, b >= 2.
```

## A002583

```
L. Alpöge announced in Dec 2026 a proof of the explicit abc inequality c <= tower_3(12n+90)*rad(abc)^(1+1/(n+1)) for coprime positive integers a + b = c and every n >= 0, where tower_3(m) = 2^2^2^m, and released its Lean statement. It implies that a(n)/n -> infinity, as Erdős asked: every prime factor of n!*(n!+1) is at most n + a(n), so rad(n!*(n!+1)) <= 4^(n+a(n)), and the inequality with index 1 applied to 1 + n! = n!+1 gives n! < K^2*64^(n+a(n)) with K = tower_3(102); if a(n) <= C*n this fails for large n (Lean-checked in the Prizmic link). Murty and Wong (2002) showed that the abc conjecture gives the stronger a(n) > (1+o(1))*n*log(n).
```

## A001122

```
L. Alpöge announced in Dec 2026 a proof of the Extended Riemann Hypothesis for the Dedekind zeta function of every number field and released its Lean statement (proof not yet released). This contains the hypothesis of Hooley's theorem (1967), the Riemann hypothesis for the Dedekind zeta functions of the fields Q(zeta_k, 2^(1/k)) with k squarefree, so Artin's conjecture for 2 follows: this sequence is infinite, and the number of its terms <= x is asymptotic to A005596*x/log(x), where A005596 = 0.3739558136... is Artin's constant. The step from Alpöge's statement to Hooley's hypothesis, as stated in the formal-conjectures repository, is checked in Lean in the Prizmic link.
```

## A019334

```
L. Alpöge announced in Dec 2026 a proof of the Extended Riemann Hypothesis for the Dedekind zeta function of every number field and released its Lean statement (proof not yet released). This contains the hypothesis of Hooley's theorem (1967), the Riemann hypothesis for the Dedekind zeta functions of the fields Q(zeta_k, 3^(1/k)) with k squarefree, so Artin's conjecture for 3 follows: this sequence is infinite, and the number of its terms <= x is asymptotic to A005596*x/log(x), where A005596 = 0.3739558136... is Artin's constant (3 is not a perfect power and 3 is not == 1 (mod 4)). The step from Alpöge's statement to Hooley's hypothesis, as stated in the formal-conjectures repository, is checked in Lean in the Prizmic link.
```

## A001913

```
L. Alpöge announced in Dec 2026 a proof of the Extended Riemann Hypothesis for the Dedekind zeta function of every number field and released its Lean statement (proof not yet released). This contains the hypothesis of Hooley's theorem (1967), the Riemann hypothesis for the Dedekind zeta functions of the fields Q(zeta_k, 10^(1/k)) with k squarefree, so Artin's conjecture for 10 follows: there are infinitely many full reptend primes, and the number of them <= x is asymptotic to A005596*x/log(x), where A005596 = 0.3739558136... is Artin's constant (10 is not a perfect power and 10 is not == 1 (mod 4)). The step from Alpöge's statement to Hooley's hypothesis, as stated in the formal-conjectures repository, is checked in Lean in the Prizmic link.
```

---

Not included: A002587 (Charles's hypothesis not yet checked against the source); A076438 (finiteness adds nothing to its definition); A181469, A181470 (they need an effective abc with c < rad², and Alpöge's constants are far too large to complete them).
