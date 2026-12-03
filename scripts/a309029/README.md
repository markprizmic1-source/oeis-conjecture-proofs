# A309029 / A309028: scripts and logs

Write-up: [notes/a309029_a309028_rank6_rank7.md](../../notes/a309029_a309028_rank6_rank7.md).

## Build and run
```
gcc -O2 -fopenmp -o q2 q2.c
./q2 LO HI SIGN THR     # a = SIGN*k for k in [LO,HI]; prints "a B" when the filter bound B >= THR
python3 hard7.py SIGN RECORD out.txt filter_files...   # curves below RECORD with exact first-descent bound >= 7
python3 mww.py out.txt bounds.txt 0 1                   # mwrank bounds after first and second descent (needs eclib's mwrank)
python3 exact2.py                                       # self-test of the 2-adic routine
python3 chk.py                                          # deeper 2-adic check and comparison with PARI (needs cypari2)
```

## Files
| File | Purpose |
|---|---|
| `q2.c` | sieve + filter bound (conditions at R and odd primes) |
| `exact2.py` | exact first-descent bound, including the 2-adic test |
| `hard7.py`, `mww.py` | select the hard curves and read mwrank's descent bounds |
| `logs/filter_*` | filter survivors (a, bound) |
| `logs/second_descent_*_rank6.txt` | mwrank result for each hard curve below the rank-6 records |
| `logs/second_descent_*_rank7.txt` | a, bound after first descent, bound after second descent |
