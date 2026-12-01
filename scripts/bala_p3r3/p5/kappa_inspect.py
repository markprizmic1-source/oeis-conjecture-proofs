import pickle
from math import comb
from fractions import Fraction as Fr
p=5
D=pickle.load(open('kappa_80_50.pkl','rb')); MOD=p**80; T=D['T']
def vi(x):
    x%=MOD
    if x==0: return 99
    c=0
    while x%p==0: x//=p;c+=1
    return c
for w in ['B','Bp']:
    K=D[w]
    g={}
    for (a,b),c in K.items():
        t=a+b; g[t]=min(g.get(t,99),vi(c))
    print(w,'min v(kappa) by degree:',[ (t,g.get(t,99)) for t in range(0,T+1)])
    print(' a=0 column v:',[vi(K.get((0,b),0)) for b in range(0,20)])
    print(' b=0 row v:',[vi(K.get((a,0),0)) for a in range(0,16)])
    print(' b=1 row v:',[vi(K.get((a,1),0)) for a in range(0,16)])
    print(' b=2 row v:',[vi(K.get((a,2),0)) for a in range(0,16)])
