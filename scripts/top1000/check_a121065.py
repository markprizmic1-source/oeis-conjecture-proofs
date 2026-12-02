# A121065: smallest number whose American English name (short scale, no "and") has n letters 'e'.
# Exact search by digit groups: name = concat over nonzero groups g_i of name(g_i) + scale(i).
ones = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
tens = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
scales = ["", "thousand", "million", "billion", "trillion", "quadrillion", "quintillion", "sextillion",
          "septillion", "octillion", "nonillion", "decillion", "undecillion", "duodecillion"]
def name3(g):  # 1..999
    h, r = divmod(g, 100); s = []
    if h: s += [ones[h], "hundred"]
    if r:
        if r < 20: s.append(ones[r])
        else:
            s.append(tens[r // 10])
            if r % 10: s.append(ones[r % 10])
    return " ".join(s)
def name(N):
    if N == 0: return "zero"
    parts, i = [], 0
    while N:
        N, g = divmod(N, 1000)
        if g: parts.append(name3(g) + (" " + scales[i] if i else ""))
        i += 1
    return " ".join(reversed(parts))
E = lambda s: s.count('e')
ge = [E(name3(g)) if g else None for g in range(1000)]
# smallest group value achieving each e-count (for a nonzero group)
minval = {}
for g in range(1, 1000):
    minval.setdefault(ge[g], g)
GE = sorted(set(ge[1:]))
CS = [{0} | {c + E(scales[i]) for c in GE} for i in range(len(scales))]
REACH = [{0}]
for i in range(len(scales)):
    REACH.append({a + b for a in REACH[-1] for b in CS[i]})
def feasible(i_top, target):  # can groups 0..i_top-1 contribute exactly target?
    return target in REACH[i_top]
def smallest(n):
    if n == 0: return 2  # 'two' is the smallest number with no e (zero has one e)
    for K in range(1, len(scales)):
        top = K - 1
        best = None
        # leading group nonzero, minimise it, then lower groups greedily from the top
        for g in range(1, 1000):
            c = ge[g] + E(scales[top])
            if c <= n and feasible(top, n - c):
                best = g; break
        if best is None: continue
        N, rem = best, n - (ge[best] + E(scales[top]))
        for i in range(top - 1, -1, -1):
            for g in range(0, 1000):
                c = 0 if g == 0 else ge[g] + E(scales[i])
                if c <= rem and feasible(i, rem - c):
                    N = N * 1000 + g; rem -= c; break
        assert E(name(N)) == n
        return N
data = [2,0,3,11,17,111,117,317,1317,3317,11317,17317,111317,117317,317317,1317317,3317317,11317317,17317317,
        111317317,117317317,317317317,1317317317,3317317317,11317317317,17317317317,111317317317,117317317317,
        317317317317,1317317317317]
a = [smallest(n) for n in range(0, 72)]
a[1] = 0  # 'zero' has one e
print('data reproduced:', a[:len(data)] == data)
conj = a[:10]
for n in range(10, 72):
    conj.append(conj[n-1] + 1000*conj[n-7] - 1000*conj[n-8])
first = next(n for n in range(72) if conj[n] != a[n])
print('recurrence holds for n <', first, '; first failure n =', first)
print('a(%d) =' % first, a[first], '->', name(a[first]))
print('conjectured value', conj[first], 'has', E(name(conj[first])), "e's:", name(conj[first]))
# brute-force sanity check of the group search for small n
bf = {}
for N in range(0, 400000):
    bf.setdefault(E(name(N)), N)
print('brute force agrees up to 399999:', all(bf[n] == a[n] for n in range(0, 12)))
