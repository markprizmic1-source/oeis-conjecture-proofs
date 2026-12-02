import re
def oeis(a):
    t = open(f'/home/claude/data/oeisdata/seq/{a[:4]}/{a}.seq').read()
    off = int([l for l in t.splitlines() if l.startswith('%O')][0][11:].split(',')[0])
    d = [int(v) for v in ''.join(l[11:].strip() for l in t.splitlines() if l[:2] in ('%S','%T','%U')).split(',') if v]
    return off, d
def fixed(m0, m1, N=3000):
    w = '0'
    while len(w) < N:
        w2 = ''.join(m0 if c == '0' else m1 for c in w)
        if w2 == w: break
        w = w2
    return [int(c) for c in w[:N]]
rows = [('001','010','A189628','A189629','A189630','A189631'),
        ('001','011','A116178','A189636','A189637','A189638'),
        ('001','100','A189632','A189633','A189634','A189635'),
        ('001','101','A189640','A026138','A026323','A189641'),
        ('001','110','A064990','A189658','A189659','A189660'),
        ('010','001','A189664','A189665','A189666','A189667'),
        ('010','011','A080846','A026225','A026179','A189672'),
        ('010','100','A189668','A189669','A189670','A189671'),
        ('010','101','A000035','A005408','A005843','A004526'),
        ('010','110','A189673','A026227','A026138','A189674'),
        ('011','001','A189706','A189707','A189708','A189709'),
        ('011','010','A156595','A189715','A189716','A189717'),
        ('011','100','A189718','A189719','A189720','A189721'),
        ('011','101','A189723','A189724','A189725','A189726'),
        ('011','110','A189727','A189728','A189729','A189730')]
for m0, m1, A, Z, O, S in rows:
    x = fixed(m0, m1)
    zeros = [i+1 for i, c in enumerate(x) if c == 0]; ones = [i+1 for i, c in enumerate(x) if c == 1]
    ps = []; s = 0
    for c in x: s += c; ps.append(s)
    out = []
    for lab, a, ref in (('seq', A, x), ('zeros', Z, zeros), ('ones', O, ones), ('psum', S, ps)):
        off, d = oeis(a)
        n = min(len(d), 60)
        if d[:n] == ref[:n]: out.append(f'{lab}:{a} exact')
        else:
            # try shifts
            found = None
            for sh in range(-3, 4):
                if sh >= 0 and d[sh:sh+40] == ref[:40]: found = f'drop first {sh} of OEIS'
                if sh > 0 and d[:40] == ref[sh:sh+40]: found = f'drop first {sh} of morphism data'
            out.append(f'{lab}:{a} ' + (found or 'MISMATCH'))
    print(m0, m1, ' | '.join(out))
