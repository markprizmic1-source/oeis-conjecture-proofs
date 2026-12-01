\\ all negative discriminants D (|D|<=10^6) with h(D)=3, via fundamental fields of class number 1 or 3
L=List();
for(n=3,10^6, D=-n; if(D%4==0||D%4==1, if(qfbclassno(D)==3, listput(L,n))));
print(Vec(L));
\q
