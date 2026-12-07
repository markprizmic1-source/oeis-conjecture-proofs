# Centrally symmetric diagonal Latin squares: none for n == 2 (mod 4).
# Check the counting lemma on random examples of order 4 and 8, and exhaustively confirm n=6 count 0 is consistent
# (exhaustive search for n = 6 with symmetry constraints).
import itertools
def is_csdls(L):
    n=len(L)
    if any(len(set(r))!=n for r in L) or any(len(set(L[i][j] for i in range(n)))!=n for j in range(n)): return False
    if len(set(L[i][i] for i in range(n)))!=n or len(set(L[i][n-1-i] for i in range(n)))!=n: return False
    sig={}
    for i in range(n):
        for j in range(n):
            a,b=L[i][j],L[n-1-i][n-1-j]
            if sig.setdefault(a,b)!=b: return False
    return True
def search(n, limit=None):
    # backtracking over cells in pairs (i,j)/(n-1-i,n-1-j) with a fixed-point-free involution sigma(x)=n-1-x
    # (any CSDLS of even order can be relabelled so that sigma is this involution)
    L=[[None]*n for _ in range(n)]; cells=[(i,j) for i in range(n) for j in range(n) if (i,j)<(n-1-i,n-1-j)]
    cnt=0
    def ok(i,j,v):
        if v in L[i] or any(L[r][j]==v for r in range(n)): return False
        if i==j and any(L[k][k]==v for k in range(n)): return False
        if i+j==n-1 and any(L[k][n-1-k]==v for k in range(n)): return False
        return True
    def rec(t):
        nonlocal cnt
        if t==len(cells): cnt+=1; return limit is not None and cnt>=limit
        i,j=cells[t]; I,J=n-1-i,n-1-j
        for v in range(n):
            w=n-1-v
            if not ok(i,j,v): continue
            L[i][j]=v
            if ok(I,J,w):
                L[I][J]=w
                if rec(t+1): return True
                L[I][J]=None
            L[i][j]=None
        return False
    rec(0); return cnt
print("order 4 found:",search(4,limit=1)>0, " order 8 found:",search(8,limit=1)>0, " order 6 count:",search(6))
