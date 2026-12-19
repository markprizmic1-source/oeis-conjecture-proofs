// independent exhaustive search: does an N-set {0..L}, with 0 and L in it, have >=K distinct differences?
#include <bits/stdc++.h>
using namespace std; typedef unsigned __int128 B; typedef long long ll;
int N,K,L,H0; const int F=3; double fr[F]={4.62,4.92,4.3}; double w[F][200],cs[F][200],top[F][200][40]; ll nodes=0; bool found=false; int mk[40];
struct Bs{uint64_t a[3];}; 
static inline bool has(const Bs&b,int i){return b.a[i>>6]>>(i&63)&1;} static inline void st(Bs&b,int i){b.a[i>>6]|=1ull<<(i&63);}
struct S{Bs U; int s,h,n; double A[F],Z[F]; bool sym;};
// A = budget for future repeat weight before |Z|^2/2 and before adding future holes' weight
static bool add(S&o,int x){ for(int i=0;i<o.n;i++){int d=abs(x-mk[i]); if(has(o.U,d)){ if(--o.s<0)return false; for(int f=0;f<F;f++)o.A[f]-=w[f][d];} else st(o.U,d);} mk[o.n++]=x; for(int f=0;f<F;f++)o.Z[f]+=cs[f][x]; return true;}
void rec(const S&o,int t){ nodes++; if(found)return; int d=L-t,q=N-o.n; 
 if(q==0){ int c=0; for(int i=1;i<=L;i++)c+=has(o.U,i); if(c>=K){found=true; for(int i=0;i<N;i++)printf("%d ",mk[i]); puts("FOUND");} return;}
 int r=d-t+1; if(r<q)return;
 double R[F]; for(int f=0;f<F;f++){ double lo=o.Z[f],hi=o.Z[f]; // cos(theta(x-L/2)) increases to centre (theta*L/2<pi)
   for(int i=0;i<q;i++){ lo+=cs[f][(i&1)?d-i/2:t+i/2]; int c=(t+d)/2; hi+=cs[f][(i&1)?c+(i+1)/2:c-i/2]; }
   double g=lo>0?lo:(hi<0?-hi:0); R[f]=o.A[f]+top[f][d][min(o.h,d)]-g*g/2; if(R[f]<-1e-7)return;}
 static thread_local int dummy; int cnt[160],nc=0; double cw[F][160]; 
 for(int x=t;x<=d;x++){ int c=0; double v[F]={0,0,0}; for(int i=0;i<o.n;i++){int e=abs(x-mk[i]); if(has(o.U,e)){c++; for(int f=0;f<F;f++)v[f]+=w[f][e];}} 
   if(c>o.s)continue; bool bad=false; for(int f=0;f<F;f++)if(v[f]>R[f]+1e-7)bad=true; if(bad)continue; cnt[nc]=c; for(int f=0;f<F;f++)cw[f][nc]=v[f]; nc++; }
 if(nc<q)return; nth_element(cnt,cnt+q-1,cnt+nc); int sm=0; for(int i=0;i<q;i++)sm+=cnt[i]; if(sm>o.s)return;
 for(int f=0;f<F;f++){ nth_element(cw[f],cw[f]+q-1,cw[f]+nc); double m=0; for(int i=0;i<q;i++)m+=cw[f][i]; if(m>R[f]+1e-7)return; }
 if(t==d){ S a=o; if(add(a,t))rec(a,t+1); return;} // q==1 here
 {S a=o; a.sym=false; if(add(a,d))rec(a,t+1);}
 if(!o.sym){S a=o; if(add(a,t))rec(a,t+1);}
 if(q>=2){S a=o; if(add(a,d)&&add(a,t))rec(a,t+1);}
 {S a=o; if(!has(a.U,d)){ if(--a.h<0)return; for(int f=0;f<F;f++)a.A[f]+=w[f][d]; } rec(a,t+1);}
}
int main(int c,char**v){N=atoi(v[1]);K=atoi(v[2]);L=atoi(v[3]);H0=L-K; if(H0<0){puts("trivial");return 0;}
 S o; memset(&o,0,sizeof o); o.sym=true;o.h=H0;o.s=N*(N-1)/2-K;
 for(int f=0;f<F;f++){double th=fr[f]/L; double W=0; for(int j=0;j<200;j++){w[f][j]=1-cos(th*j);cs[f][j]=cos(th*(j-L/2.0)); if(j>=1&&j<=L)W+=w[f][j];}
  for(int d=0;d<=L;d++){vector<double>z(w[f]+1,w[f]+1+d);sort(z.rbegin(),z.rend());top[f][d][0]=0;for(int h=1;h<40;h++)top[f][d][h]=top[f][d][h-1]+(h<=d?z[h-1]:0);}
  o.A[f]=N*N/2.0-W;}
 mk[0]=0;o.n=1;for(int f=0;f<F;f++)o.Z[f]=cs[f][0]; if(!add(o,L))return 1; rec(o,1);
 printf("N=%d K=%d L=%d %s nodes=%lld\n",N,K,L,found?"FOUND":"EXCLUDED",nodes);}
