# Składa odgłosy w jeden plik assets/s/sfx.mp3 ze spisem sfx.json
import json,glob,os,re
W='/home/user/w/snd/';LP=json.load(open(W+'loops.json'));LP.update(oddech=6.,tyka=2.,tyka_w=3.,ptaki=4.,wiatr=8.4,dron=24.,ogien=4.,gwar=16.,nuci=48*60/112,pozytywka=48*60/104)
MUS={'walc','tytul','taniec','groza','final','swit'}
b=b'';J={'_m':{k:v for k,v in LP.items() if k in MUS}}
for q in sorted(glob.glob(W+'*.mp3')):
    k=os.path.basename(q)[:-4]
    if k.startswith('v_') or k in MUS: continue
    d=open(q,'rb').read();J[k]=[len(b),len(d)]+([round(LP[k],5)] if k in LP else []);b+=d
o='/home/user/ostatki/assets/s/sfx';open(o+'.mp3','wb').write(b);open(o+'.json','w').write(json.dumps(J,separators=(',',':'),ensure_ascii=False)+'\n');print(len(J)-1,'dźwięków',len(b)>>10,'kB')
