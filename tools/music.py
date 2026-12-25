# Muzyka "Ostatków": walc w d-moll i jego odmiany. Partytura w kodzie, instrumenty z próbek CC0.
from snd import *
A_="A4:2 D5 | F5:2 E5 | D5 A#4 G4 | C#5:3 | A4:2 E5 | G5:2 F5 | E5 D5 C#5 | D5:3 | A4:2 D5 | F5:2 A5 | A#5:1.5 A5:.5 G5 | F5:2 D5 | G5 F5 E5 | F5 E5 D5 | E5 C#5 A4 | D5:3"
A_c=['Dm','Dm','Gm','A7','A7','A7','A7','Dm','Dm','Dm','Gm','Dm','Edim','Dm','A7','Dm']
B_="C5 F5 A5 | A5:2 G5 | G5 E5 C5 | F5:3 | D5 G5 A#5 | A#5:2 A5 | G5 A5:.5 G5:.5 E5 | A5:3 | C5 F5 A5 | C6:2 A5 | A#5 G5 D5 | F5:2 E5 | D5 E5 F5 | G5 E5 C#5 | E5:2 A4 | A4:3"
B_c=['F','F','C7','F','Gm','Gm','C7','F','F','F','Bb','Dm','Gm','A7','A7','A7']
C_="D6 C#6 D6 | F6:2 D6 | C6 A5 F5 | A5:3 | A#5 A5 A#5 | D6:2 A#5 | A5 G5 E5 | G5:3 | F5 E5 F5 | A5:2 F5 | E5 D5 C5 | A#4:3 | G4 A#4 D5 | C#5 E5 G5 | F5 E5 C#5 | D5:3"
C_c=['Dm','Dm','F','F','Gm','Gm','A7','A7','Dm','Dm','Bb','Bb','Gm','A7','A7','Dm']
CH={'Dm':('D',('A3','D4','F4')),'Gm':('G',('A#3','D4','G4')),'A7':('A',('A3','C#4','G4')),'F':('F',('A3','C4','F4')),'C7':('C',('A#3','C4','E4')),'Bb':('A#',('A#3','D4','F4')),'Edim':('E',('A#3','C#4','G4')),'D':('D',('A3','D4','F#4')),'G':('G',('B3','D4','G4')),'A':('A',('A3','C#4','E4')),'Em':('E',('B3','E4','G4')),'Bm':('B',('B3','D4','F#4'))}
_I={}
def I(n):
    if n in _I: return _I[n]
    S=VS+'Strings/';Wd=VS+'Woodwinds/';Br=VS+'Brass/';Id=VC+'Idiophones/Struck Idiophones/'
    P={'vln':(S+'Violin Section/susVib/*.wav',.95,-.30),'vlnT':(S+'Violin Section/Trem/*.wav',.9,-.25),'vlnP':(S+'Violin Section/Pizz/*.wav',1.,-.3),'vlnS':(S+'Violin Section/Spic/*.wav',.9,-.3),'vla':(S+'Viola Section/susvib/*.wav',.8,.12),'vlaP':(S+'Viola Section/pizz/*.wav',1.,.15),'vlaS':(S+'Viola Section/spic/*.wav',.9,.15),'vlaT':(S+'Viola Section/trem/*.wav',.8,.15),'vc':(S+'Cello Section/susvib/*.wav',.9,.28),'vcP':(S+'Cello Section/pizzT/*.wav',1.,.28),'vcS':(S+'Cello Section/spic/*.wav',1.,.28),'vcT':(S+'Cello Section/trem/*.wav',.9,.28),'cb':(S+'Solo Contrabass/SusVib/*.wav',.9,.32),'cbP':(S+'Solo Contrabass/Pizz/*.wav',1.1,.32),'cbS':(S+'Solo Contrabass/Spic/*.wav',1.1,.32),'cbT':(S+'Solo Contrabass/Trem/*.wav',1.,.3),'vs':(S+'Solo Violin/Arco Vib/*.wav',.9,-.10),'harp':(S+'Harp/*.wav',.9,-.42),'fl':(Wd+'Flute/susvib/*.wav',.7,-.06),'flS':(Wd+'Flute/stac/*.wav',.7,-.06),'cl':(Wd+'Clarinet/susLong/*.wav',.7,.10),'ob':(Wd+'Oboe/Vib/*.wav',.6,.04),'bn':(Wd+'Bassoon/vib/*.wav',.7,.2),'bnS':(Wd+'Bassoon/stac/*.wav',.7,.2),'hn':(Br+'F Horn/sus/*.wav',.6,-.35),'hnS':(Br+'F Horn/stac/*.wav',.7,-.35),'tb':(Br+'Tenor Trombone/sus/*.wav',.6,.4),'tu':(Br+'Tuba/sus/*.wav',.6,.35),'tuS':(Br+'Tuba/stac/*.wav',.7,.35),'gl':(Id+'Glockenspiel/glock_medium*.wav',.5,-.15),'chime':(Id+'Hand Chimes/*.wav',.7,.1),'tub':(Id+'Tubular Bells 1/*.wav',.7,.2),'pno':(VC+'Chordophones/Zithers/Grand Piano, Steinway B/JHPiano_Sus_*.wav',.9,0.),'up':(VC+'Chordophones/Zithers/Upright Piano, Knight/Player_vl*.wav',.9,0.),'glass':(VC+'Idiophones/Friction Idiophones/Wine Glasses/*Main.wav',.5,0.),'psal':(VC+'Chordophones/Zithers/Psaltery, Bowed and Plucked/*Pluck*.wav',.8,.2),'psalB':(VC+'Chordophones/Zithers/Psaltery, Bowed and Plucked/*LongBow*.wav',.7,-.2),'kal':(VC+'Idiophones/Plucked Idiophones/Kalimba, Kenya/*.wav',.9,0.),'org':(VC+'Aerophones/Edge-blown Aerophones/Pipe Organ/Rode_Man3Open*.wav',.5,0.)}
    p,g,pan=P[n];p=p if glob.glob(p) else os.path.dirname(p)+'/**/'+os.path.basename(p);k=glob.glob(p,recursive=True);assert k,(n,p);_I[n]=Inst(p,g=g,pan=pan);return _I[n]
