from rooms import *
# schody do szatni: otwór w posadzce [x0, x dna schodów, x1 otworu, z0, z1], dno, ściana na końcu spocznika
SZ=(3.0,8.1,6.55,-5.85,-4.65);FS=-1.87;SXK=9.3
M('stopk',('stone','#a9a59c'),('stone','#e6dfd2'),1.8,.16,.24)
def zejscie():
    """strome schody pod prawym biegiem: w dół na wschód, na dole spocznik i drzwi do szatni od południa"""
    a,b,c,za,zb=SZ;n=19;flight(b,a,za,zb,FS,G,n,1,m='stopk',ri='stopk',kd='stone');floor(b,SXK,za,zb,FS,3,'stone')
    poly('flag',(0,FS,0),X,-Zz,sbox(b,-zb,SXK,-za))
    # mury studni: nad schodami do posadzki, nad spocznikiem do stropu; w ścianie południowej drzwi
    T=G-.26;dr=dict(u=SXK-8.7,w=1.1,h=2.12,y=0,d=.30,rm='wood')
    H=G-FS;L_=SXK-a;k_=b-a   # pod stopniami muru nie widać
    wall('cellar',(a,za),(SXK,za),FS,G,solid_=False,cut=Polygon([(-.1,-.1),(k_-.5,-.1),(-.1,H-.42)]));wall('cellar',(SXK,zb),(a,zb),FS,G,[dr],solid_=False,cut=Polygon([(L_+.1,-.1),(L_-k_+.5,-.1),(L_+.1,H-.42)]));wall('cellar',(SXK,za),(SXK,zb),FS,G,solid_=False)
    solid(a,SXK+.3,z0_-.3,za,FS-.2,G-.05);solid(SXK,SXK+.4,za-.1,zb+.1,FS-.2,G-.05)
    for l,r in((a,8.7-.55),(8.7+.55,SXK+.3)): solid(l,r,zb,zb+.32,FS-.2,G-.05)
    solid(8.7-.55,8.7+.55,zb,zb+.32,FS+2.12,G-.05)
    rect('stucco',(c,T,za),X,Zz,SXK-c,zb-za);rect('stone',(c,T,za),Zz,Y,zb-za,G-T)   # strop nad spocznikiem i czoło posadzki
    # krawędź otworu: kamienna opaska
    for p_,q_ in(((a,za),(c,za)),((c,zb),(a,zb))): d=1 if q_[0]>p_[0] else -1;box('stone',(p_[0]+q_[0])/2,G-.02,p_[1]+(-.07 if d>0 else .07),abs(q_[0]-p_[0]),.045,.14,sub=.8)
    # poręcz: żelazne słupki i drewniany pochwyt od południa i od wschodu
    por=lambda P:(put('wood',tube_mesh(P,.032,8)),[lathe('iron',x_,G,z_,[(.03,0),(.03,.02),(.011,.05),(.011,.46),(.022,.50),(.011,.54),(.011,.93)],7) for x_,z_ in[(P[0][0]+(P[-1][0]-P[0][0])*t,P[0][2]+(P[-1][2]-P[0][2])*t) for t in np.linspace(0,1,max(2,int(np.hypot(P[-1][0]-P[0][0],P[-1][2]-P[0][2])/.24)+1))]])
    por([(a+.04,G+.94,zb+.06),((a+c)/2,G+.94,zb+.06),(c+.06,G+.94,zb+.06)]);por([(c+.06,G+.94,zb+.06),(c+.06,G+.94,(za+zb)/2),(c+.06,G+.94,za-.02)])
    lathe('brass',a+.04,G+.90,zb+.06,[(0,-.02),(.05,.0),(.058,.045),(.045,.085),(0,.10)],12)
    solid(a,c+.12,zb-.02,zb+.13,G-.05,G+1.15);solid(c,c+.13,za-.1,zb,G-.05,G+1.15)
    # poręcz przy murze i kinkiet na dole
    P=[(a+(b-a)*t,G+(FS-G)*t+.90,za+.07) for t in np.linspace(0,1,9)];put('iron',tube_mesh(P,.018,6));[box('iron',P[i][0],P[i][1]-.05,za+.035,.03,.06,.07) for i in(0,3,5,8)]
    sconce((6.9,FS+2.15,zb),-Zz,arms=1,I=1.5,m='iron',s=.9);sconce((8.7,FS+2.45,za),Zz,arms=2,I=1.3,m='iron',s=.9)
    # drzwi: opaska i próg; skrzydło dostają w grze
    casing('wood',(SXK,FS,zb),-X,Y,SXK-8.7,0,1.1,2.12);rect('flag',(8.15,FS,zb+.30),X,-Zz,1.1,.30,q=.6);floor(8.15,9.25,zb,zb+.30,FS,3,'stone')
    # liście i kurz nawiane na dół
    leafpile(8.75,FS,-5.5,.55,.06,seed=61);leafpile(3.6,G-.36,-5.55,.30,.03,seed=62) if False else None;litter(8.4,-5.2,.8,26,seed=63,y=FS)
    beam(4.9,G+2.9,-5.1,.42,(.22,-1,-.05),.05,.5)
