import sys
sys.path.insert(0, '/home/claude/run/scripts')
from check_ldp_constants import *
from run_ldp_batch import ITEMS, parse

for a, Phi in ITEMS.items():
    cj, norm, d_dec, c_dec, conj, asy = parse(a)
    P = sp.numer(sp.together(y - Phi))
    ok, m, rho, tau, dom = check(a, P, cj, norm, d_dec, c_dec, verbose=False)
    dist = branch_reaches_tau(P, rho, tau)
    print(a, 'exact:', ok, ' |y(rho-1e-8*rho) - tau| =', mp.nstr(dist, 3), ' (sqrt-scale ~1e-4 expected)')
