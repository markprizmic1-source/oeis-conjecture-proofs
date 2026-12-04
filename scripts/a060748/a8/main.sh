#!/bin/bash
# A060748 a(8): Selmer filter over 3..N, then GRH-conditional 2-descent on the leftovers.
cd /root/a8 || exit 1
S=/srv/www/status
mkdir -p out done out2 done2 $S; : > /srv/www/index.html
export N=1683200989469
read A B < part.txt
mine(){ for k in $(seq 1683 -1 0); do r=$((k%44)); [ $r -ge $A ] && [ $r -le $B ] && echo $k; done; }
TOTAL=$(mine | wc -l)
[ -x ./sel8 ] || gcc -O2 -fopenmp -o sel8 sel8.c || { echo "BUILD FAILED" > $S/status.txt; }
pgrep -f "http.server 8000" >/dev/null || (cd /srv/www && nohup python3 -m http.server 8000 >/dev/null 2>&1 &)
START=$(cat start.txt 2>/dev/null || date +%s | tee start.txt)
status(){ while true; do
  d=$(ls done | wc -l); s=$(cat out/*.txt 2>/dev/null | wc -l); d2=$(cat out2/*.txt 2>/dev/null | wc -l)
  { echo "A060748 a(8) run   $(date -u)"; echo "cores $(nproc)   hours elapsed $(( ($(date +%s)-START)/3600 ))"
    echo "stage 1 filter: chunks done $d / $TOTAL  (part $A-$B of 44, $(hostname))   leftovers so far $s"
    echo "stage 2 (2-descent, GRH): curves done $d2"
    [ -f ALLDONE ] && echo "FINISHED - server can be deleted"; uptime; } > $S/status.txt
  cat out/*.txt 2>/dev/null | sort -n > $S/leftovers.txt; cat out2/*.txt 2>/dev/null | sort -n > $S/stage2.txt
  cat out/*.hist 2>/dev/null | awk '/^D=/{c[$1]+=$2} END{for(k in c) print k, c[k]}' | sort > $S/hist.txt
  sleep 120; done; }
status &
one(){ k=$1; lo=$((k*1000000000)); hi=$((lo+999999999)); [ $lo -lt 3 ] && lo=3; [ $hi -gt $N ] && hi=$N
  OMP_NUM_THREADS=1 ./sel8 $lo $hi 9 > out/$k.tmp 2> out/$k.hist && mv out/$k.tmp out/$k.txt && touch done/$k; }
export -f one
mine | while read k; do [ -f done/$k ] || echo $k; done | xargs -P $(nproc) -I{} bash -c 'one {}'
[ $(ls done | wc -l) -eq $TOTAL ] || { echo "stage 1 incomplete"; exit 1; }
cat out/*.txt | awk '{print $1}' | sort -n > surv9.txt
split -n l/$(nproc) -d surv9.txt part_
two(){ p=$1; [ -f done2/$p ] && return; echo "L=readvec(\"$p\"); for(i=1,#L, my(m=L[i],r); iferr(r=ellrank(ellinit([0,0,0,0,-432*m^2])); print(m,\" \",r[1],\" \",r[2]), e, print(m,\" ERR\")))" | gp -q --default parisizemax=3000000000 > out2/$p.txt 2>out2/$p.err && touch done2/$p; }
export -f two
ls part_* | xargs -P $(nproc) -I{} bash -c 'two {}'
touch ALLDONE; sleep 300
wait
