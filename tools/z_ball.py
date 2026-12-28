from plants import *
from things import fortepian,girlanda
M('woolg',('velv0','#2c322c'),('velv0','#2a4034'),1.6,.06,.10,ds=1);M('woolb',('velv0','#262c38'),('velv0','#2a3a58'),1.6,.06,.10,ds=1);M('woolr',('velv0','#3a2422'),('velv0','#6a1e24'),1.6,.06,.12,ds=1)
def coat(x,y,z,m,h,era,k):
    P,N,Q,I=lathe_mesh([(.25,-h),(.235,-h*.7),(.205,-h*.42),(.215,-h*.2),(.19,-.10),(.10,-.035),(.05,0),(0,.0)],14,50);a=np.arctan2(P[:,2],P[:,0]);P=P*(1+.09*np.sin(a*5+k)*np.clip(-P[:,1]/h,0,1))[:,None]*A3(1,0,1)+P*A3(0,1,0);put(m,(P,N,Q,I),x,y,z,ry=.25*math.sin(k*2.1),s=(1,1,.52),era=era)
    for s in(-1,1): put(m,tube_mesh([(s*.17,-.09,0),(s*.25,-.28,.02),(s*.27,-.52,.05),(s*.25,-.70,.07)],.062,7,.05),x,y,z,ry=.25*math.sin(k*2.1),era=era)
    if k%3==0: lathe('soot',x,y+.03,z,[(0,.13),(.10,.12),(.105,.02),(.17,0),(.17,-.012),(0,-.01)],12,era)
