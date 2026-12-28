# tajne przejście: schody w murze między gabinetem a pracownią i niski tunel do krypty
from things import *
CR=-3.4
M('ziemia',('debris','#7f786c'),('debris','#8f7158'),2.6,.10,.16);M('drewno',('plank','#c4bdb0'),('plank','#c08e62'),2.,.10,.18);M('stopien',('plank','#cfc8ba'),('plank','#b98a60'),2.,.12,.20)
SX0,SX1,SZ0,SZ1=-28.2,-21.9,-8.9,-6.7;XA,XB=-23.3,-27.0;TOP=U_+2.55;HT=1.98
# korytarze tunelu: prostokąty [x0,x1,z0,z1]; pierwszy wychodzi z klatki schodowej, ostatni kończy się za niszą w krypcie
KOR=[(-23.25,-21.95,-6.7,-2.75),(-36.65,-21.95,-4.05,-2.75),(-36.65,-35.35,-5.85,-2.75),(-46.65,-35.35,-5.85,-4.55),(-46.65,-45.35,-5.85,-2.75),(-59.3,-45.35,-4.05,-2.75),(-42.8,-39.4,-8.3,-5.8)]
def rama(x,z,ax,w=1.3,seed=0):
    """stempel w tunelu: dwa słupy i belka; ax=0: tunel biegnie wzdłuż x"""
    q=np.random.default_rng(seed);h=HT-.14
    for t in(-1,1):
        a=t*(w/2-.055);dx,dz=(0,a) if ax==0 else (a,0);box('drewno',x+dx,CR,z+dz,.11,h,.10,q.uniform(-.1,.1),sub=1.,rz=q.uniform(-.02,.02))
    box('drewno',x,CR+h,z,*((.13,.13,w+.1) if ax==0 else (w+.1,.13,.13)),0,sub=1.)
def deski(O,U,w,h,n,m='drewno',seed=0,gap=.012):
    """tył mebla widziany od strony muru: pionowe deski i dwie listwy"""
    q=np.random.default_rng(seed);N=np.cross(U,Y);b=w/n;ry=math.atan2(N[0],N[2])
    for i in range(n): c=O+U*(b*(i+.5));box(m,c[0],c[1],c[2],b-gap,h,.022,ry,sub=1.)
    for y_ in(.22,h-.30): c=O+U*w/2+Y*y_+N*.02;box('drewno',c[0],c[1],c[2],w-.04,.09,.022,ry,sub=1.)
def polka(x,z,nx,nz_,y=CR+1.05,I=1.):
    """świeczka na półce wbitej w ścianę; (nx,nz) od ściany do środka"""
    box('drewno',x+nx*.09,y,z+nz_*.09,.17,.025,.17);candlestick(x+nx*.09,y+.025,z+nz_*.09,.07,2,I,m='iron',s=.8);lathe('candle',x+nx*.09,y+.025,z+nz_*.09,[(.030,0),(.026,.012),(.013,.022),(0,.026)],10,era=1)
