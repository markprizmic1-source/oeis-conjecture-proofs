from fractions import Fraction as F
def interval(dig):
    # set of x with CF starting with dig (x irrational): between [dig] and [dig..,+1 ... ] endpoints
    def val(d):
        x=F(d[-1])
        for a in reversed(d[:-1]): x=a+1/x
        return x
    e1=val(dig); d2=dig[:-1]+[dig[-1]+1]; e2=val(d2)
    return (min(e1,e2),max(e1,e2))
def ok(dig):
    lo,hi=interval(dig); L,H=interval([6*a for a in dig])
    return max(4*lo,L)<min(4*hi,H)
def a(n):
    v=((n+1)&-(n+1)).bit_length()-1
    return 5*24**(v-2) if v>=2 else 1
# at each depth, given the true prefix, list all digits d<=B (and test a huge one) that keep consistency
for k in range(1,20):
    pre=[a(n) for n in range(k)]
    good=[d for d in range(1,3000) if ok(pre+[d])]
    big=ok(pre+[10**12])
    print(k,'true',a(k),'consistent digits<3000:',good[:10],'huge ok:',big)
