N=600;
phi(y)=sum(n=1,sqrtint(N)+1,(-1)^(n+1)*y^(n^2));
Qz(y)=sum(n=1,sqrtint(N)+1,y^(n^2));
P=Vec(serreverse(Qz(x+O(x^(N+1)))));
print("P mod 2 support residues: ",Set(vector(#P,n,if(P[n]%2,n%4,-1))));
P4=Vec(serreverse(phi(x+O(x^(N+1)))));
print("phi^-1 mod 4 residues where nonzero mod 4: ",Set(vector(#P4,n,if(P4[n]%4,n%4,-1))));
print(vector(24,n,P4[n]%4));
\q
