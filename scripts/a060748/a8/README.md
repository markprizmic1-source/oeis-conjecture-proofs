# A060748 a(8): search below 1683200989470 (assuming GRH)

Write-up: [notes/a060748_unconditional.md, section 5](../../../notes/a060748_unconditional.md#5-the-rank-8-term-assuming-grh).

## Files
| File | Purpose |
|---|---|
| `sel8.c` | Selmer filter D(m) for m up to 1.7·10¹² (128-bit arithmetic version of `../sel3seg.c`; needs `../tables.h`) |
| `main.sh` | job script: filter in chunks of 10⁹, then `ellrank` in `gp` on the kept m; `part.txt` holds the residues of the chunk number mod 44 assigned to the machine |
| `results.md` | per-machine counts, check sums and key lines |

## Run
```
gcc -O2 -fopenmp -I.. -o sel8 sel8.c
./sel8 LO HI 9 > kept.txt 2> hist.txt      # prints "m D" for cubefree m in [LO, HI] with D >= 9
```
The run used 44 cores on three rented machines for about 19 hours (3–4 December 2026).

## What was kept
The complete lists of kept m with D = 9 and the complete `ellrank` output were not archived; `results.md`
has the counts, the sums of m as check sums, every line with rank upper bound ≥ 5, and all m with D = 10.
The filter is deterministic, so the lists can be regenerated.
