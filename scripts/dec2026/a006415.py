from sympy import symbols, binomial, solve, Rational, expand, simplify
data=[4,104,1020,6092,26670,94128,283338,754380,1821534,4061200]
al=symbols('a3:7')
def f(n): N=n+3; return 2*N*sum(al[i]*binomial(N+2,i+3+2) for i in range(4))
sol=solve([f(n)-data[n] for n in range(4)],al)
print(sol)
print([f(n).subs(sol) for n in range(10)]==data)
n=symbols('n')
irv=4*binomial(n+4,n)+84*binomial(n+4,n-1)+456*binomial(n+4,n-2)+996*binomial(n+4,n-3)+950*binomial(n+4,n-4)+330*binomial(n+4,n-5)
print([irv.subs(n,k) for k in range(10)]==data)
g=2*(n+3)*sum(sol[al[i]]*binomial(n+5,i+5) for i in range(4))
print(simplify(expand(g.rewrite('gamma').simplify()) - expand(irv.expand(func=True))) if False else '')
from sympy import expand_func
print(expand(expand_func(g)-expand_func(irv)))
