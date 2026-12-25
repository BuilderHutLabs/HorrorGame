from things import *
from z_nurs import tube
def glob(x,y,z):
    """globus na osi: osobny obiekt, bo potrafi się obracać"""
    with obj('glob',x,y,z,0): put('globe',lathe_mesh([(.40*math.sin(t),-.40*math.cos(t)) for t in np.linspace(0,PI,25)],44,80),0,0,0,uvm=1.)
def build():
    z=zone('lib',1024,22);H=10.6;b=(-21.3,-10.,-1.2,8.8);x0,x1,z0,z1=b
    W=[win(p,1.7,7.6,.9,1,.7,ny=9) for p in(-13.1,-18.2)]
    room(*b,G,H,dict(s=W,e=[op(4.,1.9,3.5,d=.3)],w=[op(5.7,1.5,3.0,d=.7,nocas=1)],n=[op(-12.2,1.2,2.6,d=.3)]),wall_='panel',low='panel',hd=0,fl='herr',ceil='panel',base='wood',corn='wood',wood='wood',door_cas='wood',broken=.4)
    for o in W: drapes('s',b,o,'velvg',G)
    # kasetony
    for i in range(4):
        for j in range(3): a,c_=x0+1.6+i*2.7,z0+1.75+j*3.25;frame('gold',(0,G+H,0),X,Zz,a-1.15,c_-1.4,2.3,2.8,[(p*1.6,v*2.) for p,v in FR]);lathe('gold',a,G+H-.09,c_,[(0,0),(.08,.01),(.2,.05),(.26,.09)],10)
    # galeria na wysokości U_
    gw=1.35;ge=U_-.6;sh=sbox(x0,z0,x1,z1).difference(sbox(x0+gw,z0+gw,x1-gw,z1+1))
    fl=__import__('shapely.affinity',fromlist=['scale']).scale(sh,1,-1,origin=(0,0));poly('wood',(0,ge,0),X,-Zz,fl);poly('wood',(0,ge-.16,0),X,Zz,sh)
    for a in((x0,x0+gw,z0,z1),(x1-gw,x1,z0,z1),(x0+gw,x1-gw,z0,z0+gw)): floor(*a,ge)
    sweep('gold',(0,ge-.20,0),X,-Zz,[(x0+gw,-z1),(x0+gw,-(z0+gw)),(x1-gw,-(z0+gw)),(x1-gw,-z1)][::1],[(0,0),(.03,.02),(.03,.18),(.06,.22),(0,.24)],False)
    for a,c_ in(((x0+gw,ge,z1-.05),(x0+gw,ge,z0+gw)),((x0+gw,ge,z0+gw),(x1-gw-2.0,ge,z0+gw)),((x1-gw,ge,z0+gw),(x1-gw,ge,z1-.05))): balustrade(a,c_,'iron','wood',posts=True,step=.30,h=.95)
    for a in(x0+gw,x1-gw):
        for c_ in(z0+gw,2.9,z1-.4): column(a,G,c_,ge-G-.2,.115,'wood','gold','wood',14,.9,flute=1)
    # regały: parter i galeria
    def row(side,y,h,lst,d=.36,**k):
        for p,w in lst: O,N=onwall(side,b,p,y,d/2+.02);bookcase(O[0],O[2],y,w,h,math.atan2(N[0],N[2]),d,'wood',**k)
    lo=ge-G-.42;up=G+H-ge-.95
    row('n',G,lo,[(-19.6,2.9),(-16.4,2.9),(-14.05,1.6)]);row('w',G,lo,[(.5,2.8),(3.3,2.6),(7.7,1.9)]);row('e',G,lo,[(.4,2.9),(6.9,3.2)]);row('n',ge,up-1.2,[(-19.6,2.9),(-16.4,2.9),(-13.4,2.8)],corn=True);row('w',ge,up-1.2,[(.5,2.8),(3.5,2.9),(6.7,3.)]);row('e',ge,up-1.2,[(.6,3.),(3.8,2.9),(7.,3.)])
    # ruchomy regał-drzwi (oddzielny obiekt)
    with obj('regal',x0+.2,G,5.7,PI/2): bookcase(0,0,0,1.62,3.1,0,.38,'wood',sol=False,first=.3,empty=0)
    for p in cur().parts:
        if p['obj']=='regal': p['mat']={'wood':'woodr','books':'booksr'}.get(p['mat'],p['mat'])
    # kręcone schody w narożniku NE... przy (x1-2.2,z0+gw+... )
    cx,cz=x1-gw-1.05,z0+gw+1.15;n=20;r=1.05;lathe('iron',cx,G,cz,[(.05,0),(.05,ge-G+1.0),(.08,ge-G+1.03),(0,ge-G+1.12)],8)
    a0=PI*.5;tot=2*PI*.93
    for i in range(n):
        a=a0-tot*i/n;b2=a0-tot*(i+1.15)/n;y=G+(ge-G)*(i+1)/n;P=[(.05*math.cos(a),.05*math.sin(a)),(r*math.cos(a),r*math.sin(a)),(r*math.cos((a+b2)/2),r*math.sin((a+b2)/2)),(r*math.cos(b2),r*math.sin(b2)),(.05*math.cos(b2),.05*math.sin(b2))]
        poly('iron',(cx,y,cz),X,-Zz,P if Polygon(P).exterior.is_ccw else P[::-1],lit='V');poly('iron',(cx,y-.035,cz),X,Zz,[(p[0],-p[1]) for p in P],lit='V');m=(a+b2)/2;lathe('iron',cx+r*.96*math.cos(m),y,cz-r*.96*math.sin(m),[(.012,0),(.012,.92)],5)
        q0=(cx+r*.97*math.cos(a),y-.035,cz-r*.97*math.sin(a));q1=(cx+r*.97*math.cos(b2),y-.035,cz-r*.97*math.sin(b2));d=A3(*q1)-A3(*q0);rect('iron',q0,nz(d),Y,float(np.linalg.norm(d)),.05,lit='V')
    put('wood',tube_mesh([(cx+r*.96*math.cos(a0-tot*t),G+(ge-G)*t+1.05,cz-r*.96*math.sin(a0-tot*t)) for t in np.linspace(0,1,36)],.026,6));cur().extra.append(['spiral',round(cx,3),round(cz,3),r,G,round(ge,3),round(a0,4),round(tot,4)]);csolid(cx,cz,.10,G,ge+1)
    box('wood',cx+.1,ge-.05,z0+gw+.05,1.9,.05,.3);
    # wyposażenie
    table(-15.7,3.9,G,2.6,1.25,.78,'wood');prop('book_encyclopedia_set_01',-16.4,G+.78,3.6,.4,1.,3,'#8a8175');prop('book_encyclopedia_set_01',-14.9,G+.78,4.2,2.,1.,3,'#8a8175');candelabra(-15.6,G+.78,3.9,.5,4,.16,I=1.3);oillamp(-14.75,G+.78,3.75,.62,2.2)
    for a,c_,r_ in((-17.6,5.3,.8),(-13.4,2.3,-2.2),(-17.4,2.4,2.3),(-13.6,5.6,-.7)): prop('ArmChair_01',a,G,c_,r_,1.05,3,'#402d24','#c9b8a8',sol=(.4,.4,1.))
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
    for w in W: shaft(A3(w['p'],G+6.6,z1),A3(w['p'],G+6.6,z1)-MOON*8.6,1.6,3.4,.6)
    z.box=[x0,G,z0,x1,G+H,z1];z.cam=[-15.7,G+2.4,4.4];probes(*b,(G+.8,G+2.4,ge+1.2),1.9);mark('regal',x0,G,5.7)
    # ---- gabinet Hrabiego ----
    c=(-21.3,-10.,-8.8,-1.8);K=5.2;W2=[win(p,1.5,3.0,1.0,1,.6) for p in(-13.4,-18.)]
    room(*c,G,K,dict(s=[op(-12.2,1.2,2.6,d=.3)],n=W2,w=[win(-5.3,1.5,3.0,1.0,1,.6)]),wall_='damr',low='panel',hd=1.1,fl='herr',ceil='stucco',corn='wood',base='wood',door_cas='wood',wood='wood',cs=.9,crest=False)
    for o in W2: drapes('n',c,o,'velvg',G)
    table(-15.6,-5.4,G,2.4,1.1,.8,'wood');prop('ArmChair_01',-15.6,G,-6.5,0,1.1,3,'#402d24',sol=(.4,.4,1.));candelabra(-14.8,G+.8,-5.5,.45,3,.13,I=1.3);prop('book_encyclopedia_set_01',-16.6,G+.8,-5.2,2.7,1.,3,'#8a8175');box('trim',-15.7,G+.80,-5.35,.42,.006,.30,.2);mark('desk',-15.7,G+.82,-5.3)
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
M('globe',('globe','#403c34',1.2),('globe','#e2d6be',1.3),1.,.2,.4);M('woodr',('wood_n','#5c5854'),('wood','#b98f78'),1.6,.09,.14);M('booksr',('books_n','#4c4844'),('books',),1.45,.06,.12);M('toy_b1',('velv0','#5a4038'),('velv0','#8a2a22'),.5,.08,.1);M('toy_b2',('velv0','#3a4438'),('velv0','#24583f'),.5,.08,.1);M('toy_b3',('velv0','#544a34'),('velv0','#94702e'),.5,.08,.1)
if __name__=='__main__':
    import sys;build();finish(float(sys.argv[1]) if len(sys.argv)>1 else .5)
