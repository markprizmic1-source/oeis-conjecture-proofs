# Kimberling's "a(n)/n -> theta" conjectures for positions a(n) of a letter t in a morphic word.
# For a primitive morphism the letter frequencies exist and are given by the normalized Perron eigenvector of the
# incidence matrix (for a decorated word delta(F): frequencies of letters in delta-images weighted accordingly).
# We compute the exact frequency f_t in Q(sqrt d) and compare 1/f_t with the conjectured theta.
import re, json, os, sys
import sympy as sp
sys.path.insert(0, '/home/claude/run/scripts')
from kimberling_batch import base_word, data, seq_txt, word
def perron_freq(s, deco, t):
    letters = sorted(s)
    M = sp.Matrix([[s[c].count(x) for c in letters] for x in letters])   # column c = counts in s(c)
    # primitivity: some power has all entries positive
    P = M; prim = False
    for _ in range(8):
        if all(v > 0 for v in P): prim = True; break
        P = P * M
    ev = M.eigenvects()
    lam_pf, vec = None, None
    for val, mult, vs in ev:
        if val.is_real and (lam_pf is None or float(val) > float(lam_pf)):
            lam_pf, vec = val, vs[0]
    vec = sp.Matrix([sp.radsimp(v) for v in vec])
    if float(sum(vec)) < 0: vec = -vec
    # frequency of letters in the fixed point: vec normalized; in delta(word): weights
    num = sum(vec[i] * deco[c].count(t) for i, c in enumerate(letters))
    den = sum(vec[i] * len(deco[c]) for i, c in enumerate(letters))
    return prim, sp.radsimp(num / den), lam_pf
if __name__ == '__main__':
    files = [l.strip() for l in open('/home/claude/run/scratch/pos_files.txt')]
    L = json.load(open('/home/claude/run/ledger.json'))
    out = []
    for f in files:
        a = os.path.basename(f)[:-4]
        txt = seq_txt(a)
        N = [l[11:] for l in txt.splitlines() if l.startswith('%N')][0]
        m = re.match(r'\s*Positions of (\d)\'?s? in (A\d{6})', N)
        flat = ' '.join(l[11:] for l in txt.splitlines() if l[:2] in ('%C', '%F'))
        cj = re.search(r'Conjecture:\s*(?:lim_\{n->oo\}\s*)?a\(n\)/n\s*(?:->|=)\s*(.*?)(?:\s+=\s|\s*\(A\d|,|;|\.\s|\s-\s_|\s*$)', flat)
        if not (m and cj): continue
        proof = bool(re.search(r'[Pp]roof|proved|[Tt]his is true|is a theorem', flat))
        expr = cj.group(1).strip().rstrip('.').strip()
        if re.fullmatch(r'[0-9.]+\.*', expr) or '...' in expr: continue
        try:
            theta = sp.sympify(expr.replace('^', '**'))
            bw = base_word(m.group(2))
            if bw is None: out.append((a, 'skip-base')); continue
            s, start, deco, d = bw
            w = word(s, start, deco, len(d) + 5)
            if [int(x) for x in w[:len(d)]] != d: out.append((a, 'base-mismatch')); continue
            ad = data(a); pos = [i + 1 for i, ch in enumerate(word(s, start, deco, 4 * max(ad) + 10)) if ch == m.group(1)]
            if pos[:len(ad)] != ad: out.append((a, 'data-mismatch')); continue
            prim, f, lpf = perron_freq(s, deco, m.group(1))
            ok = sp.simplify(1 / f - theta) == 0
            st = 'proved' if (ok and prim) else ('disproved' if prim and not ok else 'nonprimitive')
            out.append((a, st, str(theta), str(sp.radsimp(1 / f)), proof, a in L))
            print(a, st, 'theta', theta, ' 1/f =', sp.radsimp(1 / f), float(1 / f), ' prim', prim, ' proofish' if proof else '', ' LEDGERED' if a in L else '', flush=True)
        except Exception as e:
            out.append((a, 'error', repr(e)[:100])); print(a, 'ERROR', repr(e)[:120], flush=True)
    json.dump(out, open('/home/claude/run/scratch/kimb_limits.json', 'w'), default=str)
