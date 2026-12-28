#!/bin/bash
# par.sh poziom miejsca… : kilka prób pościgu naraz
L=$1;shift;P=${PORT:-8421};for m in "$@";do P=$((P+1));(PRE=ch$m MIEJSCE=$m T=${T:-80} N=30 n/f.sh $P ${W:-d} 2 $L '{"list":1,"lampa":1,"bal1":1,"tab":1,"prac":1,"rura":1,"kol":1,"lal":1,"lal2":1,"kb":1,"zeg":1,"dr":{"tow":1,"lib":1,"nurs":1}}' ${S:-n/n61.js} > log/ch_$m$L.txt 2>&1)& done;wait;for m in "$@";do cat log/ch_$m$L.txt;done
