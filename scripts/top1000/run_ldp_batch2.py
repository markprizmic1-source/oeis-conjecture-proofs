import sys
sys.path.insert(0, '/home/claude/run/scripts')
from check_ldp_constants import *
from run_ldp_batch import parse
ITEMS2 = {  # A-number: (Phi, y0)
 'A212383': (1 + x*y*(1 - x**3*y**3)**-1, 1),
 'A200757': (x + (x + y)**2*(1 - x - y)**-1 - y**2*(1 - y)**-1, 0),
}
for a, (Phi, y0) in ITEMS2.items():
    cj, norm, d_dec, c_dec, conj, asy = parse(a)
    P = sp.numer(sp.together(y - Phi))
    ok, m, rho, tau, dom = check(a, P, cj, norm, d_dec, c_dec)
    rat = asym_check(Phi, rho, mp.mpf(c_dec), norm, y0=y0)
    print('    ratio a(n)/(asymptotic) at n=150,300:', [mp.nstr(t, 8) for t in rat])
    print('    branch: |y(rho(1-1e-8)) - tau| =', mp.nstr(branch_reaches_tau(P, rho, tau, y0), 3))
