// #C(F_p) for Stoll's model of X0dyn(6):
//   G(u,w) = w^2(w+1)u^3 - (5w^2+w+1)u^2 - w(w^2-2w-7)u + (w+1)(w-3) = 0  in P1 x P1.
// For each w in P1(F_p), count the distinct roots in P1(F_p) of the binary cubic G(.,w).
// Usage: ./count_fp M  > N1.txt   (prints "p #C(F_p)" for primes 3 <= p <= M)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64;
static u64 P;
static u64 pw(u64 b,u64 e){u64 r=1;b%=P;while(e){if(e&1)r=r*b%P;b=b*b%P;e>>=1;}return r;}
static u64 inv(u64 a){return pw(a,P-2);}
static int deg(u64*f,int n){while(n>=0&&f[n]==0)n--;return n;}
static void mulmod(u64*r,const u64*x,const u64*y,u64 b2,u64 b1,u64 b0){
  u64 t[5]={0};for(int i=0;i<3;i++)for(int j=0;j<3;j++)t[i+j]=(t[i+j]+x[i]*y[j])%P;
  for(int d=4;d>=3;d--){u64 c=t[d];if(!c)continue;t[d]=0;t[d-1]=(t[d-1]+P*P-c*b2)%P;t[d-2]=(t[d-2]+P*P-c*b1)%P;t[d-3]=(t[d-3]+P*P-c*b0)%P;}
  r[0]=t[0];r[1]=t[1];r[2]=t[2];}
// number of distinct roots in F_p of the monic cubic x^3+b2x^2+b1x+b0 = deg gcd(f, x^p - x)
static int cubic_roots(u64 b2,u64 b1,u64 b0){
  u64 r[3]={1,0,0},s[3]={0,1,0};u64 e=P;
  while(e){if(e&1)mulmod(r,r,s,b2,b1,b0);mulmod(s,s,s,b2,b1,b0);e>>=1;}
  u64 A[4]={b0,b1,b2,1},B[4]={r[0],(r[1]+P-1)%P,r[2],0};
  int da=3,db=deg(B,2); if(db<0)return 3;
  while(db>=0){u64 iv=inv(B[db]);
    while(da>=db){u64 c=A[da]*iv%P;for(int i=0;i<=db;i++)A[da-db+i]=(A[da-db+i]+P*P-c*B[i])%P;da=deg(A,da-1);if(da<0)break;}
    for(int i=0;i<4;i++){u64 t=A[i];A[i]=B[i];B[i]=t;} int t=da;da=db;db=t;}
  return da;}
static long count(u64 p){
  P=p; long N=3;                       // w = infinity: u^3 - u, three roots for odd p
  for(u64 w=0;w<p;w++){
    u64 w2=w*w%p,w3=w2*w%p;
    u64 a3=(w3+w2)%p, a2=(3*p*p-5*w2-w-1)%p, a1=(3*p*p-w3+2*w2+7*w)%p, a0=(w2+6*p-2*w-3)%p;
    if(a3){u64 iv=inv(a3);N+=cubic_roots(a2*iv%p,a1*iv%p,a0*iv%p);}
    else{N+=1;                         // u = infinity
      if(a2){u64 d=(a1*a1%p+4*p*p-4*a2%p*a0%p)%p; if(d==0)N+=1; else if(pw(d,(p-1)/2)==1)N+=2;}
      else if(a1)N+=1;}}
  return N;}
int main(int argc,char**argv){
  long M=atol(argv[1]); char*s=calloc(M+1,1);
  for(long i=2;i*i<=M;i++)if(!s[i])for(long j=i*i;j<=M;j+=i)s[j]=1;
  for(long p=3;p<=M;p++)if(!s[p])printf("%ld %ld\n",p,count(p));
  return 0;}
