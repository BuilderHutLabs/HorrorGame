#!/bin/bash
# boty z łapaniem w każdym punkcie powrotu: lapy.sh port hash bot [port hash bot ...]  (naraz)
cd /home/user/w
while [ $# -ge 3 ]; do (LAP=1 timeout ${LIM:-280} node g.js $1 m "$2" $3 > log/lap_$(basename $3 .js).txt 2>&1) & shift 3; done; wait
