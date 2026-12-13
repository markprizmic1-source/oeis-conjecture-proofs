\\ Coset-covering certificates and exact m(xi) at rational points, real cyclic quartic fields (PARI/GP >= 2.11).
\\ For a denominator beta (an integral ideal I = (beta), h = 1): a unit-coset of (O/I)^* containing no
\\ generator of an ideal of norm < N(I) gives xi = alpha/beta with m(xi) >= 1, so K is not norm-Euclidean.
\\ minlb(bnf,B) returns the largest exact m(xi) over all xi with denominator norm <= B (a lower bound for M(K)).
\\ Results 13 Dec 2026: 16 -> 1/4, 17 -> 1/4, 41 -> 31/41, 73 -> 36/73, 89 -> 50/89, 113 -> 98/113 (B = 1500);
\\ covtest finds nothing up to B = 4000 for these six and finds beta = (prime over p) for p = 97,137,193,233.

quartfield(f)=my(G=znstar(f,1),r=0);foreach(subgrouplist(G,[4]),H,my(P=polredabs(galoissubcyclo(G,H)));if(polsturm(P)==4&&polgalois(P)[1..3]==[4,-1,1],r=P));r;

minlb(bnf,B)={
  my(nf=bnf.nf, L=ideallist(nf,B), gens=List(), U=concat([bnf.tu[2]],bnf.fu), best=[0,0,0]);
  for(n=1,B, foreach(L[n],J, listput(gens,[n,J,bnfisprincipal(bnf,J,4)[2]])));
  for(n=2,B, foreach(L[n],I,
     my(bid=idealstar(nf,I,2), cyc=bid.cyc, r=#cyc);
     if(r==0,next);
     my(UL=matconcat(vector(#U,j,ideallog(nf,U[j],bid))));
     my(H=mathnf(matconcat([matdiagonal(cyc), UL])), idx=matdet(H));
     my(S=matsnf(H,1), Uu=S[1], D=vector(r,i,S[3][i,i]), seen=Map(), cnt=0, last=0);
     for(k=1,#gens, my(g=gens[k]); if(g[1]>=n,break);
        if(idealadd(nf,g[2],I)!=1,next);
        my(v=Uu*ideallog(nf,g[3],bid), key=vector(r,i,v[i]%D[i]));
        if(!mapisdefined(seen,key), mapput(seen,key,1); cnt++; last=g[1]; if(cnt==idx,break)));
     if(cnt<idx, return([1,n,"UNCOVERED: not norm-Euclidean"]));
     if(last/n>best[1], best=[last/n, n, bnfisprincipal(bnf,I,4)[2]])));
  best }

\\ example: for(f=1,1,foreach([16,17,41,73,89,113],c, print(c," ",minlb(bnfinit(quartfield(c),1),1500)[1])))
