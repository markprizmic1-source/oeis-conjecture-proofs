from mpmath import mp, mpf, exp, pi, sqrt, nprod, inf, findroot, polyroots, qp
mp.dps = 220
def A(q):
    # prod_{n>=0} (1+q^{2n+1})/(1-q^{2n+1})
    p = mpf(1); n = 0
    while True:
        a = q**(2*n+1)
        if a < mpf(10)**(-230): break
        p *= (1+a)/(1-a); n += 1
    return p
t = [r for r in polyroots([1,-1,-1,-1],maxsteps=200,extraprec=400) if abs(r.imag)<mpf(10)**-100][0].real
q1 = exp(-pi*sqrt(11)); q2 = exp(-pi/sqrt(11))
val = A(q1)*A(q2)/sqrt(2)
print('t   =', mp.nstr(t,60))
print('val =', mp.nstr(val,60))
print('diff=', mp.nstr(val-t,5))
# Weber f(sqrt(-11)) : f(tau)=q^{-1/24} prod(1+q^{2n-1}), q=e^{pi i tau}
f = q1**(-mpf(1)/24); n=1
while q1**(2*n-1) > mpf(10)**-230:
    f *= 1+q1**(2*n-1); n+=1
print('f(sqrt-11)=', mp.nstr(f,40), ' cubic x^3-2x^2+2x-2 at f:', mp.nstr(f**3-2*f**2+2*f-2,5))
print('f^3/2 =', mp.nstr(f**3/2,40))
