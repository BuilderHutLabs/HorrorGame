from rooms import *
def frond(P0,d,L,up,w,n=9,m='leaf',era=2,droop=1.,seed=0,pairs=13):
    """liść palmy: łukowaty nerw i listki"""
    d=nz(np.asarray(d,float));P0=np.asarray(P0,float);S=nz(np.cross(d,Y));T=[];N=[];Uv=[];I=[];q=np.random.default_rng(seed)
    pt=lambda t:P0+d*L*t*(1-.18*t)+Y*(up*t-droop*L*.62*t*t)
    for i in range(pairs):
        t=.12+.88*i/(pairs-1);c=pt(t);tg=nz(pt(min(1,t+.03))-pt(max(0,t-.03)));l=w*math.sin(PI*min(1,(.18+.82*t)**.8)*.96)*(.9+.2*q.random())
        for s in(-1,1):
            e=c+S*s*l+tg*l*.55-Y*l*(.28+.25*q.random());b=c+tg*L/pairs*.62;k=len(T);T+=[c,b,e];n_=nz(np.cross(b-c,e-c));n_=n_ if n_[1]>0 else -n_;N+=[n_]*3;Uv+=[(0,0),(.12,0),(.06,l)];I.append((k,k+1,k+2))
    add(m,T,N,np.array(Uv)/MATS[m][2],I,era);put(m,tube_mesh([pt(t) for t in np.linspace(0,1,6)],.018,3,.005),era=era)
def palm(x,y,z,h=3.,L=1.9,n=11,era=2,seed=0,m='leaf',dead=True,r=.13):
    q=np.random.default_rng(seed);tp=A3(x+.25*h*.2*math.cos(seed),y+h,z+.25*h*.2*math.sin(seed*1.7));T=flora((x,y,z),(x,y+h*.4,z),tp-Y*h*.4,tp,9);put('bark',tube_mesh(T,r,8,r*.62),era=3 if dead else era)
    for i in range(n): a=i*2.399+seed;frond(tp,(math.cos(a),0,math.sin(a)),L*(.8+.3*q.random()),L*(.62 if i%2 else .30),L*.30,era=era,m=m,seed=seed*50+i)
    if dead:
        for i in range(5): a=i*1.3+seed;frond(tp,(math.cos(a),0,math.sin(a)),L*.8,-.1,L*.12,era=1,m=m,droop=1.5,seed=seed*50+i+30,pairs=9)
def broad(x,y,z,h=1.4,n=8,era=2,seed=0,m='leafd',w=.34):
    """szerokolistna roślina (bananowiec, kalatea)"""
    q=np.random.default_rng(seed)
    for i in range(n):
        a=i*2.399+seed;d=A3(math.cos(a),0,math.sin(a));S=np.cross(d,Y);H=h*(.6+.5*q.random());R=h*(.35+.35*q.random());P=[];N=[];Uv=[];I=[];k=6
        c=[A3(x,y,z)+d*R*t**1.4*(1.1)+Y*(H*math.sin(t*2.1)*.98) for t in np.linspace(.12,1,k+1)]
        for j,p in enumerate(c):
            t=j/k;ww=w*h*.55*math.sin(PI*min(1,(.12+.86*t))**.9);tg=nz(c[min(k,j+1)]-c[max(0,j-1)]);nn=nz(np.cross(tg,S));nn=nn if nn[1]>0 else -nn
            for s in(-1,0,1): P.append(p+S*s*ww+nn*abs(s)*ww*.35);N.append(nz(nn-S*s*.35));Uv.append((s*ww+.4,t*H))
        for j in range(k):
            for s in(0,1): b=j*3+s;I+=[(b,b+1,b+4),(b,b+4,b+3)]
        add(m,P,N,np.array(Uv)/MATS[m][2],I,era);put(m,tube_mesh([(x,y,z),tuple(c[0]*.5+A3(x,y,z)*.5),tuple(c[0])],.014*h,4,.01),era=era)
