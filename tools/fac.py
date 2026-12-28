# elewacje pałacu (front i ogród)
from plants import *
def fwin(O,U,u,y,w,h,arch=1,ped=0,lights=True,nx=2,ny=4,pt=0,rm='trim',I=1.1,seed=0):
    """okno na elewacji: opaska, stolarka, świecąca tafla, naczółek"""
    N=np.cross(U,Y);O=np.asarray(O,float);o=dict(u=u,w=w,h=h,y=y,arch=arch)
    if pt: o['pt']=1
    if pt: sweep('stone',O,U,Y,[tuple(v) for v in outline(o)],[(-.22,0),(-.22,.08),(-.08,.14),(.03,.06),(.03,0)],True,3,1.6)
    else: casing('trim',O,U,Y,u,y,w,h,arch)
    poly('winlit',O-N*.34,U,Y,opshape(o),lit='V',occ=0);glazing(O,U,u,y,w,h if not pt else h-arch,0 if pt else arch,glass=False,depth=.26,nx=nx,ny=ny,fm='trim' if not pt else 'iron',seed=seed)
    if not pt: c=O+U*u+Y*(y-.06)+N*.11;box_('trim',c-Y*.10,U,w+.44,.12,.26)
    if ped:
        yy=y+h+.20;hw=w/2+.34;c=O+U*u+Y*yy+N*.10;box_('trim',c,U,2*hw,.13,.30);T=[(-hw,0),(hw,0),(0,.55)] if ped==1 else [(-hw,0),(hw,0)]+arcpts(0,0,hw,.52,.25,PI-.25,8);P=O+U*u+Y*(yy+.13);poly('trim',P+N*.10,U,Y,T,lit='V');E=T[1:]+[T[0]];sweep('trim',P,U,Y,E,[(-.02,.0),(-.02,.27),(.10,.27),(.13,.0)],False,3,1.5)
        for s in(-1,1): c=O+U*(u+s*(hw-.12))+Y*(yy-.42)+N*.09;box_('trim',c,U,.16,.42,.20)
    if lights: v=O+U*u+Y*(y+h*.45)+N*.7;candle(v[0],v[1],v[2],I*1.5)
def fblock(a,b,y0,y1,ops,q=1.,m='fac',plinth=1.55,quo=True,era=3,solid_=True):
    a=np.array(a,float);b=np.array(b,float);L=float(np.linalg.norm(b-a));d=(b-a)/L;U=A3(d[0],0,d[1]);O=A3(a[0],y0,a[1]);N=np.cross(U,Y)
    wall(m,a,b,y0+plinth,y1,[dict(o,y=o['y']-plinth,d=.72 if o['kind']=='door' else .36,rm=o.get('rm','trim')) for o in ops],q=q,solid_=False)
    if plinth:
        wall('stone',a+np.array([N[0],N[2]])*.10,b+np.array([N[0],N[2]])*.10,y0,y0+plinth,[dict(u=o['u'],w=1.0,h=.62,y=.42,d=.3,kind='window') for o in ops if o.get('cel')],q=q*.8,solid_=False);sweep('trim',O+Y*plinth,U,N*1.,[(0,0),(L,0)],[(0,0),(0,0)],False) if False else None
        c=O+U*L/2+Y*(plinth-.06)+N*.08;box_('trim',c,U,L,.16,.24)
        for o in ops:
            if o.get('cel'): rect('winlit',O+U*(o['u']-.5)+Y*.42-N*.12,U,Y,1.0,.62,lit='V',occ=0);[put('iron',tube_mesh([O+U*(o['u']+k)+Y*.42+N*.02,O+U*(o['u']+k)+Y*1.04+N*.02],.014,4)) for k in(-.3,-.1,.1,.3)]
    if solid_: c=(a+b)/2-np.array([N[0],N[2]])*.3;osolid(c[0],c[1],L/2,.45,math.atan2(-d[1],d[0]),y0-1,y1)
    return O,U,N,L
def cornice(O,U,L,y,k=1.,dent=True,m='trim'):
    P=[(0,0),(.10,0),(.10,.12),(.22,.20),(.30,.34),(.52,.40),(.52,.56),(.62,.66),(.62,.78),(0,.80)];sweep(m,np.asarray(O)+Y*y,-U,np.cross(Y,-U),[(-L,0),(0,0)],[(a*k,b*k) for a,b in P],False,3,2.2)
    if dent: dentils(m,O,U,L,y+.12*k,.26*k,.14*k,.34*k,.16*k)
