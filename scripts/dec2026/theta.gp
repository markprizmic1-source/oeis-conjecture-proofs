N=400;
phi(y)=sum(n=1,sqrtint(N)+1,(-1)^(n+1)*y^(n^2));
\\ A355151: phi(A)=x/(1+x)  <=>  A = rev( phi/(1-phi) )
g1=phi(x+O(x^(N+1)))/(1-phi(x+O(x^(N+1))));
A1=serreverse(g1);
v=Vec(A1); \\ v[n]=a(n)
print(v[1..12]);
ok1=1;ok2=1;ok3=1;
for(n=0,(N-4)\4, if(n>0 && v[4*n]%2, ok1=0); if((v[4*n+1]-v[4*n+2])%2 || (v[4*n+1]-v[4*n+3])%2, ok2=0); if((v[4*n+1]-v[4*n+3])%4, ok3=0));
print("A355151 C1,C2,C3 up to ",N,": ",[ok1,ok2,ok3]);
\\ A354651: sum_{n>=1} (-1)^(n-1) A^(n^2) = 1/(1-x) - 1? check against data
A2=serreverse(phi(x+O(x^(N+1)))/(1+phi(x+O(x^(N+1))))) ;
print(Vec(A2)[1..12]);
