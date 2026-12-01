from fractions import Fraction as F
def P(s):  # "10n,n/2 | 5n,7n/2,2n"
    def c(t):
        t=t.strip(); a,_,d=t.partition('/'); a=a.replace('n','') or '1'
        return F(int(a),int(d) if d else 1)
    top,bot=s.split('|'); return [c(t) for t in top.split(',')],[c(t) for t in bot.split(',')]
FAM = {
 'A061164 a(n/2)':'10n,n/2|5n,7n/2,2n',
 'A295433 a(n/2) (=A347856)':'6n,n/2|4n,3n/2,n',
 'A295437 a(n/2)':'9n,n/2|9n/2,3n,2n',
 'A295437 a(n/3)':'6n,n/3|3n,2n,4n/3',
 'A295445 a(n/3) (=A364175, Radcliffe)':'6n,2n/3|3n,2n,5n/3',
 'A295454 a(n/2)':'15n,9n/2,5n/2|9n,15n/2,5n,n/2',
 'A295456 a(n/2)':'15n,5n/2,2n|15n/2,6n,5n,n',
 'A295456 a(n/3)':'10n,5n/3,4n/3|5n,4n,10n/3,2n/3',
 'A295458 a(n/2)':'15n,5n/2,2n|15n/2,5n,4n,3n',
 'A295458 a(n/3)':'10n,5n/3,4n/3|5n,10n/3,8n/3,2n',
 'A295460 a(n/2)':'15n,3n/2,n|15n/2,5n,3n,2n',
 'A295460 a(n/4)':'15n/2,3n/4,n/2|15n/4,5n/2,3n/2,n',
 'A295464 a(n/2)':'15n,5n/2,3n/2|15n/2,5n,7n/2,3n',
 'A295465 a(n/2)':'15n,5n/2,3n/2|15n/2,6n,5n,n/2',
 'A295468 a(n/2)':'15n,5n/2,3n/2,n|15n/2,5n,4n,3n,n/2',
 'A295470 a(n/2)':'10n,3n,n/2|6n,5n,3n/2,n',
 'A295471 a(n/2)':'10n,n/2|5n,4n,3n/2',
 'A295475 a(n/2)':'10n,3n/2|5n,9n/2,2n',
 'A295477 a(n/2)':'12n,n/2|6n,4n,5n/2',
 'A295477 a(n/4)':'6n,n/4|3n,2n,5n/4',
 'A295479 a(n/2)':'12n,2n,n/2|6n,4n,7n/2,n',
 'A295481 a(n/2)':'12n,2n,3n/2|6n,9n/2,4n,n',
 'A347855':'4n,n/3|2n,n,4n/3',
 'A347857':'6n,3n/2|3n,2n,5n/2',
}
FAM={k:P(v) for k,v in FAM.items()}
for k,(t,b) in FAM.items(): assert sum(t)==sum(b),k
