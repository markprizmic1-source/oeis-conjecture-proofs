# Proofs of conjectures from the OEIS

Proofs, disproofs and corrections of open conjectures recorded in the [On-Line Encyclopedia of Integer Sequences](https://oeis.org). Every result comes with a written argument and a script that checks it against the OEIS data.

**Author:** Mark Vladimir Prizmic. The proofs and computer checks were produced with the assistance of Claude (Anthropic). Nothing here has been refereed; the papers and notes are working preprints.

## At a glance

| | Entries | Where |
|---|---|---|
| New proofs (no earlier proof found) | 187 | [catalog → New proofs](docs/catalog.md#new-proofs) |
| Corrections: the OEIS statement is false or misprinted | 21 | [docs/corrections.md](docs/corrections.md) |
| Independent proofs of results already proved elsewhere | 207 | [catalog → Independent proofs](docs/catalog.md#independent-proofs-of-known-results) |
| Continued fractions, g.f. and recurrence conjectures (in progress) | 56 | [notes/top1000/INDEX.md](notes/top1000/INDEX.md) |
| Longer results with papers (November 2026) | about 100 | [docs/highlights.md](docs/highlights.md) |

The first three rows count the December 2026 runs only.

## Selected results

- **A333593:** a full proof of Bala's supercongruence a(mp^r) ≡ a(mp^{r−1}) (mod p^{3r}), together with his two-parameter family. [Paper](paper/a333593_supercongruence.pdf)
- **A244973:** Sun's (pn)³ supercongruence for all n. The last step uses Coleman integration. [Write-up](notes/a244973_full_proof.md)
- **A357508 family, and A352655, A357506, A357507:** Bala's p^{3r+3} supercongruences for every p ≥ 5 and r ≥ 2. [Write-up](notes/bala_p3r3_supercongruences.md)
- **A286885:** Sun's 6n+1 = x²+3y²+54z², proved under GRH and verified unconditionally to 2.1·10¹². [Paper](paper/a286885_ternary_grh.pdf)
- **A228143:** positivity of Sun's Hankel determinants for the ζ(2)-Apéry numbers, and a counterexample to Wang–Zhu Conjecture 5.2. [Write-up](notes/a228143_apery_hankel.md)
- **A232686 and A233319:** Hanna's infinite families of congruences (2^k and 3^k) for all k. [Write-up](notes/dec2026/A232686.md)
- **Nearly 90 of R. H. Hardin's "empirical" recurrences**, proved by exact automata with a rigorous degree bound. [Method](docs/methods.md#finite-automata-and-transfer-matrices-hardins-empirical-recurrences)
- **Counterexamples:** A065126 fails at m = 121; A373310 at n = 2048; A344409 at k = 1332. [All corrections](docs/corrections.md)

## How the repository is organized

| Path | Contents |
|---|---|
| [`docs/`](docs/) | Start here: the [catalog](docs/catalog.md), [corrections](docs/corrections.md), [highlights](docs/highlights.md), [papers](docs/papers.md) and [methods](docs/methods.md) |
| [`paper/`](paper/) | Typeset papers (PDF and LaTeX) |
| [`notes/`](notes/) | Markdown write-ups: November results at the top level, [`dec2026/`](notes/dec2026/) for the December runs, [`top1000/`](notes/top1000/) for the continued-fraction and g.f. results |
| [`scripts/`](scripts/) | Verification scripts, laid out the same way as `notes/` |
| [`tools/`](tools/) | Maintenance scripts (catalog generator) |

File paths are kept stable because OEIS entries link to them.

## Checking a result

Each write-up names its script. Most are standard-library Python, and a few need `sympy` or PARI/GP:

```sh
python3 scripts/a333593.py
python3 scripts/dec2026/hardin_window_transfer.py
```

## Prior art and attribution

Before claiming a result as new, we check the OEIS entry itself, [open-math-agents](https://github.com/lefttosolve2/open-math-agents), the OEIS Open benchmark, and a web search. When a proof already existed, the result is listed as an *independent proof* and the earlier work is credited. A filtering bug on 2 Dec 2026 caused 192 entries to be published before this check; they were then relabelled. See the [audit note](notes/dec2026/PRIOR_ART_open_math_agents_audit.md).

Corrections are submitted to the OEIS one entry at a time, as a link plus a one-line comment, in line with the [OEIS policy on AI-assisted contributions](https://oeis.org/wiki/Use_of_AI_for_OEIS_Submissions_is_Forbidden).

## Related repositories

- [isthmus-free-toroidal-maps](https://github.com/markprizmic1-source/isthmus-free-toroidal-maps): proof of the conjectured g.f. for [A343093](https://oeis.org/A343093)
- [cyclic-latin-transversals](https://github.com/markprizmic1-source/cyclic-latin-transversals): new terms of [A006717](https://oeis.org/A006717) and [A003111](https://oeis.org/A003111)
- [preprints](https://github.com/markprizmic1-source/preprints): other preprints by the author

## Adding a result

1. Put the write-up in `notes/<run>/` and the checking script in `scripts/<run>/`.
2. Add one row to [`docs/catalog_rows.tsv`](docs/catalog_rows.tsv), with three tab-separated columns: sequences, result, write-up path.
3. Run `python3 tools/build_catalog.py`. If the result corrects an OEIS statement, also add it to [`docs/corrections.md`](docs/corrections.md).

## License

Text: [CC BY 4.0](LICENSE-TEXT.md). Code: [MIT](LICENSE).
