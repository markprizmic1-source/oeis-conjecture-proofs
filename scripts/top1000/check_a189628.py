"""A189628 (rank 94): the table of 15 morphisms of type (3,3) and the identifications with
lower-numbered entries ("Some lower-numbered entries are conjectural").
New here: characterization of A026166 (left open in Dekking 2020), hence A026226, A026227,
A026231, A026232; the conjugacy A189673 = 0.A137893; table typo A026323 -> A026232."""
def fill(Lf, Rf, N):
    """left-right filling: Pi(1)=1; for n>=2 put n at n-L(n) if free else at n+R(n)."""
    P = {1: 1}
    for n in range(2, N):
        l = n - Lf(n)
        if l >= 1 and l not in P: P[l] = n
        else: P[n + Rf(n)] = n
    return P
N = 3**10
A026136 = fill(lambda n: n//2, lambda n: n//2, 3*N)
A026166 = fill(lambda n: (n-1)//2, lambda n: (n-1)//2, 3*N)
A026142 = fill(lambda n: (n+1)//2, lambda n: (n+1)//2, 3*N)
def oeis(a):
    t = open(f'/home/claude/data/oeisdata/seq/{a[:4]}/{a}.seq').read()
    return [int(v) for v in ''.join(l[11:].strip() for l in t.splitlines() if l[:2] in ('%S','%T','%U')).split(',') if v]
for name, P in (('A026136', A026136), ('A026166', A026166), ('A026142', A026142)):
    d = oeis(name); assert [P[n] for n in range(1, len(d)+1)] == d, name
print('filling algorithms reproduce A026136, A026166, A026142')
def lnz(k):            # last nonzero ternary digit of k >= 1
    while k % 3 == 0: k //= 3
    return k % 3
D1 = lambda k: k >= 1 and lnz(k) == 1     # A026225
D2 = lambda k: k >= 1 and lnz(k) == 2
# per-index formulas (Munn for A026136/A026142; derived here for A026166)
for n in range(2, N):
    k, r = divmod(n, 3)
    a136 = {0: 2*k, 1: (6*k+1 if D1(k) else 2*k+1), 2: 6*k+3}[r]
    a166 = {0: 6*k-2, 1: 2*k+1, 2: (6*k+2 if (k == 0 or D1(k)) else 2*k+2)}[r]
    a142 = {0: None, 1: 6*k+2, 2: (2*k+1 if k >= 1 else 4)}[r]
    assert A026136[n] == a136, ('136', n)
    assert A026166[n] == a166, ('166', n)
    if r in (1, 2): assert A026142[n] == a142, ('142', n)
    else:
        core = k
        while core % 3 == 0: core //= 3
        atL = (core == 2) or (core % 3 == 1 and core > 1)        # 2k at L  <=>  k = 2*3^i or 3^i(3j+1), j >= 1
        assert A026142[n] == (6*k if atL else 2*k), ('142', n)
print('per-index formulas for A026136, A026166, A026142 hold for n < 3^10')
M = N // 3
A026226 = [n for n in range(1, 3*M) if A026136[n] == A026166[n]]
A026231 = [n for n in range(1, 3*M) if A026166[n] == A026142[n] + 1]
assert A026226 == [1] + [3*k+1 for k in range(1, M) if D2(k) and 3*k+1 < 3*M]
assert A026231 == [3*k+2 for k in range(1, M) if D2(k) and 3*k+2 < 3*M]
A026227 = [(s + 2)//3 for s in A026226]; A026232 = [(s + 1)//3 for s in A026231]
for name, seq in (('A026226', A026226), ('A026231', A026231), ('A026227', A026227), ('A026232', A026232)):
    d = oeis(name); n = min(len(d), len(seq)); assert seq[:n] == d[:n], name
print('A026226 = {1} u {3k+1: k in D2}, A026231 = {3k+2: k in D2}; A026227, A026232 match OEIS')
# morphism fixed points (positions are 1-indexed, a(0) at position 1)
def fixed(m0, m1, L=3**9):
    w = '0'
    while len(w) < L: w = ''.join(m0 if c == '0' else m1 for c in w)
    return w[:L]
x40 = fixed('001', '101'); x73 = fixed('010', '110'); x846 = fixed('010', '011')
z = lambda w, c: [i+1 for i, ch in enumerate(w) if ch == c]
assert x40 == '0' + x846[:-1] and x73 == '0' + ''.join('1' if c == '0' else '0' for c in x846[:-1])
L = len(x846)
assert z(x846, '0') == [n for n in range(1, L+1) if D1(n)] and z(x846, '1') == [n for n in range(1, L+1) if D2(n)]
rec = []; best = 0                    # records of A026136 = A026138
for n in range(1, 3*M):
    if A026136[n] > best: rec.append(n); best = A026136[n]
assert rec == [1] + [m+1 for m in range(1, 3*M - 1) if D1(m)]
assert z(x40, '0')[:5000] == rec[:5000]                              # A026138 = zeros of A189640
assert z(x40, '1')[:3000] == A026232[:3000]                          # A026232 = ones of A189640 (table: A026323)
assert z(x73, '0')[:3000] == A026227[:3000] and z(x73, '1')[:3000] == rec[1:3001]
print('A189640: zeros = A026138, ones = A026232; A189673 = 0.A137893: zeros = A026227, ones = A026138 minus 1')
# choral A116178 and A064990
t = fixed('001', '011'); d = oeis('A116178'); assert [int(c) for c in t[:len(d)]] == d
t = fixed('001', '110'); d = oeis('A064990'); assert [int(c) for c in t[:len(d)]] == d
print('all checks passed')
