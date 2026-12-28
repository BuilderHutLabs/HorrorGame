from things import *
from z_nurs import tube
def glob(x,y,z):
    """globus na osi: osobny obiekt, bo potrafi się obracać"""
    with obj('glob',x,y,z,0): put('globe',lathe_mesh([(.40*math.sin(t),-.40*math.cos(t)) for t in np.linspace(0,PI,25)],44,80),0,0,0,uvm=1.)
def luneta(x,y,z,ry=0.):
    """mosiężna luneta na drewnianym trójnogu, patrzy na południe przez okno"""
    h=1.36;pt=-.10;D=A3(math.sin(ry)*math.cos(pt),math.sin(pt),math.cos(ry)*math.cos(pt));C=A3(x,y+h,z);at=lambda t:tuple(C+D*t)
    for a in(.5,.5+2*PI/3,.5+4*PI/3):
        f=(x+.40*math.sin(a),y,z+.40*math.cos(a));k=(x+.045*math.sin(a),y+h-.13,z+.045*math.cos(a));put('orzech',tube_mesh([f,k],.019,7));m=tuple(np.array(f)*.45+np.array(k)*.55);put('brass',tube_mesh([m,(x,m[1]-.02,z)],.007,5));lathe('brass',f[0],y,f[2],[(.012,0),(.026,.012),(.026,.05),(.02,.06)],8)
    lathe('brass',x,y+h-.20,z,[(0,0),(.05,.01),(.062,.05),(.05,.10),(.026,.12),(.026,.17)],14)
    for t0,t1,r in((-.52,-.40,.020),(-.40,-.12,.030),(-.12,.40,.041),(.40,.47,.050)): put('brass' if r!=.041 else 'mred',tube_mesh([at(t0),at(t1)],r,14))
    for t,r in((-.525,.026),(-.40,.036),(-.12,.047),(.12,.047),(.40,.054),(.475,.055)): put('brass',tube_mesh([at(t-.008),at(t+.008)],r,14))
    put('glass',tube_mesh([at(.476),at(.479)],.046,14));put('brass',tube_mesh([tuple(C+A3(-.075,-.01,-.25)),tuple(C+A3(.075,-.01,-.25))],.008,6))
    csolid(x,z,.26,y,y+1.5);mark('luneta',x,y+h,z)
def katalog(x,y,z):
    """szafka katalogowa: trzydzieści małych szuflad, jedna wysunięta"""
    W_,H_,D_=.92,1.16,.44;box('orzech',x,y+.10,z,W_,H_-.10,D_,sol=False);box('orzech',x,y+H_,z,W_+.08,.04,D_+.06);box('orzech',x,y,z,W_-.06,.10,D_-.06);osolid(x,z,W_/2,D_/2+.02,0,y,y+1.5)
    n,m=5,6;w,h=(W_-.08)/n,(H_-.20)/m;zf=z-D_/2
    for i in range(n):
        for j in range(m):
            a=x-W_/2+.04+w*(i+.5);b=y+.14+h*j;op_=(i,j)==(1,4);dz=.20 if op_ else 0
            box('wood',a,b+.006,zf-.008-dz,w-.014,h-.014,.018,faces='xXyYz');box('brass',a,b+h*.52,zf-.020-dz,w*.56,.034,.006,faces='xXyYz');box('kartki',a,b+h*.52+.004,zf-.0245-dz,w*.46,.024,.003,faces='z');lathe('brass',a,b+h*.24,zf-.030-dz,[(.012,-.012),(.012,.012)],8)
            if op_:
                for s_ in(-1,1): box('wood',a+s_*(w/2-.016),b+.010,zf-.10,.010,h*.62,.20)
                box('wood',a,b+.008,zf-.10,w-.03,.008,.20)
                for k in range(15): box('kartki',a,b+.018,zf-.018-k*.0115,w-.046,h*(.66+.05*((k*7)%3)),.0022,rx=.10)
    candelabra(x+.26,y+H_+.04,z,.42,3,.11,I=1.);prop('book_encyclopedia_set_01',x-.20,y+H_+.04,z+.02,2.9,.9,3,'#8a8175');mark('katalog',x-.18,y+.9,zf-.1)
