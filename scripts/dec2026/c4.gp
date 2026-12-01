N=200;
inC4(v)=for(n=1,#v, my(r=n%4); if(r==3 && v[n]%4, return(0)); if(r==2 && v[n]%2, return(0))); 1;
rnd()=my(s=x); for(n=2,N, my(r=n%4); s+= if(r==3, 4*random(5), r==2, 2*random(5), random(9)-4)*x^n); s+O(x^(N+1));
c3(v)=for(n=0,(#v-4)\4, if((v[4*n+1]-v[4*n+3])%4, return(0))); 1;
ok=1;okinv=1;okc3=1;okc3m=1;
for(t=1,20, f=rnd(); g=rnd(); h=subst(truncate(f),x,g); if(!inC4(Vec(h)),ok=0); if(!inC4(Vec(serreverse(f))),okinv=0); A=subst(truncate(f),x,x/(1+x)+O(x^(N+1))); if(!c3(Vec(A)),okc3=0); A=subst(truncate(f),x,x/(1-x)+O(x^(N+1))); if(!c3(Vec(A)),okc3m=0));
print("closed under composition mod 4: ",ok,"  inversion: ",okinv,"  C4∘(x/(1+x)) has C3: ",okc3,"  C4∘(x/(1-x)): ",okc3m);
\q
