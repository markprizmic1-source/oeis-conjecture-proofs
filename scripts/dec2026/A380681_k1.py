from A380681_ps import *
import random
def K(G):
    tot=[0]*N; one=[1]+[0]*(N-1)
    for n in range(-N,N+1):
        if n==0: t=one
        elif n>0: t=shift(pw(add(G,X(n)),n),n)
        else:
            m=-n
            if m*(m-1)>=N: continue
            t=shift(pw(add(one,shift(G,m)),-m),m*(m-1))
        tot=add(tot,sc((-1)**n,t))
    return tot
for trial in range(3):
    G=[random.choice([1,-1,2,3])]+[random.randint(-5,5) for _ in range(N-1)]
    print([int(v) for v in K(G)][:20])
