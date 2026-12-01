N=800;
phi(y)=sum(n=1,sqrtint(N)+1,(-1)^(n+1)*y^(n^2));
p=phi(x+O(x^(N+1)));
v=Vec(serreverse(p/(1-p)));
b=vector(N\4-1,n,v[4*(n-1)+1]%2);
print("b: ",b[1..80]);
print("ones at n-1: ",select(n->b[n]==1, vector(#b,i,i))[1..40]-vector(40,i,1));
\q