PC=lambda d,p:sorted(glob.glob(d+p))or sorted(glob.glob(d+os.path.dirname(p)+'/**/'+os.path.basename(p),recursive=True))
def hits(B,L,p,g=1.,pan=0.,pr=1.,hp=None):
    X=[pit(ld(q),pr) for q in p]
    for i,(t,v) in enumerate(L): mix(B,X[i%len(X)],t,g*v,pan)
def oom(B,ch,bpm,b0,t0=0.,v=.6,ba=('cbP','vcP'),up_=('vlaP','vlnP'),hn=False,low=0):
    """bas na raz, akord na dwa i trzy"""
    for i,c in enumerate(ch):
        r,tri=CH[c];b=b0+i*3;n=mid(r+'2');n=n if n>=mid('E2') else n+12;fi=mid(CH[c][0]+'2')+7
        lo=n if i%2==0 or low else (n-5 if n-5>=mid('D2') else n+7)
        for q in ba: seq(B,I(q),[(b,1.,lo-(12 if q.startswith('cb') else 0)+(12 if q.startswith('cb') and lo-12<mid('E1') else 0),v)],bpm,t0)
        for q in up_:
            for k,t in enumerate(tri): seq(B,I(q),[(b+1,.8,t,v*.62),(b+2,.8,t,v*.55)],bpm,t0+.004*k,hum=.007,g=.55)
        if hn: seq(B,I('hnS'),[(b+1,.5,t,v*.5) for t in tri[:2]]+[(b+2,.5,t,v*.45) for t in tri[:2]],bpm,t0,g=.35)
def pad(B,ch,bpm,b0,t0,ins,v=.5,oc=0,g=.5,every=1,vo=None):
    i=0
    while i<len(ch):
        j=i+1
        while j<len(ch) and ch[j]==ch[i]: j+=1
        for q in ins:
            for t in CH[ch[i]][1]: seq(B,I(q),[(b0+i*3,(j-i)*3,mid(t)+oc,v)],bpm,t0,lead=.10,rel=.35,hum=.012,at=.09,g=g,leg=.06)
        i=j
def line(B,n,bpm,t0,ins,g=1.,lead=.06,rel=.16,leg=.05,at=.02,off=0.,tr=0):
    for q in ins if isinstance(ins,(list,tuple)) else [ins]: seq(B,I(q),[(b,d,m+tr,v) for b,d,m,v in n],bpm,t0,lead=lead,rel=rel,leg=leg,at=at,off=off,g=g)
