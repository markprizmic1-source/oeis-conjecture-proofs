# Patched euclid 1.0 (Lezowski, GPL v2+) used for conductors 73 and 113

Upstream: https://www.math.u-bordeaux.fr/~plezowsk/euclid/version-1.0/euclid-1.0.tar.xz
Only src/main.c is changed: `intersection_unite` now uses a sorted index on the first embedding coordinate
instead of a linear scan over every problem box.

The index is a snapshot of the problem list taken at the start of each `test_des_unites` call. Problems are
only removed during a pass, so the snapshot is a superset of the live list. The test can therefore only report
more intersections than the original, never fewer, and no problem box is eliminated that the original would
keep. The patch is conservative: it can only slow elimination, never make it unsound.

Validation: identical output to the unpatched build (minimum and critical points) for disc 2048 (1/2),
disc 4913 (1/4) and conductor 41 (31/41).
Build: PARI 2.5.5 with --kernel=none and CFLAGS "-O1 -fno-strict-aliasing -fcommon -fwrapv -std=gnu89"
(the default x86_64 asm kernel segfaults in nfinit with a modern gcc); then
gcc -O2 -fcommon -fno-strict-aliasing src/*.c -lpari -lm -ldl.
Config for norm-Euclideanity: INITIAL_VALUE_OF_K 1, MINIMAL_VALUE_OF_K 1, DISPLAY_LEVEL 1.

## Patch 2 (main_patch2.c): exact pruning of the lattice-vector enumeration
`intersection_unite(vec)` can only succeed if c2 - sigma*vec lies within tol of a problem centre, so inside
[Pmin - tol, Pmax + tol] coordinatewise (Pmin/Pmax over the snapshot). Patch 2 enumerates (Fincke-Pohst) every
integer vector whose image lies in an ellipsoid containing that box. Every vector at which the original loop could
succeed is tested, and extra vectors can only add intersections, so the patch stays conservative.
Validation: identical output on disc 2048, 4913 and conductor 41; conductor 73 again gives M < 1
(792 s, against 1784 s for patch 1; same sequence of passes).
