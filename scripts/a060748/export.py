import sel3, itertools
T=[[0]*9 for _ in range(9)]
with open("tables.h","w") as f:
    f.write("static const signed char DLOG[81][3]={")
    for x in range(9):
        for y in range(9):
            v=sel3.table.get((x,y),(-1,-1,-1)); f.write("{%d,%d,%d},"%v)
    f.write("};\n")
    f.write("static const signed char FUN[81][2][4]={")
    for mc in itertools.product(range(3),repeat=4):
        try:
            L=sel3.local_lambda_subgroup(mc)
            ann=[fn for fn in itertools.product(range(3),repeat=4) if any(fn) and all(sum(fn[i]*l[i] for i in range(4))%3==0 for l in L)]
            f1=ann[0]; f2=next(g for g in ann if sel3.rank3([f1,g])==2)
        except AssertionError:
            f1=f2=(9,9,9,9)
        f.write("{{%d,%d,%d,%d},{%d,%d,%d,%d}},"%(f1+f2))
    f.write("};\n")
    c3=sel3.lamclass((3,0)); cw=sel3.lamclass((0,1)); cl=sel3.lamclass(sel3.LAM)
    f.write("static const signed char C3[4]={%d,%d,%d,%d},CW[4]={%d,%d,%d,%d},CL[4]={%d,%d,%d,%d};\n"%(c3+cw+cl))