def build():
    z=zone('ball',1536,20);H=10.4;b=(-12.5,12.5,-25.3,-10.2);x0,x1,z0,z1=b;C=G+H;q=np.random.default_rng(23);z.keyN=1.0
    Wn=[win(p,2.0,6.2,.5,1,.7,ny=7) for p in(-9.2,-4.6,4.6,9.2)];Ww=[win(p,2.0,6.2,.5,1,.7,ny=7,broken=.5) for p in(-22.2,-17.75,-13.3)]
    hole=Polygon([(4.6,-24.),(7.6,-24.6),(10.8,-23.2),(11.4,-20.),(9.6,-17.6),(6.8,-17.9),(4.9,-19.6),(5.4,-21.6)])
    room(*b,G,H,dict(n=Wn+[op(0,2.4,4.6,arch=1,d=.7)],w=Ww,s=[op(0,2.6,4.0,arch=1,d=.65)]),wall_='stucco',low='mwhite',hd=.9,fl='star',ceil='coff',base='mgreen',corn='trim',cs=1.5,panels=False,ceilcut=hole,topcut=Polygon([(p[0],-p[1]) for p in hole.buffer(.6).exterior.coords]),win_cas='gold',gl=True)
    strip('brick',[(a,C,c) for a,c in hole.exterior.coords],(0,.9,0),era=1,inward=(8,C+.4,-21))
    for i in range(6): put('wood',box_mesh(.18,.22,5.+q.random()*2,1.2),5.5+i*1.1,C+.6-.3*(i%3),-21+.6*math.sin(i*2),(q.random()-.5)*.5,1,(q.random()-.5)*.5,0,1)
    # plafon
    e1=ellip(0,-17.75,8.6,5.3,64);
    for e,g in((2,Polygon(e1)),(1,Polygon(e1).difference(hole))): poly('sunf',(0,C-.012,0),X,Zz,g,era=e,uvs=13.5,uvo=(.5,.5+17.75/13.5),lit='L',q=.7)
    sweep('gold',(0,C-.012,0),X,Zz,ellip(0,-17.75,8.65,5.35,64),[(-.10,0),(-.10,.10),(0,.18),(.08,.12),(.16,.16),(.24,.08),(.24,0)],True)
    for a,c in((-10.6,-23.3),(10.6,-12.2),(-10.6,-12.2)): lathe('gold',a,C-.14,c,[(0,0),(.15,.02),(.4,.08),(.55,.14)],16)
    # wielki porządek: kolumny, belkowanie
    ys=7.3
    for s,L in(('s',(-10.4,-7.3,-4.2,4.2,7.3,10.4)),('n',(-11.6,-6.9,-2.3,2.3,6.9,11.6)),('w',(-24.4,-20.,-15.5,-11.1)),('e',(-24.4,-20.,-15.5,-11.1))):
        O,Uu,Ln=basis(s,*b,G);N=np.cross(Uu,Y)
        for p in L:
            u=tou(s,*b,dict(p=p))['u'];pilaster('mred',O,Uu,Y,u,0,.62,ys,.10);c=O+Uu*u+N*.78
            if s in 'sn' : column(c[0],G,c[2],ys,.30,'mred',ped=.9);bk=c-N*.36;box('trim',bk[0],G+ys,bk[2],.95,.55,1.35 if s in 'sn' else .95,0);box('gold',bk[0],G+ys+.55,bk[2],1.05,.08,1.45,0)
        o_=O+Y*(ys)+N*.0;sweep('trim',O+Y*ys,-Uu,np.cross(Y,-Uu),[(-Ln,0),(0,0)],[(0,0),(.12,0),(.12,.16),(.16,.18),(.16,.34),(.22,.40),(.32,.46),(.32,.54),(.36,.60),(0,.60)],False,3,1.6);dentils('gold',O,Uu,Ln,ys+.35,.24,.09,.2,.09)
        for p in L[1:-1] if s in 'sn' else L: u=tou(s,*b,dict(p=p))['u'];wscon(s,b,(p),G+3.1,arms=3,I=1.0) if s in 'we' else None
    # pola ścian: adamaszek w złotych ramach, nad belkowaniem fryz gwiazd i słońc
    def pole(s,p,y,w,h,m,wu=None,fr_=1.5):
        O,N=onwall(s,b,p,y,.012);Uu=np.cross(Y,N);rect(m,O-Uu*w/2,Uu,Y,w,h,q=.8);frame('gold',O-Uu*w/2,Uu,Y,0,0,w,h,[(a*fr_,c*fr_) for a,c in FR]);return O,Uu,N
    for p in(-8.85,-5.75,5.75,8.85): pole('s',p,G+1.28,1.72,5.35,'damy');wscon('s',b,p,G+3.4,arms=3,I=.8)
    for s,ps,w in(('s',(-8.85,-5.75,-1.55,1.55,5.75,8.85),2.1),('n',(-9.2,-4.6,0,4.6,9.2),2.9),('w',(-22.2,-17.75,-13.3),3.0),('e',(-22.2,-17.75,-13.3),3.0)):
        for i,p in enumerate(ps): O,Uu,N=pole(s,p,G+8.12,w,1.18,'starv');sun(O+Y*.59+N*.03,Uu,Y,N,.36) if (i+len(ps)//2)%2==0 or s in 'we' else None
    O,N=onwall('n',b,0,G+5.95,.05);sun(O,np.cross(Y,N),Y,N,.58);O,N=onwall('s',b,0,G+6.55,.05);[pole('s',p,G+5.35,1.5,1.62,'damy') for p in(-2.55,2.55)];sun(O,np.cross(Y,N),Y,N,.66)
    girlanda((-1.95,G+6.75,z0+.16),(-.55,G+6.45,z0+.16),.28,9);girlanda((.55,G+6.45,z0+.16),(1.95,G+6.75,z0+.16),.28,9);fortepian(-7.7,G,-12.95,-2.25)
    # lustra na wschodniej ścianie naprzeciw okien
    for p in(-22.2,-17.75,-13.3): mirror('e',b,p,G+1.0,2.3,5.4,m='mirror')
    for o in Wn: drapes('n',b,o,'velvet',G,top=.4,w=1.1)
    for o in Ww: drapes('w',b,o,'velvet',G,top=.4,w=1.1)
    # balkon orkiestry nad wejściem
    by=G+4.75;S=sbox(-4.6,z1-2.3,4.6,z1);poly('trim',(0,by-.3,0),X,Zz,S);poly('wood',(0,by,0),X,-Zz,sbox(-4.6,-z1,4.6,-z1+2.3));sweep('trim',(0,by-.32,0),X,-Zz,[(-4.6,-z1),(-4.6,-z1+2.3),(4.6,-z1+2.3),(4.6,-z1)],[(0,0),(.03,0),(.05,.12),(.10,.18),(.10,.32),(0,.34)],False)
    rect('trim',(-4.6,by-.3,z1-2.3),X,Y,9.2,.32);[rect('trim',(s*4.6,by-.3,z1-2.3 if s<0 else z1),Zz*-s,Y,2.3,.32) for s in(-1,1)]
    balustrade((-4.6,by,z1-2.22),(4.6,by,z1-2.22),'mwhite','gold',step=.28,sol=False);[balustrade((s*4.5,by,z1-2.2),(s*4.5,by,z1),'mwhite','gold',step=.28,posts=False,sol=False) for s in(-1,1)]
    for s in(-1,1): put('gold',lathe_mesh([(.05,0),(.16,.3),(.26,.8),(.34,1.0),(.34,1.1),(0,1.1)],10),s*4.2,by-1.4,z1-1.9);put('gold',lathe_mesh([(.05,0),(.16,.3),(.26,.8),(.34,1.0),(.34,1.1),(0,1.1)],10),s*2.2,by-1.4,z1-1.9)
    for i in range(5):
        xx=-3.2+i*1.6;prop('dining_chair_02',xx,by,z1-1.0,PI,.95,3,'#7d766b');lathe('iron',xx,by,z1-1.72,[(.13,0),(.13,.02),(.014,.05),(.012,1.05)],6);put('iron',box_mesh(.40,.28,.012,2),xx,by+1.14,z1-1.72,ry=0,rx=.35);put('nuty',box_mesh(.36,.25,.004,2,'Z'),xx,by+1.145,z1-1.705,ry=0,rx=.35,uvm=.36)
    [girlanda((-4.4+i*1.76,by+.02,z1-2.42),(-4.4+(i+1)*1.76,by+.02,z1-2.42),.34,11) for i in range(5)]
    # podium z fotelami Hrabiostwa (wschód)
    for k in range(2): box('mwhite',x1-1.3+k*.0,G+.16*k,-17.75,2.6-.5*k,.16,4.6-.8*k)
    floor(x1-2.6,x1,-20.05,-15.45,G+.16,3,'stone');floor(x1-2.1,x1,-19.65,-15.85,G+.32,3,'stone');[prop('ArmChair_01',x1-1.0,G+.32,-17.75+d,-PI/2,1.25,3,'#402d24','#e8c8a8',sol=(.4,.4,1.)) for d in(-.75,.75)]
    curtain((x1-.15,G+7.2,-15.6),-Zz,2.0,6.7,'velvet',era=2,folds=8,tie=.6,gather=1);curtain((x1-.15,G+7.2,-17.9),-Zz,2.0,6.7,'velvet',era=2,folds=8,tie=.6,gather=-1)
    # żyrandole
    for a,c,R in((0,-17.75,2.0),(-7.6,-17.75,1.45),(7.6,-17.75,1.45)): chandelier(a,G+(4.9 if R<2 else 4.5),c,R,((1.,18),(.66,12),(.36,6)) if R>=2 else ((1.,14),(.6,8)),2,1.5,H-(4.9 if R<2 else 4.5)-R*1.35)
    def crash(m): P,N,Q,I=m;P=P.copy();P=rot(P*A3(1.05,.62,1.),.18,0,.42);P[:,1]=np.maximum(P[:,1]+.15,.012+.02*np.sin(P[:,0]*9));return P,nz(rot(N,.18,0,.42)),Q,I
    chandelier(-1.2,G,-16.4,2.0,((1.,18),(.66,10)),1,0,0,crash,lights=False);csolid(-1.2,-16.4,1.7,G,G+1.2,1);chandelier(-7.6,G+4.3,-17.75,1.45,((1.,12),(.6,6)),1,0,H-4.3-1.45*1.35,lambda m:(rot(m[0],.14,0,.10),rot(m[1],.14,0,.10),m[2],m[3]),lights=False)
    # ruina: drzewo przez dach, gruz, liście
    rubble(8.2,G,-21.2,2.7,60,h=.95,seed=31);csolid(8.2,-21.2,1.9,G,G+1.2,1);tree(8.6,-20.9,G+.5,9.5,21,.20,1,depth=4);beam(8.2,C+1.2,-21.2,2.9,-MOON,.05,1.);beam(8.0,C+1.0,-21.,1.6,(.1,-1,.06),.10,.35);shaft((8.4,C+.2,-21.4),tuple(A3(8.4,C+.2,-21.4)-MOON*13.4),4.2,5.4,1.1)
    ivywall((x1,G,-24.8),Zz,6.,6.,500,1,41);[vine(5.2+q.random()*6,C+.1,-23.8+q.random()*5.6,1.5+3*q.random(),1,60+i) for i in range(14)]
    for i,(a,c,r) in enumerate(((-10.6,-14.9,1.2),(4.,-13.,1.5),(-4.6,-23.,1.6),(-10.,-20.6,1.2),(2.4,-22.4,1.3),(10.4,-13.2,1.3))): leafpile(a,G,c,r,.08,seed=70+i)
    for i,(a,c) in enumerate(((-3.9,-12.9),(-3.4,-20.),(3.4,-19.),(5.9,-14.6),(-9.6,-16.2),(1.6,-12.6))): prop('dining_chair_02',a,G+.2*(i%2),c,i*1.7,1.,1,'#7d766b',rz=1.5*(i%2))
    for s in(-1,1):   # stoły z winem
        table(s*8.2,-10.95,G,3.6,.8,cloth='trim',sol=True);candelabra(s*8.2,G+.76,-10.95,.6,5,.2,I=1.);[glassw(s*8.2-1.5+i*.25,G+.76,-10.75-.25*(i%2)) for i in range(12) if abs(i-6)>1];prop('brass_goblets',s*8.2+1.3,G+.76,-10.95,.3,.8,3,'#6d5d3c')
        prop('potted_plant_02',s*11.7,G,-24.6,s,2.0,2);prop('gothic_statue',s*3.2,G+.9,-24.6,0,.95,3,'#8d877c','#e9e2d2');box('mgreen',s*3.2,G,-24.6,.62,.9,.62,sol=True)
        for c in(-15.5,-20.): candelabra(s*10.7,G,c,1.9,8,.32,I=1.,both=False)
    for w in Ww: shaft(A3(x0,G+4.6,w['p']),A3(x0,G+4.6,w['p'])-MOON*7.4,2.0,4.2,.7)
    z.box=[x0,G,z0,x1,C,z1];z.cam=[0,G+2.2,-15.0];probes(*b,(G+.9,G+3.,G+7.),2.4);mark('ball',0,G,-17.75);mark('throne',x1-1.6,G+.32,-17.75)
    # ---- przedsionek i szatnia ----
    c=(-9.4,9.4,-8.9,-6.6);h=4.3
    room(*c,G,h,dict(s=[op(0,2.2,2.6,d=.02,nocas=1)],n=[op(0,2.6,4.0,arch=1,d=.65)]),wall_='panel',low='panel',hd=0,fl='checker',ceil='stucco',base='wood',corn='wood',cs=.7,wood='wood',door_cas='gold',kind='stone');poly('checker',(0,G,0),X,-Zz,sbox(-1.1,6.30,1.1,6.6),uvo=(0,0),q=.8)
    for s in(-1,1):
        for zz in(-8.72,-6.78):
            box('wood',s*5.4,G+1.75,zz,6.0,.10,.10);put('brass',tube_mesh([(s*5.4-3.,G+1.68,zz*.0+(-8.5 if zz<-7.7 else -7.0)),(s*5.4+3.,G+1.68,-8.5 if zz<-7.7 else -7.0)],.018,5))
            for i in range(11): xx=s*5.4-2.7+i*.54;r_=q.random();coat(xx,G+1.62,-8.5 if zz<-7.7 else -7.0,('woolg','soot','woolb','woolr','ink')[int(q.integers(5))],1.05+.35*r_,3 if r_<.8 else 2,i)
        osolid(s*5.4,-8.6,3.,.3,0,G,G+2);osolid(s*5.4,-6.95,3.,.3,0,G,G+2);prop('Ottoman_01',s*8.9,G,-7.75,-s*PI/2,.9,3,'#6e675e',sol=(.44,.31,.5));wscon('n',c,s*1.9,G+2.3,arms=2,I=1.);wscon('n',c,s*8.9,G+2.3,arms=2,I=.8);chandelier(s*4.2,G+2.75,-7.75,.42,((1.,6),),2,1.1,.9)
    # trzynaście kołków na maski
    box('wood',1.95+1.2,G+1.95,-6.68,2.9,.5,.06) if False else None;mark('pegs',1.75,G+1.62,-6.72,PI);box('wood',1.75,G+1.24,-6.63,.56,.78,.06);frame('gold',(1.75,G+1.24,-6.66),-X,Y,-.28,.0,.56,.78,[(p*.7,v*.7) for p,v in FR]);wscon('s',c,1.75,G+2.62,arms=2,I=1.5);lit(1.75,G+2.2,-7.2,1.6)
    mark('vest',0,G,-7.75);return z
if __name__=='__main__':
    import sys;build();finish(float(sys.argv[1]) if len(sys.argv)>1 else .5)
