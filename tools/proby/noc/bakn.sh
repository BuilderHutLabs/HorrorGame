#!/bin/bash
# bakn.sh <jakość> <wątki> strefy...  (nowa gra: /home/user/noce)
q=$1; t=$2; shift 2
cd /home/user/noce/tools
for z in "$@"; do
 case $z in
  mir|ora) c="z_east.py $z $q";;
  por|cha|cry) c="z_west.py $z $q";;
  *) c="z_$z.py $q";;
 esac
 s=$(date +%s)
 OMP_NUM_THREADS=$t /home/user/w/bl/bin/python $c > /home/user/w/log/n_$z.log 2>&1; r=$?
 echo "$z q=$q kod=$r $(( $(date +%s)-s ))s"
done