def build():
    z=zone('taj',1024,20);z.keyN=.6;z.capN=24;q=np.random.default_rng(41)
    # ---- klatka schodowa ----
    b=(SX0,SX1,SZ0,SZ1);y0=CR
    for s,(p,c) in sides(*b).items():
        O,Uu,L=basis(s,*b,0);u=lambda x_,z_:float(np.dot(A3(x_,0,z_)-A3(O[0],0,O[2]),Uu));ops=[]
        if s=='s': ops=[dict(u=u(-22.6,0),w=1.3,h=HT,d=0,kind='pass')]
        if s=='e': ops=[dict(u=u(0,-7.9),w=.92,h=1.98,y=G-CR+.015,d=.34,kind='window'),dict(u=u(0,-7.18),w=.70,h=2.02,y=U_-CR+.015,d=.34,kind='window')]
        wall('cellar',p,c,CR,.35,[o for o in ops if o.get('y',0)<3]);wall('brick',p,c,.35,TOP,[dict(o,y=o['y']-.35+CR) for o in ops if o.get('y',0)>3])
    solid(-23.4,-21.8,SZ1,SZ1+.4,CR+HT-.02,TOP)
    poly('plank',(0,TOP,0),X,Zz,sbox(SX0,SZ0,SX1,SZ1));[box('drewno',x_,TOP-.18,(SZ0+SZ1)/2,.16,.18,2.3,sub=1.2) for x_ in(-22.6,-24.6,-26.6)]
    for h_,(ya) in((0,G),(1,U_)):   # deski szafy na dole i szafy zegarowej na górze
        zc,w_=((-7.9,.90),(-7.18,.68))[h_];deski(A3(SX1+.30,ya+.02,zc-w_/2) if False else A3(SX1+.30,ya+.015,zc+w_/2),-Zz,w_,(1.96,2.0)[h_],(6,5)[h_],'drewno',h_)
        rect('black',(SX1+.33,ya,zc-w_/2-.02),Zz,Y,w_+.04,2.04,lit='V')
    st=dict(m='stopien',ri='stopien',kd='wood');zs=(SZ1-1.05,SZ1);zn=(SZ0,SZ0+1.05)
    flight(XA,XB,*zs,CR,CR+2.5,13,1,**st);flight(XB,XA,*zn,CR+2.5,G,13,1,**st);flight(XA,XB,*zs,G,G+3.,15,1,**st);flight(XB,XA,*zn,G+3.,U_,15,1,**st)
    for y_,(xa,xb) in((G,(XA,SX1)),(U_,(XA,SX1)),(CR+2.5,(SX0,XB)),(G+3.,(SX0,XB))):
        poly('stopien',(0,y_,0),X,-Zz,sbox(xa,-SZ1,xb,-SZ0));poly('plank',(0,y_-.10,0),X,Zz,sbox(xa,SZ0,xb,SZ1));e=XA if xa==XA else XB;rect('drewno',(e,y_-.10,SZ1 if e==XB else SZ0),-Zz if e==XB else Zz,Y,2.2,.10,lit='V');floor(xa,xb,SZ0,SZ1,y_,3,'wood')
        for t in(.35,1.85): box('drewno',(xa+xb)/2,y_-.24,SZ0+t,xb-xa,.14,.12,sub=1.2)
    # przepierzenie między biegami: słupy i deski ze szparami
    zm=(SZ0+SZ1)/2;solid(XB,XA,zm-.06,zm+.06,CR,TOP)
    for i in range(5): x_=XB+.06+(XA-XB-.12)*i/4;box('drewno',x_,CR,zm,.12,TOP-CR,.10,sub=1.4)
    yy=CR+.05
    while yy<TOP-.2:
        h_=q.uniform(.13,.21)
        if q.random()<.86: L_=XA-XB-(q.uniform(.8,2.2) if q.random()<.22 else 0);x_=XB+L_/2 if q.random()<.5 else XA-L_/2;box('drewno',x_,yy,zm+.062*(1 if q.random()<.5 else -1),L_,h_,.022,0,sub=1.2,rz=q.uniform(-.006,.006))
        yy+=h_+q.uniform(.03,.17)
    # poręcz ze sznura po stronie muru
    for (xa,xb,ya,yb,zz) in((XA,XB,CR,CR+2.5,SZ1-.05),(XB,XA,CR+2.5,G,SZ0+.05),(XA,XB,G,G+3.,SZ1-.05),(XB,XA,G+3.,U_,SZ0+.05)):
        P=[(xa+(xb-xa)*t,ya+(yb-ya)*t+.92-.10*math.sin(PI*((t*4)%1)),zz) for t in np.linspace(0,1,25)];put('sack',tube_mesh(P,.014,5));[put('iron',tube_mesh([(xa+(xb-xa)*t,ya+(yb-ya)*t+.92,zz+(.05 if zz>-7 else -.05)),(xa+(xb-xa)*t,ya+(yb-ya)*t+.92,zz)],.012,5)) for t in(0,.25,.5,.75,1)]
    # pod schodami: graty
    floor(SX0,SX1,SZ0,SZ1,CR,3,'stone');poly('ziemia',(0,CR,0),X,-Zz,sbox(SX0,-SZ1,SX1,-SZ0));solid(XB-.1,XA-1.9,SZ1-1.1,SZ1,CR,CR+1.6)
    prop('wooden_crate_01',-26.2,CR,-8.45,.3,1.3,3,'#8a7f70',sol=(.5,.3,.6));prop('wooden_crate_01',-27.0,CR,-8.3,1.2,1.15,3,'#8a7f70',sol=(.35,.35,.6));cask(-27.7,CR,-7.3,.33,.8,.4,lying=False);csolid(-27.7,-7.3,.36,CR,CR+1.);prop('wooden_ladder',-25.0,CR,-8.78,0,.9,3,'#8a7f70',rx=-.10) if False else None
    # ---- tunel ----
    U=unary_union([sbox(a,c,b_,d) for a,b_,c,d in KOR]);m_=__import__('shapely.affinity',fromlist=['scale']).scale(U,1,-1,origin=(0,0))
    poly('ziemia',(0,CR,0),X,-Zz,m_);poly('cellar',(0,CR+HT,0),X,Zz,U);[floor(a,b_,c,d,CR,3,'gravel') for a,b_,c,d in KOR]
    R=list(orient_(U).exterior.coords);nw=0
    for i in range(len(R)-1):
        p,c=R[i],R[i+1]
        if abs(p[1]-SZ1)<1e-6 and abs(c[1]-SZ1)<1e-6: continue
        ops=[]
        if abs(p[0]+59.3)<1e-6 and abs(c[0]+59.3)<1e-6: ops=[dict(u=.65,w=1.1,h=.74,y=.36,d=.5,kind='window')]
        wall('cellar',p,c,CR,CR+HT,ops)
    rect('black',(-59.79,CR+.30,-2.75),-Zz,Y,1.3,.9,lit='V');[box('stone',-59.34+.0,CR+.10,-3.4,.30,.26,1.2,sub=.4)]
    for i,(x_,z_,ax) in enumerate(((-24.4,-3.4,0),(-27.2,-3.4,0),(-30.1,-3.4,0),(-33.0,-3.4,0),(-36.0,-4.3,1),(-38.2,-5.2,0),(-44.2,-5.2,0),(-46.,-4.3,1),(-48.6,-3.4,0),(-51.4,-3.4,0),(-54.3,-3.4,0),(-57.1,-3.4,0),(-22.6,-5.2,1))): rama(x_,z_,ax,seed=i)
    # rura głosowa: z krypty przez cały tunel w górę, do pracowni
    yr=CR+HT-.30;P=[(-59.3,yr,-2.86),(-45.50,yr,-2.86),(-45.46,yr,-2.90),(-45.46,yr,-4.62),(-45.42,yr,-4.66),(-36.58,yr,-4.66),(-36.54,yr,-4.62),(-36.54,yr,-2.90),(-36.50,yr,-2.86),(-22.10,yr,-2.86),(-22.06,yr,-2.90),(-22.06,yr,-6.6),(-22.02,yr+.1,-6.80),(-22.02,yr+.5,-6.82),(-22.02,U_+1.5,-6.82),(-21.85,U_+1.62,-6.82)]
    for a,b_ in zip(P[:-1],P[1:]): put('brass',tube_mesh([a,b_],.034,8),bias=.01)
    for a in P[1:-1]: put('brass',lathe_mesh([(0,-.043),(.030,-.03),(.043,0),(.030,.03),(0,.043)],10),*a)
    for x_ in np.arange(-58,-46,2.3): box('iron',x_,yr-.05,-2.80,.03,.10,.12)
    for x_ in np.arange(-44,-37,2.3): box('iron',x_,yr-.05,-4.60,.03,.10,.12)
    for x_ in np.arange(-35.5,-23,2.3): box('iron',x_,yr-.05,-2.80,.03,.10,.12)
    for y_ in np.arange(CR+2.2,U_+1.4,1.6): box('iron',-21.96,y_,-6.80,.14,.03,.10)
    # kryjówka dziecka: skrzynia zamiast stołu, koc, poduszki, lalka
    prop('wooden_crate_01',-41.0,CR,-7.75,.08,1.35,3,'#8a7f70',sol=(.52,.32,.6));mark('stolik',-41.0,CR+.50,-7.75)
    box('trim',-42.05,CR,-7.35,.95,.10,1.5,.05,sub=.3);curtain((-42.5,CR+.115,-6.62),X,.95,.001,'velvb',folds=2,amp=.01,ny=1) if False else box('velvb',-42.05,CR+.10,-7.15,.98,.035,1.05,.05,sub=.25);prop('throw_pillows_01',-42.0,CR+.10,-7.85,.4,.9,3,'#6a6258');osolid(-42.05,-7.35,.45,.72,.05,CR,CR+.2) if False else None
    candlestick(-40.55,CR+.52,-7.8,.12,2,2.0,m='brass');lathe('candle',-41.3,CR+.52,-7.62,[(.034,0),(.028,.014),(.013,.030),(0,.034)],10,era=1);basket(-39.85,CR,-7.9,.4,1.1,'food_apple_01',5)
    # światło: TERAZ księżyc przez szpary i kraty, WTEDY świeczki na półkach
    for x_,z_,r_ in((-26.4,-3.5,.13),(-33.9,-3.3,.16),(-41.4,-6.6,.24),(-49.6,-3.4,.15),(-56.2,-3.4,.17)): beam(x_,CR+HT-.03,z_,r_,(.12,-1,-.10),.03,1.25);shaft((x_,CR+HT-.03,z_),(x_+.24,CR,z_-.2),r_*1.9,r_*2.8,.75)
    for x_,z_,y_,r_ in((-27.6,-7.8,TOP-.03,.42),(-22.6,-7.4,TOP-.03,.34),(-27.6,-7.0,G+2.86,.24),(-22.7,-8.2,U_-.13,.30),(-22.6,-7.0,G-.13,.24)): beam(x_,y_,z_,r_,(.06,-1,-.03),.05,1.2)
    shaft((-27.6,TOP-.03,-7.8),(-27.5,G+3.,-7.9),.5,.8,.7);shaft((-22.7,U_-.13,-8.2),(-22.6,G,-8.3),.36,.6,.6)
    for x_ in(-25.8,-31.6,-34.6): polka(x_,-4.05,0,1)
    for x_ in(-47.4,-52.9,-58.2): polka(x_,-4.05,0,1)
    polka(-37.4,-5.85,0,1);polka(-44.9,-5.85,0,1)
    for x_,y_,z_,nz__ in((-22.7,CR+1.2,SZ0,1),(-28.12,CR+2.5+1.2,-7.8,0),(-22.9,G+1.25,SZ0,1),(-28.12,G+3+1.2,-7.8,0),(-22.9,U_+1.25,SZ0,1)): polka(x_,z_,0 if nz__ else 1,nz__,y_,1.5)
    rubble(-31.2,CR,-3.9,.45,9,h=.10,seed=5);rubble(-55.6,CR,-2.95,.40,8,h=.09,seed=6);rubble(-46.2,CR,-5.5,.40,8,h=.10,seed=7)
    for x_,z_ in((-29.0,-2.8),(-39.9,-5.9),(-52.0,-4.0)): herbs(x_,CR+HT+.02,z_,1.3,3,seed=int(-x_)) # korzenie ze stropu
    mark('gab',-22.35,G,-7.9,PI/2);mark('prac',-22.35,U_,-7.18,PI/2);mark('kryp',-58.75,CR,-3.4,-PI/2);mark('kryj',-41.1,CR,-6.4)
    z.box=[-59.3,CR,SZ0,SX1,TOP,-2.75];z.cam=[-22.7,G+1.6,-7.8];probes(-59.3,SX1,SZ0,-2.75,(CR+1.1,CR+3.4,G+1.1,G+4.,U_+1.2),1.6);return z
def orient_(g):
    from shapely.geometry.polygon import orient
    return orient(g,1.)
if __name__=='__main__':
    import sys;build();finish(float(sys.argv[1]) if len(sys.argv)>1 else .5)
