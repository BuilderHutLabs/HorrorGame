from fac import *
def car(x,z,ry):
    """samochód gracza (tylko TERAZ)"""
    S=[(-2.1,.62,.42,.80),(-2.02,.74,.30,.98),(-1.5,.80,.26,1.02),(-1.0,.82,.24,1.02),(0.,.83,.24,1.0),(.9,.82,.24,.98),(1.45,.80,.26,.90),(1.95,.74,.30,.78),(2.12,.60,.40,.66)];C=[(-1.75,.62,.98),(-1.25,.58,1.40),(-.6,.58,1.48),(.2,.57,1.46),(.55,.55,1.36),(1.05,.60,.98)]
    def loft(L,ring,m,uv=1.):
        P=[ring(s) for s in L];n=len(P[0]);V=np.concatenate(P);I=[]
        for i in range(len(P)-1):
            for j in range(n-1): a=i*n+j;I+=[(a,a+1,a+n+1),(a,a+n+1,a+n)]
        I=np.array(I);g=np.cross(V[I[:,1]]-V[I[:,0]],V[I[:,2]]-V[I[:,0]]);N=np.zeros_like(V);[np.add.at(N,I[:,k],g) for k in range(3)];c=V.mean(0);N=nz(N);fl=np.sum(N*(V-A3(0,.7,0)),1).mean()<0
        if fl: N=-N;I=I[:,::-1]
        put(m,(V,N,V[:,[0,1]],I),x,0,z,ry,era=1)
    loft(S,lambda s:np.array([(s[0],s[2],-s[1]*.9),(s[0],s[2]+.14,-s[1]),(s[0],s[3]-.10,-s[1]),(s[0],s[3],-s[1]*.86),(s[0],s[3]+.03,0),(s[0],s[3],s[1]*.86),(s[0],s[3]-.10,s[1]),(s[0],s[2]+.14,s[1]),(s[0],s[2],s[1]*.9)]),'carp');loft(C,lambda s:np.array([(s[0],.96,-.74),(s[0],s[2]-.06,-s[1]-.03),(s[0],s[2],-s[1]*.8),(s[0],s[2]+.02,0),(s[0],s[2],s[1]*.8),(s[0],s[2]-.06,s[1]+.03),(s[0],.96,.74)]),'carg')
    c,s=math.cos(ry),math.sin(ry);P=lambda a,h,b:(x+a*c+b*s,h,z-a*s+b*c)
    for a in(-1.32,1.36):
        for b in(-.80,.80): put('ink',move(lathe_mesh([(.0,-.11),(.24,-.11),(.33,-.08),(.33,.08),(.24,.11),(0,.11)],14),0,0,0,rx=PI/2),*P(a,.33,b),ry,era=1);put('trim',move(lathe_mesh([(0,-.12),(.17,-.12),(.19,-.10),(.19,.10),(.17,.12),(0,.12)],10),0,0,0,rx=PI/2),*P(a,.33,b),ry,era=1)
    for b in(-.52,.52): put('headl',move(lathe_mesh([(0,.03),(.11,.02),(.12,0)],10),0,0,0,rz=-PI/2),*P(2.08,.62,b),ry,era=1);q=P(2.2,.62,b);d=A3(c,-.03,-s);mark('head%d'%(b>0),*q,ry)
    osolid(x,z,2.1,.85,ry,0,1.5,1)
M('carp',('trim','#3d1f1c',1,.4,.5),('trim','#3d1f1c',1,.4,.5),1.,.08,.1,sp=1);M('carg',('trim','#0c1014',1,.2),('trim','#0c1014',1,.2),1.,.04,.05,sp=1);M('headl',('trim','#fff0c8'),('trim','#fff0c8'),1.,.6,.6,em=9.)
def spir(c,D,V,r,t0,t1,n=16,r0=.12):
    """spirala kowalska w płaszczyźnie (D,V) wokół c: od promienia r do r*r0"""
    return [np.asarray(c,float)+(D*math.cos(t)+V*math.sin(t))*r*(1-(1-r0)*k) for k,t in((i/n,t0+(t1-t0)*i/n) for i in range(n+1))]
