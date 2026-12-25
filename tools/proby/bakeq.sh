#!/bin/bash
# bakeq.sh <jakość> <strefy...>  szybkie próbne wypieki po kolei (zapis mats.json jest wspólny)
q=$1;shift
cd /home/user/ostatki/tools
for z in "$@"; do
 t0=$(date +%s);case $z in mir|ora) c="z_east.py $z $q";; por|cha|cry) c="z_west.py $z $q";; *) c="z_$z.py $q";; esac
 OMP_NUM_THREADS=4 /home/user/w/bl/bin/python $c > /home/user/w/log/q_$z.log 2>&1;r=$?
 echo "$z kod=$r $(( $(date +%s)-t0 ))s $(grep -m1 tris /home/user/w/log/q_$z.log)"; [ $r -ne 0 ] && tail -4 /home/user/w/log/q_$z.log
done
true
