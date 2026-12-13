# Rigorous round-off bound for the analytic class-number certificate (a(7), 226 fields).
# Input: logs/acert_a7_final.json (S, tail, M as printed by lsum; h, reg from PARI).
# For each field: |S_computed - S_exact| <= eta * A, where A = sum_{n<=M} |a_n| g(x_n) and
#   A <= (sqrt|d|/pi) (1 + log M)^2      (|a_n| <= d(n), g(x) < 2e^{-x}/x <= 2/x, sum d(n)/n <= (1+log M)^2),
#   eta = rho_interp + 1e-11 + gamma_n,  rho_interp = max over table cells of (TH^4/384) B4(x_k) / (e^{-x}/x at cell end),
#   gamma_n = n u / (1 - n u), n = 2^20 + #segments + 16 (longest chain of floating additions), u = 2^-53.
# The certificate needs (S + err + tail) / (h' R') < 2; output: worst ratio over all fields.
import json, math
recs=json.load(open('logs/acert_a7_final.json'))
TH=1/2048; XLO=0.02; u=2.0**-53
def B4(x): return math.exp(-x)*(2/x*(1+1/x)*(1+2/x)*(1+3/x)+1/x**2*(1+2/x)*(1+3/x)*(1+4/x))
RHO=max((TH**4/384)*B4(k*TH)/(math.exp(-(k+1)*TH)/((k+1)*TH)) for k in range(int(XLO/TH),int(14/TH)+3))
worst=0
for x in recs:
    d=x['d']; hR=x['h']*x['reg']; alpha=2*math.pi/math.sqrt(d)
    if 'M' in x: M,S,tail=x['M'],x['S'],x['tail']
    else: M=int(6.0/alpha)+1; S=x['ratio']*hR; tail=(x['ratio_upper']-x['ratio'])*hR
    n=(1<<20)+M//(1<<20)+17; eta=RHO+1e-11+n*u/(1-n*u)
    err=eta*(math.sqrt(d)/math.pi)*(1+math.log(M))**2*(1+eta)
    worst=max(worst,(S*(1+1e-9)+err+tail*(1+1e-5))/hR)
print('rho_interp',RHO,'worst rigorous ratio',worst)