def quoins(O,U,u,y0,y1,s=1):
    N=np.cross(U,Y);k=int((y1-y0)/.5)
    for i in range(k): w=.72 if i%2 else .48;c=np.asarray(O)+U*(u+s*w/2)+Y*(y0+i*.5+.02)+N*.03;box_('trim',c,U,w,.45,.09)
def urn(x,y,z,s=1.,m='stone'): lathe(m,x,y,z,[(.30*s,0),(.30*s,.08*s),(.10*s,.16*s),(.10*s,.24*s),(.34*s,.46*s),(.38*s,.72*s),(.31*s,.78*s),(.39*s,.83*s),(.39*s,.87*s),(.25*s,.93*s),(.12*s,.97*s),(.08*s,1.01*s),(.125*s,1.07*s),(.10*s,1.15*s),(0,1.24*s)],16)
def parapet(a,b,y,h=1.0,n=5,stat=0,m='trim'):
    a=np.array(a,float);b=np.array(b,float);L=np.linalg.norm(b-a);d=(b-a)/L;balustrade((a[0],y,a[1]),(b[0],y,b[1]),'mwhite','trim',step=.42,h=h,sol=False,posts=False)
    for i in range(n+1):
        p=a+d*L*i/n;box(m,p[0],y,p[1],.55,h+.08,.55,math.atan2(-d[1],d[0]))
        if stat==2 or(stat and i%2==stat-1): prop('gothic_statue_lo',p[0],y+h+.08,p[1],math.atan2(-d[1],d[0])+.0,.95,3,'#7f8a86','#e9e2d2')
        else: urn(p[0],y+h+.08,p[1],.9)
def tower():
    """wieża zegarowa ponad dachem"""
    x0,x1,z0,z1=-3.35,3.35,2.85,9.5;T=27.6;dc=23.15;w=dict(s=((x0,z1),(x1,z1)),e=((x1,z1),(x1,z0)),n=((x1,z0),(x0,z0)),w=((x0,z0),(x0,z1)))
    for k,(a,b) in w.items():
        a=np.array(a);b=np.array(b);L=float(np.linalg.norm(b-a));d=(b-a)/L;U=A3(d[0],0,d[1]);N=np.cross(U,Y);O=A3(a[0],13.,a[1]);wall('fac',a,b,13.,T,[dict(u=L/2,w=1.6,h=2.6,y=T-13-2.9,arch=1,d=.6,kind='window')],solid_=False,q=.8);poly('ink',O+U*L/2+Y*(T-13-2.9)-N*.6,U,Y,[(-.8,0),(.8,0),(.8,2.6),(-.8,2.6)],lit='V')
        for i in range(6): p=O+U*(L/2-.8)+Y*(T-13-2.7+.36*i)-N*.2;grid('wood',p,U,nz(Y*.8+N*.6),1.6,.34,1,1)
        cc=O+U*L/2+Y*(dc-13)+N*.05;poly('dial',cc+N*.02,U,Y,ellip(0,0,1.45,1.45,40),uvs=2.9,uvo=(.5,.5),lit='V');sweep('gold',cc,U,Y,ellip(0,0,1.5,1.5,40),[(-.30,0),(-.30,.14),(-.12,.26),(.02,.12),(.02,0)],True)
        for l,wd,t in((.80,.12,-.07),(1.22,.08,-.31)): dd=U*math.sin(t)+Y*math.cos(t);s=np.cross(N,dd);add('ink',[cc+N*.10-s*wd,cc+N*.10+s*wd,cc+N*.10+dd*l],[N]*3,[(0,0),(.1,0),(.1,.3)],[(0,1,2)])
        for s in(0,1): pilaster('trim',O,U,Y,.45 if s==0 else L-.45,2.2,.7,T-13-3.2,.14)
        cornice(O,U,L,T-13-.1,.9);cornice(O,U,L,6.2,.55);v=cc+N*1.2;candle(v[0],v[1],v[2],2.4)
    for sx in(-1,1):
        for zz in(z0+.1,z1-.1): urn(sx*3.3,T+.65,zz,1.3,'mwhite')
    z=(z0+z1)/2;lathe('roof',0,T+.6,z,[(4.3,0),(4.1,.35),(3.2,.9),(2.6,1.7),(2.5,2.6),(2.7,3.3),(2.5,4.2),(1.7,5.2),(1.1,5.9),(.9,6.6)],8,3,a0=PI/8,a1=2*PI+PI/8);lathe('trim',0,T+7.2,z,[(1.05,0),(1.05,.2),(.9,.25),(.9,.4)],8);[lathe('trim',.85*math.cos(a),T+7.5,z+.85*math.sin(a),[(.09,0),(.09,1.7)],5) for a in np.linspace(0,2*PI,8,endpoint=False)];lathe('roof',0,T+9.2,z,[(1.25,0),(1.2,.15),(.9,.5),(.95,1.),(.5,1.7),(.12,2.6),(.06,4.6),(0,4.7)],8);put('gold',lathe_mesh([(0,-.24),(.24,0),(0,.24)],10),0,T+13.2,z)