IVY=[(0,.02),(.38,-.14),(.50,.14),(.70,.46),(.40,.62),(0,1.),(-.40,.62),(-.70,.46),(-.50,.14),(-.38,-.14)]
def ivy(T,N,Uv,I,p,d,e,nn,k=.95):
    """pięcioklapowy liść: p nasada, d wektor do czubka, e wektor w bok, nn normalna"""
    b=len(T);T.append(p+d*.36+nn*float(np.linalg.norm(d))*.10);N.append(nn);Uv.append((0,.07));l=float(np.linalg.norm(d))
    for x,y in IVY: T.append(p+d*y+e*x*k-nn*l*.10*abs(x)*1.6);N.append(nz(nn+e/l*x*.7));Uv.append((x*.2,y*.2))
    m=len(IVY);I+=[(b,b+1+i,b+1+(i+1)%m) for i in range(m)]
def vine(x,y,z,L,era=1,seed=0,m='leaf',n=None,sway=.12):
    q=np.random.default_rng(seed);k=max(4,int(L/.35))
    # pęd zwisa z sufitu albo z krawędzi dziury: szuka najbliższego miejsca, w którym coś go trzyma
    from arch import sufit
    y0=None
    for r_ in(0,.18,.36,.54,.72,.9):
        for t_ in(np.arange(12)*PI/6 if r_ else(0.,)):
            y0=sufit(x+r_*math.cos(t_),z+r_*math.sin(t_),y-.6,era,2.6)
            if y0 is not None: break
        if y0 is not None: break
    if y0 is None: return
    if r_: x+=(r_+.05)*math.cos(t_);z+=(r_+.05)*math.sin(t_)
    L=L+max(0,y0-y);y=y0+.01;P=[A3(x,y,z)+A3(sway*(math.sin(i*1.1+seed)-math.sin(seed)),-L*i/k,sway*(math.cos(i*.8+seed)-math.cos(seed))) for i in range(k+1)];put('bark',tube_mesh(P,.012,3,.006),era=era);T=[];N=[];Uv=[];I=[]
    for i in range(n or int(L*7)): t=q.random();p=P[min(k-1,int(t*k))]+(P[min(k,int(t*k)+1)]-P[min(k-1,int(t*k))])*(t*k%1);a=q.random()*6.28;d=A3(math.cos(a),-.9,math.sin(a))*.105*(.7+.7*q.random());s=nz(np.cross(d,Y))*float(np.linalg.norm(d));ivy(T,N,Uv,I,p,d,s,nz(np.cross(s,d)))
    add(m,T,N,np.array(Uv)/MATS[m][2],I,era)
def ivywall(O,U,w,h,n,era=1,seed=0,m='leaf',s=.10,bias=1.6):
    """bluszcz na ścianie; gęstszy przy dole"""
    q=np.random.default_rng(seed);O=np.asarray(O,float);U=np.asarray(U,float);N0=np.cross(U,Y);T=[];N=[];Uv=[];I=[]
    for i in range(n):
        u=q.random();v=q.random()**bias*(.55+.45*abs(math.sin(u*9+seed)));p=O+U*u*w+Y*v*h+N0*(.02+.05*q.random());a=-PI/2+(q.random()-.5)*2.6;d=(U*math.cos(a)+Y*math.sin(a))*s*(.6+.8*q.random())+N0*.03;d=d*1.7;e=np.cross(N0,d);nn=nz(N0+(q.random(3)-.5)*.8);ivy(T,N,Uv,I,p,d,e,nn)
    add(m,T,N,np.array(Uv)/MATS[m][2],I,era)
