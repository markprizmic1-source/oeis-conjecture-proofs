import sympy as sp
n=sp.symbols('n',positive=True)
def summand(M):
    P=sp.prod([n+i for i in range(M+1)])
    return M*sp.factorial(M)*sum(1/(n+i)**2 for i in range(M+1))/P
for M in [1,3,5]:
    D=sp.together(summand(M+2)-summand(M))
    # look for rational G with G(n)-G(n+1)=D(n): try ansatz G = poly/denominators via sympy summation
    s=sp.summation(sp.apart(D,n),(n,1,sp.oo))
    print(M, sp.nsimplify(sp.simplify(s)))
