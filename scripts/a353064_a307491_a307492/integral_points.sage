# A353064, A307491, A307492: all integral points on the three elliptic curves.
# Run in Sage (or paste into https://sagecell.sagemath.org).
# Output of 8 Dec 2026 is recorded in README.md.

data = [
    ('A353064', [0, 18, 0, -360, 0]),   # X = 30n, Y = 180m
    ('A307491', [0, 0, 0, -16, -240]),  # X = 4(m+1), Y = 4(6n+3)
    ('A307492', [0, 9, 0, 18, -324]),   # X = 6m, Y = 18(2n+1)
]
for k, a in data:
    E = EllipticCurve(a)
    r = E.rank(proof=True)
    G = E.gens(proof=True)
    P = E.integral_points(mw_base=G)
    print(k, 'rank', r, 'gens', G, 'saturation index', E.saturation(G)[1])
    print('  integral x:', sorted(p[0] for p in P))

# Second run for A307492 on its minimal model (LMFDB 279648.b1), Sage choosing its own generators.
E = EllipticCurve([0, 0, 0, -9, -324])
print('279648.b1 rank', E.rank(proof=True), 'gens', E.gens(proof=True))
print('  integral x - 3:', sorted(p[0] - 3 for p in E.integral_points()))