def rtube(P,R,n=6,lob=0,ph=0):
    """rura o zmiennym promieniu; uv w metrach. lob: żebra korzeni u podstawy pnia"""
    P=np.asarray(P,float);k=len(P);T=nz(np.gradient(P,axis=0));ref=A3(1,0,0) if abs(T[0][1])>.8 else Y;B=nz(np.cross(T,ref));N=np.cross(B,T);l=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]);a=np.arange(n+1)*2*PI/n;c,s=np.cos(a),np.sin(a);w=2*PI*float(np.mean(R));pos=[];nn=[];uv=[]
    for i in range(k):
        v=c[:,None]*N[i]+s[:,None]*B[i];r=R[i]*(1+lob*np.exp(-l[i]/.45)*(np.cos(a*4+ph)*.6+np.cos(a*3+ph*2)*.4)) if lob else np.full(n+1,R[i]);pos.append(P[i]+v*r[:,None]);nn.append(v);uv.append(np.stack([a/(2*PI)*w,np.full(n+1,l[i])],1))
    I=[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1) for i in range(k-1) for j in range(n)]+[(i*(n+1)+j,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(k-1) for j in range(n)]
    pos=np.concatenate(pos);nn=np.concatenate(nn);I=np.array(I);g=np.cross(pos[I[:,1]]-pos[I[:,0]],pos[I[:,2]]-pos[I[:,0]]);bad=np.sum(g*nn[I[:,0]],1)<0;I[bad]=I[bad][:,::-1];return pos,nn,np.concatenate(uv),I
def twigs(L,m='twig',era=3,k=1.):
    """cienkie gałązki: wstążki zwężane do zera. L: [(nasada, środek, koniec, szerokość)]"""
    if not L: return
    A=np.array([[*a,*b,*c,w] for a,b,c,w in L]);a,b,c,w=A[:,:3],A[:,3:6],A[:,6:9],A[:,9:]*k;d=nz(c-a);r=np.random.default_rng(len(L));s=nz(np.cross(d,nz(r.normal(size=d.shape))));nn=nz(nz(np.cross(s,d))+Y*.8);n=len(L)
    P=np.concatenate([a-s*w,a+s*w,b-s*w*.62,b+s*w*.62,c]);i=np.arange(n);I=np.concatenate([np.stack([i,i+n,i+3*n],1),np.stack([i,i+3*n,i+2*n],1),np.stack([i+2*n,i+3*n,i+4*n],1)]);add(m,P,np.tile(nn,(5,1)),np.concatenate([np.tile([[0,0]],(n,1)),np.tile([[.05,0]],(n,1)),np.tile([[0,.4]],(n,1)),np.tile([[.05,.4]],(n,1)),np.tile([[.02,.8]],(n,1))]),I,era,occ=0,bias=.02)
def tree(x,z,y=0,h=9.,seed=0,r=.24,era=3,m='bark',depth=4,spread=.62,lean=0,sides=6,twig=True,over=None,near=0,weep=0.):
    """bezlistne drzewo: pień z korzeniami, konary, gałęzie i gałązki. near: drobniejsza siatka; over: kierunek (x,z), w którym konary tworzą sklepienie; weep: gałązki zwisają"""
    q=np.random.default_rng(seed);ms=[];TW=[];K=h/13.;nt,ns=(8,9) if near else (5,6);o=A3(x,y-.12,z);ph=q.random()*6.3
    ax=lambda t:o+A3(lean*h*t+.022*h*math.sin(t*4+ph)*t,h*.74*t,lean*.4*h*t+.022*h*math.cos(t*3.3+ph)*t)
    rad=lambda t:r*((1-.80*t**.85)+.85*math.exp(-t*h*.74/.30));tt=np.array([0,.025,.07,.17,.34,.55,.78,1.]) if near else np.array([0,.05,.2,.55,1.]);ms.append(rtube([ax(t) for t in tt],np.array([rad(t) for t in tt]),ns,.22 if near else 0,ph))
    n1=9 if near else 6;n2=6 if near else 4;n3=6 if near else 5
    def bend(p,d,L,k,jit,up,pull=None):
        P=[p]
        for i in range(k): d=nz(d+(q.random(3)-.5)*jit+Y*up+(pull*(i/k) if pull is not None else 0));P.append(P[-1]+d*L/k)
        return P,d
    RN=[]
    def root(M,k): ms.append(M);RN.append(k)
    at=lambda P,s:(lambda f:(P[min(len(P)-2,int(f))]*(1-(f-min(len(P)-2,int(f))))+P[min(len(P)-2,int(f))+1]*(f-min(len(P)-2,int(f))),nz(P[min(len(P)-2,int(f))+1]-P[min(len(P)-2,int(f))])))(s*(len(P)-1))
    def small(P,L,r0):   # gałązki na gałęzi
        for j in range(n3):
            s=.22+.78*(j+q.random()*.6)/n3;p,d=at(P,min(1,s));sd=nz(np.cross(d,Y+(q.random(3)-.5)*.7))*(1 if j%2 else -1);e=nz(d*(.75 if s<.9 else 1.6)+sd*(.75 if s<.9 else .15)+(q.random(3)-.5)*.5+Y*(.16-weep));l=L*(.34+.30*q.random())*(1.15-.45*s);b=p+e*l*.5;f=nz(e+(q.random(3)-.5)*.55+Y*(.18-weep*1.3));c=b+f*l*.55;TW.append((p,b,c,.0105*K+.003))
            if twig and near:
                g=nz(e+sd*.9*(-1 if q.random()<.5 else 1)+(q.random(3)-.5)*.5+Y*(.1-weep));TW.append((b,b+g*l*.25,b+g*l*.5+Y*l*(.03-weep*.1),.0065*K+.002))
    for i in range(n1+1):
        top=i==n1;t=1. if top else .30+.62*(i/(n1-1))**1.05;p=ax(t);a=i*2.399+ph+(q.random()-.5)*.5;d0=A3(math.cos(a),0,math.sin(a));inn=0. if over is None else max(0.,d0[0]*over[0]+d0[2]*over[1]);el=.42+.65*t+.2*(q.random()-.5)+.12*inn;d=nz(d0*math.cos(el)*(.75+.5*spread)+Y*math.sin(el)) if not top else nz(ax(1.)-ax(.8));L=h*(.50-.24*t)*(.85+.3*q.random())*(1+.22*inn) if not top else h*.26;r1=max(.022,(rad(t)-r*.05)*(.62 if not top else .95));k=6 if near else 4
        P,_=bend(p,d,L,k,.36,.10-.05*inn,None if over is None else A3(over[0],0,over[1])*.30*inn);s=np.linspace(0,1,k+1);R=r1*(1-.80*s**.9);R[0]*=1.0 if top else 1.45;root(rtube(P,R,5 if near else 4),5 if near else 4)
        for j in range(n2+1):
            last=j==n2;s=1. if last else .26+.68*(j+.5*q.random())/n2;b,dd=at(P,min(.999,s));sd=nz(np.cross(dd,nz(Y*.9+(q.random(3)-.5)*1.4)))*(1 if j%2 else -1);e=dd if last else nz(dd*.82+sd*.88+Y*.14);l=L*(.40-.16*s)*(.8+.4*q.random())*(1.15 if last else 1);r2=max(.010,r1*(1-.80*s**.9)*(.98 if last else .56));k2=3 if near else 2;P2,_=bend(b,e,l,k2,.46,.10-weep*.6);R2=r2*(1-.74*np.linspace(0,1,k2+1));R2[0]*=1.0 if last else 1.35;root(rtube(P2,R2,3),3);small(P2,l,r2)
            if weep>0:
                for g_ in range(4):
                    b0,_d=at(P2,.35+.64*(g_+q.random())/4);o_=nz(A3(b0[0]-x,0,b0[2]-z)+(q.random(3)-.5)*.8);v=(1.3+2.1*q.random())*min(1.,max(.3,(b0[1]-y-.5)/3.4));m1=b0+o_*.32*v-Y*.30*v;TW.append((b0,b0+o_*.20*v-Y*.06*v,m1,.008));TW.append((m1-o_*.01,m1+o_*.10*v-Y*.36*v,m1+o_*.10*v-Y*.72*v,.0065))
    P,N,U,I=merge(ms);add(m,P,N,U/MATS[m][2],I,era,bias=.03);lf=np.arange(len(P));b=0
    for M,k in zip(ms,[0]+RN):
        if k: lf[b:b+k+1]+=k+1
        b+=len(M[0])
    kit.Z.parts[-1]['lf']=lf;twigs(TW,era=era)
def wob(g,amp=.16,step=.34,seed=3.):
    """nierówny, łagodnie falujący brzeg ścieżki; drobne postrzępienie dokłada shader"""
    g=g.segmentize(step);f=lambda x,z:amp*(.62*math.sin(x*.9+z*1.05+seed)+.45*math.sin(z*2.1-x*1.4+seed*2));G_=lambda x,z:amp*(.62*math.sin(z*.95-x*.8+seed*4)+.45*math.sin(x*2.2+z*1.5+seed))
    from shapely.ops import transform
    return transform(lambda a,b:tuple(np.array([[u+f(u,v),v+G_(u,v)] for u,v in zip(np.atleast_1d(a),np.atleast_1d(b))]).T),g).buffer(0)
def mirz(g):
    """z układu rysunku (x,-z) do układu świata (x,z)"""
    from shapely.affinity import scale
    return scale(g,1,-1,origin=(0,0))
def fluff(mat,P,N,n,l=(.10,.22),w=.42,era=1,seed=0):
    """kępki liści odstające od powierzchni. P,N: punkty i normalne, z których losuje"""
    q=np.random.default_rng(seed);k=q.integers(0,len(P),n);p=P[k];nn=nz(N[k]);d=nz(nn*(.55+.5*q.random((n,1)))+(q.random((n,3))-.5)*1.5+Y*.25);L=(l[0]+(l[1]-l[0])*q.random(n)**1.6)[:,None];s=nz(np.cross(d,nz(q.normal(size=(n,3)))));p=p-nn*.03;f=nz(np.cross(s,d));f*=np.sign(np.sum(f*nn,1,keepdims=True)+1e-9);nl=nz(f*.6+nn+Y*.25)
    A=p;B=p+d*L*.5+s*L*w*.5+f*L*.06;C=p+d*L;D=p+d*L*.55-s*L*w*.5+f*L*.06;u0=q.random((n,2));m=MATS[mat][2];uv=np.concatenate([u0,u0+np.concatenate([L*w*.5,L*.5],1)/m,u0+np.concatenate([0*L,L],1)/m,u0+np.concatenate([-L*w*.5,L*.55],1)/m]);i=np.arange(n);add(mat,np.concatenate([A,B,C,D]),np.tile(nl,(4,1)),uv,np.concatenate([np.stack([i,i+n,i+2*n],1),np.stack([i,i+2*n,i+3*n],1)]),era,occ=0,bias=.06)
def reeds(cx,cz,n=7,seed=0,y=-.42,h=1.9,era=3):
    """kępa trzcin: długie zagięte liście i pałki wodne"""
    q=np.random.default_rng(seed);P=[];N=[];Uv=[];I=[]
    for i in range(n):
        a=q.random()*2*PI;b=A3(cx+(q.random()-.5)*.55,y,cz+(q.random()-.5)*.55);d=A3(math.cos(a),0,math.sin(a));H_=h*(.75+.5*q.random());R=.18+.55*q.random()**1.5;w=.013+.008*q.random();s=np.cross(d,Y);k=len(P)
        for j,t in enumerate((0,.34,.62,.84)): c=b+Y*H_*(t-.30*R*t**3)+d*R*t*t*1.2;ww=w*(1,1.1,.85,.5)[j];P+=[c-s*ww,c+s*ww];nn=nz(d*(-.5)+Y*.7);N+=[nn,nn];Uv+=[(0,H_*t),(.05,H_*t)]
        P.append(b+Y*H_*(1-.42*R)+d*R*1.35);N.append(Y);Uv.append((.02,H_));I+=[(k+2*j+a_,k+2*j+b_,k+2*j+c_) for j in range(3) for a_,b_,c_ in((0,1,3),(0,3,2))]+[(k+6,k+7,k+8)]
    add('trzcina',P,N,np.array(Uv)/MATS['trzcina'][2],I,era,bias=.04)
    for i in range(1+int(q.random()*2.2)):
        b=A3(cx+(q.random()-.5)*.5,y,cz+(q.random()-.5)*.5);t=A3((q.random()-.5)*.3,h*(.80+.35*q.random()),(q.random()-.5)*.3);put('trzcina',tube_mesh([b,b+t*.5,b+t],.007,3,.004),era=era);e=b+t;put('palka',tube_mesh([e-Y*.02,e,e+Y*.02,e+Y*.15,e+Y*.17],.019,6),era=era) if False else lathe('palka',e[0],e[1],e[2],[(0,0),(.018,.012),(.020,.05),(.020,.15),(.014,.175),(.003,.185),(0,.26)],6,era)
