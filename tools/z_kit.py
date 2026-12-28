from things import *
M('dzw',('dzw','#9c9484'),('dzw',),1.,.1,.3)
def build():
    z=zone('kit',1024,22);b=(10.,21.3,-8.8,8.8);x0,x1,z0,z1=b;H=3.3;q=np.random.default_rng(12);z.keyN=.85;z.capN=42;y=B_
    W=[win(p,1.7,1.15,2.0,.35,.7,broken=.6,ny=2) for p in(12.6,15.6,18.6)]
    room(*b,y,H,dict(s=W,e=[op(-4.7,1.3,2.25,d=.5)]),wall_='plaster',low='tiles',hd=1.45,fl='posk',ceil='brick',base=None,corn=None,panels=False,gold_='wood',kind='stone',head=False,door_cas='wood',win_cas='stone',ceil_=False)
    for i in range(5): a=z0+17.6/5*i;barrel('brick',x0,x1,a,a+17.6/5,y+H-.12,.42,0,8);box('iron',(x0+x1)/2,y+H-.24,a,x1-x0,.2,.16,sub=2) if i else None
    for s_ in 'senw': a_,c_=sides(*b)[s_];wall('plaster',a_,c_,y+H,y+H+.5,q=.5,solid_=False)
    # klatka schodowa z kredensu
    for a,c in(((11.35,-2.),(16.9,-2.)),((16.9,-4.1),(11.35,-4.1)),((16.9,-2.),(16.9,-4.1))): wall('plaster',a[::1],c,y,y+H+.5,q=.8,solid_=False)
    solid(11.35,16.9,-2.25,-2.,y,y+4);solid(11.35,16.9,-4.1,-3.85,y,y+4);solid(16.6,16.9,-4.1,-2.,y,y+4);wall('plaster',(10.,-4.0),(11.4,-4.0),y,y+H+.5,solid_=False);wall('plaster',(11.4,-4.1),(10.,-4.1),y,y+H+.5,solid_=False);solid(10,11.4,-4.1,-3.9,y,y+4)
    # wielkie palenisko z okapem
    O,N=onwall('w',b,4.2,y);
    for s in(-1,1): box('stone',10.45,y,4.2+s*1.95,.9,1.75,.42,sol=True)
    box('stone',10.45,y+1.75,4.2,1.0,.34,4.4);P=[(10.0,y+2.09),(11.0,y+2.09),(10.55,y+H+.1),(10.,y+H+.1)]
    for s in(-1,1): poly('plaster',(0,0,4.2+s*2.1),X if s>0 else -X,Y,P if s>0 else [(-a,c) for a,c in P][::-1],lit='V')
    d=nz(A3(-.45,H-1.99,0));grid('plaster',(11.0,y+2.09,6.3),-Zz,d,4.2,math.hypot(.45,H-1.99),5,2);rect('soot',(10.03,y,5.95),-Zz,Y,3.5,1.75,lit='V');put('ember',lathe_mesh([(0,.16),(.4,.10),(.7,0)],12),10.5,y+.01,4.2,s=(.6,1,1.3),era=2)
    # polana na żelaznych wilkach
    for dz_ in(-.46,.46): put('iron',tube_mesh([(10.80,y+.02,4.2+dz_),(10.78,y+.13,4.2+dz_),(10.22,y+.13,4.2+dz_),(10.20,y+.02,4.2+dz_)],.016,5));lathe('iron',10.80,y,4.2+dz_,[(.05,0),(.05,.012),(.017,.03),(.017,.34),(.03,.36),(.034,.39),(.02,.425),(0,.43)],10)
    for i,(dx_,dy_,rr_,tl_,an_) in enumerate(((.10,.185,.062,1.30,.05),(-.05,.190,.070,1.24,-.04),(-.20,.180,.058,1.34,.03),(.03,.295,.060,1.15,-.12),(-.11,.300,.064,1.18,.10),(-.04,.395,.052,1.02,-.05))):
        put('bark',move(lathe_mesh([(0,-tl_/2-.002),(rr_*.92,-tl_/2),(rr_,-tl_/4),(rr_*.96,tl_/5),(rr_*.90,tl_/2),(0,tl_/2+.002)],9),0,0,0,rx=PI/2),10.52+dx_,y+dy_,4.2,an_)
    for i in range(16): v=(10.45+q.random()*.2,y+.26+q.random()*.22,4.2+(q.random()-.5)*1.1);flame(*v,2.6+q.random()*2.2)
    for i in range(4): candle(10.7,y+.45,3.6+i*.4,6.)
    for s in(-.55,.5): put('iron',tube_mesh([(10.5,y+1.75,4.2+s),(10.5,y+1.20,4.2+s)],.012,4));put('iron',tube_mesh([(10.5+.205*math.cos(t),y+.99+.215*math.sin(t),4.2+s) for t in np.linspace(0,PI,11)],.008,4));lathe('iron',10.5,y+.62,4.2+s,[(0,0),(.16,.02),(.24,.14),(.23,.30),(.19,.36),(.21,.40)],12)
    # stół i zastawa kuchenna
    table(15.4,4.2,y,5.2,1.35,.86,'plank');TY=y+.86;candelabra(15.4,TY,4.2,.4,3,.13,I=1.5);candelabra(17.2,TY,4.4,.3,2,.12,I=1.2)
    for a,c in((13.05,3.8),(15.05,3.78),(17.75,4.05),(17.5,4.62)): plate(a,TY,c,'trim',3,.9)
    basket(13.35,TY,4.42,.3,1.25,'food_apple_01',10,seed=3);prop('wooden_bowl_01',14.05,TY,3.92,.2,1.15,3,'#8a7f70');pile('food_pears_asian_01',14.05,TY+.045,3.92,6,.09,seed=4);prop('wooden_cutting_board',14.72,TY,4.5,.25,1.25,3,'#8a7f70');pile('yellow_onion',13.95,TY-.03,4.62,5,.11,seed=5);prop('jug_01',15.92,TY,4.5,.7,1.15,3,'#8a8478');prop('brass_pot_02',16.45,TY,3.88,.4,1.1,3,'#8a8272');pile('food_pomegranate_01',16.62,TY,4.55,4,.10,seed=6);pile('sweet_potato',17.15,TY+.04,4.1,6,.13,seed=7);prop('wooden_spoon',15.55,TY+.022,3.8,1.2,1.3,3,'#8a7f70');bouquet(18.0-.25,TY,4.35,.8,8,'ceramic_vase_03',.8,seed=2) if False else None
    for a,c in((13.7,5.35),(16.9,5.3),(18.55,3.9)): prop('wooden_stool_01',a,y,c,a,1.05,3,'#8a7f70');csolid(a,c,.2,y,y+.5)
    [put('roast',lathe_mesh([(0,-.07),(.06,-.066),(.10,-.045),(.128,-.012),(.13,.012),(.115,.040),(.08,.064),(.04,.074),(0,.078)],20),a_,TY+.115,c_,g_,s=(1.5,.95,.9),era=2) for a_,c_,g_ in((14.72,4.5,.25),(15.0,4.2,.9))];prop('brass_goblets',17.85,TY,3.7,.4,.85,3,'#6d5d3c')
    # piec kuchenny, kredens, zlewy
    box('tiles',20.75,y,3.6,1.1,.9,3.4,sol=True);box('iron',20.72,y+.9,3.6,1.16,.05,3.5);[lathe('iron',20.7,y+.95,2.5+k*.75,[(.18,0),(.18,.012),(0,.012)],14) for k in range(4)];[box('iron',20.19,y+.25,2.7+k*.9,.03,.36,.5) for k in range(3)];box('tiles',20.95,y+.9,5.0,.7,2.2,.6)
    prop('brass_pot_01',20.7,y+.955,3.28,.3,1.05,3,'#8a8272','#ffb090');prop('brass_pot_02',20.72,y+.955,2.5,1.2,1.05,3,'#8a8272');prop('brass_pan_01',20.68,y+.955,4.05,-1.9,1.5,3,'#8a8272','#ffb090');lit(20.3,y+.42,2.7,1.5,1.4);lit(20.3,y+.42,3.6,1.5,1.4)
    for p,w in((7.6,2.0),): bookcase(x1-.24,p,y,w,2.5,-PI/2,.4,'wood',empty=1.,first=.85)
    for i in range(15): plate(x1-.24,y+polki(2.5,.85)[i%3],6.86+.36*(i//3),'trim',3 if i%4 else 2,.75)
    for zz in(-7.9,): box('stone',14.2,y,zz-.4,3.4,.82,.8,sol=True);box('stone',14.2,y+.82,zz-.4,3.5,.08,.9)
    prop('GothicCabinet_01',19.6,y,-8.35,0,.95,3,'#6a6358','#b9a088',sol=(.86,.42,2.2));hide(19.6,y,-8.35,0);prop('GothicCabinet_01',12.0,y,8.35-.0,PI,.92,3,'#6a6358','#b9a088',sol=(.86,.42,2.2));hide(12.0,y,8.35,PI)
    for i in range(3): cask(11.0+i*.95,y,-8.25+.0,.40,.95);
    for i,(a,c,r_) in enumerate(((18.4,-6.6,.3),(17.8,-7.3,1.2),(12.6,7.4,.5),(20.7,.3,1.45))): prop('wooden_crate_01',a,y+.01,c,r_,1.05,3,'#8a7f70',sol=(.42,.21,.5));prop('wooden_crate_01',a+.03,y+.37,c-.02,r_+.12,1.0,3,'#8a7f70') if i%2==0 else pile('sweet_potato' if i==1 else 'yellow_onion',a,y+.36,c,9,.17,seed=40+i)
    [sack(a,y,c,s_) for a,c,s_ in((10.31,-.72,1.05),(10.27,-1.10,.62),(19.35,8.46,1.05),(19.92,8.49,.95),(19.64,8.02,.9))];solid(10.,10.56,-1.2,-.45,y,y+.7);solid(19.08,20.18,7.82,8.8,y,y+.7)
    # ściana zachodnia: rondle, drewno, półka ze słojami
    put('iron',tube_mesh([(10.06,y+2.12,6.55),(10.06,y+2.12,8.55)],.014,5));[prop('brass_pan_01',10.09,y+2.12-.35*s_,6.72+i*.38,PI/2,s_,3,'#8a8272','#ffa27c',met=1,rx=PI/2,key='cu') for i,s_ in enumerate((1.6,1.45,1.3,1.15,1.0))];[put('iron',tube_mesh([(10.044,y+2.118,6.72+i*.38),(10.052,y+2.140,6.72+i*.38),(10.078,y+2.142,6.72+i*.38),(10.112,y+2.122,6.72+i*.38),(10.124,y+2.090,6.72+i*.38),(10.108,y+2.074,6.72+i*.38)],.005,4)) for i in range(5)]
    logs(10.42,y,7.45,PI/2,6,9,.62,seed=8);osolid(10.42,7.45,.62,.34,PI/2,y,y+.8);prop('wooden_bucket_01',11.35,y,6.35,.6,1.,3,'#8a7f70');prop('wooden_bucket_01',16.6,y,-7.9,2.,1.,3,'#8a7f70');lathe('iron',10.9,y,2.05,[(.12,0),(.13,.02),(.12,.30),(.10,.31),(.11,.29),(.10,.02),(0,.02)],10)
    bookcase(10.24,.55,y,1.9,2.2,PI/2,.36,'wood',empty=1.,first=.5);[jars(10.24,y+polki(2.2,.5)[k],.55,1.75,PI/2,11,seed=20+k) for k in range(3)];basket(10.26,y+2.22,.1,1.2,1.1,None,k=2);basket(10.26,y+2.22,.95,.3,1.2,None)
    # u belek: szynki, czosnek, zioła
    for a,k,c in((11.3,'h',1.76),(11.75,'h',1.76),(12.25,'g',1.76),(14.7,'z',1.76),(15.2,'z',1.76),(15.7,'g',1.76),(19.9,'h',1.76),(20.35,'z',1.76),(12.0,'z',5.28),(12.6,'z',5.28),(13.5,'g',5.28),(14.3,'h',5.28),(14.85,'h',5.28),(16.0,'z',5.28),(16.6,'g',5.28),(17.5,'z',5.28),(18.1,'z',5.28),(19.0,'h',5.28)):
        s_=.9+.25*q.random()
        if k=='h': ham(a,y+3.075-.42*s_,c,s_)
        elif k=='g': garlic(a,y+2.87,c)
        else: herbs(a,y+2.91,c,1.15*s_,3 if q.random()<.6 else 2,'leafd' if q.random()<.6 else 'leaf',int(a*10))
    prop('lantern_chandelier_01',15.4,y+H-.10,4.2,.3,1.1,3,'#6a6258');wieszak('iron',15.4,4.2,y+H-.12,sufit(15.4,4.2,y+H-.05,3) or y+H+.2,3,.010);[lit(15.4+.2*math.cos(k*2.1),y+H-1.0,4.2+.2*math.sin(k*2.1),1.7) for k in range(3)];candlestick(18.45,y+.72,-6.6,.2,2,1.8);candlestick(12.6,y+.72,7.4,.2,2,1.6);candlestick(20.9,y+.98,4.6,.18,2,1.3)
    # wieszaki z rondlami: hałas po dotknięciu
    for k,(a,c,r_) in enumerate(((13.4,1.2,0),(17.6,1.4,.2),(18.9,-3.0,PI/2),(13.0,6.4,-.2),(17.4,6.6,.15),(19.4,-6.0,.9))):
        c0,s0=math.cos(r_),math.sin(r_);L=1.5;put('iron',tube_mesh([(a-c0*L/2,y+1.98,c+s0*L/2),(a+c0*L/2,y+1.98,c-s0*L/2)],.018,5));[put('iron',tube_mesh([(a+c0*L/2*s,y+1.98,c-s0*L/2*s),(a+c0*L/2*s,(sufit(a+c0*L/2*s,c-s0*L/2*s,y+2.2,3) or y+H)+.01,c-s0*L/2*s)],.008,4)) for s in(-.9,.9)]
        with obj('pan%d'%k,a,y+1.96,c,r_): [pan(-L/2+.16+i*.29,0,0,.72+.10*(i%3),'brass' if i%2 else 'iron',ry=PI/2+.3*math.sin(i*3)) for i in range(5)]
        noise(a,c,.85)
    for (a,c) in((16.0,-.4),(19.2,1.0),(12.2,-1.0)):
        noise(a,c,.6)
        for i in range(16): u,v=a+(q.random()-.5)*1.1,c+(q.random()-.5)*1.1;t=q.random()*6;poly('trim',(u,y+.012,v),A3(math.cos(t),.1,math.sin(t)),A3(-math.sin(t),.05,math.cos(t))*-1,[(0,0),(.07,.01),(.03,.08)],era=1,lit='V')
    put('iron',tube_mesh([(20.9,y+2.6,-.72),(20.9,y+2.6,-2.58)],.013,5));[put('iron',tube_mesh([(20.9,y+2.6,c_),(20.9,(sufit(20.9,c_,y+2.62,3) or y+3.3)+.01,c_)],.009,5)) for c_ in(-.85,-2.45)]
    for i in range(6): put('iron',tube_mesh([(20.9-.0*i,y+2.6,-.9-i*.3),(20.9,y+2.25,-.9-i*.3),(20.8,y+2.16,-.9-i*.3),(20.7,y+2.24,-.9-i*.3)],.01,4))
    debrisroom(11.5,20.5,-1.6,8.2,y,5,111,r=.6);rubble(14.5,y,8.1,1.,22,h=.35,seed=113)
    for w in W: beam(w['p'],y+2.75,z1+.3,.55,-MOON,.05,1.);shaft(A3(w['p'],y+2.7,z1),A3(w['p'],y+2.7,z1)-MOON*3.4,1.1,1.6,.7)
    for i,p in enumerate((13.0,15.2)): bookcase(p,-1.79,y,2.0,2.3,0,.40,'wood',empty=1.,first=.85);[plate(p-.8+.2*(k%9),y+polki(2.3,.85)[k//9],-1.76,'trim',3 if k%4 else 2,.75) for k in range(27)] if i==0 else [jars(p,y+polki(2.3,.85)[k],-1.76,1.8,0,12,seed=30+k) for k in range(3)]
    mark('foot',11.0,y,-3.0,0)
    # ---- korytarz służby ----
    c=(21.8,43.0,-5.6,-3.8);h=2.35;kw=dict(q=.8)
    poly('flag',(0,y,0),X,-Zz,sbox(21.3,3.8,43.0,5.6),q=.7);floor(21.3,43.0,-5.6,-3.8,y,3,'stone');barrel('brick',21.8,43.0,-5.6,-3.8,y+1.75,.62,0,8,24)
    dS=[dict(u=43.0-30.2,w=1.3,h=2.05,d=.3,kind='door',rm='wood')];dN=[dict(u=36.0-21.8,w=1.3,h=2.05,d=.3,kind='door',rm='wood')]
    wall('cellar',(43.0,-3.8),(21.8,-3.8),y,y+2.4,dS);wall('cellar',(21.8,-5.6),(43.0,-5.6),y,y+2.4,dN);wall('cellar',(43.0,-5.6),(43.0,-3.8),y,y+2.6,[dict(u=.9,w=1.4,h=2.5,d=.1,kind='door')]);wall('cellar',(21.8,-3.8),(21.8,-5.6),y,y+2.6,[dict(u=.9,w=1.3,h=2.25,d=.0,kind='door')])
    for i in range(3): xx=25.2+i*6.2;put('iron',tube_mesh([(21.8,y+2.06,-3.98-.1*i),(43,y+2.06,-3.98-.1*i)],.03+.012*(i==1),5))
    for xx in(24.5,29.,33.5,38.,41.5): strip('brick',[(xx+.0,y+1.75+.60*math.sin(t),-4.7+.86*math.cos(t)) for t in np.linspace(0,PI,9)],(.32,0,0),inward=(xx,y,-4.7));lampion(xx+.16,y+2.13,-4.7,.50,y+2.36,1.5)
    for xx in(26.8,40.0): beam(xx,y+2.4,-4.7,.35,(.25,-1,-.05),.05,.9);shaft((xx,y+2.35,-4.7),(xx+.5,y,-4.8),.6,.9,.8)
    # dzwonki dla służby: rząd na ścianie północnej, każdy na zwiniętej sprężynie
    bx0,bz=26.0,-5.6;box('wood',bx0+1.6,y+1.52,bz+.025,3.3,.20,.05);box('wood',bx0+1.6,y+1.72,bz+.04,3.4,.035,.08)
    for i in range(8):
        xx=bx0+.2+i*.4;pquad('dzw',(xx-.17,y+1.565,bz+.052),X*.34,Y*.10,Zz,(i/8,0,(i+1)/8,1),3,2,1);lathe('brass',xx,y+1.50,bz+.06,[(0,0),(.018,.0),(.018,.02),(0,.025)],8)
        with obj('dz%d'%i,xx,y+1.51,bz+.12,0):
            put('iron',tube_mesh([(0,0,-.10),(0,.0,-.04)]+[((.034-.0036*k)*math.sin(k*.9),-.035+(.034-.0036*k)*math.cos(k*.9),0) for k in range(8)]+[(.012,-.07,0),(.006,-.105,0)],.0042,5));put('brass',lathe_mesh([(0,0),(.012,-.004),(.018,-.018),(.026,-.045),(.040,-.066),(.047,-.074),(.043,-.076),(.036,-.066),(0,-.03)][::-1],14),.006,-.10,0);put('iron',lathe_mesh([(0,-.012),(.010,0),(0,.012)],6),.006,-.178,0)
    mark('dzw',bx0+2.6,y+1.45,bz+.1)
    # piwniczka z winem i pralnia (kryjówki)
    for (a0,a1,c0,c1,dr) in((27.,33.4,-3.5,1.6,'n'),(33.2,39.2,-11.,-5.9,'s')):
        o=op(30.2 if dr=='n' else 36.0,1.3,2.05,d=.01,nocas=1);room(a0,a1,c0,c1,y,2.9,{dr:[o]},wall_='cellar',low='cellar',hd=0,fl='flag',ceil='brick',base=None,corn=None,kind='stone',head=False,ceil_=False,sh=False,q=.7);barrel('brick',a0,a1,c0,c1,y+2.1,.78,1 if dr=='n' else 1,10)
        rect('flag',((30.2 if dr=='n' else 36.0)-.65,y,(-3.5 if dr=='n' else -5.6)),X,-Zz,1.3,.3);floor((30.2 if dr=='n' else 36.0)-.65,(30.2 if dr=='n' else 36.0)+.65,(-3.8 if dr=='n' else -5.9),(-3.5 if dr=='n' else -5.6),y,3,'stone')
    [box('wood',27.65+d,y,-.95,.16,.135,4.9) for d in(-.33,.33)]
    for i in range(4): cask(27.65,y+.12,-2.6+i*1.1,.46,1.1,PI/2);cask(27.65,y+.855,-2.05+i*1.1,.42,1.05,PI/2) if i<3 else None
    solid(27.,28.3,-3.2,1.4,y,y+1.9);bookcase(33.1,-.6,y,3.4,1.9,-PI/2,.42,'plank',empty=1.,first=.15,corn=False)
    for i in range(30): zz=-2.1+(i%10)*.33;put('mgreen',move(lathe_mesh([(0,0),(.04,.01),(.04,.19),(.014,.25),(.014,.31),(0,.31)],7),0,0,0,rx=PI/2),32.95,y+polki(1.9,.15)[i//10]+.041,zz,-PI/2,era=3)
    prop('GothicCabinet_01',30.6,y,1.18,PI,.86,3,'#6a6358','#a08a70',sol=(.86,.42,2.));hide(30.6,y,1.18,PI)
    lathe('brass',34.3,y,-10.2,[(.55,0),(.6,.1),(.6,.72),(.66,.76),(.60,.80),(.55,.76),(.55,.2),(0,.2)],16);csolid(34.3,-10.2,.62,y,y+.9)
    for i in range(3):
        put('iron',tube_mesh([(33.3,y+2.05,-7.0-i*1.1),(39.1,y+2.05,-7.0-i*1.1)],.006,3));[curtain((34.0+k*1.75,y+2.04,-7.0-i*1.1),X,1.35,1.55,'trim',era=3 if (i+k)%2 else 2,folds=2,amp=.05,ny=4,nx=10) for k in range(3)]
    box('wood',38.7,y,-10.4,.9,.8,.9,sol=True);lathe('trim',38.7,y+.8,-10.4,[(0,0),(.2,.02),(.24,.10),(.22,.11),(0,.05)],12);candlestick(38.4,y+.8,-10.2,.2,2,1.4);candlestick(28.95,y+.5,-3.05,.2,2,1.6);box('plank',28.95,y,-3.05,.5,.5,.5,.2,sol=True)
    candlestick(32.6,y,-3.1,.25,2,1.8);candlestick(28.6,y,1.2,.25,2,1.8);hide(37.6,y,-10.5,0,'pranie')
    for r_ in((21.2,-3.7,43.1,-5.7),(26.9,1.7,33.5,-3.6),(33.1,-5.8,39.3,-11.1)): hidden((r_[0],y-.05,r_[1]),X,-Zz,r_[2]-r_[0],r_[1]-r_[3]);hidden((r_[0],y+3.0,r_[3]),X,Zz,r_[2]-r_[0],r_[1]-r_[3])
    for (a,c,e,f) in((21.7,-3.7,27.,-3.7),(33.4,-3.7,43.1,-3.7),(21.7,-5.7,33.2,-5.7),(39.2,-5.7,43.1,-5.7)): d=A3(e-a,0,f-c);l=np.linalg.norm(d);rect('black',(a,y,c),d/l,Y,l,3.,lit='V');cur().parts[-1]['mode']='H'
    z.box=[x0,y,z0,x1,y+H,z1];z.cam=[14.5,y+1.9,1.6];probes(x0,43.,-11.,8.8,(y+.9,y+2.),2.1);mark('corr',22.4,y,-4.7);return z
if __name__=='__main__':
    import sys;build();finish(float(sys.argv[1]) if len(sys.argv)>1 else .5)
