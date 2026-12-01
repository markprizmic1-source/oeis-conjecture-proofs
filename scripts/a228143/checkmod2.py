import mpmath as mp
from density import prods
mp.mp.dps=30
def f(tau): return prods(tau,3000)[1]
for tau in [mp.mpc(0.45,0.02),mp.mpc(0.44,0.03),mp.mpc(0.47,0.015)]:
    for (a,b,c,d) in [(11,-5,20,-9),(-9,5,-20,11),(1,0,5,1),(1,0,-5,1),(1,1,0,1)]:
        g=(a*tau+b)/(c*tau+d)
        print((a,b,c,d), mp.nstr(f(g)/((c*tau+d)*f(tau)),20), 'Im g',mp.nstr(mp.im(g),3))
