# A353064, A307491, A307492

Write-up: [notes/a353064_a307491_a307492.md](../../notes/a353064_a307491_a307492.md)

- `integral_points.sage`: rank, Mordell-Weil basis and all integral points of the three curves (Sage; also runs on SageMathCell).
- `verify.py`: the substitutions as polynomial identities, the map from integral points back to terms, and a direct search to index 3·10⁶. `python3 verify.py`

Output of `integral_points.sage` on SageMathCell, 8 Dec 2026:

```
A353064 rank 2 gens [(-24 : 72 : 1), (-20 : 80 : 1)] saturation index 1
  integral x: [-30, -24, -20, -12, -9, -2, 0, 12, 15, 18, 30, 40, 96, 162, 180, 375, 1470, 2028, 67240]
A307491 rank 2 gens [(8 : 12 : 1), (12 : 36 : 1)] saturation index 1
  integral x: [8, 12, 16, 57, 124, 548]
A307492 rank 2 gens [(6 : 18 : 1), (12 : 54 : 1)] saturation index 1
  integral x: [6, 9, 12, 117, 300, 870]
279648.b1 rank 2 gens [(9 : 18 : 1), (15 : 54 : 1)]
  integral x - 3: [6, 9, 12, 117, 300, 870]
```

Cross-check against LMFDB (integral points computed with Magma): 20160.f2 has integral x = −24, −18, −14, −6, −3, 4, 6, 18, 21, 24, 36, 46, 102, 168, 186, 381, 1476, 2034, 67246 (our X = x − 6), and 6011.a1 has x = 2, 3, 4, 31, 137 (our X = 4x). LMFDB has no integral-point data for 279648.b1.
