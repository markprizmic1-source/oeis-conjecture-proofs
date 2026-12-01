from sympy import bernoulli, isprime, factorint, gcd, Rational
def a(n):
    B=Rational(bernoulli(n-1)) if n>1 else Rational(1)
    if n==2: B=Rational(-1,2)
    N,D=B.p,B.q
    return gcd(n*N,D)
def carm(n): 
    if n<3 or isprime(n) or n%2==0: return False
    f=factorint(n); return all(e==1 for e in f.values()) and all((n-1)%(p-1)==0 for p in f)
def in121707(n): return n>1 and sum(pow(k,n,n**3) for k in range(1,n))%n**3==0
assert [a(n) for n in range(1,21)]==[1,2,3,1,5,1,7,1,3,1,11,1,13,1,3,1,17,1,19,1]
b1=[n for n in range(2,3000) if (a(n)==n)!=(isprime(n) or carm(n))]
b2=[n for n in range(1,3000,2) if (a(n)==1)!=(n==1 or in121707(n))]
print("conj1 failures:",b1,"conj2 failures:",b2)
