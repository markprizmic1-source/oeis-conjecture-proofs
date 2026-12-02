# Runs scripts/a323844_count.c (exhaustive C counter) for m = 14..16 and checks the conjectured
# column polynomials of A323844 for those m.  Usage: python3 check_a323844_c.py [file_with_C_output]
import os, re, subprocess, sys
import sympy as sp
b = sp.symbols('b')
stated = {
 14: 429*b**7 + 3003*b**6 - 20020*b**5 + 40495*b**4 - 38402*b**3 + 18095*b**2 - 3599*b,
 15: 5005*b**7 - 17017*b**6 + 7098*b**5 + 38500*b**4 - 62455*b**3 + 36495*b**2 - 7625*b,
 16: 1430*b**8 + 16016*b**7 - 113568*b**6 + 266560*b**5 - 308660*b**4 + 197440*b**3 - 73376*b**2 + 14159*b}
if len(sys.argv) > 1:
    out = open(sys.argv[1]).read()
else:
    here = os.path.dirname(os.path.abspath(__file__))
    subprocess.run(['gcc', '-O2', '-o', '/tmp/a323844_count', os.path.join(here, 'a323844_count.c')], check=True)
    out = ''.join(subprocess.run(['/tmp/a323844_count', str(m), '12'], capture_output=True, text=True).stdout
                  for m in (14, 15, 16))
for line in out.splitlines():
    mm = re.match(r'm=(\d+) strings_tested=(\d+) memo=\d+ W:(.*)', line)
    if not mm: continue
    m = int(mm.group(1))
    W = {int(x.split(':')[0]): int(x.split(':')[1]) for x in mm.group(3).split()}
    P = sp.expand(sum(c * sp.prod([b - i for i in range(j)]) for j, c in W.items()))
    ok = sp.expand(P - stated[m]) == 0
    lead_ok = W[max(W)] == (sp.catalan(m // 2) if m % 2 == 0 else sp.binomial(m, (m - 3) // 2))
    print(f'm={m}: {mm.group(2)} strings tested; W={W}')
    print(f'   T(b,{m}) = {P}')
    print(f'   conjectured formula: {"CORRECT" if ok else "WRONG"}; leading coefficient check: {lead_ok}')
