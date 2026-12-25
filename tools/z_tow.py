from things import *
AT=14.2
M('dialw',('dial_n','#8a8478'),('dial',),1.,.2,.5)
def wclock(side,bx,p,y,r,k=0):
    O,N=onwall(side,bx,p,y,.03);Uu=np.cross(Y,N);th=np.linspace(0,2*PI,28,endpoint=False);pp=[(0.,0.)]+[(r*k_*math.cos(t),r*k_*math.sin(t)) for k_ in(.35,.62,.79) for t in th];add('dialw',[O+N*.07+Uu*a_+Y*b_ for a_,b_ in pp],[N]*len(pp),[(a_/(2*r)+.5,b_/(2*r)+.5) for a_,b_ in pp],[(0,1+i,1+(i+1)%28) for i in range(28)]+[t_ for k_ in(1,29) for i in range(28) for t_ in((k_+i,k_+28+i,k_+28+(i+1)%28),(k_+i,k_+28+(i+1)%28,k_+(i+1)%28))]);sweep('brass' if k%2 else 'wood',O,Uu,Y,ellip(0,0,r,r,28),[(-r*.22,0),(-r*.22,.10),(-r*.08,.15),(0,.12),(.02*r,.07)],True,3,2.)
    a=.05+(k%3)*.02
    for l,w,t in((r*.52,.10,-.09),(r*.80,.07,.0-.31*1.0)): d=Uu*math.sin(t)+Y*math.cos(t);s=np.cross(N,d);add('ink',[O+N*.085-s*r*w*.5,O+N*.085+s*r*w*.5,O+N*.085+d*l],[N]*3,[(0,0),(.1,0),(.1,.3)],[(0,1,2)])
