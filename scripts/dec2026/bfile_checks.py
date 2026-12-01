# Needs b344409.txt, b006832.txt, b133315.txt from oeis.org
def load(f): return [int(l.split()[1]) for l in open(f) if l.strip() and not l.startswith('#')]
S=load('b344409.txt'); s=set(S); C=set(load('b006832.txt')); H1=set(load('b133315.txt'))
Mc=max(C); M1=max(H1)
c1=[k for k in S if (k%16==4 and k//4<=M1 and not (k//4 in s or k//4 in H1)) or (k%16==0 and k//4 not in s)]
print('conj1 violations:',c1)
c2=[k for k in S if k<=Mc and (k in C)==(k%4==0 and k//4 in s)]
print('conj2 counterexamples:',len(c2),c2[:8])
corr=[k for k in S if k<=Mc and (k in C)==any(k%(m*m)==0 and k//(m*m) in s for m in range(2,int(k**.5)+1))]
print('corrected-statement violations:',corr)
