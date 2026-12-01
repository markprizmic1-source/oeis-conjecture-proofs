from sympy import primerange
def L(b): return sum(i*b**i for i in range(1,b))
def check(p, nmax):
    P=p*(p-1); M=nmax+P+2
    Lm=[0,0]+[L(b)%p for b in range(2,M+2)]
    a=[0]
    for n in range(1,M): a.append((a[-1]+Lm[n+1])%p)
    return all(a[n+P]==a[n] for n in range(0,M-P))
assert [sum(L(b) for b in range(2,n+2)) for n in range(5)]==[0,2,23,251,3181]
print("p(p-1)-periodicity mod p holds:",[(p,check(p,60)) for p in primerange(5,40)])