def build():
    z=zone('lib',1024,22);H=10.6;b=(-21.3,-10.,-1.2,8.8);x0,x1,z0,z1=b
    W=[win(p,1.7,7.6,.9,1,.7,ny=9) for p in(-13.1,-18.2)]
    room(*b,G,H,dict(s=W,e=[op(4.,1.9,3.5,d=.3),op(4.,1.5,3.,y=U_-G,d=.3,nocas=1)],w=[op(5.7,1.5,3.0,d=.7,nocas=1)],n=[op(-12.2,1.2,2.6,d=.3)]),wall_='panel',low='panel',hd=0,fl='herr',ceil='panel',base='wood',corn='wood',wood='wood',door_cas='wood',broken=.4)
    for o in W: drapes('s',b,o,'velvg',G)
    # kasetony
    for i in range(4):
        for j in range(3): a,c_=x0+1.6+i*2.7,z0+1.75+j*3.25;frame('gold',(0,G+H,0),X,Zz,a-1.15,c_-1.4,2.3,2.8,[(p*1.6,v*2.) for p,v in FR]);lathe('gold',a,G+H-.09,c_,[(0,0),(.08,.01),(.2,.05),(.26,.09)],10)
    # galeria na wysokości U_
    gw=1.6;ge=U_-.6;gx0,gx1,gz0=x0+gw,x1-gw,z0+gw;zb,xb=7.1,-16.95   # krawędzie galerii; balkon przy zachodnim oknie: z zb..z1, x gx0..xb
    sh=sbox(x0,z0,x1,z1).difference(sbox(gx0,gz0,gx1,z1+1)).union(sbox(gx0-.01,zb,xb,z1))
    fl=__import__('shapely.affinity',fromlist=['scale']).scale(sh,1,-1,origin=(0,0));poly('wood',(0,ge,0),X,-Zz,fl);poly('wood',(0,ge-.16,0),X,Zz,sh)
    for a in((x0,gx0,z0,z1),(gx1,x1,z0,z1),(gx0,gx1,z0,gz0),(gx0,xb,zb,z1)): floor(*a,ge)
    sweep('gold',(0,ge-.20,0),X,-Zz,[(xb,-z1),(xb,-zb),(gx0,-zb),(gx0,-gz0),(gx1,-gz0),(gx1,-z1)],[(0,0),(.03,.02),(.03,.18),(.06,.22),(0,.24)],False)
    # schody na galerię: proste i szerokie, od strony sieni w górę na zachód, z poręczą po obu stronach
    fx,tz0,tz1=-13.0,gz0+.16,gz0+1.36;run_=fx-gx0;ris=ge-G;hl=lambda x:G+ris*(fx-x)/run_
    flight(fx,gx0,tz0,tz1,G,ge,28,1,'wood',3,run=2,runw=.78,ri='wood',kd='wood')
    lo_=.24;xk=-15.75                                         # policzek; do xk pod biegiem jest zabudowa
    P=[(fx,G),(fx,G+.27),(gx0,ge+.27),(gx0,ge-lo_),(fx-run_*lo_/ris,G)]
    for zc,sg in((tz1,1),(tz0,-1)):
        for k in(0,1):
            n=sg if k else -sg;zz=zc+(.06*sg if k else 0);q=[(a if n>0 else -a,c_) for a,c_ in P]
            poly('wood',(0,0,zz),X*n,Y,q if n<0 else q[::-1])
        d=nz(A3(-run_,ris,0));L_=math.hypot(run_,ris);za=min(zc,zc+.06*sg);rect('wood',(fx,G+.27,za+.06),d,-Zz,L_,.06) if False else rect('wood',(fx,G+.27,za),Zz,d,.06,L_)
    d=nz(A3(-run_,ris,0));xs=fx-run_*lo_/ris;rect('wood',A3(xs,G,tz1+.06),d,-Zz,math.hypot(xs-gx0,hl(gx0)-lo_-G),tz1-tz0+.12)
    T=[(xs,G),(xk,hl(xk)-lo_),(xk,G)]
    for zz,n in((tz1+.045,1),(tz0-.045,-1)):
        q=[(a*n,c_) for a,c_ in T];poly('panel',(0,0,zz),X*n,Y,q if Polygon(q).exterior.is_ccw else q[::-1])
    rect('panel',(xk,G,tz0-.045),Zz,Y,tz1-tz0+.09,hl(xk)-lo_-G);frame('wood',(xk-.004,G,tz0),Zz,Y,.12,.14,tz1-tz0-.24,hl(xk)-lo_-G-.34,[(p*.7,v*.7) for p,v in FR])
    for i in range(6):
        xa=fx-(fx-xk)*i/6;solid(fx-(fx-xk)*(i+1)/6,xa,tz0-.06,tz1+.06,G,max(G+.12,hl(xa)-.05))
    balustrade((fx,G,tz1+.03),(gx0,ge,tz1+.03),'iron','wood',posts=False,step=.239,h=.98)
    xr=fx-run_*(ris-1.24)/ris;balustrade((fx,G,tz0-.03),(xr,hl(xr),tz0-.03),'iron','wood',posts=False,step=.239,h=.98)
    for zz in(tz1+.03,tz0-.03): lathe('wood',fx+.06,G,zz,[(.11,0),(.11,.16),(.085,.20),(.07,.40),(.085,.62),(.07,.84),(.085,1.06),(.12,1.12),(.12,1.17),(0,1.17)],14);csolid(fx+.06,zz,.13,G,G+1.5)
    lathe('brass',fx+.06,G+1.17,tz0-.03,[(0,0),(.05,.01),(.03,.05),(.075,.12),(.09,.19),(.07,.26),(0,.29)],16);oillamp(fx+.06,G+1.17,tz1+.03,.62,2.0)
    # balustrady galerii: otwarta tylko tam, gdzie dochodzą schody
    for a,c_ in(((gx0,ge,zb),(gx0,ge,tz1+.03)),((gx0,ge,gz0),(gx1,ge,gz0)),((gx1,ge,gz0),(gx1,ge,z1-.05)),((gx0,ge,zb),(xb,ge,zb)),((xb,ge,zb),(xb,ge,z1-.05))): balustrade(a,c_,'iron','wood',posts=True,step=.30,h=.95)
    solid(gx0-.1,gx0+.1,gz0,tz0-.02,ge-.2,ge+1.3)
    for a in(gx0,gx1):
        for c_ in(gz0,2.9 if a>gx0 else 3.6,z1-.4): column(a,G,c_,ge-G-.2,.115,'wood','gold','wood',14,.9,flute=1)
    column(xb-.12,G,zb+.12,ge-G-.2,.115,'wood','gold','wood',14,.9,flute=1)
    luneta(-18.2,ge,8.12,.0);katalog(-10.98,ge,8.56)
    # regały: parter i galeria
    def row(side,y,h,lst,d=.36,**k):
        for p,w in lst: O,N=onwall(side,b,p,y,d/2+.02);bookcase(O[0],O[2],y,w,h,math.atan2(N[0],N[2]),d,'wood',**k)
    lo=ge-G-.42;up=G+H-ge-.95
    row('n',G,lo,[(-19.6,2.9),(-16.4,2.9),(-14.05,1.6)]);row('w',G,lo,[(.5,2.8),(3.3,2.6),(7.7,1.9)]);row('e',G,lo,[(.4,2.9),(6.9,3.2)]);row('n',ge,up-1.2,[(-19.6,2.9),(-16.4,2.9),(-13.4,2.8)],corn=True);row('w',ge,up-1.2,[(.5,2.8),(3.5,2.9),(6.7,3.)]);row('e',ge,up-1.2,[(.6,3.),(7.,3.)])
    O_,U2_,_l=basis('e',*b,G);casing('wood',O_,U2_,Y,4.-z0,U_-G,1.5,3.)
    for i_ in range(3): box('wood',x1-.15-.14*(3-i_)-.02,ge+.2*i_,4.,.28*(3-i_)+.04,.2,1.62,sub=.6);box('runner',x1-.15-.14*(3-i_)-.02,ge+.2*i_+.2,4.,.28*(3-i_)+.05,.006,.9,sub=.6)
    floor(x1-.45,x1+.1,3.19,4.81,U_);ramp(x1-1.02,x1-.45,3.19,4.81,ge,U_,1)
    # przejście na galerię jest węższe niż drzwi na dole: bez tych brzegów wchodziło się w mur
    for z_ in((3.0,3.25),(4.75,5.0)): solid(x1-.02,x1+.32,*z_,ge,ge+3.7)
    # ruchomy regał-drzwi (oddzielny obiekt)
    with obj('regal',x0+.2,G,5.7,PI/2): bookcase(0,0,0,1.62,3.1,0,.38,'wood',sol=False,first=.3,empty=0);box('wood',0,0,-.205,1.62,3.1,.014,faces='z')
    for p in cur().parts:
        if p['obj']=='regal': p['mat']={'wood':'woodr','books':'booksr'}.get(p['mat'],p['mat'])
    # wyposażenie
    table(-15.7,3.9,G,2.6,1.25,.78,'wood');prop('book_encyclopedia_set_01',-16.4,G+.78,3.6,.4,1.,3,'#8a8175');prop('book_encyclopedia_set_01',-14.9,G+.78,4.2,2.,1.,3,'#8a8175');candelabra(-15.6,G+.78,3.9,.5,4,.16,I=1.3);oillamp(-14.75,G+.78,3.75,.62,2.2)
    for a,c_,r_ in((-17.6,5.3,.8),(-13.55,2.95,-2.2),(-17.6,2.85,2.3),(-13.6,5.6,-.7)): prop('ArmChair_01',a,G,c_,r_,1.05,3,'#402d24','#c9b8a8',sol=(.4,.4,1.))
    # globus
    gx,gz=-19.6,7.6;lathe('wood',gx,G,gz,[(.30,0),(.30,.05),(.06,.12),(.05,.45),(.08,.5)],10);glob(gx,G+.98,gz);sweep('brass',(gx,G+.98,gz),X,Y,ellip(0,0,.45,.45,28),[(-.02,-.02),(-.02,.02),(.02,.02),(.02,-.02)],True);csolid(gx,gz,.45,G,G+1.4)
    prop('wooden_ladder',-20.6,G,2.0,PI/2,2.4,3,'#7a7368',rx=-.12);prop('chess_set',-12.2,G+.56,7.6,.3,1.1,3,'#8a8175');table(-12.2,7.6,G,.8,.8,.56,'wood')
    # pulpit z Księgą
    lathe('wood',-15.7,G,7.3,[(.26,0),(.26,.05),(.07,.12),(.06,.85),(.10,.95)],10);box('wood',-15.7,G+1.0,7.3,.72,.04,.52,rx=-.38,ry=PI);box('trim',-15.7,G+1.05,7.28,.58,.05,.42,rx=-.38,ry=PI);mark('ledger',-15.7,G+1.12,7.3,PI);csolid(-15.7,7.3,.32,G,G+1.2)
    prop('marble_bust_01',-10.45,G+1.1,2.35,-PI/2,1.5,3,'#9a958c');box('mgreen',-10.4,G,2.35,.42,1.1,.42,sol=True)
    rect('rug',(-18.5,G+.012,6.7),X,-Zz,5.6,5.6,uvs=5.6,lit='V',occ=0);chandelier(-15.7,G+4.9,3.9,1.15,((1.,12),(.62,6)),2,2.1,4.0);prop('Chandelier_02',-15.5,G+5.6,3.9,.3,2.2,1,'#6a6258',rz=.25);wieszak('iron',-15.972,4.046,G+7.515,sufit(-15.972,4.046,G+7.6,1) or G+10.5,1,.014)
    for s,p in(('w',4.75),('e',2.35),('e',5.35),('n',-17.95),('n',-15.1)): wscon(s,b,p,G+2.5,I=1.7)
    for s,p in(('w',2.0),('w',5.1),('e',2.2),('e',5.4),('n',-17.95),('n',-15.)): wscon(s,b,p,ge+2.4,arms=2,I=1.6)
    q=np.random.default_rng(4)
    for i in range(46): a,c_=x0+.8+q.random()*9.6,z0+.8+q.random()*8.2;s=.7+.5*q.random();box(('toy_b1','toy_b2','toy_b3')[i%3],a,G+(.03 if i%7 else .05),c_,.17*s,.035,.24*s,q.random()*6,1,rx=.05*q.random(),sub=1)
    debrisroom(*b,G,7,61);rubble(-19.8,G,.8,.8,18,h=.25,seed=62)
    for p_,y_,l_ in((-13.1,G+6.6,8.6),(-18.2,G+4.4,5.6),(-18.2,G+8.1,10.)): shaft(A3(p_,y_,z1),A3(p_,y_,z1)-MOON*l_,1.6,3.4 if y_>G+5 else 2.6,.6 if p_>-14 else .45)
    z.box=[x0,G,z0,x1,G+H,z1];z.cam=[-15.7,G+2.4,4.4];probes(*b,(G+.8,G+2.4,ge+1.2),1.9);mark('regal',x0,G,5.7)
    # ---- gabinet Hrabiego ----
    c=(-21.3,-10.,-8.8,-1.8);K=5.2;W2=[win(p,1.5,3.0,1.0,1,.6) for p in(-13.4,-18.)]
    room(*c,G,K,dict(s=[op(-12.2,1.2,2.6,d=.3)],n=W2,w=[win(-5.3,1.5,3.0,1.0,1,.6)]),wall_='damr',low='panel',hd=1.1,fl='herr',ceil='stucco',corn='wood',base='wood',door_cas='wood',wood='wood',cs=.9,crest=False)
    for o in W2: drapes('n',c,o,'velvg',G)
    table(-15.6,-5.4,G,2.4,1.1,.8,'wood');prop('ArmChair_01',-15.6,G,-6.5,0,1.1,3,'#402d24',sol=(.4,.4,1.));candelabra(-14.8,G+.8,-5.5,.45,3,.13,I=1.3);prop('book_encyclopedia_set_01',-16.38,G+.8,-5.25,2.7,1.,3,'#8a8175');box('trim',-15.7,G+.80,-5.35,.42,.006,.30,.2);mark('desk',-15.7,G+.82,-5.3)
    fireplace('e',c,-5.3,G,1.6,1.3,'mgreen');painting('e',c,-5.3,G+2.78,1.5,2.1,'paint1',(.25,.04,.5,.4055),fw=.14);prop('vintage_grandfather_clock_01',-19.2,G,-2.05,PI,1.1,3,'#7d766b',sol=(.3,.25,2.2));zegarek(-10.25,G+1.38,-5.3,-PI/2,1.3,3,'orzech')
    for p,w in((-16.4,2.4),): O,N=onwall('s',c,p,G,.2);bookcase(O[0],O[2],G,w,3.4,PI,.36,'wood')
    prop('GothicCabinet_01',-20.85,G,-7.9,PI/2,.95,3,'#7a7368',sol=(.86,.42,2.2));prop('kite_shield',-21.24,G+2.6,-3.0,PI/2,1.4,3,'#7a7368');chandelier(-15.6,G+3.1,-5.2,.62,((1.,8),),2,1.2,.9);rect('rug',(-17.8,G+.012,-3.2),X,-Zz,4.4,4.4,uvs=4.4,lit='V',occ=0)
    # półka z modelami zegarów: wszystkie stoją na tej samej godzinie
    box('wood',-18.25,G+.98,-8.62,3.9,.05,.36);box('wood',-18.25,G+.93,-8.70,3.7,.05,.20)
    for xx in(-19.9,-18.25,-16.6): box('wood',xx,G+.66,-8.74,.09,.27,.12);box('wood',xx,G+.80,-8.66,.07,.13,.26)
    for i,(k_,sc) in enumerate((('s',1.),('k',.62),('s',1.18),('k',.74),('s',.92),('k',.58),('s',1.1))):
        a=-19.9+i*.55
        if k_=='s': zegar_slup(a,G+1.03,-8.60,(i%3-1)*.12,sc,3,'brass',('mgreen','mred','mwhite')[i%3])
        else: zegarek(a,G+1.03,-8.60,(i%2-.5)*.2,sc,3,('orzech','mgreen','orzech')[i%3],k=.6)
    for s,p in(('w',-7.0),('w',-3.4),('e',-7.6),('e',-2.8),('n',-15.7)): wscon(s,c,p,G+2.3,arms=2,I=.9)
    debrisroom(*c,G,5,63)
    return z
M('kartki',('trim_n','#a89a7c',1,1.),('trim','#efe2c2',1,1.),1.,.1,.2);M('globe',('globe','#403c34',1.2),('globe','#e2d6be',1.3),1.,.2,.4);M('woodr',('wood_n','#5c5854'),('wood','#b98f78'),1.6,.09,.14);M('booksr',('books_n','#4c4844'),('books',),1.45,.06,.12);M('toy_b1',('velv0','#5a4038'),('velv0','#8a2a22'),.5,.08,.1);M('toy_b2',('velv0','#3a4438'),('velv0','#24583f'),.5,.08,.1);M('toy_b3',('velv0','#544a34'),('velv0','#94702e'),.5,.08,.1)
if __name__=='__main__':
    import sys;build();finish(float(sys.argv[1]) if len(sys.argv)>1 else .5)
