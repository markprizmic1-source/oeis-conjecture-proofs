import mpmath as mp
mp.mp.dps=30
def leg5(n): return [0,1,-1,-1,1][n%5]
def t_of(tau):
    q=mp.e**(2j*mp.pi*tau)
    return q*mp.fprod([(1-q**n)**(5*leg5(n)) for n in range(1,400)])
def f_of(tau):
    q=mp.e**(2j*mp.pi*tau)
    p=mp.fprod([(1-q**n)**2 for n in range(1,400)])
    d=mp.fprod([(1-q**n)**5 for n in range(1,400) if n%5 in (1,4)])
    return p/d
phi=(1+mp.sqrt(5))/2
