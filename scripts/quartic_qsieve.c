// Structured witness sieve for the real cyclic quartic field of prime conductor p = 1 mod 8.
// Witness: n = qa*u with qa || n, p-n = qb*v with qb || (p-n), n a quartic residue mod p,
// where qa, qb are distinct primes that are not quartic residues mod p. Such n proves
// the field is not norm-Euclidean. Primes with no witness found are printed as EXCEPTION.
// Build: gcc -O3 -march=native -o qsieve quartic_qsieve.c -lm ; run: ./qsieve LO HI
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
static u64 mulm(u64 a,u64 b,u64 m){return (u64)((u128)a*b%m);}
static u64 powm(u64 a,u64 e,u64 m){u64 r=1;a%=m;while(e){if(e&1)r=mulm(r,a,m);a=mulm(a,a,m);e>>=1;}return r;}
static u64 inv(u64 a,u64 m){long long t=0,nt=1,r=m,nr=a%m;while(nr){long long q=r/nr,x;x=t-q*nt;t=nt;nt=x;x=r-q*nr;r=nr;nr=x;}return t<0?t+m:t;}
int SP[2000],nsp=0;
static int try_pair(u64 p,u64 e,u64 qa,u64 qb,int lim){
  u64 u0=mulm(p%qb,inv(qa%qb,qb),qb); if(u0==0)u0=qb;
  for(int k=0;k<lim;k++){u64 u=u0+(u64)k*qb; if(qa*u>=p)return 0;
    if(u%qa==0)continue; u64 n=qa*u; u64 v=(p-n)/qb; if(v%qb==0)continue;
    if(powm(n,e,p)==1)return 1;}
  return 0;}
int main(int argc,char**argv){
  u64 lo=strtoull(argv[1],0,10),hi=strtoull(argv[2],0,10);
  for(int i=2;nsp<2000;i++){int pr=1;for(int j=2;j*j<=i;j++)if(i%j==0){pr=0;break;}if(pr)SP[nsp++]=i;}
  u64 r=(u64)sqrtl((long double)hi)+2; char*bs=calloc(r+1,1); u64*bp=malloc(sizeof(u64)*(r/2+10)); int nb=0;
  for(u64 i=2;i<=r;i++)if(!bs[i]){bp[nb++]=i;for(u64 j=i*i;j<=r;j+=i)bs[j]=1;}
  const u64 SEG=1<<24; char*seg=malloc(SEG); u64 cnt=0,exc=0;
  for(u64 s=lo;s<=hi;s+=SEG){u64 t=s+SEG-1;if(t>hi)t=hi;memset(seg,0,t-s+1);
    for(int i=0;i<nb;i++){u64 q=bp[i];if(q*q>t)break;u64 st=(s+q-1)/q*q;if(st<q*q)st=q*q;for(u64 j=st;j<=t;j+=q)seg[j-s]=1;}
    for(u64 p=s+((9-(s%8))%8);p<=t;p+=8){ if(p<17||seg[p-s])continue; cnt++;
      u64 e=(p-1)/4; int nq[8],k=0;
      for(int i=0;i<nsp&&k<8;i++){if((u64)SP[i]>=p)break; if(powm(SP[i],e,p)!=1)nq[k++]=SP[i];}
      int found=0;
      for(int a=0;a<k&&!found;a++)for(int b=0;b<k&&!found;b++)if(a!=b)found=try_pair(p,e,nq[a],nq[b],4000);
      if(!found){exc++;printf("EXCEPTION %llu",p);for(int i=0;i<k;i++)printf(" %d",nq[i]);printf("\n");}
    }}
  printf("DONE range [%llu,%llu] primes=%llu exceptions=%llu\n",lo,hi,cnt,exc);return 0;}