z0_=-6.
def build():
    z=zone('hall',1536,26);x0,x1,z0,z1=-9.4,9.4,-6.,8.8;C=13.0
    # posadzka
    otw=sbox(SZ[0],-SZ[4],SZ[2],-SZ[3]);poly('checker',(0,G,0),X,-Zz,sbox(x0,-z1,x1,-z0).difference(otw),uvo=(0,0))
    for r_ in((x0,SZ[0],z0,z1),(SZ[0],x1,SZ[4],z1),(SZ[0],x1,z0,SZ[3]),(SZ[2],x1,SZ[3],SZ[4])): floor(*r_,G,3,'stone')
    zejscie()
    for a,b,c,d in((x1,9.78,3.05,4.95),(-9.78,x0,3.05,4.95),(-1.1,1.1,-6.31,z0),(-1.2,1.2,z1,9.14)): poly('checker',(0,G,0),X,-Zz,sbox(a,-d,b,-c),uvo=(0,0),q=.8)
    # ściany parteru
    F=[dict(u=9.4,w=2.4,h=4.3,arch=1,d=.7,rm='trim')]+[dict(u=9.4+s*5.2,w=1.7,h=3.7,y=.95,arch=1,d=.7,kind='window',rm='trim') for s in(-1,1)]
    F2=[dict(u=9.4+s*5.2,w=1.9,h=4.1,y=.55,arch=1,d=.7,kind='window',rm='trim') for s in(-1,0,1)]
    dD=[dict(u=10.,w=1.9,h=3.5,d=.3,rm='wood')];dL=[dict(u=4.8,w=1.9,h=3.5,d=.3,rm='wood')]
    uR=[dict(u=10.,w=1.5,h=3.,d=.3,rm='wood'),dict(u=1.2,w=1.3,h=2.9,d=.3,rm='wood')];uL=[dict(u=13.6,w=1.3,h=2.9,d=.3,rm='wood'),dict(u=4.8,w=1.5,h=3.,d=.3,rm='wood')]
    WL=dict(front=((x1,z1),(x0,z1)),right=((x1,z0),(x1,z1)),back=((x0,z0),(x1,z0)),left=((x0,z1),(x0,z0)))
    lo=dict(front=F,right=dD,back=[dict(u=9.4,w=2.2,h=2.6,d=.6,rm='wood')],left=dL);up=dict(front=F2,right=uR,back=[],left=uL)
    for k,(a,b) in WL.items():
        wall('stucco',a,b,G,7.0,lo[k]);wall('damr',a,b,7.0,C,[dict(o,y=o.get('y',0)+.6) for o in up[k]],uvo=(0,.3))
    lp=room_loop(x0,x1,z0,z1)
    # cokół, gzymsy
    for k,(a,b) in WL.items():
        a=np.array(a);b=np.array(b);L=np.linalg.norm(b-a);d=(b-a)/L;Uu=A3(d[0],0,d[1]);O=A3(a[0],G,a[1]);cuts=sorted([(o['u']-o['w']/2-.18,o['u']+o['w']/2+.18) for o in lo[k] if o.get('y',0)<.4]);s=0;segs=[]
        for l,r in cuts: segs.append((s,l));s=r
        segs.append((s,L))
        for s,e in segs: sweep('mgreen',O+Uu*s,Uu,np.cross(Y,Uu),[(0,0),(e-s,0)],BASE,False,cap=True) if False else sweep('mgreen',O+Uu*s,-Uu,np.cross(Y,-Uu),[(0,0),(-(e-s),0)][::1] if False else [(-(e-s),0),(0,0)],[(-p,q) for p,q in BASE][::-1] if False else BASE,False)
        cu=sorted([(o['u']-o['w']/2-.18,o['u']+o['w']/2+.18) for o in up[k] if o.get('y',0)<.4]);s=0;segs=[]
        for l,r in cu: segs.append((s,l));s=r
        segs.append((s,L))
        for s,e in segs: sweep('trim',O+Y*6.+Uu*s,-Uu,np.cross(Y,-Uu),[(-(e-s),0),(0,0)],BASE,False);sweep('gold',O+Y*6.9+Uu*s,-Uu,np.cross(Y,-Uu),[(-(e-s),0),(0,0)],DADO,False)
    hsweep('trim',C-.6,lp,CORN);hsweep('gold',C-.78,lp,DADO)
    for k,(a,b) in WL.items(): a=np.array(a);b=np.array(b);L=np.linalg.norm(b-a);d=(b-a)/L;dentils('trim',A3(a[0]+0,0,a[1]),A3(d[0],0,d[1]),L,C-.44,.17,.10,.2,.11)
    # galeria: strop, posadzka, belka
    gw=2.2;inn=sbox(x0+gw,z0,x1-gw,z1-gw);ring=sbox(x0,z0,x1,z1).difference(inn);land=sbox(-7.2,z0,7.2,-3.4);fl=ring.difference(sbox(-7.2,z0,7.2,z0+gw));fl=sbox(x0,z0,x0+gw,z1).union(sbox(x1-gw,z0,x1,z1)).union(sbox(x0,z1-gw,x1,z1))
    gap=Polygon([(x0,3.0),(x0+1.2,2.7),(x0+gw+.1,3.2),(x0+gw+.1,6.0),(x0+1.1,5.7),(x0,6.1)]);fn_=fl.difference(gap);flip=lambda g:__import__('shapely.affinity',fromlist=['scale']).scale(g,1,-1,origin=(0,0))
    for e,s in((1,fn_),(2,fl)): poly('herr',(0,U_,0),X,-Zz,flip(s),era=e);poly('stucco',(0,7.0,0),X,Zz,s,era=e)
    floor(x0,x0+gw,z0,2.9,U_,3);floor(x0,x0+gw,2.9,6.0,U_,2);floor(x0,x0+gw,6.0,z1,U_,3);floor(x1-gw,x1,z0,z1,U_,3);floor(x0+gw,x1-gw,z1-gw,z1,U_,3)
    ed=[(x0+gw,z0),(x0+gw,z1-gw),(x1-gw,z1-gw),(x1-gw,z0)]     # krawędź studni
    pr=[(0,0),(.02,0),(.02,.12),(.06,.16),(.06,.34),(.10,.38),(.16,.44),(.16,.56),(.10,.60),(0,.60)]
    sweep('trim',(0,7.0,0),X,-Zz,[(p[0],-p[1]) for p in ed[::-1]],[(-a,b) for a,b in pr][::-1],False) if False else sweep('trim',(0,7.0,0),X,-Zz,[(p[0],-p[1]) for p in ed],pr,False)
    dentils('gold',(x0+gw+.02,0,z1-gw),A3(0,0,-1),12.4,7.2,.05,.06,.15,.09);dentils('gold',(x1-gw-.02,0,z0),A3(0,0,1),12.4,7.2,.05,.06,.15,.09);dentils('gold',(x1-gw,0,z1-gw-.02),A3(-1,0,0),14.4,7.2,.05,.06,.15,.09)
    # belki stropu galerii i kolumny
    for s in(-1,1):
        for zz in(6.6,2.9,-.8): column(s*7.35,G,zz,5.4,.27,'mred')
        column(s*3.4,G,6.75,5.4,.27,'mred')
        pilaster('mred',(s*x1,G,z1 if s<0 else z0),A3(0,0,s),Y,(z1-6.6 if s<0 else 6.6-z0),0,.5,5.4);pilaster('mred',(s*x1,G,z1 if s<0 else z0),A3(0,0,s),Y,(z1-1.2 if s<0 else 1.2-z0),0,.5,5.4)
        for u in(5.2-2.0,5.2+2.1): pilaster('mred',(x1,G,z1),-X,Y,9.4-s*u,0,.5,5.4)
        for zz in(z1-gw+.1,1.0,-3.0): pilaster('mwhite',(s*x1,U_,z1 if s<0 else z0),A3(0,0,s),Y,(z1-zz if s<0 else zz-z0),.0,.5,C-.6-U_)
        for u in(2.6,7.9): pilaster('mwhite',(x1,U_,z1),-X,Y,9.4-s*u,0,.5,C-.6-U_)
        for u in(2.6,6.2): pilaster('mwhite',(x0,U_,z0),X,Y,9.4+s*u,0,.5,C-.6-U_)
        # balustrada galerii
        g=() if s>0 else((.02,.32),)
        balustrade((s*7.2,U_,6.6),(s*7.2,U_,-3.4+.12),'mwhite','mred',gap=((.06,.36),(.62,.70)) if s<0 else((.45,.55),))
    balustrade((-7.2,U_,6.6),(7.2,U_,6.6),'mwhite','mred',gap=((.40,.47),),posts=False)
    # ramy na damaszku i boniowanie parteru
    for s in(-1,1):
        O=(s*x1,U_,z1 if s<0 else z0);Ud=A3(0,0,s)
        for u,w in(((8.05,1.6),) if s<0 else ((10.9-7.4,1.6),)): frame('gold',O,Ud,Y,u-.2,1.35,w+1.0,3.0)
    for u,w in((.75,1.9),(13.9+2.2,1.9)): frame('gold',(x0,U_,z0),X,Y,u,1.35,w,3.0)
    for y in np.arange(.9,5.2,.62):
        for k,(a,b) in WL.items():
            a=np.array(a);b=np.array(b);L=np.linalg.norm(b-a);d=(b-a)/L;Uu=A3(d[0],0,d[1]);iv=[(0,L)]
            for o in lo[k]:
                if o.get('y',0)-.12<y<o.get('y',0)+o['h']+.12: l,r=o['u']-o['w']/2-.2,o['u']+o['w']/2+.2;iv=[q for s,t in iv for q in((s,min(t,l)),(max(s,r),t)) if q[1]-q[0]>.05]
            for s,t in iv: grid('ink',A3(a[0],G+y,a[1])+Uu*s+np.cross(Uu,Y)*.003,Uu,Y,t-s,.022,max(1,int((t-s)/2)),1,3,occ=0)
    # drzwi i okna: opaski, stolarka
    Of=(x1,G,z1);doorway(Of,-X,9.4,2.4,4.3,0,1,head=False)
    for o in F[1:]: casing('trim',Of,-X,Y,o['u'],o['y'],o['w'],o['h'],1);glazing(Of,-X,o['u'],o['y'],o['w'],o['h'],1,seed=int(o['u']),depth=.45)
    for o in F2: casing('gold',(x1,7.,z1),-X,Y,o['u'],o['y']+.6,o['w'],o['h'],1);glazing((x1,7.,z1),-X,o['u'],o['y']+.6,o['w'],o['h'],1,seed=int(o['u'])+9,depth=.45,broken=.55)
    doorway((x1,G,z0),Zz,10.,1.9,3.5);doorway((x0,G,z1),-Zz,4.8,1.9,3.5);doorway((x1,U_,z0),Zz,10.,1.5,3.);doorway((x1,U_,z0),Zz,1.2,1.3,2.9,crest=False);doorway((x0,U_,z1),-Zz,13.6,1.3,2.9,crest=False);doorway((x0,U_,z1),-Zz,4.8,1.5,3.)
    casing('trim',(x0,G,z0),X,Y,9.4,0,2.2,2.6);pass
    # zasłony okien górnych
    for s in(-1,0,1):
        c=s*5.2
        for t in(-1,1): curtain((c-t*(-.0)+(1.35 if t<0 else -.35)-(0 if t<0 else 1.),12.2,z1-.12) if False else (c+1.5 if t<0 else c-.55,12.3,z1-.10),-X,.95,4.65,tie=.62,gather=t,era=2,folds=6);curtain((c+1.5 if t<0 else c-.6,12.3,z1-.10),-X,.9,4.0,tie=.6,gather=t,era=1,folds=5,rag=.55,ny=7)
        box('gold',c,12.28,z1-.16,3.3,.14,.22,era=2);curtain((c+1.6,12.42,z1-.2),-X,3.2,.55,era=2,folds=9,amp=.05,ny=2,nx=40)
    # schody główne
    sk=range(7,16);flight(-2.,2.,2.2,-3.4,G,G+3,18,2,run=2,runw=2.2,skip=sk)
    for s in(-1,1):
        full=Polygon([(0,0),(5.6,0),(5.6,2.75),(0,.0)]);O=(s*2.,G,2.2) if s<0 else (s*2.,G,-3.4)
        T=Polygon([(0,0),(5.6,0),(5.6,2.72),(5.2,2.72),(0,.12)]);Uu=A3(0,0,-1) if s<0 else A3(0,0,1)
        if s>0: T=Polygon([(5.6-a,b) for a,b in T.exterior.coords])
        # normalna na zewnątrz: s<0 -> -x ; U=-z,V=y => (-z)x(y)= x ... odwróć
        O=(s*2.,G,-3.4) if s<0 else (s*2.,G,2.2);Uu=A3(0,0,1) if s<0 else A3(0,0,-1);T=Polygon([(0,0),(5.6,0),(5.6,.12),(.4,2.95),(0,2.95)]) if s<0 else Polygon([(0,0),(5.6,0),(5.6,2.95),(5.2,2.95),(0,.12)])
        cut=Polygon([(-.1,3.2),(-.1,.9),(.35,.7),(.8,.35),(1.5,.5),(2.2,.2),(3.0,.55),(3.45,.4),(3.45,3.2)]) if s<0 else Polygon([(5.7,3.2),(5.7,.8),(5.1,.5),(4.4,.6),(3.7,.25),(2.9,.5),(2.25,.42),(2.15,3.2)])
        poly('mwhite',O,Uu,Y,T.difference(cut),era=1);poly('mwhite',O,Uu,Y,T,era=2)
        balustrade((s*1.86,G+.0,2.12),(s*1.86,G+3.0,-3.4),'mwhite','mred',gap=((.36,.93),),posts=False,sol=False);solid(s*2-.13,s*2+.13,-3.4,2.2,G,G+1.6,3)
        for i in range(6): t=(i+.5)/6;zc=2.2-5.6*t;y=G+3*t;e=2 if .36<t<.93 else 3;osolid(s*1.9,zc,.47,.12,PI/2,y,y+1.2,e)
        # słup początkowy z posągiem i kandelabrem
        box('mred',s*2.25,G,2.55,.62,.16,.62);box('mred',s*2.25,G+.16,2.55,.50,1.0,.50);box('mwhite',s*2.25,G+1.16,2.55,.62,.12,.62,sol=True);csolid(s*2.25,2.55,.36,G,G+2.6)
        prop('gothic_statue',s*2.25,G+1.28,2.55,(0 if s>0 else 0)+s*-.35,.62,3,'#8d877c','#e9e2d2');[candlestick(s*2.25+dx,G+1.28,2.8,.34,2,1.1) for dx in(-.22,.22)]
    solid(-2,2,-3.4,-1.0,G,G+1.2,1)
    # podest
    ls=sbox(-2.4,3.4,2.4,6.);poly('mwhite',(0,G+3,0),X,-Zz,ls);poly('stucco',(0,G+2.75,0),X,Zz,sbox(-2.4,-6,2.4,-3.4));floor(-2.4,2.4,-6,-3.4,G+3,3,'stone')
    rect('mwhite',(-2.,G+2.75,-3.4),X,Y,4.,.25);rect('runner',(-1.1,G+3.012,-3.4),X,-Zz,2.2,2.6,era=2,uvs=2.2,lit='V',occ=0);solid(-2.4,2.4,-3.5,-3.4,G+2.75,G+2.9)
    # biegi boczne
    for s in(-1,1):
        sk=range(5,14) if s<0 else ();flight(s*2.4,s*7.2,-6.,-3.4,G+3,U_,18,1,run=2,runw=1.7,skip=sk)
        for e,cut in((1,None),(2,None)):
            u0=2.4;P=[(0,0),(4.8,3.),(4.8,2.75),(.3,-.08),(0,-.08)];T=Polygon(P if s>0 else [(4.8-a,b) for a,b in P]);O=(2.4,G+3,-3.4) if s>0 else (-7.2,G+3,-3.4)
            if e==1 and s<0: T=T.difference(sbox(4.8-4.8*14/18,-1,4.8-4.8*5/18,4))
            poly('mwhite',O,X,Y,T,era=e)
            sl=[(0,2.6),(math.hypot(4.8,3),2.6)];D=nz(A3(s*4.8,3,0));Wn=A3(0,0,1);L=math.hypot(4.8,3)
            seg=[(0,L)] if not(e==1 and s<0) else [(0,L*5/18),(L*14/18,L)]
            for a,b in seg:
                O2=A3(s*2.4,G+2.72,-6.)+D*a
                if s>0: rect('stucco',O2,D,Zz,b-a,2.6,era=e)
                else: rect('stucco',O2+Zz*2.6,D,-Zz,b-a,2.6,era=e)
        balustrade((s*2.4,G+3,-3.45),(s*7.2,U_,-3.45),'mwhite','mred',gap=((.28,.78),) if s<0 else (),sol=False)
        for i in range(6): t=(i+.5)/6;osolid(s*(2.4+4.8*t),-3.45,.42,.12,0,G+3+3*t,G+4.2+3*t,2 if s<0 and .28<t<.78 else 3)
        solid(min(s*2.4,s*4.2),max(s*2.4,s*4.2),-5.9,-3.4,G+2.0,G+2.7)
    # zegar
    clock(0,9.98,z0,1.34)
    # sufit z zodiakiem
    c=(0,1.4);R=5.6;hole=jag(-.6,.6,1.35,18,4,.28);sq=sbox(-R,c[1]-R,R,c[1]+R);circ=Polygon(ellip(0,c[1],R,R,64))
    full=sbox(x0,z0,x1,z1).difference(circ);poly('stucco',(0,C,0),X,Zz,full)
    for e,g in((1,circ.difference(Polygon(hole))),(2,circ)): poly('zodiac',(0,C+.22,0),X,Zz,g,era=e,uvs=2*R,uvo=(.5,.5-c[1]/(2*R)))
    strip('gold',[(x,C,z_) for x,z_ in ellip(0,c[1],R,R,64)+[ellip(0,c[1],R,R,64)[0]]],(0,.22,0),inward=(0,C,c[1]));sweep('gold',(0,C,0),X,Zz,ellip(0,c[1],R+.05,R+.05,64),[(-.16,0),(-.16,.05),(-.10,.09),(-.04,.07),(.0,.11),(.05,.06),(.05,0)][::-1],True) if False else sweep('gold',(0,C,0),X,Zz,ellip(0,c[1],R+.05,R+.05,64),[(-.05,0),(-.05,.06),(0,.11),(.04,.07),(.10,.09),(.16,.05),(.16,0)],True)
    strip('brick',[(x,C+.22,z_) for x,z_ in hole+[hole[0]]],(0,.9,0),era=1,inward=(-.6,C+.6,.6))
    for sx in(-1,1):   # kasetony po bokach
        for zc in(-3.9,0.0,3.6,7.0): frame('trim',(sx*7.6 -1.1 ,C,zc-1.2),X,Zz,0,0,2.2,2.4,[(a*1.6,b*1.8) for a,b in FR]);lathe('gold',sx*7.6,C-.10,zc,[(0,0),(.08,.01),(.2,.05),(.28,.10)],12)
    for q in(-1,1): put('wood',box_mesh(.16,.2,3.4,1.),-.7+q*.55,C+.75,.6,.2*q,1,.1*q,0,1)
    beam(-.6,C+.9,.6,1.1,(.10,-1,-.02),.05,.95);shaft((-.6,C+.2,.6),(.5,G+.6,.4),1.5,1.5,.9)
    for s in(-1,0,1): p=A3(s*5.2,U_+3.0,z1);q=p-MOON*8.;shaft(p,q,1.5,3.2,.55)
    # meble i ruina
    chandelier(0,8.55,2.9,1.55,((1.,16),(.62,8)),2,1.25,2.1)
    def crash(m): P,N,Q,I=m;P=P.copy();P[:,1]=np.where(P[:,1]<.2,.2-(.2-P[:,1])*.25,P[:,1]);P=rot(P*A3(1.05,.72,1.),.32,0,-.5);P[:,1]=np.maximum(P[:,1]+.05,.01+.02*np.sin(P[:,0]*9));return P,nz(rot(N,.32,0,-.5)),Q,I
    chandelier(.9,G+.05,4.3,1.55,((1.,16),(.62,8)),1,0,0,crash,lights=False);csolid(.9,4.3,1.15,G,G+1.,1)
    for s in(-1,1):
        for zz in(-2.6,): sconce((s*x1,G+2.4,1.2+zz+.0),A3(-s,0,0))
        for zz in(2.4,5.9): sconce((s*x1,G+2.7,zz),A3(-s,0,0),I=.9)
        for zz in(1.9,-1.2,6.1): sconce((s*x1,U_+2.3,zz),A3(-s,0,0),I=.8)
        for u in(3.6,8.6): sconce((s*u,U_+2.3,z0),Zz,I=.7)
        sconce((s*3.2,G+2.7,z1),-Zz,I=.9)
        mirror('e' if s>0 else 'w',(x0,x1,z0,z1),-2.9,G+1.25,1.3,2.6);box('mred',s*(x1-.26),G,-2.9,.5,.92,1.5,sol=True);box('mwhite',s*(x1-.28),G+.92,-2.9,.6,.06,1.66)
        for dz in(-.6,.6): candelabra(s*(x1-.3),G+.98,-2.9+dz,.45,3,.13,I=.9)
        prop('marble_bust_01',s*(x1-.3),G+.98,-2.9,-s*PI/2,1.15,3,'#9a958c')
        prop('potted_plant_02',s*8.6,G,7.9,s,1.7,2);prop('ArmChair_01',s*8.5,G,6.6 if s<0 else 1.8,-s*PI/2,1.05,3,'#402d24',sol=(.4,.4,1.))
    prop('vintage_grandfather_clock_01',-8.9,G,-4.9,PI/2,1.15,3,'#7d766b',sol=(.35,.3,2.2));prop('Sofa_01',8.6,G,-4.7,-PI/2,1.1,2,sol=(.8,.35,.9));prop('Sofa_01',7.95,G,-4.0,-2.5,1.1,1,'#5d564d',rx=0,sol=(.8,.35,.9))
    prop('dining_chair_02',3.5,G+.12,5.1,1.,1.,1,'#7d766b',rx=1.5);prop('dining_chair_02',-3.9,G,4.7,2.2,1.,1,'#7d766b');prop('dining_chair_02',-5.,G+.2,.3,.4,1.,1,'#7d766b',rz=1.55)
    # stolik z księgą gości
    prop('small_table' if False else 'gothic_coffee_table',4.6,G,7.4,0,1.,3,'#8a8175',sol=(.5,.35,.6)) if os.path.exists(W+'p/gothic_coffee_table.npz') else box('wood',4.6,G,7.4,1.1,.8,.6,sol=True)
    rubble(0.3,G,-1.6,1.9,46,h=.75,seed=3);rubble(-5.6,G,-4.6,1.7,34,h=.5,seed=6);rubble(-8.35,G,5.8,.95,26,h=.42,seed=7);csolid(-8.3,5.75,.5,G,G+.8,1);csolid(-5.6,-4.6,1.1,G,G+.9,1)
    for i,(a,b,r) in enumerate(((2.6,7.6,1.6),(-6.2,7.7,1.2),(6.3,3.2,1.3),(8.4,-1.0,.9),(-3.2,3.0,1.1),(-1.2,6.8,1.4),(4.3,-1.8,1.0),(-8.5,.5,1.1))): leafpile(a,G,b,r,.07,seed=i)
    for i,(a,b,r) in enumerate(((7.9,5.0,.9),(8.6,-2.2,.8),(3.,7.9,.9),(-3.8,7.8,1.))): leafpile(a,U_,b,r,.05,seed=i+20)
    # świeczniki stojące
    for a,b in((-4.4,7.2),(3.4,1.7),(-3.4,1.7),(6.3,-3.0),(-6.3,-3.0)): candelabra(a,G,b,1.55,6,.24,I=.85,both=False);csolid(a,b,.18,G,G+1.6,2)
    wops=dict(s=[win(o['p'],o['w'],o['h'],o['y'],1,.7) for o in [dict(p=t*5.2,w=1.7,h=3.7,y=.95) for t in(-1,1)]+[dict(p=t*5.2,w=1.9,h=4.1,y=7.0+.6+.55-G) for t in(-1,0,1)]])
    shell(x0,x1,z0,z1,G,C,wops,.72,top=Polygon([(a,-b) for a,b in jag(-.6,.6,1.9,18,4,.1)]),bot=False)
    poly('black',(0,G-.3,0),X,-Zz,sbox(x0-.7,-z1-.7,x1+.7,-z0+.7).difference(sbox(SZ[0]-.02,-SZ[4]-.02,SZ[2]+.02,-SZ[3]+.02)),lit='V');z.parts[-1]['mode']='H';shell(SZ[0],SXK,SZ[3],SZ[4],FS,G-.5,{},.33,top=False)
    probes(x0,x1,z0,z1,(FS+1.1,G+.9,G+2.6,U_+1.3,U_+3.4),1.9)
    z.box=[x0,G,z0,x1,C,z1];z.cam=[0,G+2.4,3.4];mark('start',0,G,7.6,0);mark('landing',0,G+3,-4.6);mark('clock',0,9.98,z0+.3)
    return z
