# Checks for the A005799 note (Bala's Bernoulli-number formula), exact arithmetic.
from sympy import bernoulli, binomial, euler, Rational, symbols
data = [1,1,2,10,104,1816,47312,1714000,82285184,5052370816,386051862272]
S = [abs(euler(2*i)) for i in range(40)]                    # secant numbers A000364
a = [Rational(sum(binomial(n, i)*S[i] for i in range(n+1)), 2**n) for n in range(30)]
print('definition a(n) = 2^-n sum C(n,i) A000364(i) matches data:', a[:11] == data)
x = symbols('x')
E1 = [euler(m, x).subs(x, 1) for m in range(70)]
lus = [2**n*sum((-1)**k*binomial(n, k)*E1[n+k] for k in range(n+1)) for n in range(30)]
print('Luschny: a(n) = 2^n sum (-1)^k C(n,k) E_{n+k}(1), n<30:', lus == a)
print('E_m(1) = 2(2^(m+1)-1)B_(m+1)/(m+1) for odd m, 0 for even m>=2 (m<69):',
      all(E1[m] == (2*(2**(m+1)-1)*bernoulli(m+1)/(m+1) if m % 2 else (1 if m == 0 else 0)) for m in range(69)))
bala = [(-2)**(n+1)*sum(binomial(n, 2*k+1)*(2**(2*n-2*k)-1)*bernoulli(2*n-2*k)/(2*n-2*k) for k in range((n-1)//2+1)) for n in range(1, 30)]
print("Bala's formula, 1 <= n < 30:", bala == a[1:])
