"""Fundamental discriminants D < 0 whose class group has exponent E (E = 3, 4, 5, 6, 7),
for |D| <= N. Needs cypari2 (PARI/GP). quadclassunit is GRH-conditional in PARI; for an
imaginary quadratic field GRH for zeta_K is GRH for L(s, (D|.)), certified Nov 2026.
Usage: python class_group_exponent.py [N]   (N = 600000 takes ~1.5 min; 6e6 ~20 min)
"""
import sys, json, cypari2
pari = cypari2.Pari()
N = int(float(sys.argv[1])) if len(sys.argv) > 1 else 600000
res = {e: [] for e in (3, 4, 5, 6, 7)}
for n in range(3, N + 1):
    if not pari.isfundamental(-n):
        continue
    cyc = pari.quadclassunit(-n)[1]
    e = int(cyc[0]) if len(cyc) else 1
    if e in res:
        res[e].append(n)
print({e: (len(v), max(v) if v else None) for e, v in res.items()})
json.dump(res, open(f"class_group_exponent_{N}.json", "w"))