def fin(B,L=None,db=-20.,T=2.2,wet=.25,loop=True,hp=34):
    """pogłos, pętla, kompresja i głośność db liczona tak, jak słychać na telefonie"""
    B=rev(flt(B,hp),T,wet,5200)
    if L: B=loopx(B,L,min(4.,len(B)/SR-L)) if loop else B[:int(L*SR)]
    B=B*10**((db-glos(B))/20);B=comp(B,.42,2.6);B=B*10**((db-glos(B))/20);k=float(np.abs(B).max());k9=float(np.quantile(np.abs(B),.999));print('  szczyt przed ogranicznikiem %.2f, 99.9%% %.2f'%(k,k9));return lim(B,.94)
def bars(n,bpm): return n*3*60/bpm
def walc():
    bpm=171;n=64;L=bars(n,bpm);B=sil(L+5);a,_=mel(A_,0,.62);a2,_=mel(A_,48,.72);b,_=mel(B_,96,.72);a3,_=mel(C_,144,.86)
    # A: klarnet i skrzypce solo, B: dęte i dzwonki, C: tutti
    oom(B,A_c,bpm,0,v=.55);line(B,a,bpm,0,'vs',.85);line(B,a,bpm,0,'cl',.40,tr=-12)
    oom(B,A_c,bpm,48,v=.62,hn=True);line(B,a2,bpm,0,'vln',.85);line(B,a2,bpm,0,'vc',.45,tr=-12);pad(B,A_c,bpm,48,0,['vla'],.4,0,.28)
    cm,_=mel("- F6 E6 | D6:2 - | - D6 D6 | E6:2 - | - A5 C#6 | E6:2 - | - G5 A5 | F5 A5 D6 | - F6 E6 | D6:2 - | - G6 F6 | A5:2 - | - A#5 C#6 | A5:2 - | - G5 E5 | D5 A5 D6",48,.5);line(B,cm,bpm,0,'fl',.42)
    oom(B,B_c,bpm,96,v=.6,hn=True);line(B,b,bpm,0,['fl','cl'],.5);line(B,b,bpm,0,'vln',.55,tr=0);seq(B,I('gl'),[(q,d,m+12,.45) for q,d,m,v in b if q%3==0 or d>=2],bpm,g=.22);pad(B,B_c,bpm,96,0,['vla','vc'],.4,-12,.22)
    for i,c in enumerate(B_c):
        t=CH[c][1];ar=[mid(t[0]),mid(t[1]),mid(t[2]),mid(t[0])+12,mid(t[1])+12,mid(t[2])+12];seq(B,I('harp'),[(96+i*3+k*.5,1.5,m,.45) for k,m in enumerate(ar)],bpm,g=.35)
    oom(B,C_c,bpm,144,v=.8,hn=True,ba=('cbP','vcP','tuS'));line(B,a3,bpm,0,['vln'],1.);line(B,a3,bpm,0,'vln',.5,tr=-12);line(B,a3,bpm,0,['fl'],.4);line(B,a3,bpm,0,'ob',.35,tr=-12);pad(B,C_c,bpm,144,0,['hn'],.5,0,.20)
    q=60/bpm;D=PC(VC,'Membranophones/Struck Membranophones/Bass Drum 1/BDrumNew_hit_v[23]*.wav');hits(B,[((48+i*3)*q,.5 if i<32 else .8) for i in range(48)],D,.45,.05)
    T=PC(VS,'Percussion/temp/Triangle3-Hit_v1*.wav') or PC(VC,'Idiophones/Struck Idiophones/Triangles/*v1*.wav');hits(B,[((96+i*3+k)*q,.7) for i in range(32) for k in(1,2)],T[:2],.10,-.4)
    C=PC(VC,'Idiophones/Struck Idiophones/Suspended Cymbal 1/susCymb1_cresc_*.wav');hits(B,[(143*q-1.5,.6)],C[:1],.35)
    return fin(B,L,-19.,2.4,.26)
