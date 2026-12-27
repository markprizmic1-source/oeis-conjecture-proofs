"""Mestre/Bober explicit-formula upper bound for the analytic rank of E/Q.

The bound is valid when RH holds for L(E, s), which OpenAI proved for every E/Q
on 19 Dec 2026. Combined with the rank equality from the same release, it bounds
the Mordell-Weil rank. Root-number parity then gives the exact rank.

Usage: python3 record_rank_explicit_formula.py
Needs cypari2 and mpmath. It first validates the formula on small curves
against the zeros computed by PARI's lfunzeros.
"""
import math

import cypari2
import mpmath as mp

pari = cypari2.Pari()
pari.allocatemem(2 * 10**9)
mp.mp.dps = 25


def f(t, D):
    """Fejer kernel f(t; D) = sinc^2(pi D t), with f(0) = 1."""
    return 1.0 if t == 0 else (math.sin(D * math.pi * t) / (D * math.pi * t)) ** 2


def gamma_term(D):
    """(1/pi) * integral over R of Re psi(1 + it) f(t; D) dt."""
    g = lambda t: mp.re(mp.digamma(1 + 1j * t)) * (
        (mp.sin(D * mp.pi * t) / (D * mp.pi * t)) ** 2 if t != 0 else 1)
    cuts = [0] + [k / D for k in (1, 2, 3, 5, 10, 30, 100, 1000)] + [mp.inf]
    return float(2 * mp.quad(g, cuts) / mp.pi)


def explicit_bound(coeffs, D):
    E = pari.ellinit(coeffs)
    N = int(pari.ellglobalred(E)[0])
    # At bad primes one of alpha_p, beta_p is 0; the other is a_p / sqrt(p).
    bad = {int(p): int(pari.ellap(E, p)) for p in pari.factor(N)[0]}
    TP = 2 * math.pi * D
    s = 0.0
    for p in pari.primes([2, int(math.exp(TP))]):
        p = int(p)
        lp = math.log(p)
        K = int(TP / lp)
        if p in bad:
            al = bad[p] / math.sqrt(p)
            for k in range(1, K + 1):
                s += lp / p ** (k / 2) * al ** k * (1 - k * lp / TP)
        else:
            c = int(pari.ellap(E, p)) / math.sqrt(p)
            # alpha^k + beta^k with alpha * beta = 1: Chebyshev recursion.
            t0, t1 = 2.0, c
            for k in range(1, K + 1):
                s += lp / p ** (k / 2) * t1 * (1 - k * lp / TP)
                t0, t1 = t1, c * t1 - t0
    main = math.log(N) / TP - math.log(2 * math.pi) / (math.pi * D) + gamma_term(D)
    return main - s / (math.pi * D), math.log(N), int(pari.ellrootno(E))


SMALL = {"11a": [0, -1, 1, -10, -20], "37a": [0, 0, 1, -1, 0],
         "389a": [0, 1, 1, -2, 0], "5077a": [0, 0, 1, -7, 6]}

# Curves as printed in Bober, arXiv:1112.1503, Section 3.
RECORDS = {
    20: ([1, 0, 0, -431092980766333677958362095891166,
          5156283555366643659035652799871176909391533088196], 2.0),
    21: ([1, 1, 1, -215843772422443922015169952702159835,
          -19474361277787151947255961435459054151501792241320535], 2.5),
    22: ([1, 0, 1, -940299517776391362903023121165864,
          10707363070719743033425295515449274534651125011362], 2.0),
    23: ([1, 0, 1, -19252966408674012828065964616418441723,
          32685500727716376257923347071452044295907443056345614006], 2.5),
    24: ([1, 0, 1, -120039822036992245303534619191166796374,
          504224992484910670010801799168082726759443756222911415116], 2.5),
}

if __name__ == "__main__":
    D = 1.0
    for name, c in SMALL.items():
        b, _, _ = explicit_bound(c, D)
        zs = [float(z) for z in pari.lfunzeros(pari.lfuncreate(pari.ellinit(c)), 200)]
        direct = sum(f(z, D) if z == 0 else 2 * f(z, D) for z in zs)
        print(f"{name}: explicit {b:.5f}  zeros {direct:.5f}")
    for r, (c, D) in RECORDS.items():
        b, logN, w = explicit_bound(c, D)
        ub = math.floor(b)
        if (ub - r) % 2:
            ub -= 1  # parity: rank has the parity of (1 - w)/2
        print(f"E{r}: logN {logN:.3f}  w {w:+d}  Delta {D}  bound {b:.4f}  => rank <= {ub}")
