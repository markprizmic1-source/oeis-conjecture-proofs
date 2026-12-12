import subprocess, re, sys, os
repo='/home/claude/oaimath'
targets=sys.argv[1:]
def path(mod): return 'lean/'+mod.replace('.','/')+'.lean'
have=set(); todo=set(targets); ext=set()
subprocess.run(['git','-C',repo,'sparse-checkout','init','--no-cone'],check=True,capture_output=True)
while todo:
    have|=todo
    pats=['/lean/lakefile.lean','/lean/lake-manifest.json','/lean/lean-toolchain']+['/'+path(m) for m in sorted(have)]
    open('/tmp/sp.txt','w').write('\n'.join(pats)+'\n')
    subprocess.run(['git','-C',repo,'sparse-checkout','set','--no-cone','--stdin'],stdin=open('/tmp/sp.txt'),check=True,capture_output=True)
    new=set()
    for m in todo:
        p=os.path.join(repo,path(m))
        if not os.path.exists(p): print('MISSING',m,file=sys.stderr); continue
        for imp in re.findall(r'^\s*(?:public\s+|meta\s+)*import\s+(?:all\s+)?([\w.«»\-]+)',open(p).read(),re.M):
            if imp.startswith('OAI'):
                if imp not in have: new.add(imp)
            else: ext.add(imp.split('.')[0])
    todo=new
    print('closure',len(have),'new',len(todo),file=sys.stderr)
print(len(have)); print('external roots:',sorted(ext))
open('/tmp/closure_mods.txt','w').write('\n'.join(sorted(have)))