def tytul():
    bpm=88;L=bars(32,bpm);B=sil(L+6);a,_=mel(A_,0,.5);seq(B,I('gl'),[(b,d,m+12,.35) for b,d,m,v in a],bpm,g=1.5,hum=.014);seq(B,I('kal'),[(b,d,m,.5) for b,d,m,v in a],bpm,g=1.6,hum=.014)
    for i,c in enumerate(A_c+A_c):
        t=CH[c][1];seq(B,I('harp'),[(i*3+k,2.2,mid(t[k]),.32) for k in range(3)],bpm,g=1.1 if i<16 else .6,hum=.015);
    ch=['Dm']*4+['Gm']*2+['A7']*2;pad(B,A_c,bpm,0,0,['cb'],.3,-24,.55);pad(B,A_c,bpm,48,0,['vc','cb'],.35,-12,.17);pad(B,A_c,bpm,48,0,['vlaT'],.2,0,.07)
    a2,_=mel(A_,48,.55);line(B,a2,bpm,0,'vs',.5,lead=.08,rel=.35,leg=.08,at=.05);X=noise(L+6,3);X=flt(X,150,700)*.018;B[:len(X)]+=X[:len(B)]
    G=I('glass')
    for t,m in((0,'D5'),(9,'A5'),(17,'F5'),(26,'C#6')): mix(B,fade(G.note(mid(m),7.5,.6,2.),1.5,2.),t,.16,.3 if m[0]=='A' else -.3)
    return fin(B,L,-23.,3.4,.36)
def taniec():
    bpm=126;n=48;L=bars(n,bpm);B=sil(L+5);P=I('pno');ch=B_c+A_c+B_c
    for i,c in enumerate(ch):
        r,t=CH[c];lo=mid(r+'2');seq(B,P,[(i*3,2.8,lo,.36)],bpm,g=.8);seq(B,P,[(i*3+k,.95,q,.24) for k in(1,2) for q in t],bpm,g=.5)
    b,_=mel(B_,0,.5);a,_=mel(A_,48,.55);b2,_=mel(B_,96,.6);seq(B,I('up'),[(q,d,m+12,.30) for q,d,m,v in b],bpm,g=.55);seq(B,I('gl'),[(q,d,m+12,.25) for q,d,m,v in b],bpm,g=.14);line(B,a,bpm,0,'vs',.75,rel=.3,leg=.07,at=.04);line(B,b2,bpm,0,'vs',.7,rel=.3,leg=.07,at=.04);line(B,b2,bpm,0,'fl',.28,tr=12);pad(B,ch[16:],bpm,48,0,['vla','vc'],.3,-12,.20)
    return fin(B,L,-22.,2.6,.30)
def poscig():
    bpm=174;L=24*60/bpm*2;B=sil(L+3);q=60/bpm;D=PC(VC,'Membranophones/Struck Membranophones/Bass Drum 1/BDrumNew_hit_v[57]*.wav');T=PC(VC,'Membranophones/Struck Membranophones/Tom 2/TomL_HitM_v4*.wav')+PC(VC,'Membranophones/Struck Membranophones/Tom 2/TomL_HitM_v3*.wav');Wb=PC(VC,'Idiophones/Struck Idiophones/Woodblock/*_f*.wav');Ti=PC(VC,'Membranophones/Struck Membranophones/Timpani 1/Timpani1_Hit_v4*.wav')
    for r in range(8):
        o=r*6;N=['D2','D2','D2','D#2','D2','D2'] if r%4<3 else ['D2','F2','E2','D#2','A#1','C#2']
        for k,m in enumerate(N): seq(B,I('cbS'),[(o+k,.4,mid(m),.85)],bpm,g=.9);seq(B,I('vcS'),[(o+k,.35,mid(m)+12,.8),(o+k+.5,.3,mid(m)+12,.45)],bpm,g=.75);
        if r>=2: seq(B,I('vlaS'),[(o+k*1.,.3,mid('A3')+(1 if k==3 else 0),.6) for k in range(6)],bpm,g=.5)
        hits(B,[((o)*q,1.),((o+3)*q,.75),((o+4.5)*q,.5)],D,.75);hits(B,[((o+k)*q,.5+.3*(k%3==0)) for k in(1,2,4,5,5.5)],T,.30,.25);hits(B,[((o+k)*q,.8) for k in((0,2,3.5) if r%2 else (0,1.5,2,4))],Wb,.42,-.35)
        if r%2==1: hits(B,[(o*q,.9)],Ti,.5)
    for r,m in((4,'A4'),(5,'A#4'),(6,'B4'),(7,'C5')): seq(B,I('vlnT'),[(r*6,6,mid(m),.6),(r*6,6,mid(m)+1,.5)],bpm,g=.40,rel=.1)
    for r in(3,7): seq(B,I('hnS'),[(r*6+3,1,mid(m),.95) for m in('D3','A3','D#4')],bpm,g=.6)
    return fin(B,L,-17.,1.1,.16)