def roofs():
    """dachy skrzydeł korpusu"""
    for x0,x1,z0,z1 in((-22.,22.,-9.4,9.5),):
        y=13.4;h=4.4;i=4.6;A=[(x0,z1),(x1,z1),(x1,z0),(x0,z0)];B=[(x0+i,z1-i),(x1-i,z1-i),(x1-i,z0+i),(x0+i,z0+i)]
        for k in range(4):
            a,b,c,d=A[k],A[(k+1)%4],B[(k+1)%4],B[k];P=[A3(a[0],y,a[1]),A3(b[0],y,b[1]),A3(c[0],y+h,c[1]),A3(d[0],y+h,d[1])];U=nz(P[1]-P[0]);V=P[3]-P[0];V=nz(V-U*(V@U));O=P[0];poly('roof',O,U,V,[((p-O)@U,(p-O)@V) for p in P],lit='V' if False else 'L',q=.35)
        poly('roof',(0,y+h,0),X,-Zz,sbox(x0+i,-(z1-i),x1-i,-(z0+i)),q=.3)
        for cx in(-19.2,-15.,15.,19.2,-8.5,8.5):   # lukarny
            z=z1-1.9;box('fac',cx,y+1.0,z-.5,1.5,1.9,2.2);poly('winlit',(cx,y+1.35,z+.61),X,Y,opshape(dict(u=0,w=.9,h=1.2,y=0,arch=1)),lit='V');casing('trim',(cx,y+1.35,z+.60),X,Y,0,0,.9,1.2,1);sweep('roof',(cx,y+2.9,z-.8),X,Y,[(.95,-.05),(0,.62),(-.95,-.05)],[(0,-1.2),(0,1.6),(.08,1.6),(.08,-1.2)],False,3,3.,flip=True)
        for cx,cz in((-17,0),(17,0),(-11,-3),(11,-3),(-20,-6),(20,-6)): box('brick',cx,y+2,cz,1.1,4.6,1.5);box('stone',cx,y+6.6,cz,1.35,.22,1.75)
def lamp(x,z,y=0,h=2.7,I=2.2): lathe('iron',x,y,z,[(.16,0),(.16,.10),(.07,.2),(.045,.4),(.04,h-.4),(.09,h-.3),(.05,h-.2)],7);lathe('paper',x,y+h-.2,z,[(.05,0),(.15,.05),(.17,.32),(.05,.36)],6,2);lathe('glass',x,y+h-.2,z,[(.05,0),(.15,.05),(.17,.32),(.05,.36)],6,1);lathe('iron',x,y+h+.16,z,[(.20,0),(.12,.10),(.03,.18),(0,.24)],6);lit(x,y+h+.02,z,I*3.,1.5)
def horse(x,z,ry,y=0): prop('horse_statue_01',x,y-.05*9.2,z,ry,9.2,2,'#3a332c','#5a4636',clip=.052)
def crv(P,n=8):
    """gładka krzywa przez punkty (Catmull-Rom)"""
    P=[np.asarray(p,float) for p in P];Q=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]];o=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for k in range(n): t=k/n;o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o+[P[-1]]
