#!/bin/bash
# wszystkie boty po dwa naraz; wynik w log/bot_*.txt
cd /home/user/w
run(){ # port urządzenie hash bot limit
 local n=$(basename $4 .js)$6; timeout $5 node g.js $1 $2 "$3" $4 > log/bot_$n.txt 2>&1; echo "$n $?" >> log/boty.txt; }
A(){ run 8161 m '#ch=0' intro.js 280; run 8161 m '#ch=1' c1.js 290; run 8161 m '#ch=2' c2h.js 290; run 8161 m '#ch=3' c3b.js 290; run 8161 m '#ch=3' caught.js 290; run 8161 m '#ch=4' c4b.js 290; run 8161 m '#ch=4' c4z.js 290; run 8161 m '#ch=5' c5b.js 290; run 8161 m '#ch=5&b=2' c5e.js 290; run 8161 m '#ch=6' c6a.js 290; run 8161 m '#ch=6&b=2' c6c.js 290; run 8161 m '#ch=6&b=2' c6e.js 290; run 8161 m '#ch=6&b=2&tata' c6c.js 290 _tata; run 8161 m '' start.js 200; }
B(){ run 8151 m '#ch=0' c0.js 290; run 8151 m '#ch=2' c2.js 290; run 8151 m '#ch=3' c3.js 290; run 8151 m '#ch=3' c3n.js 290; run 8151 m '#ch=4' c4.js 290; run 8151 m '#ch=4' c4c.js 290; run 8151 m '#ch=4' save.js 290; run 8151 m '#ch=5' c5.js 290; run 8151 m '#ch=5&b=2' c5c.js 290; run 8151 m '#ch=5&b=2' c5g.js 290; run 8151 m '#ch=6&b=1' c6b.js 290; run 8151 m '#ch=6&b=2' c6d.js 290; run 8151 m '#ch=6&b=2' c6f.js 290; run 8151 m '' touch.js 200; run 8151 d '#noetc&ch=1' noetc.js 290; }
: > log/boty.txt; A & B & wait; echo koniec >> log/boty.txt