def leafgate(P0,D,W=2.62,s=1):
    """skrzydło bramy: słupki, dwie poprzeczki, falisty szczyt, zwoje w dole i pół słońca przy środku"""
    D=np.asarray(D,float);N=np.cross(D,Y);pt=lambda u,y:P0+D*u+Y*y;top=lambda u:2.72+.95*(lambda t:t*t*(3-2*t))(u/W)+.10*math.sin(u/W*PI);T=lambda L,r,n=4,m='iron':put(m,tube_mesh(L,r,n))
    T([pt(.0,.04),pt(.0,top(0)+.10)],.042,6);T([pt(W,.06),pt(W,top(W)+.05)],.034,6);[lathe('gold',*pt(u,top(u)+h),[(.0,0),(.055,.05),(.03,.11),(.045,.15),(0,.30)],7) for u,h in((0,.08),(W,.04))]
    for y,r in((.12,.026),(.98,.024),(1.10,.018)): T([pt(0,y),pt(W,y)],r)
    T([pt(u,top(u)-.02) for u in np.linspace(0,W,12)],.026);T([pt(u,top(u)-.34) for u in np.linspace(0,W,12)],.018)
    n=17;sc=(W,1.86);R=.50
    for i in range(1,n):
        u=W*i/n;y1=top(u)+.10+(.10 if i%2 else 0);inR=abs(u-sc[0])<R*.98;h=math.sqrt(max(0,R*R-(u-sc[0])**2)) if inR else 0
        for a,b in(((1.10,sc[1]-h),(sc[1]+h,y1)) if inR else ((.98,y1),)): T([pt(u,a),pt(u,b)],.0135)
        lathe('gold',*pt(u,y1-.01),[(.0,0),(.030,.045),(.012,.06),(.022,.09),(0,.20)],4)
        if i%2: T([pt(u,.12),pt(u,.98)],.0115)
        lathe('gold',*pt(u,top(u)-.36),[(.013,0),(.028,.015),(.013,.03)],5)
    T([pt(sc[0]-R*math.sin(a),sc[1]+R*math.cos(a)) for a in np.linspace(0,PI,15)],.022);sun(pt(sc[0]-.02,sc[1]),D,Y,N,.36,half=-1)
    for i in range(4):   # zwoje w dolnym polu, parami jak litera S
        c=pt(W*(i+.5)/4,.55);w=W/8*.86
        for e in(-1,1): T(spir(c+D*e*w*.52+Y*.17*e,D*e,Y*e,w*.50,-PI*.55,PI*2.1,18),.0125);T([c+D*e*w*.52+Y*.17*e+(D*e*math.cos(-PI*.55)+Y*e*math.sin(-PI*.55))*w*.50,c],.0125)
        lathe('gold',*(c-Y*.03),[(0,0),(.035,.03),(0,.06)],6)
    for i in range(3):   # zwoje pod szczytem
        u=W*(i+.55)/3.2;T(spir(pt(u,top(u)-.18),D,Y,.135,0,PI*3.1,16,.15),.010)
def overthrow():
    """łuk z kutego żelaza nad bramą: dwa pasy, zwoje, słońce i latarnia pośrodku"""
    z=127.;x=2.74;f=lambda t,h0,h1:A3(-x+2*x*t,h0+h1*math.sin(PI*t)**.85 if 0<t<1 else h0,z);n=26;A=[f(t,4.02,1.15) for t in np.linspace(0,1,n+1)];B=[f(t,4.46,1.30) for t in np.linspace(0,1,n+1)]
    for dz in(-.10,.10): put('iron',tube_mesh([p+Zz*dz for p in A],.030,5));put('iron',tube_mesh([p+Zz*dz for p in B],.024,5))
    for i in range(0,n+1,2): put('iron',tube_mesh([A[i]-Zz*.10,A[i]+Zz*.10],.014,4));put('iron',tube_mesh([B[i]-Zz*.10,B[i]+Zz*.10],.012,4))
    for i in range(1,n):
        a,b=A[i],B[i];T_=nz(A[min(n,i+1)]-A[i-1]);M_=(a+b)/2;h=float(np.linalg.norm(b-a))
        if i in(12,13,14): continue
        s=-1 if i<13 else 1
        if i%2: put('iron',tube_mesh(spir(M_,T_*s,Y,h*.44,PI*.5,PI*3.4,18,.12),.0125,4))
        else: put('iron',tube_mesh([a,b],.012,4));lathe('gold',*(b+Y*.02),[(0,0),(.035,.04),(.015,.07),(.026,.10),(0,.24)],5)
    for s in(-1,1):   # wielkie zwoje przy filarach i u szczytu
        put('iron',tube_mesh(spir((s*2.36,3.78,z),X*s,Y,.33,PI*.5,PI*3.3,22,.10),.020,5));put('iron',tube_mesh(spir((s*.86,6.05,z),X*s,Y,.24,PI*1.35,PI*4.0,20,.12),.015,5));put('iron',tube_mesh([A3(s*.60,5.78,z),A3(s*.42,6.02,z),A3(s*.40,6.30,z)],.015,4))
    sun((0,6.20,z),X,Y,Zz,.52);put('iron',tube_mesh([A3(.425*math.cos(a),6.20+.425*math.sin(a),z) for a in np.linspace(0,2*PI,25)],.022,5));lathe('gold',0,6.90,z,[(0,0),(.05,.05),(.02,.10),(.04,.14),(0,.36)],7)
    put('iron',tube_mesh([A3(0,5.16,z),A3(0,4.92,z)],.012,4));y=4.40;lathe('iron',0,y+.44,z,[(.24,0),(.20,.06),(.06,.18),(.03,.24),(.0,.26)],6);lathe('iron',0,y-.10,z,[(0,0),(.05,.03),(.10,.10),(.16,.12)],6);[put('iron',tube_mesh([A3(.15*math.cos(a),y+.02,z+.15*math.sin(a)),A3(.20*math.cos(a),y+.46,z+.20*math.sin(a))],.010,4)) for a in np.linspace(0,2*PI,6,endpoint=False)];lathe('paper',0,y+.02,z,[(.13,0),(.18,.42)],6,2);lathe('glass',0,y+.02,z,[(.14,0),(.19,.42)],6,1);lit(0,y+.14,z,3.2,1.7)
