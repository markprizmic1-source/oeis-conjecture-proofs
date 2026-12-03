# A309068: scripts and logs

Write-up: [notes/a309068_rank5.md](../../notes/a309068_rank5.md).

| File | Purpose |
|---|---|
| `crude.py` | the elementary bound s1 + s2 + 1 and its comparison with PARI for k <= 2500 |
| `search.py` | PARI `ellrank` on every cube-free k in a range whose bound is at least a threshold |
| `cert.py` | 2-descent with `bnfcertify` |
| `acert2.py`, `acw.py` | 2-descent with the analytic class group certificate; needs the `lsum` binary built from `../a060748/lsum.c` in the working directory |
| `logs/below5.txt` | the 17,636 values of k below 293410 with bound >= 5 |
| `logs/cert_*.txt` | certified rank bounds for those curves |

Needs `cypari2` (PARI >= 2.15).
