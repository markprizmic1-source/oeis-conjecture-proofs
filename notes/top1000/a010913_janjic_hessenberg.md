# A010913 — Janjić's Hessenberg-determinant conjecture: proved

**Status:** proved. It follows from the recurrence a(n) = 6a(n-1) - 2a(n-2), which Sloane proved with PtoRv, together with the standard composition expansion of Toeplitz–Hessenberg determinants.
**Check:** symbolic determinants for n <= 11, in `scripts/top1000/check_batch8.py`.

**Claim (M. Janjić, May 2012).** Let p_i = Fibonacci(2i+2), and let H_n be the n × n Hessenberg matrix with H[i,j] = p_{j-i+1} for i <= j, H[i,j] = -1 for i = j+1, and 0 otherwise. Then det H_n = a(n-1).

**Proof.** Expanding along the first column gives det H_n = Sum_{j=1..n} p_j det H_{n-j}, with det H_0 = 1. (The -1's on the subdiagonal make every sign positive.) So Sum_n det H_n x^n = 1/(1 - P(x)) with

    P(x) = Sum_{k>=1} F(2k+2) x^k = (3x - x^2)/(1 - 3x + x^2).

Therefore

    Sum_{n>=0} det H_n x^n = (1 - 3x + x^2)/(1 - 6x + 2x^2) = 1 + x(3 - x)/(1 - 6x + 2x^2).

By the proved recurrence, the last term is Sum_{n>=1} a(n-1) x^n, since the g.f. of a is (3 - x)/(1 - 6x + 2x^2). QED.
