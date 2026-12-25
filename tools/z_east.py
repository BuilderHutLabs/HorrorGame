from plants import *
from things import lampion
from shapely.geometry import LineString,Point
M('terra',('trim_n','#8a6a58',1.3),('trim','#b06a4c',1.2),.7,.25,.35)
def mir():
    z=zone('mir',1024,26);H=5.3;b=(22.7,41.3,3.,8.4);x0,x1,z0,z1=b;xs=[24.5+3.0*i for i in range(6)]
    W=[win(p,1.6,3.7,.55,1,.6,broken=.35) for p in xs]
    room(*b,G,H,dict(s=W,w=[op(5.7,1.7,3.2,d=.7)],e=[op(5.7,1.7,3.2,d=.5)]),wall_='stucco',low='mwhite',hd=.5,fl='herr',ceil='stucco',base='mgreen',corn='trim',panels=False)
    for o in W[::1]: drapes('s',b,o,'velvet',G,top=.25,w=.55)
    for i,p in enumerate(xs):
        O,N=onwall('n',b,p,G+.55,.03);sh=opshape(dict(u=0,w=1.9,h=3.7,y=0,arch=.75));R=outline(dict(u=0,w=1.9,h=3.7,y=0,arch=.75))
        P=np.array(R);poly('mirrorP',O+N*.03,X,Y,sh,lit='V',uvs=1.9*1.0,uvo=(.5+i*1.0,0));sweep('gold',O,X,Y,[tuple(v) for v in R],[(-.13,0),(-.13,.05),(-.08,.12),(-.03,.08),(0,.10),(.04,.04)],True,3,1.6)
        put('gold',move(lathe_mesh([(0,0),(.16,.03),(.22,.12),(.12,.26),(0,.32)],10),0,3.68,0),*(O+N*.06),s=(1.6,1,.5));Z=kit.Z;mark('mir%d'%i,p,G+2.2,z0+.06)
    for i in range(7):
        p=23.0+3.0*i;p=min(max(p,x0+.35),x1-.35)
        for s_ in('s','n'):
            O,Uu,L=basis(s_,*b,G);u=tou(s_,*b,dict(p=p))['u'];pilaster('mred',O,Uu,Y,u,0,.42,H-.62)
            if 0<i<6: wscon(s_,b,p,G+2.6,arms=2,I=.8)
        if 0<i<6: box('mgreen',p,G,z1-.36,.42,1.05,.42,sol=True);prop('marble_bust_01',p,G+1.05,z1-.36,PI,1.35,3,'#9a958c')
    for p in xs[::1]:
        if xs.index(p)%2==0: chandelier(p+1.5,G+3.15,5.7,.62,((1.,8),),2,1.2,.75)
    for i in range(5):
        a=x0+2.1+3.6*i;frame('gold',(0,G+H,0),X,Zz,a-1.5,z0+.9,3.0,3.6,[(p*1.6,v*2.) for p,v in FR]);poly('sunf',(a,G+H-.004,5.7),X,Zz,sbox(-1.42,-1.72,1.42,1.72),uvs=3.44,uvo=(.5,.5),lit='V')
    prop('Ottoman_01',26.,G,7.9-.0,PI,1.,3,'#6e675e',sol=(.44,.31,.5));prop('Ottoman_01',35.,G,7.95,PI,1.,3,'#6e675e',sol=(.44,.31,.5));prop('Sofa_01',31.0,G,3.45,0,1.,2,sol=(.8,.35,.8))
    debrisroom(x0+1,x1-1,z0,z1,G,8,71,r=.8)
    for w in W: shaft(A3(w['p'],G+2.9,z1),A3(w['p'],G+2.9,z1)-MOON*4.0,1.4,2.3,.55)
    z.box=[x0,G,z0,x1,G+H,z1];z.cam=[32,G+1.7,5.7];probes(*b,(G+.8,G+2.4),1.8)