def ball(x,y,z,r=.44,m='stone'): lathe(m,x,y,z,[(r*.95,0),(r*.95,.06),(r*.80,.10),(r*.52,.17),(r*.48,.24),(r*.60,.29)],24);lathe(m,x,y+.29,z,[(r*math.cos(a),r*.83+r*math.sin(a)) for a in np.linspace(-.98,PI/2,13)],28)
M('hust',('plank','#8d8678'),('trim','#f0e6d0'),1.4,.1,.25)
def build():
    z=zone('front',2048,12);z.snow=.85;z.keyN=.95;z.keyT=.62;q=np.random.default_rng(41);ZF=9.5;CY=13.3
    # ---- korpus główny: parter wysoki + piano nobile ----
    gA=[(13.0,1.7,3.7,G+.95),(18.2,1.7,3.7,G+.95)];uA=[(13.0,1.5,2.9,U_+.7),(18.2,1.5,2.9,U_+.7)]
    ops=[];sp=[]
    for s in(-1,1):
        for (p,w,h,y) in gA+uA: xx=s*p+(-.1 if s<0 and p==13.0 else 0);ops.append(dict(u=xx+22.,w=w,h=h,y=y,arch=1,kind='window',cel=y<4));sp.append((xx+22.,y,w,h,2 if y<4 else 1))
        ops.append(dict(u=s*5.2+22,w=1.7,h=3.7,y=G+.95,arch=1,kind='window'));sp.append((s*5.2+22,G+.95,1.7,3.7,0))
    for p in(-5.2,0,5.2): ops.append(dict(u=p+22,w=1.9,h=4.1,y=8.15,arch=1,kind='window'));sp.append((p+22,8.15,1.9,4.1,0))
    door=dict(u=22,w=2.4,h=4.3,y=G,arch=1,kind='door');O,U,N,L=fblock((-22,ZF),(22,ZF),0,CY,ops+[door],solid_=False);[solid(a,b,ZF-.8,ZF,-1,CY) for a,b in((-22,-1.2),(1.2,22))]
    for i,(u,y,w,h,pd) in enumerate(sp): fwin(O,U,u,y,w,h,1,pd,seed=i)
    casing('trim',O,U,Y,22,G,2.4,4.3,1,[(a*1.7,b*1.8) for a,b in CAS]);cornice(O,U,L,CY-.7,1.15);cornice(O,U,L,7.0,.5,False)
    for u in(.6,7.0,11.6,32.4,37.0,43.4): pilaster('trim',O,U,Y,u,1.6,.95,CY-2.3,.18)
    parapet((-22,ZF+.1),(-9.8,ZF+.1),CY+.15,1.05,4,1);parapet((9.8,ZF+.1),(22,ZF+.1),CY+.15,1.05,4,1)
    for s in(-1,1): fblock((s*22,ZF) if s>0 else (-22,-9.4),(22,-9.4) if s>0 else (-22,ZF),0,CY,[],q=.6);cornice(A3(s*22,0,ZF if s>0 else -9.4),A3(0,0,-s),18.9,CY-.7,1.15,False)
    roofs();tower()
    # ---- portyk ----
    PZ=13.4;hx=9.3;box('stone',0,0,(ZF+PZ+.9)/2,2*hx,G-.02,PZ+.9-ZF,sub=2.4,faces='xXZ');poly('flag',(0,G,0),X,-Zz,sbox(-hx,-(PZ+.9),hx,-ZF));floor(-hx,hx,ZF-.2,PZ+.9,G,3,'stone');floor(-1.2,1.2,8.8,ZF,G,3,'stone');rect('flag',(-1.2,G,ZF),X,-Zz,2.4,.7)
    n=10;flight(-6.6,6.6,PZ+.9+3.4,PZ+.9,0,G,n,2,'stone',ri='stone')
    for s in(-1,1):
        box('stone',s*7.45,0,PZ+.9+1.7,1.6,G+.0,3.4,sub=1.2,sol=True);box('trim',s*7.45,G,PZ+.9+1.7,1.75,.14,3.5);prop('lion_head_lo',s*7.45,.75,PZ+.9+3.42,0,1.5,3,'#8d877c','#e9e2d2');box('stone',s*7.45,G+.14,PZ+3.5,1.0,1.0,1.0);prop('gothic_statue_lo',s*7.45,G+1.14,PZ+3.5,-s*.3,1.35,3,'#7f8a86','#f0ead8');lamp(s*6.95,PZ+1.7,G+.14,2.6,2.6);solid(s*7.45-.85,s*7.45+.85,PZ+.9,PZ+4.3,G,G+3)
        balustrade((s*(hx-.2),G,ZF+.2),(s*(hx-.2),G,PZ+.7),'mwhite','stone',step=.3)
    cx=(-8.2,-4.95,-2.15,2.15,4.95,8.2);HC=11.2
    for c in cx: column(c,G,PZ,HC-G,.56,'trim','trim','stone',20,ped=.9,flute=1);pilaster('trim',O,U,Y,c+22,G,.95,HC-G,.16)
    by=HC;[box('trim',0,by+a,(ZF+PZ)/2+b,2*hx+d,h,PZ-ZF+e,sub=2.5) for a,h,b,d,e in((0,.95,.35,-.5,.7),)];poly('stucco',(0,by-.01,0),X,Zz,sbox(-hx,ZF,hx,PZ-.5),lit='V')
    Of=A3(-hx,0,PZ+.70);cornice(Of,X,2*hx,by+.90,1.15);[cornice(A3(s*hx,0,PZ+.70 if s>0 else ZF),A3(0,0,-s),PZ+.7-ZF,by+.90,1.15,False) for s in(-1,1)]
    ty=by+1.8;T=[(-hx-.3,0),(hx+.3,0),(0,3.5)];poly('fac',(0,ty,PZ+.62),X,Y,T,q=.8);sweep('trim',(0,ty,PZ+.62),X,Y,[T[1],T[2],T[0]],[(-.05,0),(-.05,.35),(.18,.45),(.30,.62),(.42,.62),(.42,0)],False,3,2.)
    for s in(-1,1): d=nz(A3(s*(hx+.3),-3.5,0));l=math.hypot(hx+.3,3.5);O2=A3(0,ty+3.62,PZ+.62) if s>0 else A3(-(hx+.3),ty+.12,PZ+.62);Uu=d if s>0 else -d;rect('roof',O2,Uu,-Zz,l,PZ+.6-4.,q=.4)
    cc=A3(0,ty+1.35,PZ+.66);poly('gold',cc,X,Y,ellip(0,0,.72,.72,24),lit='V');lathe('gold',0,0,0,[(0,0),(.1,0),(0,.1)],4) if False else None
    for i in range(16): a=i*PI/8;r=(1.25 if i%2==0 else 1.0);P=[cc+(X*math.cos(a+t)+Y*math.sin(a+t))*.76 for t in(-.13,.13)]+[cc+(X*math.cos(a)+Y*math.sin(a))*r];add('gold',[p+Zz*.04 for p in P],[Zz]*3,[(0,0),(.1,0),(.05,.3)],[(0,1,2)])
    for e in(-.26,.26): poly('ink',cc+X*e+Y*.12+Zz*.03,X,Y,ellip(0,0,.15,.08,12),lit='V')
    add('gold',[cc+Zz*.02-X*.10-Y*.12,cc+Zz*.02+X*.10-Y*.12,cc+Zz*.14-Y*.10,cc+Zz*.02+Y*.16],[nz(Zz-X),nz(Zz+X),Zz,Zz],[(0,0),(.1,0),(.05,0),(.05,.2)],[(0,2,3),(2,1,3)]);[prop('gothic_statue_lo',a,ty+(.9 if abs(a)<1 else .2)+(2.75 if abs(a)<1 else 0),PZ-.0,0,1.5,3,'#7f8a86','#e9e2d2') for a in(-9.,0.,9.)]
    for c in(-3.5,3.5,-6.6,6.6): lathe('iron',c,by-2.2,PZ-1.8,[(.012,.7),(.012,2.2)],4);lathe('paper',c,by-2.2,PZ-1.8,[(.06,0),(.24,.08),(.28,.6),(.08,.7)],6,2);lathe('glass',c,by-2.2,PZ-1.8,[(.06,0),(.24,.08),(.28,.6),(.08,.7)],6,1);candle(c,by-1.9,PZ-1.8,4.)
    # skrzydła drzwi (osobne obiekty)
    for s in(-1,1):
        with obj('door%s'%('L' if s<0 else 'R'),s*1.2,G,ZF-.55): leafdoor((0 if s<0 else -1.2,0,0),X,1.2,3.05,'wood',3,0,0 if s<0 else 1);sh=opshape(dict(u=0,w=2.4,h=4.3,y=0,arch=1)).intersection(sbox(-1.2,3.05,0,4.4) if s<0 else sbox(0,3.05,1.2,4.4));sh=__import__('shapely.affinity',fromlist=['translate']).translate(sh,1.2 if s<0 else -1.2,0);poly('wood',(0,0,.03),X,Y,sh);poly('wood',(0,0,-.03),-X,Y,__import__('shapely.affinity',fromlist=['scale']).scale(sh,-1,1,origin=(0,0)))
    # ---- galerie ----
    for s in(-1,1):
        a,b=(22,41.6) if s>0 else(-41.6,-22);W=[dict(u=(24.5+3*i-a) if s>0 else (-39.5+3*i-a),w=1.6,h=3.7,y=G+.55,arch=1,kind='window',cel=1) for i in range(6)];Og,Ug,Ng,Lg=fblock((a,9.),(b,9.),0,8.5,W)
        for i,o in enumerate(W): fwin(Og,Ug,o['u'],o['y'],o['w'],o['h'],1,0,seed=i+40,I=.9)
        for i in range(7): pilaster('trim',Og,Ug,Y,min(max((23.0+3*i-22 if s>0 else -41.0+3*i-a),.5),Lg-.5),1.6,.6,5.9,.12)
        cornice(Og,Ug,Lg,7.7,.9);parapet((a,8.9),(b,8.9),8.5,.95,6,0);poly('roof',(0,8.5,0),X,-Zz,sbox(a,-9.,b,-2.4),q=.3)
    # ---- kaplica (zachód) ----
    a,b=-60.7,-41.4;T=11.2;W=[dict(u=p-a,w=1.5,h=4.2,y=G+1.6,arch=1.5,pt=1,kind='window',rm='stone') for p in(-57.75,-53.25,-48.75,-44.25)];Oc,Uc,Nc,Lc=fblock((a,12.7),(b,12.7),0,T,W,m='plaster',plinth=.9)
    for i,o in enumerate(W): fwin(Oc,Uc,o['u'],o['y'],1.5,4.2,1.5,0,pt=1,ny=5,seed=i+60)
    for i in range(5): xx=a+.5+i*(Lc-1.)/4;box('stone',xx,0,13.2,.9,6.2,1.3,sub=1.6);box('stone',xx,6.2,13.,.8,2.4,.8,sub=1.6);lathe('stone',xx,8.6,13.,[(.5,0),(.12,.9),(0,1.7)],4)
    cornice(Oc,Uc,Lc,T-.5,.8,False);fblock((b,12.7),(b,9.),0,T,[],q=.5,m='plaster',plinth=.9)
    for s in(-1,1): d=nz(A3(0,5.6,-s*9.7));l=math.hypot(5.6,9.7);rect('roof',(a-.3,T+.1,3+s*9.8) if s>0 else (b+.3,T+.1,3+s*9.8),X if s>0 else -X,d,b-a+.6,l,q=.35);rect('wood',(b+.3,T+.04,3+s*9.8) if s>0 else (a-.3,T+.04,3+s*9.8),-X if s>0 else X,d,b-a+.6,l,lit='V')
    poly('plaster',(b,T,3.),-Zz,Y,[(-9.7,0),(9.7,0),(0,5.6)],q=.4);poly('plaster',(b,8.0,3.),-Zz,Y,[(-6.1,0),(9.7,0),(9.7,3.2),(-6.1,3.2)],q=.4);box('fac',-51,T+3.8,3.,2.2,4.4,2.2);lathe('roof',-51,T+8.2,3.,[(1.8,0),(1.3,.6),(1.2,1.2),(.5,2.6),(.1,5.2),(0,5.4)],8);box('gold',-51,T+13.5,3.,.07,1.2,.07);box('gold',-51,T+14.1,3.,.6,.07,.07)
    # ---- oranżeria (wschód) ----
    x0,x1,z1=42.,60.,12.;R=4.6;S0=G+5.4;wall('stone',(x0,z1),(x1,z1),0,G+.75,q=.7);solid(x1-.2,x1+.4,-6,z1,0,7)
    for i in range(13): xx=x0+i*1.5;put('iron',tube_mesh([(xx,G+.75,z1),(xx,S0,z1)],.05 if i%2 else .10,5))
    for h in(.75,2.3,3.8,5.4): put('iron',tube_mesh([(x0,G+h,z1),(x1,G+h,z1)],.05,4))
    arc=[(51-9*math.cos(PI*t),S0+R*math.sin(PI*t)) for t in np.linspace(0,1,13)]
    for zz in np.linspace(z1,-6,7): put('iron',tube_mesh([(p,y,zz) for p,y in arc],.075,5))
    for i,(p,y) in enumerate(arc): put('iron',tube_mesh([(p,y,z1),(p,y,-6)],.035,4));put('iron',tube_mesh([(p,S0,z1),(p,y,z1)],.03,4)) if 0<i<12 else None
    for i in range(12):
        for j in range(3): rect('glass',(x0+1.5*i,G+.75+1.55*j,z1+.01),X,Y,1.5,1.55,era=3 if q.random()>.4 else 2,lit='V',occ=0)
        p,r_=arc[i],arc[i+1];poly('glass',(51,S0,z1+.01),X,Y,[v for v in((p[0]-51,0),(r_[0]-51,0),(r_[0]-51,r_[1]-S0),(p[0]-51,p[1]-S0)) if not(v[1]<1e-6 and abs(v[0])>8.99 and v!=(p[0]-51,0) and v!=(r_[0]-51,0))][:4],era=3 if i%3 else 2,lit='V',occ=0)
    for s_ in(0,1):   # boczne ściany i podłoga, żeby nie była samą fasadą
        xs=(x0,x1)[s_];wall('stone',(xs,-6.) if s_ else (xs,z1),(xs,z1) if s_ else (xs,-6.),0,G+.75,q=.6,solid_=False);wall('stone',(xs,z1) if s_ else (xs,-6.),(xs,-6.) if s_ else (xs,z1),0,G+.75,q=.6,solid_=False)
        for k in range(13): zk=z1-1.5*k;put('iron',tube_mesh([(xs,G+.75,zk),(xs,S0,zk)],.05 if k%2 else .09,5))
        for h in(.75,2.3,3.8,5.4): put('iron',tube_mesh([(xs,G+h,z1),(xs,G+h,-6)],.045,4))
        for k in range(12):
            for j in range(3): rect('glass',(xs,G+.75+1.55*j,z1-1.5*k),-Zz,Y,1.5,1.55,era=3 if q.random()>.4 else 2,lit='V',occ=0)
    poly('flag',(0,G,0),X,-Zz,sbox(x0,-z1,x1,6.),q=.4)
    for i in range(6): a_,c_=44+i*2.9,9.5-(i%3)*2;box('wood',a_,G,c_,.95,.62,.95);box('ground',a_,G+.60,c_,.84,.03,.84);palm(a_,G+.60,c_,3.+1.0*q.random(),2.,9,2,seed=80+i,dead=True);candle(44.5+i*2.8,G+4.2,9.,5.);lathe('paper',44.5+i*2.8,G+4.0,9.,[(.08,0),(.18,.04),(.25,.15),(.25,.28),(.18,.39),(.08,.43)],14,2)
    # ---- dziedziniec ----
    circ=lambda x,z:math.hypot(x,(z-30))
    path=unary_union([Point_(0,-30,13.),sbox(-3.4,-128,3.4,-20),sbox(-6.6,-24,6.6,-17.7),sbox(-30,-24,30,-18.)]);yard=sbox(-46,-52,46,-ZF);path=wob(path,.17)
    port=sbox(-hx,-(PZ+.9),hx,-ZF).union(sbox(-8.3,-(PZ+4.3),8.3,-(PZ+.9)));basin=Point_(0,-30,4.6)
    poly('gravel',(0,0,0),X,-Zz,path.difference(port).difference(basin),q=.55);poly('ground',(0,0,0),X,-Zz,yard.difference(path).difference(port),q=.42);poly('ground',(0,0,0),X,-Zz,sbox(-16,-128,16,-52).difference(path),q=.42)
    bump=lambda x,z:.25*math.sin(x*.21+z*.13)+.18*math.sin(x*.09-z*.17)-.18
    terr('ground',-130,-46,-20,135,6.,bump);terr('ground',46,130,-20,135,6.,bump);bmp=lambda x,z:bump(x,z)*min(1.,max(0.,(abs(x)-16)/10));terr('ground',-46,-16,52,135,2.5,bmp);terr('ground',16,46,52,135,2.5,bmp);terr('ground',-130,130,-70,-20,14.,bump)
    floor(-64,64,-10,127.,0,3,'grass')
    # fontanna
    box('stone',0,0,30,.1,.1,.1) if False else None;sweep('stone',(0,0,0),X,-Zz,ellip(0,-30,4.6,4.6,36),[(-.34,0),(-.34,.10),(-.24,.16),(-.24,.44),(-.36,.52),(-.36,.62),(.06,.62),(.06,-.4)][::-1],True);poly('ink',(0,-.1,0),X,-Zz,Polygon(ellip(0,-30,4.6,4.6,36)),lit='V');poly('water',(0,.36,30.),X,-Zz,ellip(0,0,4.55,4.55,30),era=1,lit='V',occ=0);poly('ice',(0,.42,30.),X,-Zz,ellip(0,0,4.55,4.55,30),era=2,lit='V');csolid(0,30,5.05,-1,3)
    lathe('stone',0,0,30,[(1.7,0),(1.7,.5),(1.2,.7),(1.1,1.5),(1.35,1.65),(1.35,1.8),(0,1.8)],16);prop('horse_statue_01',0,1.8,30,PI/2+.4,11.,3,'#5d6a62','#7a6a50')
    for i in(0,1,2,3,4,7): a=i*PI/4+PI/8;x,zz=15.2*math.cos(a),30+15.2*math.sin(a);box('stone',x,0,zz,.9,1.05,.9,a,sol=True);(prop('gothic_statue_lo',x,1.05,zz,PI/2-a+PI,1.15,3,'#7f8a86','#f0ead8') if i%2 else urn(x,1.05,zz,1.2))
    for s in(-1,1):
        for zz in(20.5,39.5,49.): lamp(s*(7.6 if zz<30 else 4.9),zz)
        for zz in(60.,74.,88.,102.,116.): lamp(s*4.1,zz,h=2.5,I=2.)
        # żywopłoty i cisy
        for (a,c,l,ry) in((s*22,21.0,14.,0),(s*31.,32,18.,PI/2),(s*24.,46.,13.,0)): box('hedge',a,0,c,l,1.15,1.1,ry,sub=1.,sol=True)
        for a,c in((s*16.5,18.5),(s*28,18.5),(s*30.5,46.5),(s*18.4,46.5),(s*13.2,12.6)): lathe('hedge',a,0,c,[(.9,0),(1.0,.4),(.8,1.6),(.45,3.),(0,4.2)],9);csolid(a,c,.9,0,3)
    for x,zz,ry,m in((-9.6,24.2,.35,'mred'),(9.9,25.4,PI-.5,'mgreen'),(-12.6,37.4,1.2,'velvb')): sleigh(x,zz,ry,m)
    # huśtawka: dwa kozły, belka i deska na sznurach (osobny przedmiot)
    hx_,hz_,hr=-6.7,35.6,.35;hc_,hs_=math.cos(hr),math.sin(hr);hp=lambda a,h_,b:A3(hx_+a*hc_+b*hs_,h_,hz_-a*hs_+b*hc_)
    for t in(-1,1):
        for b in(-1,1): put('hust',tube_mesh([hp(t*1.28,-.1,b*.72),hp(t*1.12,2.62,b*.02)],.052,6,.044))
        put('hust',tube_mesh([hp(t*1.21,1.05,-.42),hp(t*1.21,1.05,.42)],.034,5));q_=hp(t*1.25,0,0);csolid(q_[0],q_[2],.3,0,2.6)
    put('hust',tube_mesh([hp(-1.42,2.62,0),hp(1.42,2.62,0)],.060,7));girl_=[hp(a,2.62-.10*abs(math.sin(a*4.7)),.07) for a in np.linspace(-1.2,1.2,17)];put('leafd',tube_mesh(girl_,.045,6),era=2)
    with obj('hust',hx_,2.56,hz_,hr):
        for t in(-1,1): put('hust',tube_mesh([(t*.27,0,0),(t*.27,-1.05,0),(t*.27,-2.06,0)],.0115,5));lathe('iron',t*.27,0-.02,0,[(.0,-.02),(.026,0),(0,.02)],8)
        box('hust',0,-2.085,0,.66,.035,.24)
    mark('hust',hx_,.5,hz_)
    # ---- aleja ----
    k=0
    for s in(-1,1):
        for i in range(11): x=s*(7.2+.4*math.sin(i*3+s));zz=55.5+i*6.7+(0 if s>0 else 1.2);tree(x,zz,0,14.5+2*q.random(),200+k,.40,3,spread=.62,lean=-s*.03,over=(-s,0),near=1);csolid(x,zz,.48,-1,4);k+=1
    for i in range(16): a=(-1)**i;x=a*(18+q.random()*26);zz=56+q.random()*66;tree(x,zz,bmp(x,zz)-.05,10+5*q.random(),300+i,.30,3)
    onp=lambda x,z:path.contains(Pt(x,-z)) and (abs(x)<2.2 or (int(x*91+z*53)%5>0))
    for i in range(16): leafpile((-1)**i*(4.4+2.8*q.random()),0,53+i*4.7,1.3+.9*q.random(),.09,seed=i+130)
    litter(0,0,1,1500,501,box_=(-9.5,9.5,52,126),skip=onp);litter(0,0,1,420,502,box_=(-30,30,11,51),skip=lambda x,z:math.hypot(x,z-30)<5.3 or abs(x)<9.5 and z<18);litter(0,0,1,170,503,box_=(-3.8,3.8,128,141))
    # ---- brama i mur ----
    for s in(-1,1):
        a,b=(3.75,46.) if s>0 else(-46.,-3.75);wall('brick',(b,126.7),(a,126.7),0,2.5,q=.5,solid_=False);wall('brick',(a,127.3),(b,127.3),0,2.5,q=.5,solid_=False);box('stone',(a+b)/2,2.5,127.,b-a,.14,.8,sub=2.5);solid(a,b,126.7,127.3,0,4)
        box('stone',s*3.2,0,127.,1.15,.5,1.15);box('fac',s*3.2,.5,127.,.98,3.3,.98,sub=.8);box('stone',s*3.2,3.8,127.,1.25,.24,1.25);ball(s*3.2,4.04,127.);prop('lion_head_lo',s*3.2,2.4,127.52,0,1.1,3,'#8d877c','#e9e2d2');osolid(s*3.2,127.,.6,.6,0,0,5)
        ang=(-1.15 if s<0 else 1.3);D=A3(-s*math.cos(ang),0,-abs(math.sin(ang)));P0=A3(s*2.7,0,126.9)
        leafgate(P0,D)
        c=P0+D*1.25;osolid(c[0],c[2],1.25,.06,math.atan2(-D[2],D[0]),0,3)
    solid(-64,-46,120,128,0,5);solid(46,64,120,128,0,5);overthrow();box('stone',0,-.06,127.3,5.3,.085,.66,sub=.6);[(lamp(s*5.5,128.5,0,2.8,3.0),csolid(s*5.5,128.5,.12,0,3)) for s in(-1,1)];mark('tally',-2.60,1.55,127.,PI/2);mark('tally2',-3.2,1.75,127.495,0)
    # za bramą: droga i samochód
    poly('cobble',(0,.01,0),X,-Zz,sbox(-4,-150,4,-127.6),q=.4);poly('ground',(0,0,0),X,-Zz,sbox(-46,-150,46,-127.6).difference(sbox(-4,-150,4,-127.6)),q=.3);floor(-10,10,127,147,0,3,'gravel');solid(-9,-6,127,150,0,4);solid(6,9,127,150,0,4);solid(-9,9,143.5,146,0,4);tree(-6.4,134.,0,12,411,.34,3,near=1);tree(7.2,141.,0,13,412,.34,3,near=1)
    box('wood',5.2,.9,129.4,1.3,.85,.05,-.35);box('wood',5.2,0,129.4,.09,1.0,.09,-.35);mark('sign',5.2,1.3,129.45,-.35)
    forest(0,40,92,124,210,seed=5,skip=lambda x,zz:zz>124 and abs(x)<13);[spruce((-1)**i*(13+q.random()*22),131+q.random()*24,11+6*q.random(),9000+i) for i in range(26)];[spruce(-12+i*2.2,150+q.random()*6,12+5*q.random(),9100+i) for i in range(12)];[spruce(s*(25+i*4.6+2.2*q.random()),-15-9*q.random()-(i%3)*5,17+8*q.random()+(i%2)*3,9300+i+(s>0)*50) for s in(-1,1) for i in range(12)];[spruce(s*(52+7*q.random()),20+i*7.5,15+7*q.random(),9400+i+(s>0)*50) for s in(-1,1) for i in range(5)];z.chunks=[-90,-52,-20];[flame(*z.marks['head%d'%k][:3],9.) for k in ()]
    ivywall((-22,1.6,ZF),X,6.,8.5,700,1,51,s=.16);ivywall((14.2,1.6,ZF),X,7.,6.,500,1,52,s=.16);ivywall((-41.4,.2,9.),X,9.,6.,500,1,53,s=.16);ivywall((-3.72,.02,127.50),X,1.05,3.3,430,1,54,s=.052,bias=1.5);ivywall((-2.70,.02,127.50),-Zz,1.0,2.8,240,1,56,s=.05,bias=1.9);ivywall((2.72,.02,127.50),X,1.0,1.5,130,1,57,s=.05);ivywall((3.8,0.,127.32),X,5.,2.7,520,1,55,s=.062,bias=.9);ivywall((-9.8,0.,127.32),X,6.,2.7,620,1,58,s=.062,bias=.9)
    rubble(11.6,0,12.4,1.8,26,h=.6,seed=151);rubble(-27.,0,10.6,1.6,22,h=.5,seed=152);tree(38.,11.6,0,9.,55,.2,1,depth=3)
    lawn(mirz(unary_union([yard.difference(path).difference(port),sbox(-34,-127,34,-52).difference(path),sbox(-12,-149,12,-127.4).difference(sbox(-4.2,-150,4.2,-127))]).buffer(0)),hf=bmp,terr=[16,10,52])
    z.box=[-60,-2,ZF,60,40,140];z.cam=[0,3.2,20.];probes(-30,30,10,140,(1.2,),6.);mark('spawn',-1.6,0,136.5,0);mark('lantern',2.6,G+.0,PZ+.4);mark('fdoor',0,G,ZF);return z
from shapely.geometry import Point as Pt
def Point_(x,y,r): return Polygon(ellip(x,y,r,r,48))
if __name__=='__main__':
    import sys;build();finish(float(sys.argv[1]) if len(sys.argv)>1 else .5,sky=.075,hor=.12)
