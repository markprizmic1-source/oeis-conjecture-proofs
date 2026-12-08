# Detlefs's "first order rational sequences" (six entries)

In 2010 Gary Detlefs added comments of the following form to several entries: "It appears that if s(n) is a first order rational sequence of the form s(0) = …, s(n) = (αs(n−1) + β)/(βs(n−1) + α), then s(n) = …". Each is an iteration of a Möbius map. The iteration is diagonalized by the vectors (1, 1) and (1, −1).

**Lemma.** Write s = u/v and iterate (u, v) ↦ (αu + βv, βu + αv). Then

- u + v is multiplied by α + β at each step, and
- u − v is multiplied by α − β.

So after k steps from (u₀, v₀):

- u_k = ((α+β)^k·(u₀+v₀) + (α−β)^k·(u₀−v₀))/2;
- v_k = ((α+β)^k·(u₀+v₀) − (α−β)^k·(u₀−v₀))/2.

Hence s = u_k/v_k exactly, as long as no denominator vanishes. Here every v_k is positive.

| Entry | a(n) | Map, start | u_k / v_k | Claim |
|---|---|---|---|---|
| A003462 | (3ⁿ − 1)/2 | (2s+1)/(s+2), s(0) = 0 | ((3ⁿ − 1)/2) / ((3ⁿ + 1)/2) | s(n) = a(n)/(a(n)+1) ✓ |
| A052919 | 1 + 2·3^(n−1) | same, s(1) = 3 | (2·3^(n−1) + 1) / (2·3^(n−1) − 1) | s(n) = a(n)/(a(n)−2) ✓ |
| A168607 | 3ⁿ + 2 | same, s(1) = 5 | (3ⁿ + 2)/(3ⁿ − 2) | s(n) = a(n)/(a(n)−4) ✓ |
| A057198 | (5·3^(n−1) + 1)/2 | same, s(0) = 4 | (5·3ⁿ + 3)/(5·3ⁿ − 3) | s(n) = a(n)/(a(n)−1) ✓ |
| A083065 | (3·5ⁿ + 1)/4 | (3s+2)/(2s+3), s(0) = 2 | (3·5ⁿ + 1)/(3·5ⁿ − 1) | s(n) = 2a(n)/(2a(n)−1) ✓ |
| A152011 | (3ⁿ − (−1)ⁿ)/2 | (s+2)/(2s+1), s(1) = 2 | ((3ⁿ − (−1)ⁿ)/2) / ((3ⁿ + (−1)ⁿ)/2) | s(n) = a(n)/(a(n) + (−1)ⁿ) ✓ |

Each row is the lemma with k = n or n − 1, compared with the closed form given in the entry. For A057198, divide u and v by 3. **Status: PROVED** (all six). A007051 has the same kind of comment, already proved in open-math-agents.

`scripts/dec2026b/detlefs_moebius.py` iterates each map with exact fractions for 60 steps and compares the result with the claim.
