#!/bin/bash
cd /home/user/w; : > log/lapy.txt
r(){ LAP=1 timeout 600 node g.js $1 m "$2" $3 > log/lap_$4.txt 2>&1; echo "$4 $? zle:$(grep -c '^!! punkt' log/lap_$4.txt) ok:$(grep -c '^ok punkt' log/lap_$4.txt)" >> log/lapy.txt; }
(r 8171 '#ch=4' c4.js c4; r 8171 '#ch=5' c5.js c5; r 8171 '#ch=6&b=1' c6b.js c6b) & (r 8172 '#ch=3' c3.js c3; r 8172 '#ch=5&b=2' c5c.js c5c; r 8172 '#ch=6&b=2' c6d.js c6d; r 8172 '#ch=2' c2.js c2) & wait; echo koniec >> log/lapy.txt
