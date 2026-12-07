# A337442: number of cycles of the LFSR state map for feedback polynomial 1 + sum bits(n) x^i.
# Claim: a(n) even for n >= 3.  Proof: cycles(pi) == |X| + [pi odd] (mod 2); GL(d,2) perfect for d>=3.
def cycles(n):
    if n==0: return 1
    d=n.bit_length(); taps=[i+1 for i in range(d) if (n>>i)&1]  # coefficient of x^i for i=1..d
    seen=[False]*(1<<d); c=0
    for s in range(1<<d):
        if seen[s]: continue
        c+=1; x=s
        while not seen[x]:
            seen[x]=True
            # state bits s_{t},...,s_{t+d-1}; new bit = sum_{i in taps} s_{t+d-i}
            new=0
            for i in taps: new^=(x>>(i-1))&1
            x=((x<<1)&((1<<d)-1))|new
    return c
data=[1,2,3,2,4,2,2,4,6,2,4,4,2,6,4,4,8,4,2,6,2,4,8,2,4,8,4,2,6,2,2,8,14,2,6,4,8,8,4,6,6,8,12,4,4,2,8,6,2,12]
A=[cycles(n) for n in range(1<<12)]
assert A[:len(data)]==data, (A[:20])
assert all(A[n]%2==0 for n in range(3,1<<12))
print("A337442: matches data; a(n) even for 3 <= n < 4096")
