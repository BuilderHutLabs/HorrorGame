#!/bin/bash
# nagrywa muzykę: muzyka.sh nazwy… (dwie naraz)
cd /home/user/ostatki/tools; printf '%s\n' "$@" | xargs -P 2 -I{} sh -c '/home/user/w/bl/bin/python music.py {} > /home/user/w/log/muz_{}.log 2>&1; echo {} kod $?'
