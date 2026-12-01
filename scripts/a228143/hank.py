# Hankel determinants of Apery numbers; exact via fraction-free Bareiss.
from math import comb
from fractions import Fraction
import sys
def A(n): return sum(comb(n,k)**2*comb(n+k,k)**2 for k in range(n+1))   # A005259
def B(n): return sum(comb(n,k)**2*comb(n+k,k) for k in range(n+1))      # A005258
def bareiss(M):
    M=[r[:] for r in M]; n=len(M); prev=1; sign=1
    for k in range(n-1):
        if M[k][k]==0:
            for i in range(k+1,n):
                if M[i][k]!=0: M[k],M[i]=M[i],M[k]; sign=-sign; break
            else: return 0
        for i in range(k+1,n):
            for j in range(k+1,n):
                M[i][j]=(M[i][j]*M[k][k]-M[i][k]*M[k][j])//prev
        prev=M[k][k]
    return sign*M[n-1][n-1]
def hankel(f,n,s=0): return bareiss([[f(i+j+s) for j in range(n+1)] for i in range(n+1)])
if __name__=='__main__':
    N=int(sys.argv[1])
    for n in range(N):
        a=hankel(A,n); b=hankel(B,n); b1=hankel(B,n,1); a1=hankel(A,n,1)
        print(n, a>0, a%24**n==0, b>0, b%10**n==0, 'shift1 A>0',a1>0,'shift1 B>0',b1>0)