def pnacze(O,Uu,L,ud):
    """ściana pałacu w oranżerii: pilastry, gzyms i łukowe kraty; WTEDY obrośnięte zielenią i kwiatami"""
    N=np.cross(Uu,Y);q=np.random.default_rng(77);W_,H_=2.3,4.4
    for u in(.45,ud-1.75,ud+1.75,L-.45): pilaster('mwhite',O,Uu,Y,u,0,.55,5.5)
    for h0,h1,d in((5.5,5.62,.14),(5.62,5.86,.08),(5.86,6.0,.24),(6.0,6.08,.30)): c=O+Uu*L/2+Y*h0+N*d/2;box('trim',c[0],c[1],c[2],d,h1-h0,L)
    ar=[(-W_/2,0),(W_/2,0)]+[(W_/2*math.cos(t),H_-W_/2+W_/2*math.sin(t)) for t in np.linspace(0,PI,17)];sh=Polygon(ar)
    for j,u0 in enumerate((2.45,9.9,12.75,15.6)):
        B=O+Uu*u0+Y*.12+N*.05;sweep('gold' if 0 else 'trim',B,Uu,Y,ar,[(-.05,0),(-.05,.05),(.04,.05),(.04,0)],True,3,1.6)
        for k in range(-12,13):
            for sg in(-1,1):
                x_=k*.36;l=sh.intersection(LineString([(x_-4*sg,-1.),(x_+(6-4)*sg+0.,5.)]))
                if l.is_empty or l.length<.15: continue
                (a,b),(c,d)=l.coords[0],l.coords[-1];p,e=B+Uu*a+Y*b+N*(.018+.012*sg),B+Uu*c+Y*d+N*(.018+.012*sg);t=nz(e-p);n=nz(np.cross(N,t))*.017;add('trim',[p-n,p+n,e+n,e-n],[N]*4,[(0,0),(.02,0),(.02,1),(0,1)],[(0,2,1),(0,3,2)] if np.dot(np.cross(e+n-(p-n),2*n),N)>0 else [(0,1,2),(0,2,3)])
        ivywall(B-Uu*W_*.5+N*.02,Uu,W_,H_*.96,330,2,40+j,m='leafd',s=.12,bias=1.05)
        for i in range(26):
            a,b=(q.random()-.5)*W_*.92,H_*q.random()**.8*.95
            if not sh.contains(Point(a,b)): continue
            p=B+Uu*a+Y*b+N*(.09+.04*q.random());r=.038+.02*q.random();put('flo%d'%(1+(j+i)%3),lathe_mesh([(0,-.4*r),(r,0),(.8*r,.5*r),(0,.7*r)],8,70),*p,rx=0,rz=-PI/2+.5*(q.random()-.5),era=2)