def groza():
    L=56.;B=sil(L+7);G=I('glass');rr=np.random.default_rng(3)
    for i in range(16):
        t=i*3.5+rr.random()*1.2;m=[mid(x) for x in('D5','D#5','A5','G#5','F5','E5')][i%6];x=G.note(m,5.,.6,2.5);k=np.arange(len(x));w=k*(1+.006*np.sin(k/SR*.9+i))-0;x=np.stack([np.interp(w,k,x[:,c]) for c in(0,1)],1);mix(B,fade(x.astype('f4'),1.8,2.5),t,.20,rr.random()*1.2-.6)
    for i in range(8): seq(B,I('cbT'),[(0,7,mid(('E1','F1','E1','D#1')[i%4]),.25)],60,i*7.,g=.42,rel=2.,at=1.8);seq(B,I('cb'),[(0,7,mid(('A1','A#1','A1','B1')[i%4]),.2)],60,i*7.+.5,g=.32,rel=2.,at=2.)
    for p,t,g in zip(PC(VC,'Idiophones/Struck Idiophones/Suspended Cymbal 1/susCymb1_bow_*.wav'),(4,15,27,39,49),(.5,.4,.5,.4,.45)): mix(B,fade(pit(ld(p),.62)[:int(7*SR)],.8,2.),t,g*.45,rr.random()-.5)
    a,_=mel("A4:2 D5 F5:2 E5",0,.4)
    for t in(11.,36.): seq(B,I('up'),[(b,d,m+12,.2) for b,d,m,v in a],58,t,g=.22,hum=.03)
    D=PC(VC,'Membranophones/Struck Membranophones/Bass Drum 1/BDrumNew_hit_v2*.wav');hits(B,[(2.8*i+j*.42,.8-.3*j) for i in range(20) for j in(0,1)],D,.40)
    return fin(B,L,-26.5,3.2,.38)
def final_():
    bpm=198;n=48;L=bars(n,bpm);B=sil(L+4);q=60/bpm;ch=A_c+C_c+A_c
    for i,c in enumerate(ch):
        r,t=CH[c];lo=mid(r+'1');lo+=12 if lo<mid('E1') else 0;seq(B,I('cbS'),[(i*3+k,.4,lo,.9-.2*(k>0)) for k in range(3)],bpm,g=.8);ar=[mid(t[0])-12,mid(t[1])-12,mid(t[2])-12];seq(B,I('vcS'),[(i*3+k*.5,.25,ar[(0,1,2,1,2,1)[k]],.75) for k in range(6)],bpm,g=.6);seq(B,I('vlaS'),[(i*3+k*.5,.25,ar[(2,1,0,1,2,0)[k]]+12,.65) for k in range(6)],bpm,g=.45)
    a,_=mel(A_,0,.8,-12);line(B,a,bpm,0,['hn'],1.);line(B,a,bpm,0,['tb'],.55,tr=0);a2,_=mel(C_,48,.9);line(B,a2,bpm,0,['vln'],1.);line(B,a2,bpm,0,['hn'],.7,tr=-24);a3,_=mel(A_,96,1.);line(B,a3,bpm,0,['vln'],1.);line(B,a3,bpm,0,['vs','fl'],.6,tr=12);line(B,a3,bpm,0,['hn','tb'],.7,tr=-12);pad(B,ch[16:],bpm,48,0,['vlnT'],.6,12,.22)
    D=PC(VC,'Membranophones/Struck Membranophones/Bass Drum 1/BDrumNew_hit_v[57]*.wav');Ti=PC(VC,'Membranophones/Struck Membranophones/Timpani 1/Timpani1_Hit_v4*.wav');hits(B,[(i*3*q,1. if i%2==0 else .7) for i in range(n)],D,.7);hits(B,[((i*3+k)*q,.6) for i in range(16,n) for k in(1,2)],PC(VC,'Membranophones/Struck Membranophones/Tom 2/TomL_HitM_v3*.wav'),.30,.3);hits(B,[(i*12*q,1.) for i in range(12)],Ti,.55);T_=I('tub');[mix(B,T_.note(mid(m),6,.95,2),i*12*q,.55,.2) for i,m in enumerate(('D4','D4','A3','D4')*3)]
    C=PC(VC,'Idiophones/Struck Idiophones/Suspended Cymbal 1/susCymb1_cresc_*.wav');hits(B,[(47*q-.6,1.),(95*q-.6,1.)],C[:1],.6);X=PC(VC,'Idiophones/Struck Idiophones/Clash Cymbals 1/*.wav');hits(B,[(48*q,1.),(96*q,1.)],[p for p in X if re.search('ff|v3|v4',p)][:1] or X[:1],.35)
    return fin(B,L,-17.5,2.2,.24)
