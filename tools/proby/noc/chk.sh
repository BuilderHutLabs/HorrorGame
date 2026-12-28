#!/bin/bash
# składnia wszystkich modułów (node --check na .js przepuszcza błędy w modułach)
D=/home/user/w/tmp/chk; mkdir -p $D
for f in /home/user/noce/src/*.js; do cp $f $D/x.mjs; node --check $D/x.mjs 2>$D/err || { echo "ZLE $(basename $f)"; grep -m3 -v '^$' $D/err | cut -c1-300; }; done; echo skladnia sprawdzona
