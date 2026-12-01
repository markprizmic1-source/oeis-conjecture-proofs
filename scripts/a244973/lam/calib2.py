import sys
exec(open('calib.py').read().split("p=int(sys.argv[1])")[0])
for p in [13,17,19,23,29,31]:
    K=4; t=2
    pr=pred(p,K)
    l1=run(p,t,1,K)
    print(p,'(5/p)=',legendre_symbol(5,p),'pred',pr,'Lambda1(t=2)',l1,'match mod p^%d:'%K,(pr[0]-l1)%p**K==0, 'match mod p^3',(pr[0]-l1)%p**3==0)