def swit():
    bpm=74;B=sil(92);P=I('pno');ch=['D','D','G','D','Bm','Em','A','D','D','G','D','Bm','Em','A','D','D'];M="A4:2 D5 | F#5:2 E5 | D5 B4 G4 | A4:3 | D5 E5 F#5 | G5:2 E5 | F#5 E5 C#5 | D5:3 | A5:2 F#5 | B5:2 A5 | A5 F#5 D5 | F#5:3 | G5 F#5 E5 | C#5 E5 A5 | D6:3 | D6:3";m,_=mel(M,0,.5);m2,_=mel(M,48,.62)
    for i,c in enumerate(ch+ch):
        r,t=CH[c];lo=mid(r+'2');ar=[lo,lo+7,mid(t[0]),mid(t[1]),mid(t[2]),mid(t[1])];seq(B,P,[(i*3+k*.5,2.2,x,.26+.006*i) for k,x in enumerate(ar)],bpm,g=.62 if i<16 else .5,hum=.012,rel=.5)
    seq(B,P,[(b,d+.3,x+12,.42) for b,d,x,v in m],bpm,g=.7,rel=.6,hum=.012);line(B,[x for x in m if x[0]>=24],bpm,0,'vs',.7,lead=.09,rel=.5,leg=.1,at=.06);pad(B,ch,bpm,0,0,['vla','vc'],.3,-12,.22);pad(B,ch,bpm,0,0,['cb'],.3,-24,.2)
    line(B,m2,bpm,0,'vln',.75,lead=.10,rel=.5,leg=.1,at=.08);line(B,m2,bpm,0,'vs',.45,lead=.09,rel=.5,leg=.1,at=.06);line(B,m2,bpm,0,'fl',.32,tr=0,at=.05);line(B,m2,bpm,0,'hn',.30,tr=-12,at=.08);pad(B,ch,bpm,48,0,['vla','vc'],.4,-12,.34);pad(B,ch,bpm,48,0,['cb'],.35,-24,.3);pad(B,ch,bpm,48,0,['vln'],.35,0,.16);T_=I('tub');[mix(B,T_.note(mid(x),6,.4,2),b*60/bpm,.20,.2) for b,x in((48,'D4'),(60,'D4'),(72,'D4'),(84,'A3'),(90,'D4'))]
    seq(B,I('harp'),[(45+k*.33,4,mid(x),.5) for k,x in enumerate(('D4','F#4','A4','D5','F#5','A5','D6','F#6'))]+[(92+k*.4,5,mid(x),.45) for k,x in enumerate(('D4','A4','D5','F#5','A5','D6'))],bpm,g=.4)
    return fin(B,86.,-21.,3.2,.32,loop=False)
ALL=dict(walc=(walc,2,112),tytul=(tytul,2,96),taniec=(taniec,2,96),groza=(groza,2,80),final=(final_,2,112),swit=(swit,2,112),poscig=(poscig,1,72))
if __name__=='__main__':
    import json,fcntl
    for n in sys.argv[1:]:
        f,c,b=ALL[n];x=f();L=None
        if n!='swit': L=len(x)/SR;m=int(.1*SR);x=np.concatenate([x[-m:],x,x[:m]])  # zapas na szew pętli
        s=mp3(x,(W+'snd/' if n=='poscig' else '/home/user/ostatki/assets/s/')+n+'.mp3',b,c);print(n,'%.1f s'%(len(x)/SR),s//1024,'kB rms %.3f pk %.2f'%(rms(x),np.abs(x).max()))
        if L:
            with open(W+'snd/loops.json','a+') as h: fcntl.flock(h,2);h.seek(0);t=h.read();D=json.loads(t) if t else {};D[n]=round(L,5);h.seek(0);h.truncate();h.write(json.dumps(D))
