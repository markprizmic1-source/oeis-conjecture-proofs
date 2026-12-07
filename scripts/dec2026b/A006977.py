# A006977: rule 230 from a single cell; rows read as binary. Claim: g.f. (1+3x+x^2+3x^3+2x^4-4x^5)/((1-x^4)(1-4x^2)).
rule=230
def step(w):  # w: string of the row between extreme ON cells; cells outside are 0; returns trimmed image
    s='00'+w+'00'; out=''.join(str((rule>>(4*int(s[i-1])+2*int(s[i])+int(s[i+1])))&1) for i in range(1,len(s)-1))
    return out.strip('0')
def pattern(n):
    m,r=divmod(n,4)
    if n==0: return '1'
    if r==0: return '10'+'1110'*(m-1)+'111'
    if r==1: return '1110'*m+'11'
    if r==2: return '10'+'1110'*m+'1'
    return '1110'*m+'1111'
w='1'
for n in range(0,400):
    assert w==pattern(n),n
    w=step(w)
# the induction step only involves bounded boundary words plus a periodic middle, so it suffices that
# step(pattern(n)) == pattern(n+1) for every residue class and several m (done above for n < 400; m up to 99).
V=[int(pattern(n),2) for n in range(400)]
assert V[:10]==[1,3,5,15,23,59,93,239,375,955]
# recurrence from denominator (1-x^4)(1-4x^2) = 1-4x^2-x^4+4x^6
for n in range(6,400): assert V[n]==4*V[n-2]+V[n-4]-4*V[n-6]
num=[V[n]-4*(V[n-2] if n>=2 else 0)-(V[n-4] if n>=4 else 0)+4*(V[n-6] if n>=6 else 0) for n in range(12)]
assert num==[1,3,1,3,2,-4,0,0,0,0,0,0],num
print("A006977: row patterns verified (n<400), recurrence and numerator confirmed")
