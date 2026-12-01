# Verify: B_n = int x^n rho(x) dx with rho from the modular jump formulas.
import mpmath as mp
mp.mp.dps=20
def leg5(n): return [0,1,-1,-1,1][n%5]
def prods(tau,K):
    q=mp.e**(2j*mp.pi*tau)
    t=q; f=mp.mpf(1); qn=1
    for n in range(1,K):
        qn*=q; a=1-qn
        t*=a**(5*leg5(n)); f*=a**2
        if n%5 in (1,4): f/=a**5
    return t,f
def K_for(tau): return int(60/(2*mp.pi*mp.im(tau)))+20
def piece(center,rad,kind,nmax):
    # returns list of integrals int x^n rho dx over this arc
    def integrand(th,n):
        tau=center+rad*mp.e**(1j*th)
        t,f=prods(tau,K_for(tau))
        # dt/dtheta numerically via derivative of t along arc
        h=mp.mpf('1e-8')
        t2,_=prods(center+rad*mp.e**(1j*(th+h)),K_for(tau))
        dt=(t2-t)/h
        x=1/mp.re(t); dx=abs(mp.re(dt))/mp.re(t)**2
        if kind==0: Q=mp.im(5*tau*f); rho=Q/(2*mp.pi*x)
        else: P=mp.im((tau-mp.mpf(1)/2)*f); rho=-10*P/(mp.pi*x)
        return x**n*rho*dx
    return [mp.quad(lambda th:integrand(th,n),[0.05,0.5,1.5,2.6,3.05]) for n in range(nmax)]
if __name__=="__main__":
  I0=piece(mp.mpf(1)/5,mp.mpf(1)/5,0,6)
  I1=piece(mp.mpf(9)/20,mp.mpf(1)/20,1,6)
  from math import comb
  for n in range(6):
      Bn=sum(comb(n,k)**2*comb(n+k,k) for k in range(n+1))
      print(n,Bn,mp.nstr(I0[n]+I1[n],10),' (neg part',mp.nstr(I1[n],6),')')
