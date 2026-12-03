# restartable mwrank worker: reads only the rank bounds after the first and second local descents, then stops mwrank.
# usage: mww.py listfile outfile part nparts     output lines: a  bound_after_first_descent  bound_after_second_descent
import sys, subprocess, re, os
lst,out,part,nparts=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
done=set()
if os.path.exists(out): done=set(int(l.split()[0]) for l in open(out))
f=open(out,"a")
for i,l in enumerate(open(lst)):
    a=int(l.split()[0])
    if i%nparts!=part or a in done: continue
    p=subprocess.Popen(["mwrank","-q","-v","1"],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
    p.stdin.write(f"[0,0,0,{a},0]\n"); p.stdin.close()
    b1=b2=-1
    for line in p.stdout:
        m=re.search(r"After first local descent, rank bound = (\d+)",line)
        if m: b1=int(m.group(1))
        m=re.search(r"After second local descent, rank bound = (\d+)",line)
        if m: b2=int(m.group(1)); break
    p.kill(); p.wait()
    f.write(f"{a} {b1} {b2}\n"); f.flush()
