# A060748: scripts and logs

Proves that a(6) = 9902523 and a(7) = 1144421889 are minimal without BSD or GRH.
Write-up: [notes/a060748_unconditional.md](../../notes/a060748_unconditional.md).

## Build
```
python3 export.py                      # writes tables.h (local conditions at sqrt(-3))
gcc -O2 -fopenmp -o sel3seg sel3seg.c  # Selmer filter
gcc -O2 -fopenmp -o lsum lsum.c -lm    # analytic class number sum
pip install cypari2                    # PARI >= 2.15
```

## Run
```
./sel3seg 3 9902522 7    > surv_a6.txt     # 12 values of m, about 10 s
./sel3seg 3 1144421888 8 > surv_a7.txt     # 226 values of m, about 15 min on 2 cores
python3 certify.py                         # a(6): bnfcertify + ellrank on the 12 curves
python3 acert.py surv_a7.txt out.jsonl     # a(7): fast certificate + ellrank, about 2.5 h on 2 cores
python3 stage3.py surv_a7.txt out.txt 0 1 1   # optional: full bnfcertify (15 min to hours per field)
```

## Files
| File | Purpose |
|---|---|
| `sel3.py` | reference implementation of the Selmer dimension D(m) |
| `export.py`, `tables.h` | local data at the prime above 3 for the C code |
| `sel3seg.c` | segmented C version of D(m) for a whole range |
| `lsum.c` | h·R of a pure cubic field from the analytic class number formula |
| `acert.py` | class group certificate (exact checks, saturation, analytic bound), then `ellrank` |
| `certify.py`, `stage3.py` | PARI `bnfcertify` route |
| `validate.py`, `validate2.py` | comparison of the bound with `ellrank` for m < 30000 |
| `logs/` | survivor lists, histograms, per-curve certificates, cross-checks |

## a(8)
The search below 1683200989470 (GRH) is in [a8/](a8/).
