from plants import *
from shapely.geometry import Point
for n in('paint1','paint2','paint3'): M(n,(n,'#66625a'),(n,),1.,.10,.22)
CR=-3.4
M('starv',('starv_n',),('starv',),3.4,.10,.22);M('plq',('plq',),('plq',),1.,.3,.4);M('plqz',('plqz',),('plqz',),1.,.3,.4)
def por():
    z=zone('por',1024,26);H=5.3;b=(-41.3,-22.7,3.,8.4);x0,x1,z0,z1=b;xs=[-39.5+3.0*i for i in range(6)];q=np.random.default_rng(5)
    W=[win(p,1.6,3.7,.55,1,.6,broken=.35) for p in xs];pit=sbox(-33.6,-z1,-30.4,-z0);jp=Polygon([(-33.6,-z1),(-30.5,-z1),(-30.1,-7.6),(-30.8,-6.7),(-30.2,-5.6),(-30.9,-4.4),(-30.4,-z0),(-33.4,-z0),(-33.9,-3.9),(-33.2,-4.8),(-34.0,-6.1),(-33.3,-7.3)])
    room(*b,G,H,dict(s=W,e=[op(5.7,1.5,3.0,d=.7)],w=[op(5.7,1.7,3.2,d=.35)]),wall_='damr',low='panel',hd=1.,fl='herr',ceil='coff',base='wood',corn='trim',wood='wood',door_cas='wood',fcut=jp)
    poly('herr',(0,G,0),X,-Zz,jp,era=2);floor(x0,-33.6,z0,z1,G,3);floor(-30.4,x1,z0,z1,G,3);floor(-33.6,-30.4,z0,z1,G,2)
    # dziura: legary, ściany dołu, gruz
    ring=[(p[0],G,-p[1]) for p in jp.exterior.coords];strip('plank',ring,(0,-.35,0),era=1,inward=(-32,G,5.7))
    for i in range(7): zz=3.4+i*.78;box('plank',-32+(q.random()-.5)*.6 if i%3==1 else -32,G-.30,zz,4.4 if i%3!=1 else 2.6,.18,.12,.02*(i-3),1,rz=.0 if i%3!=1 else .22)
    for (a,c),(e,f) in(((-34.2,z0-.2),(-29.8,z0-.2)),((-29.8,z0-.2),(-29.8,z1+.2)),((-29.8,z1+.2),(-34.2,z1+.2)),((-34.2,z1+.2),(-34.2,z0-.2))): d=A3(e-a,0,f-c);l=np.linalg.norm(d);rect('cellar',(a,B_,c),d/l,Y,l,G-.3-B_,era=1)
    rect('ground',(-34.2,B_,z1+.2),X,-Zz,4.4,5.8,era=1);rubble(-32,B_,5.7,1.9,30,h=.7,seed=12);hidden((-34.3,B_-.05,z1+.3),X,-Zz,4.6,6.)
    for o in W: drapes('s',b,o,'velvet',G,top=.25,w=.5)
    for i in range(7):
        p=min(max(-41.0+3.0*i,x0+.35),x1-.35)
        for s_ in('s','n'):
            O,Uu,L=basis(s_,*b,G);u=tou(s_,*b,dict(p=p))['u'];pilaster('mgreen',O,Uu,Y,u,0,.38,H-.62) if s_=='n' or i in(0,6) else None
            if 0<i<6 and s_=='n': wscon(s_,b,p,G+2.6,arms=2,I=.9)
    # portrety: tło (puste) i postać jako osobny obiekt
    for i,p in enumerate(xs):
        c=(i+2)%4;r_=(i+2)//4;uv=(c*.25,r_*.5,c*.25+.25,r_*.5+.5);painting('n',b,p,G+2.62,1.42,2.72,'paint2',uv,fw=.13)
        O,N=onwall('n',b,p,G+2.62,.06)
        with obj('pt%d'%i,O[0],O[1],O[2],0): pquad('paint1',(-.71,-1.36,0),A3(1.42,0,0),A3(0,2.72,0),Zz,uv,3)
        box('gold',p,G+1.02,z0+.03,.62,.13,.02);mark('pt%d'%i,p,G,z0+.5)
        if i<5: P_=p+1.5;painting('s',b,P_,G+2.62,.80,1.054,'paint3',((i%4)*.25,(i//4)*.5,(i%4)*.25+.25,(i//4)*.5+.5),fw=.09,tilt=.05*math.sin(i*2.7))
    painting('w',b,3.85,G+2.5,.82,1.08,'paint3',(.25,.5,.5,1.));painting('e',b,7.5,G+2.5,.82,1.08,'paint3',(.5,.5,.75,1.));mark('self',x0+.5,G,3.85)
    for p in(-38.,-26.0): prop('Ottoman_01',p,G,7.9,PI,1.,3,'#6e675e',sol=(.44,.31,.5))
    for p in(-36.5,-27.5): chandelier(p,G+3.1,5.7,.66,((1.,8),),2,1.25,.8)
    rect('runner',(x0+.4,G+.012,6.5),X,-Zz,8.0,1.6,uvs=1.6,lit='V',occ=0,uvr=1);rect('runner',(-29.4,G+.012,6.5),X,-Zz,6.4,1.6,uvs=1.6,lit='V',occ=0,uvr=1);rect('runner',(-33.6,G+.014,6.5),X,-Zz,4.2,1.6,uvs=1.6,lit='V',occ=0,uvr=1,era=2)
    prop('GothicCabinet_01',-40.8,G,7.6,PI/2+.0,.92,3,'#7a7368',sol=(.86,.42,2.2));hide(-40.8,G,7.6,PI/2)
    debrisroom(-29.5,x1-.5,z0,z1,G,4,81,r=.7);debrisroom(x0+.5,-34.5,z0,z1,G,4,82,r=.7)
    for w in W: shaft(A3(w['p'],G+2.9,z1),A3(w['p'],G+2.9,z1)-MOON*4.0,1.4,2.3,.55)
    z.box=[x0,G,z0,x1,G+H,z1];z.cam=[-37,G+1.7,5.7];probes(*b,(G+.8,G+2.4),1.8);return z
def rura(x,y,z,r,h,era=3,**k):
    lathe('cyna',x,y,z,[(r*.20,0),(r*.97,.17+r*1.6),(r,.19+r*1.6),(r,h),(r*.84,h),(r*.84,h-.12)],10,era,ang=50,**k)
def organy(xw,y,zc):
    """prospekt organowy na chórze, przodem na zachód (-x)"""
    q=np.random.default_rng(12);box('wood',xw-.42,y,zc,.84,1.22,5.0);O=A3(xw-.845,y,zc-2.5)
    for i in range(5): frame('gold',O,Zz,Y,.12+i*.98,.16,.80,.86,[(a*.8,b) for a,b in FR]);rect('panel',O+Zz*(.17+i*.98)+Y*.21-X*.004,Zz,Y,.70,.76,lit='V')
    box('gold',xw-.44,y+1.20,zc,.94,.05,5.12);box('wood',xw-.44,y+1.25,zc,.98,.07,5.2);yb=y+1.32
    for c,R,H,n in((-2.02,.40,2.15,7),(0.,.52,2.95,9),(2.02,.40,2.15,7)):   # wieże
        put('wood',lathe_mesh([(R*.55,-.42),(R*.95,-.10),(R*1.08,-.04),(R*1.08,.06),(0,.06)],18,a0=PI/2,a1=3*PI/2),xw-.60,yb,zc+c);lathe('gold',xw-.60-R*.55,yb-.62,zc+c,[(0,0),(.06,.05),(.09,.14),(.05,.22),(0,.23)],8)
        for i in range(n):
            a=(i/(n-1)-.5)*PI*.92;h=H*(.70+.30*math.cos(a));e=2 if q.random()<.16 else 3;px,pz=xw-.60-R*.84*math.cos(a),zc+c+R*.84*math.sin(a);rura(px,yb+.06,pz,R*.125,h,e)
            if e==2: rura(px-.05,yb+.02,pz+.03,R*.125,h*.92,1,rz=.10+.10*q.random(),rx=(q.random()-.5)*.25)
        yt=yb+.06+H+.10;put('wood',lathe_mesh([(R*1.0,0),(R*1.06,.05),(R*1.22,.16),(R*1.22,.24),(0,.24)],18,a0=PI/2,a1=3*PI/2),xw-.60,yt,zc+c);put('gold',lathe_mesh([(R*1.23,.17),(R*1.27,.20),(R*1.23,.23)],18,a0=PI/2,a1=3*PI/2),xw-.60,yt,zc+c);box('wood',xw-.31,yb,zc+c,.62,H+.40,R*2.02)
        for d in(-1,1): put('gold',tube_mesh([(xw-.62-.06*k,yt+.24-.16*k-.50*t,zc+c+d*(R*1.02+.16*math.sin(t*5)*(1-t))) for k in(0,) for t in np.linspace(0,1,9)],.030,5,r1=.012))
        lathe('gold',xw-.60-R*.5,yt+.24,zc+c,[(0,0),(.07,.02),(.04,.06),(.09,.12),(.07,.20),(.02,.25),(0,.31)],10) if c else None
    for c in(-1.02,1.02):   # pola płaskie
        box('wood',xw-.30,yb,zc+c,.52,2.0,1.10)
        for i in range(8): u=(i-3.5)*.122;h=1.10+.42*abs(i-3.5)/3.5*(1 if c>0 else 1);rura(xw-.62,yb+.0,zc+c+u,.050,h,3 if (i*7+int(c*3))%9 else 2)
        put('gold',tube_mesh([(xw-.66,yb+1.62+.20*math.cos((t-.5)*PI*2)*.5+.10,zc+c+(t-.5)*1.06) for t in np.linspace(0,1,15)],.026,5));box('wood',xw-.44,yb+1.80,zc+c,.50,.10,1.14);box('gold',xw-.46,yb+1.90,zc+c,.54,.03,1.16)
    sun((xw-.80,yb+3.72,zc),Zz,Y,-X,.30);box('wood',xw-1.02,y,zc,.36,.80,1.30);box('trim',xw-1.10,y+.80,zc,.20,.02,1.02);[box('black',xw-1.13,y+.82,zc-.48+i*.0715,.11,.012,.016) for i in range(14) if i%7 not in(2,6)];box('wood',xw-1.62,y,zc,.30,.46,.86);candelabra(xw-.98,y+.84,zc+.82,.42,3,.13,2,I=.9);candelabra(xw-.98,y+.84,zc-.82,.42,3,.13,2,I=.9)
def choragiew(x,z,m,s=1):
    """chorągiew na drzewcu przy końcu ławki"""
    lathe('wood',x,G,z,[(.028,0),(.028,3.05),(.02,3.06)],7);lathe('gold',x,G+3.05,z,[(0,0),(.035,.02),(.02,.05),(.05,.11),(.03,.18),(0,.24)],8);put('wood',tube_mesh([(x,G+2.92,z-.42),(x,G+2.92,z+.42)],.016,5));[lathe('gold',x,G+2.92,z+d,[(0,-.03),(.03,0),(0,.03)],6) for d in(-.43,.43)]
    w,h,nx,ny=.80,1.50,12,16;q=np.random.default_rng(int(abs(x*7+z*3)));cut=np.interp(np.linspace(0,1,nx+1),np.linspace(0,1,7),q.random(7))*.34
    for e in(1,2):
        P=[];UV=[]
        for j in range(ny+1):
            for i in range(nx+1):
                u,t=i/nx,j/ny*(1-(cut[i] if e==1 else 0));P.append((x+.05+.045*math.sin(u*9+t*2.2)*t**.7+.02*math.sin(u*17+1),G+2.90-t*h,z+(.5-u)*w*(1-.05*math.sin(t*3))));UV.append((m*.5+u*.5,-t))
        P=np.array(P);Q=P.reshape(ny+1,nx+1,3);N3=nz(np.cross(np.gradient(Q,axis=1),-np.gradient(Q,axis=0))).reshape(-1,3);I=[]
        for j in range(ny):
            for i in range(nx): a=j*(nx+1)+i;I+=[[a,a+nx+1,a+nx+2],[a,a+nx+2,a+1]]
        add('chor',P,N3,np.array(UV),I,e)
def epitafium(side,b,p,y,w=.95,h=1.35):
    O,N=onwall(side,b,p,y,.0);Uu=np.cross(Y,N);sh=opshape(dict(u=0,w=w,h=h,y=0,arch=w*.42));poly('mgreen',O+N*.05,Uu,Y,sh,lit='V',uvs=1.6);R=outline(dict(u=0,w=w,h=h,y=0,arch=w*.42));sweep('mwhite',O,Uu,Y,[tuple(v) for v in R],[(-.10,0),(-.10,.05),(-.05,.12),(0,.09),(.03,.05)],True,3,1.6);sweep('gold',O,Uu,Y,[tuple(v) for v in R],[(.03,.05),(.045,.075),(.06,.05)],True,3,1.6)
    sun(O+N*.06+Y*(h*.66),Uu,Y,N,.17);[box('gold',*(O+N*.055+Y*(h*(.40-.09*i))),w*(.62 if i%2 else .74),.018,.012,ry=math.atan2(-Uu[2],Uu[0]),era=3) for i in range(4)];put('gold',lathe_mesh([(0,-.18),(.05,-.14),(.09,-.05),(.16,0),(0,.01)],10),*(O+N*.05),s=(1.6,1,.6),ry=math.atan2(N[0],N[2]))
def cha():
    z=zone('cha',1536,20);b=(-60.,-42.,-6.,12.);x0,x1,z0,z1=b;T=G+9.4;E=[x0+4.5*i for i in range(5)];na,nb_=-1.5,7.5;z.keyN=1.1;z.rose=[-60.35,8.6,3.,2.2]
    well=sbox(-56.72,-3.8,-51.,-2.2);poly('poch',(0,G,0),X,-Zz,sbox(x0,-z1,x1,-z0).difference(well));pquad('plyta',(-56.72,G,3.8),X*5.72,-Zz*1.6,Y,(0,0,1,1),2,14,4)
    floor(x0,x1,z0,2.2,G,3,'stone');floor(x0,x1,3.8,z1,G,3,'stone');floor(x0,-56.72,2.2,3.8,G,3,'stone');floor(-51.,x1,2.2,3.8,G,3,'stone')
    gw=[win(p,1.5,4.2,1.6,1.5,.6,pt=1,nx=2,ny=5) for p in(-57.75,-53.25,-48.75,-44.25)];gn=[win(p,1.3,3.6,1.9,1.3,.6,pt=1,nx=2,ny=5) for p in(-53.25,-48.75)]
    R=2.2;yc=8.6-G
    wall('plaster',(x1,z1),(x0,z1),G,T,[dict(tou('s',*b,o),rm='stone') for o in gw]);wall('plaster',(x0,z0),(x1,z0),G,T,[dict(tou('n',*b,o),rm='stone') for o in gn]);wall('plaster',(x1,z0),(x1,z1),G,T,[dict(tou('e',*b,op(5.7,1.7,3.2,d=.35)),rm='stone')]);O,Uu,L=basis('e',*b,G);doorway(O,Uu,5.7-z0,1.7,3.2,cm='stone',crest=True);p=O+Uu*(5.7-z0-.85);rect('flag',p,Uu,X,1.7,.35);floor(x1,x1+.35,4.85,6.55,G,3,'stone')
    c_=Point(z1-3.,yc).buffer(R,24);wall('plaster',(x0,z1),(x0,z0),G,T,[],cut=c_);O,Uu,L=basis('w',*b,G);cc=O+Uu*(z1-3.)+Y*yc
    strip('stone',[cc+Uu*R*math.cos(a)+Y*R*math.sin(a) for a in np.linspace(0,2*PI,49)],(-.6,0,0),inward=cc);poly('rose',cc-X*.35,Uu,Y,ellip(0,0,R,R,48),uvs=2*R,uvo=(.5,.5),lit='V',occ=0);sweep('stone',cc,Uu,Y,ellip(0,0,R+.1,R+.1,40),[(-.22,0),(-.22,.08),(-.1,.16),(.02,.10),(.10,.10),(.10,0)],True)
    for i in range(12):   # maswerk
        a=i*PI/6;A=cc-X*.33+Uu*.62*math.cos(a)+Y*.62*math.sin(a);B=cc-X*.33+Uu*R*math.cos(a)+Y*R*math.sin(a);put('stone',tube_mesh([A,B],.05,5))
    put('stone',tube_mesh([cc-X*.33+Uu*.62*math.cos(a)+Y*.62*math.sin(a) for a in np.linspace(0,2*PI,21)],.06,5))
    for s,ws in(('s',gw),('n',gn)):
        O,Uu,L=basis(s,*b,G)
        for o in ws: u=tou(s,*b,o)['u'];sweep('stone',O,Uu,Y,[tuple(v) for v in outline(dict(o,u=u))],[(-.2,0),(-.2,.06),(-.08,.12),(.03,.06),(.03,0)],True);glazing(O,Uu,u,o['y'],o['w'],o['h']-1.3,0,seed=int(u*7),depth=.35,fm='iron',nx=2,ny=5,broken=.35);rect('glass',O+Uu*(u-o['w']/2)+Y*(o['y']+o['h']-1.35)-np.cross(Uu,Y)*.35,Uu,Y,o['w'],1.3,era=2,lit='V',occ=0)
    # arkady, filary, sklepienia
    ops=[dict(u=2.25+4.5*i,w=3.5,h=5.6,arch=2.1,pt=1,kind='pass') for i in range(4)]
    arcade('plaster',(x0,na),(x1,na),G,T,ops,.7,'stone');arcade('plaster',(x1,nb_),(x0,nb_),G,T,ops,.7,'stone')
    for zc,s in((na,1),(nb_,-1)):
        for i in range(5):
            for d in(.42,-.42): lathe('stone',E[i]+(.3 if i==0 else -.3 if i==4 else 0),G,zc+d,[(.34,0),(.34,.3),(.24,.42),(.22,.5),(.22,(5.9 if d*s>0 else 3.4)),(.28,(6.0 if d*s>0 else 3.5)),(.36,(6.2 if d*s>0 else 3.7)),(.36,(6.32 if d*s>0 else 3.82))],10)
    for i in range(4):
        groin('starv',E[i],E[i+1],na+.35,nb_-.35,G+6.2,3.0,5,14,r=.09);groin('starv',E[i],E[i+1],z0,na-.35,G+3.7,2.3,4,12);groin('starv',E[i],E[i+1],nb_+.35,z1,G+3.7,2.3,4,12);lathe('gold',(E[i]+E[i+1])/2,G+9.0,3.,[(0,0),(.16,.03),(.22,.12),(0,.2)],10)
    # prezbiterium i ołtarz
    for k,(d,h) in enumerate(((2.9,.16),(2.45,.32),(2.0,.48))): box('mwhite',x0+d/2,G+h-.16,3.,d,.16,6.4-.7*k);floor(x0,x0+d,3-(6.4-.7*k)/2,3+(6.4-.7*k)/2,G+h,3,'stone')
    ay=G+.48;box('mwhite',x0+1.15,ay,3.,.9,.95,2.6,sol=True);box('mwhite',x0+1.15,ay+.95,3.,1.05,.09,2.9);box('trim',x0+1.17,ay+1.040,3.,1.085,.008,2.44,era=2);curtain((x0+1.70-.02,ay+1.046,4.2),-Zz,2.4,.66,'trim',era=2,folds=11,amp=.02,ny=2,nx=40);box('wood',x0+.35,ay,3.,.5,1.5,3.4,sol=True)
    for s in(-1,1): column(x0+.62,ay+1.5,3+s*1.35,2.3,.13,'mred');[candlestick(x0+1.05,ay+1.04,3+s*(.5+.3*j),.42+.08*j,3,1.1) for j in range(3)];candelabra(x0+.7,G+.48,3+s*2.6,1.7,7,.3,I=1.);prop('gothic_statue',x0+.6,ay+.0,3+s*3.1,PI/2,.85,3,'#8d877c','#e9e2d2')
    box('gold',x0+.62,ay+3.8,3.,.5,.16,3.3);poly('gold',(x0+.60,ay+3.96,3.),-Zz,Y,[(-1.6,0),(1.6,0),(0,.85)],lit='V');lathe('gold',x0+.66,ay+4.05,3,[(0,0),(.22,.05),(.28,.2),(.2,.36),(0,.42)],12)
    box('gold',x0+.42,ay+1.7,3,.05,1.7,.12);box('gold',x0+.42,ay+2.7,3,.05,.12,.95);rect('velvb',(x0+.36,ay+1.5,4.2),-Zz,Y,2.4,2.3,lit='V')
    for i,(zz) in enumerate((-.9,.25,1.4,4.6,5.75,6.9)): candelabra(-56.5 if abs(zz-3)>1.7 else -57.15,G+(0 if abs(zz-3)>3.2 else .0),zz,1.5,3,.17,1,I=.9);candelabra(-56.5 if abs(zz-3)>1.7 else -57.15,G,zz,1.5,3,.17,2 if i in(0,2,3,5) else 2,I=.9 if i in(0,2,3,5) else 0) if i in(0,2,3,5) else None;mark('cs%d'%i,-56.5 if abs(zz-3)>1.7 else -57.15,G+1.72,zz);csolid(-56.5 if abs(zz-3)>1.7 else -57.15,zz,.2,G,G+1.6)
    # stopnie, które zapadają się w posadzkę
    n=22;w=5.72/n
    for i in range(n):
        xx=-51.-w*(i+.5)
        with obj('st%d'%i,xx,G,3.): box('stone',0,-.55,0,w-.004,.55,1.59,sub=2,era=1,faces='xXyzZ');pquad('plyta',(-(w-.004)/2,.0,.795),X*(w-.004),-Zz*1.59,Y,(1-(i+1)/n,0,1-i/n,1),1,1,3)
    for zz,Uu,ox in((2.2,X,-56.72),(3.8,-X,-51.)): rect('cellar',(ox,CR,zz),Uu,Y,5.72,G-CR,era=3)
    rect('cellar',(-51.,CR,2.2),Zz,Y,1.6,G-CR);cur().extra.append(['sink',-51.,w,n,2.2,3.8,G,CR])
    # dolny pas ścian: malowana zasłona
    for sd,cuts in(('s',[]),('n',[(12.4,14.6)]),('e',[(10.5,12.9)]),('w',[])):
        O,Uu,L=basis(sd,*b,G);Nn=np.cross(Uu,Y);u0=0
        for c0,c1 in cuts+[(L,L)]:
            k=max(1,int((c0-u0)/1.1))
            for i in range(k): a0=u0+(c0-u0)*i/k;a1=u0+(c0-u0)*(i+1)/k;pquad('kotara',O+Uu*a0+Nn*.012,Uu*(a1-a0),Y*1.55,Nn,(a0/1.55,0,a1/1.55,1),3,2,4)
            u0=c1
    # chór z organami, pod nim fresk
    ly=G+4.22;box('wood',x1-.98,ly,3.,1.96,.13,8.3);[box('wood',x1-.96,ly-.15,-.85+i*1.1,1.9,.15,.13) for i in range(8)];box('wood',x1-1.93,ly-.24,3.,.17,.40,8.3);box('gold',x1-2.02,ly-.16,3.,.03,.05,8.3);box('gold',x1-2.02,ly+.12,3.,.03,.04,8.3);box('panel',x1-1.93,ly+.16,3.,.09,.92,8.3);box('wood',x1-1.93,ly+1.08,3.,.20,.08,8.3);O=A3(x1-1.977,ly+.16,-1.15)
    for i in range(6): frame('gold',O,Zz,Y,.17+i*1.35,.10,1.20,.70,[(a*.8,c*.9) for a,c in FR]);rect('starv' if i%2 else 'velvet',O+Zz*(.23+i*1.35)+Y*.16-X*.005,Zz,Y,1.08,.58,lit='V');sun(O+Zz*(.77+i*1.35)+Y*.45-X*.02,Zz,Y,-X,.17) if i%2==0 else None
    for zz in(-.86,4.44): column(x1-1.9,G,zz,3.98,.13,'wood','gold','wood',12,.32)
    organy(x1,ly+.13,3.);pquad('fresk',(x1-.02,G+1.74,-1.05),Zz*5.4,Y*2.025,-X,(0,0,1,1),3,18,7);[sconce((x1-.02,G+2.35,zz),-X,2,2,.8) for zz in(-1.24,4.60)]
    for p in(-55.5,-51.,-46.5): epitafium('s',b,p,G+1.95)
    epitafium('n',b,-56.9,G+1.95);epitafium('n',b,-51.,G+1.95);pquad('plyta',(-47.45,G+2.80,z0+.03),X*1.9,Y*.53,Zz,(0,0,1,1),3,5,3)
    for xx,zz,mm in((-49.95,1.60,0),(-49.95,4.40,1)): choragiew(xx,zz,mm)
    # ławki
    q=np.random.default_rng(3)
    for i in range(5):
        xx=-49.8+i*1.5
        for s in(-1,1):
            zc=3+s*2.75
            if s>0 and i in(1,2): zc=3+s*2.95
            for e in(1,2):
                t=(q.random()-.5)*.5*(e==1);tip=e==1 and (i+(s>0))%4==2;rz_=-1.52 if tip else 0.
                # przewrócona ławka leży na oparciu: wszystkie części obracają się razem
                for lx,ly,lz,sx,sy,sz in((0,.42,0,.36,.05,2.5),(.2,.45,0,.05,.5,2.5),*((0,0,d,.38,.42,.06) for d in(-1.15,0,1.15))): o_=rot(A3(lx,ly,lz)[None],0,t,rz_)[0];box('wood',xx+o_[0],G+o_[1]+(.238 if tip else 0),zc+o_[2],sx,sy,sz,t,e,rz=rz_ if tip else (-.12 if lx else 0))
            osolid(xx+.06,zc,.24,1.28,0,G,G+.95)
    # konfesjonał (kryjówka)
    for d in(-.75,0,.75): box('panel',-46.5+d*1.25,G,z0+.62,.08,2.5,1.0)
    box('panel',-46.5,G,z0+.14,2.0,2.5,.06);box('wood',-46.5,G+2.5,z0+.62,2.2,.16,1.2);curtain((-46.45,G+2.4,z0+1.12),X,.85,2.0,'velvet',era=3,folds=5,amp=.04);leafdoor((-47.4,G,z0+1.12),X,.86,2.2,h if False else 'panel',both=False);osolid(-46.5,z0+.62,1.05,.55,0,G,G+2.6);hide(-46.05,G,z0+.7,0,'konfesjonał')
    for i in range(4): chandelier((E[i]+E[i+1])/2,G+4.4,3.,.7,((1.,10),),2,1.1,3.4) if i in(1,3) else None
    for xx in(E[1],E[2],E[3]):
        for zc,Nn in((na+.35,Zz),(nb_-.35,-Zz)): sconce((xx,G+2.5,zc+Nn[2]*.3),Nn,arms=2,I=.9)
    prop('Chandelier_02',-51.5,G+.15,6.2,.3,1.5,1,'#6a6258',rz=1.35);debrisroom(-59,-43,-5.5,-2.2,G,4,91);debrisroom(-59,-43,8.2,11.5,G,4,92);rubble(-44.2,G,-3.8,1.6,30,h=.6,seed=93);ivywall((x0,G,z1),-Zz,5.,5.5,260,1,9)
    for p in gw: shaft(A3(p['p'],G+4.2,z1),A3(p['p'],G+4.2,z1)-MOON*5.4,1.3,2.4,.5)
    c=A3(x0,8.6,3.);shaft(c,c-MOON*9.6,2.9,3.6,.9)
    shell(*b,G,T,dict(s=[dict(o,arch=0) for o in gw],n=[dict(o,arch=0) for o in gn],w=[win(3.,2*R+.2,2*R+.2,yc-R-.1,0,.6)]),.62,bot=False);hidden((-57,CR-.05,4.),X,-Zz,6.2,2.);hidden((x0-.7,G-.02,z0-.7+18.) ,X,-Zz,19.4,8.) if False else None
    for r_ in((x0-.7,2.2,x1+.7,z0-.7),(x0-.7,z1+.7,x1+.7,3.8),(-50.9,3.8,x1+.7,2.2)): hidden((r_[0],G-.05,r_[1]),X,-Zz,r_[2]-r_[0],r_[1]-r_[3])
    z.box=[x0,G,z0,x1,T,z1];z.cam=[-50.2,G+2.2,.6];probes(*b,(G+.8,G+2.6,G+5.5),2.2);mark('altar',x0+1.7,ay+1.05,3.);return z
OPEN=[(42,32),(32,31),(31,41),(41,40),(40,30),(30,20),(20,21),(21,22),(22,23),(32,33),(33,43),(43,44),(44,34),(34,24),(24,23),(23,13),(13,14),(14,4),(4,3),(3,2),(2,12),(12,11),(0,10),(0,1),(10,11),(1,11)]
def cry():
    z=zone('cry',1024,22);S=3.2;x0,z0=-76.,-5.;H=1.7;q=np.random.default_rng(17);z.keyN=.55;z.capN=26;isop=lambda a,c:(a,c) in OPEN or (c,a) in OPEN;x1=x0+5*S;z1=z0+5*S
    poly('stone',(0,CR,0),X,-Zz,sbox(x0,-z1,x1,-z0));floor(x0,x1,z0,z1,CR,3,'stone');rect('stone',(x1,CR,3.8+.1),X,-Zz,3.4,1.8);floor(x1,x1+3.4,2.0,4.0,CR,3,'stone')
    zn=0;NM=[]
    def niches(a,c,seed,deep=True):
        """zamknięta ściana z niszami grobowymi"""
        nonlocal zn
        a=np.array(a,float);c=np.array(c,float);L=np.linalg.norm(c-a);d=(c-a)/L;Uu=A3(d[0],0,d[1]);N=np.cross(Uu,Y);r=np.random.default_rng(seed);k=r.random()
        ops=[dict(u=L/2,w=2.0,h=.72,y=yy,arch=.22,d=.7 if deep else .34,kind='window') for yy in((.38,1.32) if k<.72 else ())]
        if seed==700:   # nisza bez trumny i bez tylnej ściany: za nią zaczyna się tunel
            O=A3(a[0],CR,a[1])+Uu*L/2;wall('cellar',a,c,CR,CR+3.3,[dict(u=L/2,w=1.1,h=.74,y=.36,d=.62,kind='window'),dict(u=L/2,w=2.0,h=.72,y=1.36,arch=.22,d=.34,kind='window')]);rect('black',O-Uu*.6+Y*.3-N*.62,Uu,Y,1.2,.9,lit='V');rect('cellar',O-Uu*1.+Y*1.36-N*.34,Uu,Y,2.,.74,lit='V');[box('wood',*(O+Uu*u_+Y*.02+N*v_),1.05,.05,.16,math.atan2(-Uu[2],Uu[0])+r_,3,sub=.6) for u_,v_,r_ in((-.1,.45,.35),(.25,.62,-.5))];return
        wall('cellar',a,c,CR,CR+3.3,ops)
        for o in ops:
            O=A3(a[0],CR,a[1])+Uu*o['u']+Y*o['y'];rect('cellar',O-Uu*1.-N*(.7 if deep else .34),Uu,Y,2.0,.74,lit='V');t=r.random() if deep else .6
            if t<.42: P=O-N*.36;box('wood',P[0],P[1],P[2],1.75,.42,.5,math.atan2(-Uu[2],Uu[0])+(r.random()-.5)*.12,3,sub=1.2)
            elif t<.8: k_=len(NM)%12;poly('plq',O-N*.05,Uu,Y,[(-1.,0),(1.,0),(1.,.70),(-1.,.70)],lit='V') if False else add('plq',[O-Uu*1.-N*.05,O+Uu*1.-N*.05,O+Uu*1.-N*.05+Y*.7,O-Uu*1.-N*.05+Y*.7],[N]*4,[(k_%2*.5,-(k_//2+1)/6),(k_%2*.5+.5,-(k_//2+1)/6),(k_%2*.5+.5,-(k_//2)/6),(k_%2*.5,-(k_//2)/6)],[(0,1,2),(0,2,3)]);NM.append([round(float(v),2) for v in(*(O+Y*.36-N*.04),math.atan2(N[0],N[2]))])
            else:
                for j in range(5): v=O-N*(.2+.3*r.random())+Uu*(r.random()-.5)*1.6;put('trim',lathe_mesh([(0,0),(.07,.02),(.095,.09),(.08,.16),(0,.19)],8),*v)
        zn+=1
    for i in range(5):
        for j in range(5):
            a0,b0=x0+i*S,z0+j*S;groin('cellar',a0,a0+S,b0,b0+S,CR+H,1.45,3,10,rib='stone',r=.06,edges=False)
            for(di,dj) in((1,0),(0,1)):
                ii,jj=i+di,j+dj
                if ii>4 or jj>4: continue
                c=(i*10+j,ii*10+jj);op_=isop(*c);ch=c[0] in(0,1,10,11) and c[1] in(0,1,10,11)
                if op_: arcade('cellar',*(((a0+S,b0+S),(a0+S,b0)) if di else ((a0,b0+S),(a0+S,b0+S))),CR,CR+3.3,[dict(u=S/2,w=2.4 if not ch else 2.7,h=2.75,arch=1.25,pt=1,kind='pass')],.42,'stone')
                elif di: niches((a0+S-.21,b0),(a0+S-.21,b0+S),i*9+j,False);wall('cellar',(a0+S+.21,b0+S),(a0+S+.21,b0),CR,CR+3.3)
                else: wall('cellar',(a0+S,b0+S-.21),(a0,b0+S-.21),CR,CR+3.3);niches((a0,b0+S+.21),(a0+S,b0+S+.21),i*9+j+300,False)
    for j in range(5):
        niches((x0,z0+(j+1)*S),(x0,z0+j*S),400+j);niches((x0+j*S,z0),(x0+(j+1)*S,z0),500+j);niches((x0+(j+1)*S,z1),(x0+j*S,z1),600+j)
        if j!=2: niches((x1,z0+j*S),(x1,z0+(j+1)*S),700+j)
    wall('cellar',(x1,z0+2*S),(x1,z0+3*S),CR,CR+3.3,[dict(u=S/2,w=1.6,h=2.6,arch=.8,d=.6,kind='pass')])
    for zz,a in((2.2,((x1,2.2),(x1+3.4,2.2))),(3.8,((x1+3.4,3.8),(x1,3.8)))): wall('cellar',*a,CR,CR+3.4)
    barrel('cellar',x1,x1+2.6,2.2,3.8,CR+2.3,.5,0,8);grid('cellar',(x1+2.6,CR+2.3,2.2),Zz,Y,1.6,2.8,3,4);solid(x1+3.4,x1+3.8,2.,4.,CR,CR+.1) if False else None
    for i in range(6):   # filary
        for j in range(6): lathe('stone',x0+i*S,CR,z0+j*S,[(.42,0),(.42,.18),(.32,.30),(.30,1.45),(.36,1.55),(.46,1.72)],8);csolid(x0+i*S,z0+j*S,.40,CR,CR+3)
    # komora Helenki: biały sarkofag dziecka, świeże zawilce, dzwon
    cx,cz=x0+S*.52,z0+S*1.5;box('mwhite',cx,CR,cz,2.4,.18,1.5,sol=True);[box('mwhite',cx,CR+.18,cz+t*.385,1.7,.62,.08) for t in(-1,1)];[box('mwhite',cx+t*.81,CR+.18,cz,.08,.62,.69) for t in(-1,1)];box('velvb',cx,CR+.18,cz,1.54,.09,.69,sub=.2);[box('velvb',cx,CR+.27,cz+t*.340,1.54,.42,.010,sub=.3) for t in(-1,1)];[box('velvb',cx+t*.765,CR+.27,cz,.010,.42,.67,sub=.3) for t in(-1,1)];put('trim',lathe_mesh([(0,-.05),(.12,-.045),(.17,-.02),(.175,.0),(.15,.03),(0,.045)],18),cx+.52,CR+.32,cz,s=(.8,1,1.45));frame('gold',(cx-.85,CR+.18,cz+.425),X,Y,.12,.12,1.46,.38,[(p*.5,v*.5) for p,v in FR]);osolid(cx,cz,.95,.52,0,CR,CR+1.)
    with obj('lid',cx,CR+.80,cz):
        box('mwhite',0,0,0,1.8,.10,.95);lathe('gold',0,.10,0,[(.17,0),(.165,.012),(.08,.022),(0,.026)],28)
        for i_ in range(16): a_=i_*PI/8;l_=.15 if i_%2 else .10;poly('gold',(0,.106,0),X,-Zz,[(math.cos(a_-.09)*.20,math.sin(a_-.09)*.20),(math.cos(a_+.09)*.20,math.sin(a_+.09)*.20),(math.cos(a_)*(.21+l_),math.sin(a_)*(.21+l_))])
        for s_ in(-1,1): box('gold',0,.10,s_*.41,1.66,.008,.022);box('gold',s_*.83,.10,0,.022,.008,.84)
    for s in(-1,1): candelabra(cx+s*1.7,CR,cz+1.5,1.3,3,.16,I=1.2)
    mark('tomb',cx,CR+.85,cz);O,N=onwall('w',(x0,x1,z0,z1),cz,CR+1.55,.02);box('wood',x0+.21,CR+.88,cz,.44,.06,1.7);[box('wood',x0+.12,CR+.64,cz+d,.26,.24,.07) for d in(-.62,.62)];box('stone',x0+.018,CR+1.16,cz,.052,.78,1.50);mark('plaque',x0+.05,CR+1.55,cz,PI/2)
    # rura głosowa: z tunelu, nad niszami północnej ściany, aż do sarkofagu
    yr=CR+2.18;P=[(x1-.02,CR+1.68,-2.86),(x1-.10,CR+1.68,-2.86),(x1-.10,yr,-2.9),(x1-.10,yr,z0+.10),(x0+.10,yr,z0+.08),(x0+.08,yr,z0+.12),(x0+.08,yr,-1.36),(x0+.08,CR+.42,-1.38),(x0+.08,CR+.42,cz-.02),(x0+.12,CR+.42,cz),(cx-.80,CR+.42,cz)]
    for a,b in zip(P[:-1],P[1:]): put('brass',tube_mesh([a,b],.034,8),bias=.01)
    for a in P[1:-1]: put('brass',lathe_mesh([(0,-.043),(.030,-.03),(.043,0),(.030,.03),(0,.043)],10),*a)
    for i in range(10): box('iron',x0+.9+i*1.6,yr-.05,z0+.05,.03,.10,.12)
    put('brass',move(lathe_mesh([(.030,0),(.032,.05),(.045,.09),(.072,.125),(.078,.13),(.070,.13),(.040,.095),(0,.07)],20),0,0,0,rz=-PI/2),cx-.80,CR+.42,cz)
    for i in range(9): a,c=x0+.25+q.random()*.14,cz-.7+1.4*q.random();lathe('leaf',a,CR+.94,c,[(.02,0),(.004,.04),(.004,.12)],4);lathe('trim',a,CR+1.05,c,[(0,0),(.035,.01),(.045,.03),(0,.02)],6)
    for (i,j) in((4,2),(3,1),(2,3),(1,3),(0,3),(3,4),(4,0)): a,c=x0+(i+.5)*S,z0+(j+.5)*S;beam(a+.4,CR+3.1,c-.3,.16,(.2,-1,-.1),.03,1.0);shaft((a+.4,CR+3.0,c-.3),(a+.95,CR,c-.6),.3,.5,.8)
    beam(cx,CR+3.1,cz,.5,(.05,-1,-.05),.05,.85);shaft((cx,CR+3.1,cz),(cx+.1,CR+.8,cz),.9,1.1,1.1)
    for (i,j) in((4,2),(2,2),(1,1),(0,0),(3,0),(4,4),(2,4),(0,4)): a,c=x0+(i+.5)*S+1.0,z0+(j+.5)*S+1.0;candlestick(a,CR,c,.12,2,1.3)
    for i in range(12): a,c=x0+q.random()*16,z0+q.random()*16;rubble(a,CR,c,.35,6,h=.05,seed=i+900)
    hidden((x0-1,CR-.05,z1+1),X,-Zz,21,18);hidden((x0-1,CR+3.35,z0-1),X,Zz,21,18)
    z.box=[x0,CR,z0,x1,CR+3.2,z1];z.cam=[x0+S*2.5,CR+1.5,z0+S*2.5];probes(x0,x1,z0,z1,(CR+1.2,),1.6);return z
if __name__=='__main__':
    import sys
    for n in sys.argv[1].split(','): dict(por=por,cha=cha,cry=cry)[n]();finish(float(sys.argv[2]) if len(sys.argv)>2 else .5)