def sleigh(x,z,ry,m='mred',y=0,era=3):
    """sanie: na dwóch giętych płozach, z wysokim oparciem i zawiniętym przodem; przód w stronę +a"""
    c,s=math.cos(ry),math.sin(ry);P=lambda a,h,b:np.array((x+a*c+b*s,y+h,z-a*s+b*c));W=.56
    for t in(-1,1):
        R_=crv([(-1.55,.10),(-1.2,.045),(0,.04),(1.1,.05),(1.62,.20),(1.96,.62),(1.90,1.02),(1.62,1.10),(1.50,.92),(1.62,.80)],7);put('iron',tube_mesh([P(a,h,t*.52) for a,h in R_],.030,7),era=era)
        for a,a2 in((-1.05,-.92),(-.2,-.2),(.72,.66)): put('iron',tube_mesh(crv([P(a,.05,t*.52),P(a+.07,.24,t*.50),P(a2,.47,t*.46)],5),.019,6),era=era);put('iron',tube_mesh([P(a2,.46,-.46),P(a2,.46,.46)],.017,6),era=era)
    # burta: obrys z miękką linią górną
    G_=crv([(-1.42,1.46),(-1.36,.98),(-1.18,.62),(-.90,.48)],6)+crv([(-.90,.48),(.1,.46),(.80,.47),(1.10,.58),(1.30,.86),(1.42,1.14)],6)[1:];T_=crv([(1.42,1.14),(1.18,1.02),(.80,.84),(.20,.80),(-.40,.92),(-.86,1.20),(-1.42,1.46)],7)[1:-1];S=Polygon([(float(p[0]),float(p[1])) for p in G_+T_]).buffer(0);sc=__import__('shapely.affinity',fromlist=['scale']).scale
    for t in(-1,1):
        for e in(1,-1): O=P(0,0,t*W+t*e*.022);U=A3(c,0,-s)*t*e;poly(m if e>0 else 'velvet',O,U,Y,sc(S,t*e,1,origin=(0,0)),era=era,q=.8)
        put('gold',tube_mesh([P(p[0],p[1],t*W) for p in T_],.020,6),era=era);put('gold',tube_mesh([P(p[0],p[1],t*(W+.004)) for p in G_],.015,5),era=era)
        put('gold',tube_mesh([P(-.62+.20*math.cos(a),.80+.13*math.sin(a),t*(W+.026)) for a in np.linspace(0,2*PI,19)],.008,4),era=era)
    n=len(G_);V=np.array([P(p[0],p[1],b) for p in G_ for b in(-W,W)]);T2=np.gradient(np.array([p[:2] for p in G_]),axis=0);Nn=np.array([nz(A3(*(P(-g[1],g[0],0)-P(0,0,0)))) for g in T2 for _ in(0,1)]);u=np.array([(w_,k*.12) for k in range(n) for w_ in(0,1.1)]);I=[t for k in range(n-1) for t in((2*k,2*k+1,2*k+3),(2*k,2*k+3,2*k+2))];J=[(a,c_,b) for a,b,c_ in I]
    fl=np.dot(np.cross(V[1]-V[0],V[3]-V[0]),Nn[0])>0;add('velvet',V+Nn*.02,Nn,u,I if fl else J,era);add(m,V-Nn*.02,-Nn,u,J if fl else I,era)
    q=P(-.72,.50,0);box('wood',*q,.62,.26,2*W-.05,ry,era);q=P(-.72,.76,0);box('velvet',*q,.60,.11,2*W-.09,ry,era);[put('gold',tube_mesh([P(a,1.12 if a>1 else 1.44,-W),P(a,1.12 if a>1 else 1.44,W)],.020,6),era=era) for a in(1.42,-1.42)]
    # dyszel opuszczony na ziemię: nikt nie został, żeby zaprząc
    for t in(-1,1): put('wood',tube_mesh([P(1.30,.42,t*.40),P(2.4,.17,t*.34),P(3.75,.035,t*.30)],.030,6,.022),era=era)
    put('wood',tube_mesh([P(2.35,.19,-.36),P(2.35,.19,.36)],.022,5),era=era);osolid(x,z,1.75,.66,ry,y-1,y+1.5,era);candle(*P(1.6,1.3,0),1.2);prop('Lantern_01',*(P(1.42,1.13,W-.10)),ry,.72,era,'#b7a98c','#ffffff',only=(0,)) if False else None