def bell(r,h): return lathe_mesh([(r,0),(r*.97,h*.05),(r*.80,h*.20),(r*.62,h*.45),(r*.55,h*.70),(r*.50,h*.86),(r*.30,h*.97),(0,h)],24)
def build():
    z=zone('tow',1536,20);b=(-21.3,-10.,-8.8,-1.8);x0,x1,z0,z1=b;H=4.6;Yy=U_;q=np.random.default_rng(31);z.keyN=.9;z.capN=22
    Wn=[win(p,1.4,2.8,.75,1,.6) for p in(-13.4,-18.)];Ww=[win(-5.3,1.6,2.9,.7,1,.6)];hc=(-19.6,-3.5)
    hs=Polygon(ellip(hc[0],hc[1],1.25,1.25,24))
    room(*b,Yy,H,dict(n=Wn,w=Ww,e=[op(-4.8,1.3,2.9,d=.3)]),wall_='damg',low='panel',hd=1.1,fl='herr',ceil='panel',base='wood',corn='wood',wood='wood',door_cas='wood',cs=.8,ceil_=False)
    full=sbox(x0,z0,x1,z1).difference(hs);poly('panel',(0,Yy+H,0),X,Zz,full,q=.7);strip('wood',[(a,Yy+H,c) for a,c in list(hs.exterior.coords)],(0,AT-Yy-H,0),inward=(hc[0],AT-1,hc[1]))
    spiral(hc[0],hc[1],Yy,AT-.015,1.05,36,PI*1.5,2*PI*1.75)
    for i,(s,p,y,r) in enumerate((('s',-11.2,2.6,.34),('s',-12.3,3.2,.26),('s',-12.4,2.1,.22),('s',-13.5,2.7,.42),('s',-14.7,3.3,.24),('s',-14.8,2.2,.30),('s',-15.9,2.8,.36),('s',-17.0,2.2,.22),('s',-17.1,3.2,.30),('n',-11.2,2.4,.38),('n',-11.4,3.4,.24),('n',-15.2,2.2,.28),('n',-15.8,3.0,.44),('n',-16.4,2.1,.22),('n',-20.4,2.6,.40),('e',-2.8,2.4,.36),('e',-7.4,2.6,.46),('e',-8.2,1.8,.22),('e',-6.6,1.9,.24),('w',-7.8,2.5,.34),('w',-8.3,3.3,.22),('w',-3.3,2.7,.36))): wclock(s,b,p,Yy+y,r,i)
    table(-14.6,-6.1,Yy,3.0,1.1,.82,'wood');table(-19.9,-7.9,Yy,1.9,.8,.85,'wood');[put('brass',gear(.10+.05*(i%4),14,.025),-15.8+i*.27,Yy+.835,-6.1+.3*math.sin(i*2.3),i,rx=PI/2) for i in range(10)];[(put('brass',gear(r_,20,.04),xx,Yy+hh,z0+.06,0),put('iron',move(lathe_mesh([(.03,-.05),(.03,.05),(0,.055)],8),0,0,0,rx=PI/2),xx,Yy+hh,z0+.06)) for xx,hh,r_ in((-20.75,1.32,.22),(-20.12,1.42,.34),(-19.18,1.46,.46))]
    candelabra(-14.0,Yy+.82,-6.2,.42,3,.13,I=1.4);candlestick(-15.6,Yy+.82,-6.4,.25,2,1.4);candlestick(-19.4,Yy+.85,-7.9,.25,2,1.4);zegarek(-13.4,Yy+.82,-6.1,.4,1.2,3,'orzech');box('trim',-15.0,Yy+.82,-5.8,.4,.006,.3,.3);mark('bench',-14.8,Yy+.86,-5.8)
    for p,r_ in((-10.45,-PI/2),): prop('vintage_grandfather_clock_01',p,Yy,-3.4+0.0,r_,1.1,3,'#7d766b',sol=(.3,.25,2.2))
    for p in(-11.8,-16.9): prop('vintage_grandfather_clock_01',p,Yy,z1-.32 if p>-13 else z1-.32,PI,1.1,3,'#7d766b',sol=(.3,.25,2.2)) if p<-13 else None
    prop('ArmChair_01',-14.6,Yy,-7.2,0,1.05,3,'#402d24',sol=(.4,.4,1.));bookcase(-16.6,z0+.2,Yy,1.4,2.6,0,.34,'wood');rect('rug',(-16.8,Yy+.012,-2.6),X,-Zz,4.0,4.0,uvs=4.,lit='V',occ=0);chandelier(-14.6,Yy+2.75,-5.0,.58,((1.,8),),2,1.2,.9)
    for w in Wn: drapes('n',b,w,'velvg',Yy)
    drapes('w',b,Ww[0],'velvg',Yy);shaft(A3(x0,Yy+2.4,-5.3),A3(x0,Yy+2.4,-5.3)-MOON*3.6,1.5,2.5,.7);debrisroom(-16,-10.6,-8.,-2.4,Yy,4,121);mark('work',-12.,Yy,-4.8)
    # ---- strych ----
    a=(-20.9,3.2,-5.8,3.0);ax0,ax1,az0,az1=a;ri=5.4;kn=1.3;zc=(az0+az1)/2;hw=(az1-az0)/2;jz=lambda s:zc+s*hw
    gap=Polygon([(-2.1,-.3),(-.8,-1.0),(.7,-.8),(1.2,.6),(.6,2.0),(-1.0,2.1),(-2.2,1.2)]);pg=-math.radians(50);pd=Polygon([(hc[0],hc[1])]+[(hc[0]+1.3*math.cos(a_),hc[1]-1.3*math.sin(a_)) for a_ in np.linspace(pg,0,8)]).intersection(hs);fl=sbox(ax0,az0,ax1,az1).difference(hs).union(pd);fp=lambda g:__import__('shapely.affinity',fromlist=['scale']).scale(g,1,-1,origin=(0,0))
    poly('plank',(0,AT,0),X,-Zz,fp(fl.difference(gap)),era=1);poly('plank',(0,AT,0),X,-Zz,fp(fl),era=2);strip('plank',[(p[0],AT,p[1]) for p in gap.exterior.coords],(0,-.3,0),era=1,inward=(-.5,AT-.1,.6))
    for (u0,u1,w0,w1,e) in((ax0,ax1,-1.0,3.0,0),):
        pass
    # podest na końcu schodów (od wschodu do 50 stopni na południe), dookoła otworu okrągła barierka
    poly('plank',(0,AT-.08,0),X,Zz,pd);strip('plank',[(hc[0],AT,hc[1]),(hc[0]+1.25*math.cos(pg),AT,hc[1]-1.25*math.sin(pg))],(0,-.08,0),inward=(hc[0]-.5,AT-.04,hc[1]+1.));strip('plank',[(hc[0],AT,hc[1]),(hc[0]+1.25,AT,hc[1])],(0,-.08,0),inward=(hc[0]+.6,AT-.04,hc[1]-1.))
    hp=lambda r_,a_,y_=0.:(hc[0]+r_*math.cos(a_),AT+y_,hc[1]-r_*math.sin(a_));A0,A1=math.radians(15),2*PI+pg
    for a_ in np.linspace(A0,A1,21): p_=hp(1.27,a_);lathe('iron',*p_,[(.013,0),(.013,.99)],5)
    for r_ in(.45,.85): p_=hp(r_,pg);lathe('iron',*p_,[(.013,0),(.013,.99)],5)
    put('wood',tube_mesh([hp(1.27,a_,1.0) for a_ in np.linspace(A0,A1,40)]+[hp(.06,pg,1.0)],.028,7));put('iron',tube_mesh([hp(1.27,a_,.52) for a_ in np.linspace(A0,A1,40)]+[hp(.06,pg,.52)],.009,5))
    for a_ in np.linspace(A0,A1,16)[:-1]+(A1-A0)/30: p_=hp(1.27*math.cos((A1-A0)/30),a_);osolid(p_[0],p_[2],1.27*math.sin((A1-A0)/30)+.02,.03,a_+PI/2,AT,AT+1.)
    p_=hp(.69,pg);osolid(p_[0],p_[2],.60,.03,pg,AT,AT+1.)
    # podłoga strychu bez otworu, pasami
    floor(ax0,-2.2,az0,hc[1]-1.25,AT,3);floor(ax0,-2.2,hc[1]+1.25,az1,AT,3)
    for i in range(10):
        za=hc[1]-1.25+i*.25;dz=za+.125-hc[1];w_=math.sqrt(max(0.,1.25**2-dz*dz));floor(ax0,hc[0]-w_,za,za+.25,AT,3);floor(hc[0]+(min(w_,(dz-.125)/math.tan(-pg)) if dz>0 else min(w_,1.10)),-2.2,za,za+.25,AT,3)
    floor(1.2,ax1,az0,az1,AT,3);floor(-2.2,1.2,az0,-1.0,AT,3);floor(-2.2,1.2,2.1,az1,AT,3);floor(-2.2,1.2,-1.0,2.1,AT,2);
    for s in(-1,1): wall('plank',*(((ax0,az0),(ax1,az0)) if s<0 else ((ax1,az1),(ax0,az1))),AT,AT+kn,[] if s<0 else [dict(u=ax1+2.3,w=1.3,h=1.29,d=.01,kind='open',nocas=1)],q=.7,solid_=False)
    solid(ax0,ax1,az0-.4,az0,AT,AT+6);solid(ax0,-2.95,az1,az1+.4,AT,AT+6);solid(-1.65,ax1,az1,az1+.4,AT,AT+6)
    rh=[sbox(9.0,1.0,11.0,3.2),sbox(17.6,2.2,19.8,4.6),sbox(3.2,2.4,4.6,4.2)]
    for s in(-1,1):
        d=nz(A3(0,ri-kn,-s*hw));L=math.hypot(ri-kn,hw);sh=sbox(0,0,ax1-ax0,L);O=(ax1,AT+kn,jz(s)) if s>0 else (ax0,AT+kn,jz(s));Uu=-X if s>0 else X;mir=lambda g:__import__('shapely.affinity',fromlist=['scale']).scale(g,-1,1,origin=((ax1-ax0)/2,0)) if s>0 else g
        big=Polygon([(18.6,1.6),(21.6,1.2),(22.4,3.2),(21.,4.6),(18.9,4.2)]);S1=sh.difference(unary_union(rh+[big])) if s>0 else sh.difference(sbox(12.,1.2,13.4,2.6));poly('plank',O,Uu,d,mir(S1),era=1,q=.6);poly('plank',O,Uu,d,sh,era=2,q=.6)
    for g_,s in((ax0,1),(ax1,-1)):
        P=[(-hw,0),(hw,0),(hw,kn),(0,ri),(-hw,kn)];S=Polygon(P);S=S.difference(Polygon(ellip(0,2.9,.6,.6,20)));O=(g_,AT,zc);poly('brick',O,Zz*(-1 if g_==ax0 else 1),Y,S,q=.6);solid(g_-(.4 if g_==ax0 else 0),g_+(.4 if g_==ax1 else 0),az0,az1,AT,AT+6)
    for i in range(8):   # wiązary
        xx=ax0+1.5+i*3.2
        if xx>ax1-.3: continue
        for s in(-1,1): d=A3(0,ri-kn-.1,-s*hw);l=np.linalg.norm(d);c=A3(xx,AT+kn-.1,jz(s))+d/2;put('wood',box_mesh(.16,.18,l,1.2),*c,ry=0,rx=s*math.atan2(ri-kn,hw));lathe('wood',xx,AT,jz(s)-s*.25,[(.09,0),(.09,kn+.1)],4)
        box('wood',xx,AT+2.75,zc,.16,.18,hw*1.25,sub=1.2);box('wood',xx,AT+2.9,zc,.15,ri-3.0,.15)
    q=np.random.default_rng(77)
    box('brick',-12.6,AT,-3.2,1.1,5.2,.9,sol=True);box('brick',-7.2,AT,1.2,1.0,5.,.9,sol=True);box('brick',2.2,AT,-3.6,.9,5.,.9,sol=True)
    for (p,xx,zz,r_,s,so) in(('GothicCommode_01',-15.6,2.3,PI,1.,(.6,.3,1.)),('ArmChair_01',-10.2,2.0,2.6,1.,(.4,.4,1.)),('Rockingchair_01',-9.4,-4.6,.6,1.,(.35,.45,1.)),('GothicCabinet_01',-5.2,-5.3,0,.8,(.86,.42,2.)),('horse_statue_01',-14.9,-4.9,.7,2.6,None),('Sofa_01',-16.9,-5.1,.1,1.,(.8,.35,.8)),('marble_bust_01',-7.4,-4.9,.4,1.6,None)): prop(p,xx,AT,zz,r_,s,3,'#8a8175','#b8a890',sol=so)
    for i,(xx,zz) in enumerate(((-11.0,-4.9),(-10.5,-.2),(-4.4,2.1),(-3.6,-4.8),(-16.2,-.6),(-18.,1.9),(1.9,2.0))): prop('wooden_crate_01',xx,AT,zz,i*.7,1.15,3,'#8a7f70',sol=(.44,.24,.7));prop('wooden_crate_01',xx+.04,AT+.39,zz,i*.7+.2,1.05,3,'#8a7f70') if i%2 else basket(xx,AT+.39,zz,i,1.3,None)
    prop('treasure_chest',-8.7,AT,2.35,PI-.15,1.15,3,'#8a7f70',sol=(.48,.27,.62));prop('vintage_suitcase',-12.0,AT,-4.75,.1,.85,3,'#8a7f70',sol=(.75,.2,.6));prop('vintage_suitcase',-6.0,AT,2.45,PI+.2,.8,3,'#8a7f70',sol=(.7,.2,.6));rockhorse(-13.2,AT,-1.9,2.2,4.);osolid(-13.2,-1.9,.2,.5,2.2,AT,AT+1.);oillamp(-8.7,AT+.70,2.3,.45,2.0)
    for i,(xx,zz) in enumerate(((-13.6,1.8),(-6.0,-3.4),(-17.4,1.0))): curtain((xx-.5,AT+1.5,zz),X,1.0,1.5,'trim',era=3,folds=3,amp=.16,ny=6,nx=14);curtain((xx+.5,AT+1.5,zz-.02),-X,1.0,1.5,'trim',era=3,folds=3,amp=.16,ny=6,nx=14);csolid(xx,zz,.35,AT,AT+1.6);lathe('trim',xx,AT+1.38,zz,[(.30,0),(.2,.14),(.12,.24),(0,.3)],8)
    beam(-2.0,AT+4.6,2.4,1.25,-MOON,.05,1.);shaft((-1.3,AT+4.2,1.7),(1.2,AT,-.6),1.8,2.4,1.);[beam(xx,AT+3.6,1.6,.9,-MOON,.05,1.) or shaft((xx,AT+3.4,1.5),(xx+2.4,AT,-.5),1.4,1.9,.8) for xx in(-11.0,-2.4+-.0-7.+7.)] if False else [beam(xx,AT+3.4,1.7,.95,-MOON,.05,1.) or shaft((xx,AT+3.2,1.6),(xx+2.2,AT,-.2),1.3,1.8,.8) for xx in(-11.0,-16.6)]
    for xx,zz in((-13.4,.6),(-6.2,-.8),(1.4,1.6)): candlestick(xx,AT,zz,.3,2,2.2)
    # ---- wieża ----
    T0,T1,V0,V1=-2.9,2.9,3.3,9.1;PF=AT+7.2;TT=AT+13.4;t=(T0,T1,V0,V1)
    dc=PF+1.75;R=1.45
    for s,(p,c) in sides(*t).items():
        O,Uu,L=basis(s,*t,AT);cut=Polygon(ellip(L/2,dc-AT,R,R,40)).union(Polygon(arch.archpath(L/2,TT-AT-2.6,1.6,2.0)));ops=[dict(u=.6,w=1.3,h=2.2,d=.3,kind='door',rm='wood')] if s=='n' else []
        if s=='n': cut=Polygon(ellip(L/2,dc-AT,R,R,40)).union(Polygon(arch.archpath(L/2,TT-AT-2.6,1.6,2.0)))
        wall('brick',p,c,AT,TT,ops,cut=cut,q=.75);cc=O+Uu*L/2+Y*(dc-AT);N=np.cross(Uu,Y);strip('stone',[cc+Uu*R*math.cos(k)+Y*R*math.sin(k) for k in np.linspace(0,2*PI,41)],-N*.45,inward=cc);poly('dial',cc-N*.4,-Uu if False else Uu,Y,ellip(0,0,R,R,40),uvs=2*R,uvo=(.5,.5),lit='V');sweep('brass',cc,Uu,Y,ellip(0,0,R,R,40),[(-.16,0),(-.16,.08),(-.04,.12),(.04,.05)],True)
        beam(*(cc-N*.3+Y*.0),.9,N*1.+Y*-.35+Uu*.1,.18,.55);[put('ink',box_mesh(.10,l,.03,9),*(cc-N*.36+(Uu*math.sin(g)+Y*math.cos(g))*l*.42),ry=math.atan2(N[0],N[2]),rz=-g) for l,g in((.8,-.07),(1.2,.0-.31*1.0))] if False else None
        for k in(-1,1): pa=O+Uu*(L/2)+Y*(TT-AT-2.6)
    rect('flag',(T0-.0+.0+.0-.0-.0+.6-.65+.0,AT,V0),X,Zz*1. if False else -Zz,1.3,.3);floor(-2.95,-1.65,3.0,3.3,AT,3)
    poly('flag',(0,AT,0),X,-Zz,sbox(T0,-V1,T1,-V0));floor(T0,T1,V0,V1,AT,3,'stone')
    st=dict(m='stone',ri='stone');w=1.1;r=2.4
    flight(T0,T0+w,V0+w,V1-w,AT,AT+r,12,2,**st);rect('stone',(T0,AT+r,V1),X,-Zz,w,w);floor(T0,T0+w,V1-w,V1,AT+r,3,'stone')
    flight(T0+w,T1-w,V1-w,V1,AT+r,AT+2*r,12,1,**st);rect('stone',(T1-w,AT+2*r,V1),X,-Zz,w,w);floor(T1-w,T1,V1-w,V1,AT+2*r,3,'stone')
    flight(T1-w,T1,V1-w,V0+w,AT+2*r,PF,12,2,**st);floor(T1-w,T1,V0,V0+w,PF)
    for O,D,l in(((T0+w,AT-.18,V0+w),A3(0,r,V1-V0-2*w),0),((T0+w,AT+r-.18,V1-w),A3(T1-T0-2*w,r,0),0),((T1-w,AT+2*r-.18,V1-w),A3(0,r,-(V1-V0-2*w)),0)):
        l=float(np.linalg.norm(D));n=np.cross(Y,D);n=nz(n);O=A3(*O);d=D/l;c=O+D/2;side=A3(0,6.2,0);
        S=A3(-1,0,0) if abs(D[0])<.1 and O[0]<0 else A3(1,0,0) if abs(D[0])<.1 else A3(0,0,1);P0=O if True else O;rect('wood',P0,d,Y,l,.32,lit='V');rect('wood',P0+D,-d,Y,l,.32,lit='V');rect('wood',O+S*0,d,S,l,w,lit='V');rect('wood',O+S*w,d,-S,l,w,lit='V')
        put('wood',tube_mesh([O+Y*1.2,O+D+Y*1.2],.035,6));[lathe('iron',*(O+D*k/9+Y*.2),[(.014,0),(.014,1.)],4) for k in range(10)]
    for k in range(4):
        zz=V0+w+(V1-V0-2*w)*(k+.5)/4;solid(T0+w-.04,T0+w+.05,zz-.46,zz+.46,AT+r*(k+.5)/4-.2,AT+r*(k+.5)/4+1.3);solid(T1-w-.05,T1-w+.04,zz-.46,zz+.46,PF-r*(k+.5)/4-.2,PF-r*(k+.5)/4+1.3);xx=T0+w+(T1-T0-2*w)*(k+.5)/4;solid(xx-.46,xx+.46,V1-w-.05,V1-w+.04,AT+r+r*(k+.5)/4-.2,AT+r+r*(k+.5)/4+1.3)
    sh=sbox(T0,V0,T1-w,V1).union(sbox(T1-w-.01,V0,T1,V0+w)).difference(sbox(-.8,5.5,.6,6.9));poly('plank',(0,PF,0),X,-Zz,fp(sh));poly('plank',(0,PF-.2,0),X,Zz,sh);floor(T0,T1-w,V0,5.5,PF);floor(T0,T1-w,6.9,V1,PF);floor(T0,-.8,5.5,6.9,PF);floor(.6,T1-w,5.5,6.9,PF);solid(-.8,.6,5.5,6.9,PF-.1,PF+1.2)
    balustrade((T1-w,PF,V0+w),(T1-w,PF,V1),'iron','wood',posts=False,step=.3,h=1.);[balustrade(p,c,'iron','wood',posts=False,step=.3,h=1.,sol=False) for p,c in(((-.8,PF,5.5),(.6,PF,5.5)),((-.8,PF,6.9),(.6,PF,6.9)),((-.8,PF,5.5),(-.8,PF,6.9)),((.6,PF,5.5),(.6,PF,6.9)))]
    # mechanizm zegara: rama i koła (ruchome)
    for s in(-1,1): box('iron',-.1+s*.95,PF,6.2,.10,1.75,1.5)if False else None
    for zz in(5.75,6.65):
        for s in(-1,1): box('iron',-.1+s*1.0,PF,zz,.09,2.4,.09)
        box('iron',-.1,PF+2.35,zz,2.1,.09,.09);box('iron',-.1,PF+1.05,zz,2.1,.07,.07)
    for n_,xx,yy,zz,r_,k in(('g0',-.1,1.7,5.85,.78,30),('g1',.62,2.25,5.98,.30,14),('g2',-.80,1.05,5.98,.36,16),('g3',.5,.85,6.30,.52,22),('g4',-.35,2.35,6.42,.42,18)):
        with obj(n_,xx,PF+yy,zz): put('brass',gear(r_,k,.07))
        put('iron',move(lathe_mesh([(.028,0),(.028,.90)],8),0,0,0,rx=PI/2),xx,PF+yy,5.75)
    with obj('pend',-.1,PF+1.0,6.2): put('brass',tube_mesh([(0,0,0),(0,-4.4,0)],.025,6));put('brass',move((lambda m:(m[0][:,[0,2,1]],m[1][:,[0,2,1]],m[2],m[3][:,::-1]))(lathe_mesh([(0,-.07),(.30,-.05),(.36,0),(.30,.05),(0,.07)],20)),0,-4.6,0))
    with obj('bell',0,TT-2.9,6.2): put('brass',bell(.95,1.35))
    with obj('clap',0,TT-1.7,6.2): put('iron',tube_mesh([(0,0,0),(0,-1.3,0)],.03,6));put('iron',lathe_mesh([(0,-1.5),(.11,-1.4),(.12,-1.3),(0,-1.18)],10))
    box('wood',0,TT-1.55,6.2,5.8,.24,.26);poly('plank',(0,TT,0),X,Zz,sbox(T0,V0,T1,V1));mark('mech',-.1,PF+1.3,5.6);mark('top',-1.8,PF,8.2)
    for i in range(4): xx,zz=(-2.6,3.6) if i==0 else (-2.6,8.7) if i==1 else (1.4,3.55) if i==2 else(-2.6,3.7);candlestick(xx,(AT if i==3 else PF),zz,.3,2,2.4)
    candle(-.1,PF+2.9,6.2,3.);candle(0,AT+3.2,6.2,4.);[lathe('iron',xx,PF,zz,[(.10,0),(.12,.05),(.12,.3),(.05,.36),(0,.4)],8) for xx,zz in((-2.5,6.2),(-2.4,4.6))]
    # szczelność
    shell(*b,Yy,Yy+H,dict(n=Wn,w=Ww),.62,top=False)
    for (u0,u1,w0,w1,yy,up) in((x0-.7,x1+.7,z0-.7,az0,Yy+H+.3,1),(x0-.7,x1+.7,-1.9,z1+.7,Yy+H+.3,1)): hidden((u0,yy,w1),X,-Zz,u1-u0,w1-w0)
    for s in(-1,1): hidden((ax0-.5,AT-.35,az1+.5),X,-Zz,ax1-ax0+1,az1-az0+1) if s<0 else None
    for s,(p,c) in sides(ax0-.0,ax1+.0,az0,az1).items():
        O,Uu,L=basis(s,*a,AT);N=np.cross(Uu,Y);h_=kn if s in 'ns' else 7
        if s in 'ns': rect('black',O-N*.4-Uu*.4-Y*.3,Uu,Y,L+.8,h_+.3,lit='V');cur().parts[-1]['mode']='H'
    hidden((T0-.6,AT-.1,V1+.6),X,-Zz,7.,7.);hidden((T0-.6,TT+.05,V0-.6),X,Zz,7.,7.)
    z.box=[x0,Yy,z0,x1,Yy+H,z1];z.cam=[-13.,Yy+2.1,-3.6];probes(x0,ax1,z0,V1,(Yy+1.,Yy+2.6,AT+1.,AT+2.8,PF+1.4),2.3)
    return z
if __name__=='__main__':
    import sys;build();finish(float(sys.argv[1]) if len(sys.argv)>1 else .5)