def clock(x,y,zz,R=1.5,hands=True):
    O=A3(x,y,zz)
    # obramienie: promienie słońca, wieniec, kolumienki
    for i in range(24):
        a=i*PI/12;l=R*(1.62 if i%2==0 else 1.42);w=.05;d=A3(math.cos(a),math.sin(a),0);s=A3(-math.sin(a),math.cos(a),0);b=R*1.02;P=np.array([O+d*b-s*w*1.6+Zz*.05,O+d*l+Zz*.03,O+d*b+s*w*1.6+Zz*.05,O+d*b+Zz*.12]);I=[(0,1,3),(1,2,3)];n=np.cross(P[1]-P[0],P[3]-P[0]);n2=np.cross(P[2]-P[1],P[3]-P[1]);add('gold',[P[0],P[1],P[3],P[1],P[2],P[3]],nz(np.array([n,n,n,n2,n2,n2])),np.zeros((6,2)),[(0,1,2),(3,4,5)])
    sweep('gold',O+Zz*.02,X,Y,ellip(0,0,R*1.02,R*1.02,48),[(-.02,.16),(-.02,.10),(.05,.18),(.10,.12),(.14,.16),(.20,.04),(.20,0)][::-1] if False else [(-.20,0),(-.20,.04),(-.14,.16),(-.10,.12),(-.05,.18),(.02,.10),(.02,.06)],True)
    poly('dial',O+Zz*.07,X,Y,ellip(0,0,R,R,48),uvs=2*R,uvo=(.5,.5));mark('dial',x,y,zz+.10)
    # postument i skrzydła
    box('mgreen',x,y-R*1.95,zz+.18,2.6,.22,.36);box('gold',x,y-R*1.80,zz+.2,2.8,.05,.42)
    for s in(-1,1): column(x+s*(R+.45),y-R*1.77,zz+.24,R*2.5,.12,'mgreen','gold','gold',10,sol=False);lathe('gold',x+s*(R+.45),y-R*1.77+R*2.5,zz+.24,[(.09,0),(.16,.05),(.17,.14),(.10,.22),(.04,.26),(.06,.32),(0,.40)],10)
    for(a,b)in(((-R-.7,R*.98),(0,R*1.75)),((0,R*1.75),(R+.7,R*.98))):
        sweep('gold',O+Zz*.02,X,Y,[b,a],[(-.05,0),(-.05,.30),(.02,.34),(.06,.30),(.12,.36),(.12,0)][::-1] if False else [(-.12,0),(-.12,.36),(-.06,.30),(-.02,.34),(.05,.30),(.05,0)],False)
M('dial',('dial_n',),('dial',),1.,.2,.6,em=.30)
if __name__=='__main__':
    import sys;build();finish(float(sys.argv[1]) if len(sys.argv)>1 else .5)
