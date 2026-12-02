import sys, re
sys.path.insert(0, '/home/claude/run/scripts')
from check_ldp_constants import *
ITEMS = {  # A-number: Phi(x, y) with A = Phi(x, A)
 'A200029': 1 + x*y**3 + x**2*y**2 + x**3*y,
 'A200030': 1 + x*y**3 - 2*x**2*y**2 + x**3*y,
 'A200755': 1 + x*y**3 - x**2*y**2,
 'A216447': (1 + x*(1 - x)*y**2)*(1 + x**2*y**2),
 'A218250': (1 + x*y)*(1 + x**2*y)**2,
 'A023433': (1 + x**3*y**2)*(1 - x + x**3 + x**4)**-1,
 'A101786': 1 + x*y*(1 - 2*x**2*y**2)**-1,
 'A122446': 1 + x*y**2 + 2*x**2*(y**2 - y),
 'A198888': (1 + x*y)*(1 + x**3*y**4),
 'A198951': (1 + x*y)*(1 + x**3*y**3),
 'A198953': (1 + x*y)*(1 + x*y**3),
 'A199874': (1 + x*y**2)*(1 + x**2*y**2),
 'A200028': 1 + x*y**3 + 2*x**2*y**2 + x**3*y,
 'A200074': (1 + x*y**2)*(1 + x**2*y),
 'A200075': (1 + x*y**2)*(1 + x**2*y**3),
 'A200725': (1 + x**2)*(1 + x*y**3),
 'A216490': 1 + x*y**2 + x**3*y**5,
 'A216617': (1 + x*(1 - x)*y**2)*(1 + x**2*y),
 'A218251': (1 + x*y)**2*(1 + x**3*y),
 'A101785': 1 + x*y*(1 - x**2*y**2)**-1,
}
def parse(a):
    txt = load(a)
    lines = [l[11:] for l in txt.splitlines() if l[:2] in ('%F', '%N', '%C')]
    conj = [l for l in lines if 'Conjecture: in the asymptotic formula above, c =' in l][0]
    asy = [l for l in lines if 'a(n) ~' in l and 'd^n' in l and 'Conjecture' not in l][0]
    norm = 'sqrtpi' if re.search(r'sqrt\(Pi\)\s*\*\s*n\^\(3/2\)', asy.replace(' ', '')) or 'c*d^n/(sqrt(Pi)*n^(3/2))' in asy.replace(' ', '') else 'plain'
    if 'd^n/n^(3/2)' not in asy.replace(' ', '') and norm == 'plain':
        raise ValueError('unknown normalization: ' + asy[:80])
    decs = re.findall(r'(\d+\.\d{8,})', asy)
    d_dec, c_dec = decs[0], decs[-1]
    body = conj.split('c =', 1)[1].split('(agrees')[0].strip().rstrip(',').strip()
    loc = {'d': d, 'r': r, 'Pi': sp.pi, 'pi': sp.pi, 'sqrt': sp.sqrt}
    if 'where r' in body:
        expr = body.split(', where r')[0]
        poly = re.search(r'root of (.*?) = 0', body).group(1)
        cj = (sp.sympify(expr.replace('^', '**'), locals=loc), sp.sympify(poly.replace('^', '**'), locals=loc))
    else:
        cj = sp.sympify(body.replace('^', '**'), locals=loc)
    return cj, norm, d_dec, c_dec, conj, asy
def main():
  results = {}
  for a, Phi in ITEMS.items():
    try:
        cj, norm, d_dec, c_dec, conj, asy = parse(a)
        P = sp.numer(sp.together(y - Phi))
        ok, m, rho, tau, dom = check(a, P, cj, norm, d_dec, c_dec)
        c_true = None
        rat = asym_check(Phi, rho, mp.mpf(c_dec), norm)
        print('    ratio a(n)/(asymptotic) at n=150,300:', [mp.nstr(t, 8) for t in rat], ' normalization:', norm)
        results[a] = (ok, dom)
    except Exception as e:
        print(a, 'ERROR', repr(e)[:200]); results[a] = None
  print(results)
if __name__ == '__main__':
    main()
