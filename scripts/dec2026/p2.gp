N=600;
Qz(y)=sum(n=1,sqrtint(N)+1,y^(n^2));
P=Vec(serreverse(Qz(x+O(x^(N+1)))));
ok=1; for(j=0,(N-4)\4, if((P[4*j+1]-P[4*j+4])%2, ok=0; print("fail j=",j); break));
print("P_{4j+1}==P_{4j+4} mod 2: ",ok);
\\ also verify directly the conjecture-equivalent: A=P(x/(1+x)) has (1+x)A in x(1+x^3)F2[[x^4]]
\q
