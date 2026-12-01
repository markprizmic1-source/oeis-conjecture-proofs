#!/bin/sh
set -e
cd "$(dirname "$0")"
python3 kappa.py 80 50
python3 check_moments.py
python3 decomp_check.py | grep expansion
python3 lowpart.py 8
python3 lowcheck.py | head -1
python3 highpart.py
python3 direct.py 4
