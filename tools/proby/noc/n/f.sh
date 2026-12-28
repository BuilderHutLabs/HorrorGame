#!/bin/bash
# f.sh port m|d ch lat json skrypt  — jedna próba nocy
F=$(python3 -c 'import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))' "$5")
cd /home/user/w && DIR=/home/user/noce timeout ${T:-110} node gt.js $1 $2 "#ch=$3&lat=$4&f=$F" $6 2>&1 | grep -v "KHR_parallel" | cut -c1-1500 | tail -${N:-24}