def spruce(x,z,h,seed=0,y=0,era=3,k=None):
    q=np.random.default_rng(seed);T=[];N=[];Uv=[];I=[];k=k or max(8,int(h*.62));n=8;lx,lz=(q.random(2)-.5)*.03*h
    for t_ in range(k):
        t=t_/k;w=1-t;r=h*(.185+.02*q.random())*w**.92+.10;y0=y+h*(.05+.90*t**.94);top=y+h*min(1.,.05+.90*t**.94+(.20*w+.055));b=len(T);cx,cz=x+lx*t,z+lz*t;T.append((cx,top,cz));N.append((0,1,0));Uv.append((0,top));ph=q.random()*6.3
        for i in range(2*n):
            a=ph+i*PI/n+.10*(q.random()-.5);tip=i%2;rr=r*((.80+.38*q.random()) if tip else (.42+.10*q.random()));T.append((cx+rr*math.cos(a),y0-(.13*r*(.6+.8*q.random()) if tip else -.20*r),cz-rr*math.sin(a)));N.append((math.cos(a)*.85,.5,-math.sin(a)*.85));Uv.append((a*r,y0))
        I+=[(b,b+1+i,b+1+(i+1)%(2*n)) for i in range(2*n)]
    b=len(T);T+=[(x+lx-.05,y+h*.97,z+lz),(x+lx+.05,y+h*.97,z+lz),(x+lx,y+h*1.06,z+lz)];N+=[(0,1,0)]*3;Uv+=[(0,0),(.1,0),(0,.3)];I.append((b,b+1,b+2))
    add('spruce',T,nz(np.array(N,float)),np.array(Uv,float),I,era,occ=0 if h>9 else 1)
def forest(cx,cz,r0,r1,n,a0=0,a1=2*PI,seed=0,h=(11,19),skip=lambda x,z:False):
    q=np.random.default_rng(seed)
    for i in range(n): a=a0+(a1-a0)*(i+q.random())/n;r=r0+(r1-r0)*q.random();None if skip(cx+r*math.cos(a),cz-r*math.sin(a)) else spruce(cx+r*math.cos(a),cz-r*math.sin(a),h[0]+(h[1]-h[0])*q.random(),seed*1000+i)
def treeline(cx,cz,r,h,a0,a1,n=90,seed=0,m='hedge',era=3):
    q=np.random.default_rng(seed);T=[];N=[];Uv=[];I=[];A=np.linspace(a0,a1,n)
    for k,a in enumerate(A):
        hh=h*(.62+.38*q.random()+.22*math.sin(k*.31+seed)+(.25 if k%2 else -.1));p=A3(cx+r*math.cos(a),0,cz-r*math.sin(a));d=nz(A3(cx,0,cz)-p);T+=[p-Y*1.,p+Y*hh*.6,p+Y*hh];N+=[d,nz(d+Y*.3),nz(d+Y)];Uv+=[(k*3.,0),(k*3.,hh*.6),(k*3.,hh)]
    for k in range(n-1):
        for j in(0,1): b=k*3+j;I+=[(b,b+3,b+4),(b,b+4,b+1)]
    T=np.array(T);N=np.array(N);I=np.array(I);g=np.cross(T[I[:,1]]-T[I[:,0]],T[I[:,2]]-T[I[:,0]]);bad=np.sum(g*N[I[:,0]],1)<0;I[bad]=I[bad][:,::-1];add(m,T,N,np.array(Uv)/MATS[m][2],I,era,occ=0)
def terr(m,x0,x1,z0,z1,step,f=None,era=3,hole=None,q=1.):
    """teren: siatka z wysokością f(x,z)"""
    nx=max(1,int((x1-x0)/step));nzz=max(1,int((z1-z0)/step));xs=np.linspace(x0,x1,nx+1);zs=np.linspace(z0,z1,nzz+1);P=np.array([(a,(f(a,c) if f else 0.),c) for c in zs for a in xs]);H=P[:,1].reshape(nzz+1,nx+1);gx=np.gradient(H,axis=1)/(xs[1]-xs[0]) if nx else 0*H;gz=np.gradient(H,axis=0)/(zs[1]-zs[0]);N=nz(np.stack([-gx,np.ones_like(H),-gz],2)).reshape(-1,3);I=[]
    for j in range(nzz):
        for i in range(nx):
            c=((xs[i]+xs[i+1])/2,(zs[j]+zs[j+1])/2)
            if hole and hole(*c): continue
            a=j*(nx+1)+i;I+=[(a,a+nx+1,a+nx+2),(a,a+nx+2,a+1)]
    add(m,P,N,P[:,[0,2]]/MATS[m][2],I,era,bias=.03)
