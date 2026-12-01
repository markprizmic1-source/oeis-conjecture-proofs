# Certify: every high term kappa_ab N^a M_b(N), a+b>K, has v >= 3nu+6 for N=+-5^nu, nu>=NU0.
import pickle, math
p=5; K=8; NU0=3
D=pickle.load(open('kappa_80_50.pkl','rb')); T=D['T']
def vi(x,prec):
    x=int(x)
    if x==0: return prec
    c=0
    while x%p==0 and c<prec: x//=p;c+=1
    return c
def vfact(n): return sum(n//p**i for i in range(1,30))
# 1) v(d_t) >= 4t/7 for odd t (computed t<=51, analytic beyond)
for t in range(3,T+2,2): assert D['dv'][t]>=4*t/7, t
for t in range(T+2,10**5,2): assert t-2-math.log(t,5)>=4*t/7
# analytic kappa bound g(t)=ceil(41t/84) ; check numerically for t<=T as sanity
g=lambda t: math.ceil(41*t/84)
ok=True; worst={}
for w,cB in [('B',1),('Bp',0)]:   # cB: extra 1/5 loss in M_b (A005258 only)
    kap=D[w]; prec=D[w+'prec']-2
    vk={}
    for (a,b),c in kap.items(): vk[(a,b)]=vi(c,prec)
    for t in range(2,T+1):
        for a in range(0,t+1):
            b=t-a; vv=vk.get((a,b),prec)
            assert vv>=g(t) or vv>=prec, (w,a,b,vv)
    # exact a=0 column: kappa_0b = (b-1)(-1)^b 5^b H(b)
    from fractions import Fraction as Fr
    for b in range(2,T+1):
        Hb=sum(Fr(1,k**b) for k in range(1,5)); ex=(b-1)*(-1)**b*p**b*Hb
        exm=ex.numerator*pow(ex.denominator,-1,p**80)%p**80
        assert (exm-kap.get((0,b),0))%p**prec==0, b
    def mb(b,nu):
        if b==0: return 0
        if b==1: return nu
        if b==2: return 2*nu
        if w=='B':
            return 3*nu-1-vfact(b-1) if b<=p**nu else 2*nu
        return 3*nu-vfact(b-1)          # Lemma M'(iii), all b>=3
    def margin(a,b,nu,vk_ab): return vk_ab+a*nu+mb(b,nu)-(3*nu+6)
    # numeric region K<t<=T, nu in NU0..NU0+6 (slopes are >=0 beyond, see proof)
    for t in range(K+1,T+1):
        for a in range(0,t+1):
            b=t-a; vv=vk.get((a,b),prec)
            for nu in range(NU0,NU0+7):
                m=margin(a,b,nu,vv)
                if m<0: ok=False; print('FAIL',w,a,b,nu,vv,m)
                worst[(w,nu)]=min(worst.get((w,nu),99),m)
    # analytic region t>T: a=0 exact (v>=b), a>=1 v>=g(t); check t up to 3000 and nu up to 8 (slopes nonneg)
    for t in range(T+1,3001):
        for a in range(0,t+1):
            b=t-a; vv=b if a==0 else g(t)
            for nu in range(NU0,9):
                if margin(a,b,nu,vv)<0: ok=False; print('FAIL-an',w,a,b,nu)
print('high part certified:',ok)
print('min margins:',worst)