def ora():
    z=zone('ora',1024,20);b=(42.,60.,-6.,12.);x0,x1,z0,z1=b;S0=5.4;R=4.6;cx=51.;q=np.random.default_rng(8);z.keyN=1.0
    hole=sbox(43.,4.0,49.2,5.4);pool=Polygon(ellip(cx,-3.,4.3,4.3,40));poly('mosaic',(0,G,0),X,-Zz,sbox(x0,-z1,x1,-z0).difference(hole).difference(pool))
    for a in((x0,x1,-4.0,z1),(x0,43.,z0,-4.0),(49.2,x1,z0,-4.0),(43.,49.2,z0,-5.4)): floor(*a,G,3,'stone')
    # ściana zachodnia (pałac), niskie murki, szkło
    wall('fac',(x0,z1),(x0,z0),G,G+S0+R*.96,[dict(tou('w',*b,op(5.7,1.7,3.2,d=.5)),rm='trim')],cut=None);O,Uu,_=basis('w',*b,G);doorway(O,Uu,z1-5.7,1.7,3.2,crest=True)
    ivywall(O+Uu*.2,Uu,5.2,5.,420,1,3);ivywall(O+Uu*8.,Uu,9.5,6.5,760,1,4)
    pnacze(O,Uu,18.,z1-5.7)
    zs=np.linspace(z0,z1,7);xs=np.linspace(x0,x1,7);arc=lambda t:(cx-9.*math.cos(PI*t),G+S0+R*math.sin(PI*t))
    for s,(a,c) in sides(*b).items():
        if s=='w': continue
        wall('stone',a,c,G,G+.75,(),q=.8,solid_=False);O,Uu,L=basis(s,*b,G);N=np.cross(Uu,Y);rect('stone',O+Y*.75-N*.35,Uu,N,L,.35,lit='V') if False else grid('stone',O+Y*.75,Uu,-N,L,.35,12,1)
        solid(min(a[0],c[0])-(.4 if s=='w' else 0),max(a[0],c[0])+(.4 if s=='e' else 0),min(a[1],c[1])-(.4 if s=='n' else 0),max(a[1],c[1])+(.4 if s=='s' else 0),G,G+6)
        for i in range(7): p=O+Uu*L*i/6-N*.15;lathe('iron',p[0],G,p[2],[(.11,0),(.11,.2),(.07,.3),(.06,S0-.4),(.10,S0-.25),(.12,S0)],8)
        for h in(.8,2.3,3.8,S0): p=O-N*.15+Y*h;put('iron',tube_mesh([p,p+Uu*L*.5,p+Uu*L],.035 if h<5 else .07,4))
        for i in range(12): p=O+Uu*L*(i+.5)/12-N*.15;put('iron',tube_mesh([p+Y*.8,p+Y*S0],.018,3))
        for i in range(12):
            for j in range(3):
                e=3 if q.random()>.42 else 2;p=O+Uu*L*i/12-N*.15+Y*(.8+1.5*j);rect('glass',p,Uu,Y,L/12,1.5 if j<2 else S0-3.8,era=e,lit='V',occ=0)
                if e==2 and q.random()<.8:
                    w,h=L/12,1.5;t=q.random(4);poly('glass',p,Uu,Y,[(0,0),(w,0),(w,h*.3*t[0]),(w*.6,h*.12),(w*.35,h*.35*t[1]),(0,h*.6*t[2])],era=1,lit='V',occ=0)
    # sklepienie z żeber
    k=12;PT=[arc(t) for t in np.linspace(0,1,k+1)]
    for zz in zs: put('iron',tube_mesh([(a,y,zz) for a,y in PT],.075,6));
    for i,(a,y) in enumerate(PT): put('iron',tube_mesh([(a,y,z0),(a,y,3.),(a,y,z1)],.035 if i%3 else .06,4))
    for zz in(zs[:-1]+zs[1:])/2: put('iron',tube_mesh([(a,y,zz) for a,y in PT],.022,3))
    for i in range(k):
        a=A3(PT[i][0],PT[i][1],0);c=A3(PT[i+1][0],PT[i+1][1],0);d=c-a;l=float(np.linalg.norm(d));u=d/l
        for j in range(12):
            e=3 if q.random()>.46 else 2;za=z0+1.5*j;rect('glass',(a[0],a[1],za+1.5) if False else (a[0],a[1],za),u,Zz,l,1.5,era=e,lit='V',occ=0)
    for zz,Uu in((z0,X),(z1,-X)):   # szczyty
        for i in range(1,k): a,y=PT[i];put('iron',tube_mesh([(a,G+S0,zz),(a,y,zz)],.03,4))
        for i in range(k): a0,y0=PT[i];a1,y1=PT[i+1];e=3 if q.random()>.4 else 2;P=[(a0-cx,0),(a1-cx,0),(a1-cx,y1-G-S0),(a0-cx,y0-G-S0)];P=[p for n_,p in enumerate(P) if n_ in(0,1) or p[1]>1e-3];poly('glass',(cx,G+S0,zz),X,Y,P,era=e,lit='V',occ=0) if zz==z0 else poly('glass',(cx,G+S0,zz),-X,Y,[(-p[0],p[1]) for p in P][::-1],era=e,lit='V',occ=0)
    lathe('iron',cx,G+S0+R-.1,3.,[(.5,0),(.5,.1),(.1,.2),(.06,1.2),(0,1.6)],8)
    # basen z wyspą i fontanną zatrzymaną w czasie
    for r0,r1,y0,y1,m in((4.3,4.3,0,.55,'mwhite'),):
        sweep('mwhite',(0,G,0),X,-Zz,ellip(cx,-3.,4.3,4.3,40),[(.22,0),(.22,.42),(.28,.46),(.28,.54),(-.06,.54),(-.06,-.5)][::-1] if False else [(-.28,0),(-.28,.04),(-.22,.08),(-.22,.42),(-.28,.46),(-.28,.54),(.06,.54),(.06,-.6)],True)
    poly('ink',(0,G-.55,0),X,-Zz,pool,lit='V');poly('water',(cx,G+.30,3.),X,-Zz,ellip(0,0,4.25,4.25,36),era=1,lit='V',occ=0);poly('water',(cx,G+.38,3.),X,-Zz,ellip(0,0,4.25,4.25,36),era=2,lit='V',occ=0)
    for i in range(16): a=i*PI/8;c=(cx+4.3*math.cos(a),3.+4.3*math.sin(a));osolid(c[0],c[1],.86,.16,PI/2-a,G,G+1.3,1 if i==0 else 3)
    lathe('mwhite',cx,G-.4,3.,[(1.25,0),(1.25,.85),(1.32,.9),(1.32,1.0),(1.1,1.0),(1.0,1.02),(.7,1.02)],20);floor(cx-.95,cx+.95,2.05,3.95,G+.62,3,'stone');box('mwhite',cx-.35,G+.62,3.,.62,.75,.62);prop('gothic_statue',cx-.35,G+1.37,3.,PI/2+.5,1.05,3,'#7d8a80','#efe8d8');csolid(cx-.35,3.,.42,G,G+3)
    # WTEDY na wodzie pływają świece i lilie; TERAZ zostało kilka pustych miseczek
    qw=np.random.default_rng(21)
    for i in range(15):
        a=i*2*PI/15+.12+.18*qw.random();rr=(2.1,2.9,3.65)[i%3]+.3*qw.random();u,v=cx+rr*math.cos(a),3.+rr*math.sin(a)
        if u>cx+1. and abs(v-3.)<.95: continue
        lathe('gold',u,G+.375,v,[(0,.004),(.075,.004),(.115,.036),(.125,.036),(.085,-.01),(0,-.012)],14,2);lathe('candle',u,G+.38,v,[(.020,0),(.020,.07),(0,.074)],8,2);lit(u,G+.475,v,.9 if i%3==0 else 1.1,.85)
        if i%4==1: lathe('brass',u*.6+cx*.4,G+.298,v*.6+1.2,[(0,.004),(.075,.004),(.115,.036),(.125,.036),(.085,-.01),(0,-.012)],14,1)
    for i in range(34):
        a=qw.random()*2*PI;rr=1.55+2.5*qw.random();u,v=cx+rr*math.cos(a),3.+rr*math.sin(a);r0=.10+.13*qw.random();a0=qw.random()*6.28
        if u>cx+1. and abs(v-3.)<.85: continue
        th=np.linspace(a0+.22,a0+2*PI-.22,13);P=[A3(u,G+.392,v)]+[A3(u+r0*math.cos(t),G+.394+.006*(k_%2),v+r0*math.sin(t)) for k_,t in enumerate(th)];add('leafd',P,[Y]*14,[(p[0]*1.7,p[2]*1.7) for p in P],[(0,k_+2,k_+1) for k_ in range(12)],2)
        if i%6==0: put('flo%d'%(1+i//6%3),lathe_mesh([(0,0),(.06,.01),(.085,.05),(.05,.045),(.03,.03),(0,.035)],8,70),u+.02,G+.40,v,era=2)
    mark('hand1',cx+.05,G+2.05,3.4);mark('isle',cx+.55,G+.62,3.)
    # mostek tylko WTEDY
    br=[(cx+5.0,G+.02),(cx+4.4,G+.45),(cx+3.2,G+.86),(cx+2.0,G+.80),(cx+1.1,G+.62)]
    for i in range(4): (a,y),(c,y2)=br[i],br[i+1];ramp(c-(.2 if i==3 else 0),a,2.35,3.65,y2,y,1,2,'wood');d=A3(a-c,y-y2,0);l=float(np.linalg.norm(d));rect('wood',(c,y2,3.65),d/l,-Zz,l,1.3,era=2,lit='V');[put('gold',tube_mesh([(c,y2+.85,s),(a,y+.85,s)],.03,5),era=2) for s in(2.38,3.62)]
    for s in(2.38,3.62):
        for i in range(14): t=i/13;a=cx+5.0-3.9*t;y=np.interp(-a,[-p[0] for p in br],[p[1] for p in br]);lathe('gold',a,y,s,[(.014,0),(.014,.85)],4,2)
        osolid(cx+3.1,s,1.95,.05,0,G,G+2,2)
    kr=[]
    for j,(n,Rr,hh) in enumerate(((14,2.9,2.3),(9,1.7,1.6))):
        for i in range(n):
            a=i*2*PI/n+j*.3
            for t in np.linspace(.04,.97,16): r=.35+Rr*t;y=1.4+hh*4*t*(1-t)*.9-1.15*t;kr.append((r*math.cos(a)+(q.random()-.5)*.05,y+(q.random()-.5)*.06,r*math.sin(a)+(q.random()-.5)*.05))
    P,N,U2,I=drops([A3(*p) for p in kr],.035);add('crystal',P+A3(cx-.1,G+.3,3.),N,U2,I,2)
    # rabaty z roślinami
    def bed(a0,a1,c0,c1,n,sd):
        sh=sbox(a0,-c1,a1,-c0);sweep('stone',(0,G,0),X,-Zz,[(a0,-c1),(a1,-c1),(a1,-c0),(a0,-c0)],[(-.12,0),(-.12,.42),(.12,.42),(.12,.30)],True);poly('ground',(0,G+.32,0),X,-Zz,sh,lit='V' if False else 'L',q=.6);solid(a0-.12,a1+.12,c0-.12,c1+.12,G-.1,G+.5)
        r=np.random.default_rng(sd)
        for i in range(n):
            a=a0+.4+(a1-a0-.8)*r.random();c=c0+.4+(c1-c0-.8)*r.random();t=(i+sd)%4
            if t==0: palm(a,G+.32,c,2.2+2.6*r.random(),1.7+.6*r.random(),10,seed=sd*10+i)
            elif t==1: broad(a,G+.32,c,1.5+1.*r.random(),8,seed=sd*10+i)
            elif t==2: broad(a,G+.32,c,.8+.4*r.random(),10,seed=sd*10+i,m='leaf',w=.5)
            else: palm(a,G+.32,c,.5,1.2,12,seed=sd*10+i,dead=False);broad(a+.3,G+.32,c,.5,5,1,seed=i,m='leaf',w=.3)
    bed(43.2,45.4,-3.0,3.6,6,1);bed(43.2,46.,8.0,11.2,5,2);bed(48.2,53.8,9.2,11.3,6,3);bed(56.6,59.2,6.4,11.2,6,4);bed(57.2,59.3,-4.6,2.0,6,5);bed(50.6,55.4,-5.4,-3.4,5,6)
    for a,c,s in((46.9,-2.6,1.5),(46.8,7.2,1.6),(55.8,-1.6,1.5),(55.9,8.6,1.4)): prop('potted_plant_01',a,G-.24*s*.6,c,a,s,2,sol=(.3,.3,1.));lathe('terra',a+.9,G,c,[(.0,0),(.27,0),(.29,.05),(.27,.10),(.31,.26),(.37,.46),(.40,.58),(.45,.60),(.46,.66),(.44,.71),(.39,.71),(.38,.62)],28,3);broad(a+.9,G+.60,c,1.05,9,seed=int(a*3),m='leaf',w=.42);csolid(a+.9,c,.42,G,G+.7)
    for a,c,r_ in((46.6,1.0,PI/2),(55.6,4.8,-PI/2)): prop('ClassicConsole_01',a,G,c,r_,1.,3,'#6e675e',sol=(.75,.3,.9))
    # lampiony
    for i in range(18):
        a=44+(i%6)*2.9;c=-3.5+(i//6)*6.2+(i%2)*1.4;y=G+4.6+.8*math.sin(i*2.1);lampion(a,y,c,1.05,G+S0+R*math.sin(PI*(a-x0)/18)-.02,3.6)
    for i in range(16): a,c=43.5+q.random()*15,-5+q.random()*16;t=(a-42)/18;y=G+S0+R*math.sin(PI*t);vine(a,y,c,1.5+3.5*q.random(),1,i)
    tree(55.2,6.0-.2,G,6.2,5,.16,1,depth=3);debrisroom(43,59,-3,11,G,10,73);
    for i in range(3): shaft((46+4*i,G+8.6,8.-2*i),tuple(A3(46+4*i,G+8.6,8.-2*i)-MOON*9.5),1.6,3.,.5)
    for a,Uu,O in((None,-X,(49.2,B_,-4.0)),(None,X,(43.0,B_,-5.4))): rect('plaster',O,Uu,Y,6.2,G-B_)
    rect('plaster',(49.2,B_,-5.4),Zz,Y,1.4,G-B_) if False else None;flight(43.0,49.2,-5.4,-4.0,B_,G,22,1,'stone',ri='stone');solid(43.,49.2,-4.05,-3.95,G,G+1.05);solid(43.,49.2,-5.45,-5.35,G,G+1.05);solid(42.95,43.05,-5.4,-4.,G,G+1.05)
    balustrade((43.0,G,-4.0),(49.2,G,-4.0),'iron','iron',posts=False,step=.4,sol=False);balustrade((43.0,G,-5.4),(43.,G,-4.0),'iron','iron',posts=False,step=.4,sol=False)
    hidden((x0-.5,G-.3,z1+.5),X,-Zz,19,19) if False else hidden((42.9,B_-.02,-3.9),X,-Zz,6.4,1.6);hidden((x0-.55,G,2.),Zz,Y,8.,4.)
    z.box=[x0,G,z0,x1,G+S0+R,z1];z.cam=[51,G+2.6,8.];probes(*b,(G+.8,G+2.6,G+5.),2.4)
    return z
M('sunf',('sunf_n',),('sunf',),1.,.1,.25)
if __name__=='__main__':
    import sys;w=sys.argv[1]
    for n in w.split(','): (mir if n=='mir' else ora)();finish(float(sys.argv[2]) if len(sys.argv)>2 else .5)
