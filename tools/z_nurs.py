from things import *
M('draw',('draw',),('draw',),1.,.4,.6,ds=1);M('paint1',('paint1','#66625a'),('paint1',),1.,.10,.22);M('paint2',('paint2','#66625a'),('paint2',),1.,.10,.22);M('toy',('trim_n','#7a5a50'),('trim','#c8402e'),.6,.12,.3);M('toy2',('trim_n','#5a6a78'),('trim','#3a6ea8'),.6,.12,.3)
M('hair1',('velv0','#1e1612'),('velv0','#3a2216'),.3,.08,.1);M('hair2',('velv0','#4a3c28'),('velv0','#b98a48'),.3,.08,.1);M('hair3',('velv0','#2a1712'),('velv0','#6a2c18'),.3,.08,.1);M('hedge',('hedge','#6a7064'),('hedge',),1.,.1,.2) if 'hedge' not in kit.MATS else None;M('toy_n1',('velv0','#4a3038'),('velv0','#a8323a'),.5,.08,.1);M('toy_n2',('velv0','#34444c'),('velv0','#2a6a8a'),.5,.08,.1)
def dollhouse(x,y,z,s=1/46.,era=3):
    """makieta pałacu na stole, otwarta od góry: x_model = x + X*s; każda sala ma swoje ściany, podłogę i meble"""
    P=lambda a,b:(x+a*s,z+b*s);hb=.105;F=y+.05
    dr=[(9.4,4),(10,4),(-9.4,4),(-10,4),(0,-6),(0,-6.6),(0,-8.9),(0,-10.2),(19.6,-.6),(19.6,-1.2),(21.3,5.7),(22.7,5.7),(41.3,5.7),(42,5.7),(-12.2,-1.2),(-12.2,-1.8),(-21.3,5.7),(-22.7,5.7),(-41.3,5.7),(-42,5.7),(0,8.8)]
    def rm(x0,x1,z0,z1,m,wm,h=hb,wu=.16):
        a=P(x0,z0);b=P(x1,z1);rect(m,(a[0],F+.002,b[1]),X,-Zz,b[0]-a[0],b[1]-a[1],era=era,lit='V',uvs=.25)
        for (p,q) in(((x0,z0),(x1,z0)),((x1,z0),(x1,z1)),((x1,z1),(x0,z1)),((x0,z1),(x0,z0))):
            p2,q2=P(*p),P(*q);L=math.dist(p2,q2);d=A3((q2[0]-p2[0])/L,0,(q2[1]-p2[1])/L);ry=math.atan2(-d[2],d[0]);n=np.cross(d,Y);hh=[]
            for (dx,dz) in dr:
                e=P(dx,dz);t=(e[0]-p2[0])*d[0]+(e[1]-p2[1])*d[2]
                if 0<t<L and abs((e[0]-p2[0])*d[2]-(e[1]-p2[1])*d[0])<.012: hh.append(t)
            for u,v in segs(L,[(t-.022,t+.022) for t in hh]):
                c=(u+v)/2;px,pz=p2[0]+d[0]*c,p2[1]+d[2]*c;box('fac',px,F,pz,v-u,h,.012,ry,era,sub=.5);box('gold',px,F+h,pz,v-u+.004,.005,.017,ry,era,sub=.5)
                for sg in(1,-1):   # tapeta po stronie sali
                    O=A3(p2[0],F,p2[1])+d*(u if sg>0 else v)+n*.0068*sg;mid=O+d*sg*(v-u)/2+n*sg*.01
                    if a[0]<mid[0]<b[0] and a[1]<mid[2]<b[1]: rect(wm,O,d*sg,Y,v-u,h,era=era,lit='V',uvs=wu)
    box('wood',x,y-.02,z-.12,2.86,.07,1.36,era=era,sub=.5);[box('gold',x,y+.05,z-.12+t*.675,2.86,.012,.012,era=era,sub=.6) for t in(-1,1)];rect('hedge',(x-1.42,y+.0508,z+.55),X,-Zz,2.84,1.34,era=era,lit='V',uvs=.3)
    D=dict(hall=(-9.4,9.4,-6,8.8,'checker','mred'),din=(10,21.3,-.6,8.8,'herr','damg'),kr=(10,21.3,-8.8,-1.2,'tiles','tiles'),lib=(-21.3,-10,-1.2,8.8,'herr','wood'),stu=(-21.3,-10,-8.8,-1.8,'herr','damr'),ves=(-9.4,9.4,-8.9,-6.6,'checker','panel'),ball=(-12.5,12.5,-25.3,-10.2,'star','damy'),mir=(22.7,41.3,3,8.4,'herr','stucco'),ora=(42,60,-6,12,'mosaic','trim'),por=(-41.3,-22.7,3,8.4,'herr','damr'),cha=(-60,-42,-6,12,'poch','starv'))
    for k,(a,b,c,d,m,w) in D.items(): rm(a,b,c,d,m,w,hb if k!='ora' else .035)
    bb=lambda m,a,c,w,h,d,ry=0,y0=0,e=era: box(m,P(a,c)[0],F+.002+y0,P(a,c)[1],w*s,h,d*s,ry,e,sub=.6)
    bb('wood',15.6,4.1,8.2,.018,1.6);bb('trim',15.6,4.1,7.6,.002,1.2,y0=.018);[bb('mred',12.2+i*1.1,4.1+t*1.5,.5,.022,.45) for i in range(7) for t in(-1,1)]
    [bb('books',a,c,w,.06,d) for a,c,w,d in((-20.8,1.2,.6,4.2),(-20.8,7.6,.6,1.8),(-17.,-.7,6.,.6),(-10.5,.6,.6,3.),(-10.5,7.2,.6,2.6))];bb('rug',-15.7,4.,6,.002,5.);bb('wood',-15.7,3.9,2.8,.016,1.5);bb('wood',-15.6,-5.4,2.6,.016,1.3);bb('rug',-15.6,-4.8,5,.002,4)
    bb('rug',0,1.2,4.6,.002,10.);[bb('mwhite',t*3.4,-4.4,1.3,.01+.008*i,.7-.0*i,y0=0) for i in range(1) for t in(-1,1)];[bb('mwhite',0,-3.2-.42*i,4.4,.008*(i+1),.42) for i in range(6)]
    for t in(-1,1): bb('mgreen',t*8.2,-10.9,3.6,.016,.8);bb('gold',11.6,-17.75+t*.8,1.0,.035,.9)
    [lathe('gold',*[(P(a,c)[0]),F+.002,P(a,c)[1]],[(.012,0),(.004,.012),(.003,.055),(.014,.06),(0,.068)],6,era) for a,c in((-7,-14),(7,-14),(-7,-22),(7,-22))]
    [bb('mirror',24.5+3*i,3.12,1.7,.075,.12) for i in range(6)];[bb('gold',a,5.7,.5,.045,.5) for a in(27,33,39)];[bb('paint3',-39.5+3*i,3.12,1.5,.05,.12,y0=.03) for i in range(6)]
    [bb('wood',-46.-1.4*(i//2),3.+(2.2 if i%2 else -2.2),.5,.018,2.6) for i in range(10)];bb('mwhite',-57.5,3.,1.4,.03,3.);bb('gold',-59.4,3.,.4,.085,2.2);bb('stone',15,-7.9,4,.02,.8)
    for i in range(6): a,c=P(44+i*3,-3+((i*7)%11));lathe('leaf' if i%2 else 'mgreen',a,F,c,[(.01,0),(.004,.03),(.022,.045),(0,.09)],7,era)
    a,b=P(0,1);b-=.10;box('fac',a,F,b,.14,.34,.14,era=era,sub=.2);box('gold',a,F+.34,b,.156,.008,.156,era=era,sub=.2);lathe('roof',a,F+.348,b,[(.105,0),(.05,.08),(.02,.16),(0,.2)],4,era);lathe('gold',a,F+.53,b,[(.004,0),(.004,.05),(.012,.055),(0,.07)],6,era)
    for n_,ry in((Zz,0),(X,PI/2),(-X,-PI/2)): c=A3(a,F+.27,b)+n_*.0712;poly('dial',c,np.cross(Y,n_),Y,ellip(0,0,.055,.055,24),era=era,lit='V',uvs=.11,uvo=(.5,.5))
    for u in(-1.28,1.28):
        for v in(-.7,.44): lathe('wood',x+u,y-.62,z+v,[(.03,0),(.05,.06),(.03,.2),(.045,.45),(.03,.6)],8,era)
    cur().marks['doll']=[round(x,3),round(y+.055,3),round(z,3),round(s,6)];osolid(x,z-.12,1.43,.68,0,y-.62,y+.2,era)
def fr3(x,z,ry):
    """układ lokalny mebla: a w prawo, h w górę, b do przodu"""
    c,s=math.cos(ry),math.sin(ry);return A3(c,0,-s),A3(s,0,c),(lambda a,h,b:A3(x+a*c+b*s,h,z-a*s+b*c))
def teatrzyk(x,y,z,ry):
    """domowy teatrzyk: dekoracja z pierwszym obrazem fresku, brak następnych"""
    U,N,at=fr3(x,z,ry);bx=lambda m,a,h0,b,w,h,d,**k:box(m,*at(a,y+h0,b),w,h,d,ry,**k)
    bx('mred' if 0 else 'velvet',0,0,0,1.30,.80,.50);bx('gold',0,.0,0,1.34,.05,.54);bx('gold',0,.78,.02,1.38,.045,.60);O=at(-.65,y,.253)
    for i in range(3): frame('gold',O,U,Y,.05+i*.42,.12,.36,.58,[(p*.55,v*.6) for p,v in FR]);sun(at(-.42+i*.42,y+.41,.268),U,Y,N,.115)
    for t in(-1,1): bx('velvet',t*.58,.825,-.02,.16,.90,.44);lathe('gold',*at(t*.58,y+.825,.24),[(.045,0),(.045,.02),(.026,.05),(.024,.80),(.04,.85),(.045,.90)],12)
    bx('velvet',0,1.725,-.02,1.34,.16,.46);bx('gold',0,1.72,.02,1.38,.02,.50);bx('gold',0,1.875,.02,1.42,.03,.52);sh=[(.52*math.cos(a),.30*math.sin(a)) for a in np.linspace(0,PI,17)];poly('starv',at(0,y+1.905,.21),U,Y,sh,lit='V',uvs=.8);poly('starv',at(0,y+1.905,.15),-U,Y,sh,lit='V',uvs=.8);put('gold',tube_mesh([at(p[0],y+1.905+p[1],.19) for p in sh],.022,6));sun(at(0,y+2.02,.235),U,Y,N,.15)
    bx('wood',0,.825,-.02,1.0,.006,.42);pquad('fresk',at(-.50,y+.83,-.215),U*1.0,Y*.89,N,(.0127,.034,.329,.841),3,6,6);bx('wood',0,.82,-.235,1.3,1.0,.02)
    for t in(-1,1): curtain(at(t*.50,y+1.72,.13),-U*t,.23,.88,'velvet',folds=4,amp=.018,ny=6,nx=16)
    curtain(at(-.50,y+1.735,.17),U,1.0,.13,'velvet',folds=10,amp=.012,ny=2,nx=40);put('gold',tube_mesh([at(-.5+.1*i,y+1.60-.010*(i%2),.275) for i in range(11)],.006,4))
    for a in(-.36,-.12,.12,.36): lathe('gold',*at(a,y+.825,.225),[(.026,0),(.030,.03),(0,.035)],8);lit(*at(a,y+.93,.12),.32,.5)
    # drewniany Turoń na scenie
    p=at(.10,y+.90,.03);put('bark',lathe_mesh([(0,-.15),(.05,-.13),(.066,-.04),(.06,.06),(.035,.14),(0,.155)],10),*p,ry=ry,rz=PI/2);q=at(-.10,y+.89,.05);put('wood',lathe_mesh([(0,-.07),(.02,-.065),(.034,0),(.03,.05),(0,.065)],8),*q,ry=ry,rz=PI/2-.25)
    for t in(-1,1): put('trim',tube_mesh([at(-.075,y+.915,.05+t*.02),at(-.06,y+.96,.05+t*.045),at(-.085,y+1.0,.05+t*.04)],.008,5,r1=.002))
    osolid(x,z,.68,.27,ry,y,y+2.1)
M('lalt',('lalt_n','#d6d0c4'),('lalt','#fff8ee'),1.,.10,.35);M('porc',('trim_n','#b8b0a2'),('trim','#efe0d2'),1.,.10,.30)
def glowka(hair,at=(0,0,0),n=44,m=34):
    """porcelanowa główka: kula z oczodołami, nosem, policzkami i brodą; twarz to malunek rzutowany z przodu; at = środek głowy"""
    th=np.linspace(.0,PI,m);fi=np.linspace(-PI,PI,n+1);T,F=np.meshgrid(th,fi,indexing='ij');x=np.sin(T)*np.sin(F);y=np.cos(T);z=np.sin(T)*np.cos(F);X_=x*.0665*(1-.10*np.clip(-y,0,1)**2);Y_=y*.0790;Z_=z*np.where(z>0,.0640,.0700)
    g=lambda a,b,sa,sb:np.exp(-((X_-a)/sa)**2-((Y_-b)/sb)**2);fr=np.clip(z,0,1)**.5
    dz_=fr*(.0105*g(0,-.0075,.0062,.0115)+.0035*g(0,.006,.0050,.016)-.0040*(g(.0245,.0085,.0135,.0085)+g(-.0245,.0085,.0135,.0085))+.0032*(g(.031,-.020,.017,.016)+g(-.031,-.020,.017,.016))+.0040*g(0,-.0345,.0105,.0055)+.0050*g(0,-.058,.017,.011)+.0016*g(0,.036,.030,.016));Z_=Z_+dz_
    P=np.stack([X_,Y_,Z_],-1).reshape(-1,3);I=[]
    for j in range(m-1):
        for i in range(n):
            a=j*(n+1)+i;I+=[(a,a+n+1,a+1),(a+1,a+n+1,a+n+2)]
    I=np.array(I);c=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);bad=(c*P[I].mean(1)).sum(1)<0;I[bad]=I[bad][:,::-1];c[bad]*=-1;N=np.zeros_like(P);[np.add.at(N,I[:,k],c) for k in range(3)]
    for j in range(m): a=j*(n+1);q=N[a]+N[a+n];N[a]=N[a+n]=q
    N=nz(N);A=np.array(at);Q=np.stack([P[:,0]/.150+.5,P[:,1]/.170+.5],1);fz=P[I][:,:,2].min(1)>.004;ok=np.abs(c).sum(1)>1e-12;zw=lambda m_,P_,N_,U_,J:(lambda u,v:add(m_,P_[u]+A,N_[u],U_[u],v.reshape(-1,3)))(*np.unique(J,return_inverse=True));zw('lalt',P,N,Q,I[fz&ok]);zw('porc',P,N,P[:,:2]*4,I[~fz&ok])
    # włosy: czepiec z grzywką nad czołem i loki po bokach
    h=1.075+.018*np.sin(F*23)+.010*np.sin(T*31+F*5);H_=np.stack([X_*h*1.02,Y_*h,(z*.0690)*h-.002],-1).reshape(-1,3);yy=P[I][:,:,1].min(1);zz=P[I][:,:,2].max(1);xx=np.abs(P[I][:,:,0]).max(1);k=(yy>.040+.010*np.cos(P[I][:,:,0].mean(1)*150))|(zz<.012)|((xx>.0575)&(yy>-.03));k&=~((yy<-.052)&(zz>-.01));cn=np.cross(H_[I[:,1]]-H_[I[:,0]],H_[I[:,2]]-H_[I[:,0]]);Nh=np.zeros_like(H_);[np.add.at(Nh,I[:,q],cn) for q in range(3)];zw(hair,H_,nz(Nh),H_[:,:2]*5,I[k&ok])
    # grzywka: pasemka od ciemienia na czoło
    for i_ in range(13):
        u=(i_-6)/6;xa=.0500*u;yb=.0365+.0035*math.sin(i_*2.3)-.010*u*u;pts=[]
        for w in np.linspace(0,1,9):
            yy=.0770*(1-w)+yb*w if w<1 else yb;rx_=max(0,1-(yy/.0820)**2)**.5;xx_=xa*(.35+.65*w);zz_=.0700*max(0,rx_*rx_-(xx_/.0690)**2)**.5;pts.append((A[0]+xx_*1.05,A[1]+yy*1.055,A[2]+zz_*1.075+.001))
        put(hair,tube_mesh(pts,.0062,7,.0030))
    for t in(-1,1):
        for(b,r0,l_,q0) in((.012,.0125,.088,0.),(-.016,.0115,.098,1.4),(-.040,.0110,.092,2.6)):
            pts=[(A[0]+t*(.0640+.010*u+.0055*math.cos(u*21+q0)),A[1]+.024-l_*u,A[2]+b+.0055*math.sin(u*21+q0)) for u in np.linspace(0,1,20)];put(hair,tube_mesh(pts,r0,8,r0*.45))
def lalka(i,x,y,z,ry,cl,hair):
    """porcelanowa lalka; głowa to osobny obiekt lal<i>"""
    U,N,at=fr3(x,z,ry);lathe(cl,x,y,z,[(.125,0),(.13,.015),(.085,.10),(.050,.19),(.046,.215),(.030,.235),(0,.24)],14);lathe('trim',x,y+.205,z,[(.052,0),(.062,.008),(.040,.028),(.02,.034)],12)
    for t in(-1,1):
        put('trim',tube_mesh([at(t*.040,y+.035,.07),at(t*.048,y+.030,.18),at(t*.050,y-.04,.215),at(t*.050,y-.13,.222)],.017,6));put('ink',lathe_mesh([(.021,-.030),(.024,-.01),(.018,.012),(0,.014)],8),*at(t*.050,y-.135,.232),s=(1,1,1.6),ry=ry);put(cl,tube_mesh([at(t*.040,y+.195,.0),at(t*.082,y+.15,.03),at(t*.075,y+.095,.085)],.022,6,.016));put('trim',lathe_mesh([(0,-.014),(.014,0),(0,.014)],6),*at(t*.070,y+.088,.098))
    with obj('lal%d'%i,x,y+.232,z,ry):
        lathe('porc',0,-.012,0,[(.022,0),(.019,.022)],12);glowka(hair,(0,.075,0));[put('velvet',lathe_mesh([(0,-.022),(.018,-.012),(.018,.012),(0,.022)],10),t*.022,.162,-.004,rz=PI/2+t*.3,s=(1,1,.5)) for t in(-1,1)]
def krzeselko(x,y,z,ry,m='trim'):
    U,N,at=fr3(x,z,ry);bx=lambda a,h0,b,w,h,d,mm=m:box(mm,*at(a,y+h0,b),w,h,d,ry)
    [bx(a*.14,0,b*.13,.026,.30 if b>0 else .66,.026) for a in(-1,1) for b in(-1,1)];bx(0,.29,0,.33,.022,.31,'toy_n1');bx(0,.60,-.13,.31,.07,.02);bx(0,.46,-.13,.29,.04,.016);osolid(x,z,.17,.17,ry,y,y+.6)
def tube(side,bx,p,y,H,name=None,era=3):
    """rura głosowa: pion przy ścianie, łagodne kolano i toczony kielich z wywiniętym brzegiem"""
    O,N=onwall(side,bx,p,y,.075);R_=.030;c0=1.62;rb=.15
    L=[O+Y*(H-.05),O+Y*(c0+.35),O+Y*c0]+[O+Y*(c0-rb*math.sin(t))+N*rb*(1-math.cos(t)) for t in np.linspace(.12,1.32,14)];put('brass',tube_mesh(L,R_,20),era=era)
    for h in [q for q in(1.72,2.45,3.2) if q<H-.35]+[H-.25]: lathe('brass',*(O+Y*h),[(R_,-.030),(R_+.010,-.026),(R_+.012,0),(R_+.010,.026),(R_,.030)],20,era);box('brass',*(O+Y*(h-.012)-N*.045),.12 if abs(N[0])<.5 else .05,.024,.05 if abs(N[0])<.5 else .12,era=era)
    d=nz(L[-1]-L[-2]);S=nz(np.cross(Y,d));B=np.cross(S,d);pr=[(.0305,-.012),(.036,-.010),(.038,.0),(.036,.010),(.031,.014),(.032,.030),(.036,.055),(.044,.080),(.057,.103),(.073,.118),(.088,.126),(.094,.128),(.0975,.1255),(.0985,.121),(.0975,.1165),(.092,.1155)]
    ins=[(.092,.1262),(.080,.1195),(.064,.109),(.050,.091),(.040,.066),(.030,.030),(.016,.012),(0,.010)]
    f=lathe_mesh(pr,40,70);M_=np.stack([S,d,B]);add('brass',L[-1]+f[0]@M_,nz(f[1]@M_),f[2],f[3] if np.linalg.det(M_)>0 else f[3][:,::-1],era)
    g=lathe_mesh(ins,40,70);nn=-nz(g[1]@M_);gI=g[3][:,::-1] if np.linalg.det(M_)>0 else g[3];g0=g[0]@M_;ge=g[0][:,1]>.062   # lathe_mesh zawsze patrzy na zewnątrz, tu widać środek
    add('brass',L[-1]+g0,nn,g[2],gI[ge[gI].all(1)],era);add('ink',L[-1]+g0,nn,g[2],gI[~ge[gI].all(1)],era)
    if name: v=L[-1]+d*.12;mark(name,v[0],v[1],v[2],math.atan2(N[0],N[2]))
def childbed(x,z,y,ry=0,cl='velvb'):
    c,s=math.cos(ry),math.sin(ry);at=lambda a,b:(x+a*c+b*s,z-a*s+b*c);bx=lambda m,a,h0,b,w,h,d,**k:box(m,*[at(a,b)[0],y+h0,at(a,b)[1]],w,h,d,ry,**k)
    bx('trim',0,0,-.92,1.12,1.35,.07);bx('trim',0,0,.92,1.12,.85,.07);[bx('trim',t*.54,.28,0,.05,.22,1.8) for t in(-1,1)];bx('trim',0,.36,0,1.02,.14,1.78,era=3);bx(cl,0,.50,.2,1.04,.10,1.36,era=2);bx('trim',0,.50,-.66,.7,.13,.36,era=2);bx(cl,0,.49,.25,1.0,.05,1.2,era=1)
    for t in(-1,1):
        for v in(-.92,.92): lathe('gold',at(t*.54,v)[0],y,at(t*.54,v)[1],[(.035,0),(.035,1.0 if v>0 else 1.45),(.05,1.05 if v>0 else 1.5),(0,1.12 if v>0 else 1.58)],7)
    lathe('gold',at(0,-.5)[0],y+3.1,at(0,-.5)[1],[(.32,0),(.34,.03),(.30,.08),(.08,.16),(0,.3)],12)
    for t in(-1,1):
        a=A3(at(t*.10,-.55)[0],y+3.1,at(t*.10,-.55)[1]);b_=at(t*.62,-.95);e=A3(b_[0]-a[0],0,b_[1]-a[2]);curtain(a,nz(e),max(.5,np.linalg.norm(e)),2.7,cl,era=2,folds=5,amp=.05);curtain(a,nz(e),max(.5,np.linalg.norm(e)),2.2,cl,era=1,folds=4,amp=.05,rag=.6)
    osolid(x,z,.56,.95,ry,y,y+.9)
def build():
    z=zone('nurs',1024,24);H=4.6;Yy=U_;b=(10.,21.3,-.6,8.8);x0,x1,z0,z1=b
    W=[win(p,1.5,2.9,.7,1,.6) for p in(13.0,18.2)];E_=[win(p,1.4,2.8,.75,1,.6) for p in(1.4,6.4)]
    room(*b,Yy,H,dict(s=W,e=E_,w=[op(4.,1.5,3.,d=.3)],n=[op(12.2,1.2,2.6,d=.3)]),wall_='nurs',low='trim',hd=.95,fl='herr',cs=.8,wuv=.2,ceil='gwiaz')
    for o in W: drapes('s',b,o,'velvb',Yy)
    for o in E_: drapes('e',b,o,'velvb',Yy)
    dollhouse(14.9,Yy+.62,4.7);childbed(19.6,1.1+.35,Yy,PI/2*0+PI*0,'velvb')
    prop('GothicCabinet_01',10.52,Yy,1.2,PI/2,1.,3,'#8a8175','#e8dccb',sol=(.86,.42,2.3));mark('wardrobe',10.55,Yy,1.2,PI/2)
    fireplace('n',b,15.6,Yy,1.7,1.25,'mwhite');mirror('n',b,15.6,Yy+1.42,1.15,1.7);[candelabra(15.6+d,Yy+1.33,z0+.24,.36,3,.10) for d in(-.65,.65)];zegarek(15.6,Yy+1.33,z0+.215,0,1.16,3,'orzech')
    tube('w',b,6.9,Yy,H,'tube');table(12.0,7.3,Yy,1.1,.75,.52,'trim');prop('tea_set_01',12.0,Yy+.52,7.3,.6,.62,3,'#8a8478')
    with obj('bujak',19.9,Yy,7.4,-2.4): prop('Rockingchair_01',0,0,0,0,1.,3,'#7d766b')
    osolid(19.9,7.4,.35,.45,-2.4,Yy,Yy+1.)
    for i,(a,c,rr,cl,hr) in enumerate(((11.55,6.62,.42,'toy_n1','hair1'),(12.75,8.02,-2.45,'toy_n2','hair2'),(11.15,7.62,1.75,'velvb','hair3'),(12.86,6.80,-1.0,'velvet','hair1'))): krzeselko(a,Yy,c,rr);lalka(i,a,Yy+.312,c,rr,cl,hr)
    krzeselko(11.86,Yy,8.20,PI-.10);mark('puste',11.86,Yy+.312,8.20,PI-.10)
    teatrzyk(20.95,Yy,3.95,-PI/2);mark('teatr',20.7,Yy+1.2,3.95,-PI/2)
    prop('dutch_ship_large_01',19.6,Yy+1.155,8.45,PI,.030,3,'#8a8175');box('wood',19.6,Yy+1.02,8.55,1.3,.05,.4);[box('wood',19.6+d,Yy+1.07,8.45,.035,.055,.13) for d in(-.22,.16)];[box('wood',19.6+d,Yy+.80,8.68,.07,.22,.13) for d in(-.5,.5)];prop('chess_set',12.35,Yy,5.4,.5,1.,3,'#8a8175')
    
    with obj('konik',18.85,Yy,5.15,-2.5): rockhorse(0,0,0,0)
    osolid(18.85,5.15,.22,.55,-2.5,Yy,Yy+1.);bunting((10.08,Yy+3.35,2.7),(15.6,Yy+3.35,-.45),.5);bunting((15.6,Yy+3.35,-.45),(21.2,Yy+3.35,3.3),.5);bunting((10.08,Yy+3.35,5.4),(13.4,Yy+3.35,8.7),.4);prop('carved_wooden_elephant',11.7,Yy+.52,7.45,.6,2.0,3,'#8a8175');prop('throw_pillows_01',20.75,Yy,6.1,-1.9,.95,3,'#8a8175');basket(20.8,Yy,6.95,.4,1.3,None,k=2);[box(('toy_n1','toy_n2')[i%2],20.3+.04*i,Yy+.02+.036*i,3.55+.03*(i%2),.26,.035,.19,.4*i,3,sub=1) for i in range(5)]
    q=np.random.default_rng(9)
    kl=None
    for i in range(16):
        a,c,r_=16.8+q.random()*1.4,6.6+q.random()*1.3,q.random()*3
        if i%5==4 and kl: a,c=kl[0]+.02,kl[1]-.015      # piąty klocek leży na poprzednim
        box(('toy','toy2','trim','gold')[i%4],a,Yy+(.12 if i%5==4 else 0),c,.12,.12,.12,r_,sub=1);kl=(a,c)
    lathe('toy',18.0,Yy+.16,3.6,[(0,-.16),(.09,-.13),(.16,0),(.09,.13),(0,.16)],14)
    # rysunki Zosi: przypięte do ściany (8 wycinków atlasu 4x2)
    for i in range(8): u,v=(i%4)/4,(i//4)/2;p=(16.9+(i%4)*.62) if i<4 else(16.95+(i%4)*.62);painting('n',b,p,Yy+1.95-.52*(i//4)+.05*math.sin(i*2.3),.46,.36,'draw',(u,v,u+.25,v+.5),fr='trim',fw=.012,tilt=.06*math.sin(i*3.1),d=.006)
    mark('drawings',17.8,Yy+1.7,z0,0)
    rect('rug',(12.9,Yy+.012,7.2),X,-Zz,4.2,4.2,uvs=4.2,lit='V',occ=0);chandelier(15.6,Yy+2.75,4.1,.62,((1.,8),),2,1.3,.7);prop('potted_plant_01',10.7,Yy-.15,8.2,1.,1.,2)
    for s,p in(('w',2.6),('w',5.6),('n',13.6),('n',20.6)): wscon(s,b,p,Yy+2.1,arms=2,I=.9)
    debrisroom(*b,Yy,6,51);rubble(20.4,Yy,5.2,.8,16,h=.22,seed=52)
    for w in W: shaft(A3(w['p'],Yy+2.6,z1),A3(w['p'],Yy+2.6,z1)-MOON*3.6,1.4,2.2,.6)
    mark('window',18.2,Yy+2.1,z1);mark('bed',19.6,Yy,1.4);z.box=[x0,Yy,z0,x1,Yy+H,z1];z.cam=[15.6,Yy+1.9,5.5];probes(*b,(Yy+.8,Yy+2.2),1.7)
    # ---- sypialnia Hrabiny ----
    c=(10.,21.3,-8.8,-1.2);W2=[win(p,1.4,2.8,.75,1,.6) for p in(13.4,18.4)]
    room(*c,Yy,H,dict(s=[op(12.2,1.2,2.6,d=.3)],n=W2,e=[win(-5.,1.4,2.8,.75,1,.6)],w=[op(-4.8,1.3,2.9,d=.3)]),wall_='damb',low='trim',hd=.95,fl='herr',cs=.8,ceil='coff')
    for o in W2: drapes('n',c,o,'velvb',Yy)
    prop('GothicBed_01',18.9,Yy,-3.2,PI,1.18,3,'#7d766b','#f0e6d8',sol=(.75,1.05,1.));[lathe('gold',18.9+t*1.05,Yy,-2.0+v,[(.05,0),(.05,.3),(.03,.4),(.045,1.6),(.03,2.9),(.06,3.0),(0,3.1)],8) for t in(-1,1) for v in(0,-2.4)]
    box('gold',18.9,Yy+2.95,-3.2,2.3,.10,2.6);[curtain((18.9+(t*1.05 if t<0 else 1.05),Yy+2.95,-2.0) if t<0 else (18.9+1.05,Yy+2.95,-4.4),A3(0,0,-1 if t<0 else 1),2.4,2.8,'velvb',era=2,folds=9,tie=.55,gather=t) for t in(-1,1)];curtain((17.75,Yy+3.0,-4.5),X,2.3,.5,'velvb',era=2,folds=9,ny=2,nx=40,amp=.04);curtain((17.9,Yy+2.95,-4.35),X,.9,1.9,'velvb',era=1,rag=.7)
    prop('GothicCommode_01',13.6,Yy,-1.55,PI,1.,3,'#8a8175',sol=(.6,.3,1.1));mirror('s',c,13.6+2.2,Yy+1.0,.95,1.6);box('mwhite',15.8,Yy,-1.55,1.3,.78,.5,sol=True);[candelabra(15.8+t*.5,Yy+.78,-1.5,.36,3,.10) for t in(-1,1)];prop('Ottoman_01',15.8,Yy,-2.4,0,.8,3,'#7d766b',sol=(.35,.25,.4));[mirror('s',c,15.8+t*.85,Yy+1.05,.5,1.2,crest=False) for t in(-1,1)]
    prop('Sofa_01',11.3,Yy,-7.6,.9,1.05,3,'#7d766b',sol=(.8,.35,.8));fireplace('e',c,-7.4+.2,Yy,1.4,1.2,'mwhite');rect('rug',(12.0,Yy+.012,-3.4),X,-Zz,4.4,4.4,uvs=4.4,lit='V',occ=0);chandelier(14.2,Yy+2.8,-5.2,.6,((1.,8),),2,1.2,.6)
    painting('w',c,-7.2,Yy+2.35,1.25,1.78,'paint1',(0,.085,.25,.45),fw=.12)
    for a,k in((17.4,0),(20.42,1)): prop('ClassicNightstand_01',a,Yy,-1.5,PI,.95,3,'#8a8175','#e8d8c0',sol=(.29,.21,.7));oillamp(a,Yy+.665,-1.5,.5) if not k else prop('standing_picture_frame_01',a,Yy+.665,-1.5,PI/2+.3,.9,3,'#8a8175')
    bouquet(13.6,Yy+1.21*1.,-1.55,.95,10,'antique_ceramic_vase_01',.62,seed=8);prop('chinese_screen_panels',20.6,Yy,-6.9,-.9,1.,3,'#8a8175') if os.path.exists(W_('chinese_screen_panels')) else None
    for s,p in(('w',-2.6),('n',16.0),('n',11.0),('s',19.4)): wscon(s,c,p,Yy+2.1,arms=2,I=.9)
    debrisroom(*c,Yy,5,53);mark('vanity',15.8,Yy+.8,-1.6,PI);mark('cbed',18.9,Yy,-3.2)
    return z
def W_(n): return W+'p/'+n+'.npz'
if __name__=='__main__':
    import sys;build();finish(float(sys.argv[1]) if len(sys.argv)>1 else .5)
