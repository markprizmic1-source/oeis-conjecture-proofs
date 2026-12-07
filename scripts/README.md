# Scripts

Verification scripts, laid out the same way as [`notes/`](../notes/). Each write-up names the script that checks it.

| Location | Checks |
|---|---|
| top-level `*.py` | the November papers and notes (for example `a333593.py` for [paper/a333593_supercongruence.pdf](../paper/a333593_supercongruence.pdf)) |
| subfolders `a035378/`, `a058265/`, `a228143/`, `a244973/`, `a286885/`, `bala_fractional/`, `bala_p3r3/`, `bala_qseries/` | the multi-file November write-ups of the same name |
| [`dec2026/`](dec2026/) | the December runs ([catalog](../docs/catalog.md)) |
| [`dec2026b/`](dec2026b/) | the second December batch; `lib/` holds a shared helper and `A204804/` a multi-file check |
| [`top1000/`](top1000/) | the continued-fraction and g.f. results ([index](../docs/continued-fractions.md)) |

Most scripts use only the Python standard library. A few need `sympy` or PARI/GP, and say so at the top. Run them from the repository root, for example `python3 scripts/a183069.py`.
