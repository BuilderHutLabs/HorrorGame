from fac import *
CS=3.5;MX0,MZ0=-17.5,-70.;NX,NZ=10,8
def maze(seed0=1):
    """labirynt z krawędziami zależnymi od epoki. Krawędź: (i,j,d) d=0 wschód, 1 południe (z+). Wartość: 0 przejście, 1 cierń TERAZ, 2 żywopłot WTEDY, 3 zawsze ściana.
    Warunki: samym TERAZ przejść się nie da, w całości WTEDY da się (droga powrotna), a droga właściwa wymaga dwóch świateł i dwóch ciemności."""
    nb=lambda c:[((c[0]+a,c[1]+b)) for a,b in((1,0),(-1,0),(0,1),(0,-1)) if 0<=c[0]+a<NX and 0<=c[1]+b<NZ];ed=lambda a,b:(min(a[0],b[0]),min(a[1],b[1]),0 if a[0]!=b[0] else 1);st=(5,NZ-1);en=(4,0)
    def way(W,ok):
        q=[st];par={st:None}
        for c in q:
            if c==en: break
            for x in nb(c):
                if x not in par and W[ed(c,x)] in ok: par[x]=c;q.append(x)
        if en not in par: return None
        P=[en]
        while par[P[-1]]: P.append(par[P[-1]])
        return P[::-1]
    for seed in range(seed0,seed0+60000):
        q=np.random.default_rng(seed);W={(i,j,0):3 for i in range(NX-1) for j in range(NZ)};W.update({(i,j,1):3 for i in range(NX) for j in range(NZ-1)});seen={st};S=[st]
        while S:
            n=[x for x in nb(S[-1]) if x not in seen]
            if not n: S.pop();continue
            x=n[int(q.integers(len(n)))];seen.add(x);W[ed(S[-1],x)]=0;S.append(x)
        P=way(W,(0,));n=len(P)-1
        if not 15<=n<=21: continue
        E=[ed(a,b) for a,b in zip(P,P[1:])]
        for f,e in((.14,1),(.36,2),(.60,1),(.82,2)): W[E[int(n*f)]]=e
        cl=[k for k,v in W.items() if v==3];q.shuffle(cl)
        for k,e in [(tuple(int(v) for v in k),e) for k,e in zip(cl,[0]*7+[1]*4+[2]*6)]:
            W[k]=e
            if way(W,(0,2)) or way(W,(0,1,2))!=P: W[k]=3
        R=way(W,(0,1))
        if R and len(R)<=len(P)+7 and sum(v!=3 for v in W.values())>=NX*NZ+7: return W,P,R,seed
    raise SystemExit('labirynt: brak układu')
def hedge(a,b,era=3,h=2.35,t=.78,seed=0,dead=False):
    a=np.array(a,float);b=np.array(b,float);L=float(np.linalg.norm(b-a));d=(b-a)/L;n=max(2,int(L/.7));pr=[(-t/2,-.14),(-t/2*1.02,h*.35),(-t/2*.98,h*.72),(-t/2*.72,h*.97),(0,h),(t/2*.72,h*.97),(t/2*.98,h*.72),(t/2*1.02,h*.35),(t/2,-.14)];q=np.random.default_rng(seed);P=[];N=[];Uv=[];I=[];m=len(pr)
    for i in range(n+1):
        c=a+d*(L*i/n)
        for j,(s,y) in enumerate(pr): j_=(q.random()-.5)*.16*(0<j<m-1);P.append((c[0]-d[1]*(s+j_*np.sign(s)),y+(q.random()-.5)*.14*(1<j<m-2),c[1]+d[0]*(s+j_*np.sign(s))));w=[(-1,0),(-1,.1),(-1,.25),(-.6,.8),(0,1),(.6,.8),(1,.25),(1,.1),(1,0)][j];N.append((-d[1]*w[0],w[1],d[0]*w[0]));Uv.append((L*i/n,j*h*.27))
    for i in range(n):
        for j in range(m-1): k=i*m+j;I+=[(k,k+m,k+m+1),(k,k+m+1,k+1)]
    P=np.array(P);N=nz(np.array(N,float));I=np.array(I);g=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);bad=np.sum(g*N[I[:,0]],1)<0;I[bad]=I[bad][:,::-1];add('hedge',P,N,np.array(Uv)/MATS['hedge'][2],I,era,bias=.05)
    for i,sg in((0,-1),(n,1)):   # zaokrąglone końce żywopłotu
        R=P[i*m:i*m+m];C=R.mean(0)+A3(d[0],0,d[1])*sg*.14;C[1]=h*.52;V=np.concatenate([R,C[None]]);nd=A3(d[0],0,d[1])*sg;Nn=nz(np.concatenate([N[i*m:i*m+m]*.55+nd*.8,nd[None]]));I2=np.array([(j,j+1,m) for j in range(m-1)]);g=np.cross(V[I2[:,1]]-V[I2[:,0]],V[I2[:,2]]-V[I2[:,0]]);I2[g@nd<0]=I2[g@nd<0][:,::-1];w=np.array([p_[0] for p_ in pr]+[0.]);add('hedge',V,Nn,np.stack([w+i*.37,V[:,1]],1)/MATS['hedge'][2],I2,era,bias=.05)
    if era!=2:   # TERAZ: nieprzycinany od lat
        nn_=N.copy();nn_[:,1]=np.maximum(nn_[:,1],0);wt=np.array([j for i in range(n+1) for j in ([] if i>n else [i*m+c for c in (1,2,2,3,3,3,4,4,5,5,5,6,6,7)])]);pp=P[wt]+(q.random((len(wt),1))-.5)*A3(d[0],0,d[1])*(L/n);fluff('hedge',pp,nn_[wt],int(17*L),(.09,.21),.46,1,seed+7)
        for g_ in range(int(L*1.5)):
            u=q.random()*L;s_=(q.random()-.5)*t*.8;b_=A3(a[0]+d[0]*u-d[1]*s_,h*.94,a[1]+d[1]*u+d[0]*s_);l_=.18+.42*q.random()**2;v_=nz(A3((q.random()-.5)*.9,1,(q.random()-.5)*.9));twigs([(b_,b_+v_*l_*.5,b_+v_*l_+A3(q.random()-.5,0,q.random()-.5)*.15,.005)],era=1);kk=5;fluff('hedge',np.array([b_+v_*l_*(.25+.75*i/kk) for i in range(kk)]),np.tile(v_,(kk,1))+(q.random((kk,3))-.5)*1.6,7,(.05,.10),.6,1,seed*31+g_)
    c=(a+b)/2;osolid(c[0],c[1],L/2+.05,t/2+.05,math.atan2(-d[1],d[0]),-1,3,era)
def bramble(a,b,seed=0):
    """zwalone drzewo i kolczaste pędy jeżyn: przeszkoda tylko TERAZ"""
    a=np.array(a,float);b=np.array(b,float);q=np.random.default_rng(seed);d=b-a;L=float(np.linalg.norm(d));u=d/L;ms=[];TH=[];TW=[]
    for i in range(30):   # pędy: łuki od ziemi do ziemi, każdy z kolcami
        t=q.random();p=a+d*t;s=(q.random()-.5)*1.3;P0=A3(p[0]-u[1]*s,-.03,p[1]+u[0]*s);w=q.random()*2*PI;r=.55+.75*q.random();h=.75+.85*q.random();e=A3(math.cos(w),0,math.sin(w));c=np.cross(e,Y)*(q.random()-.5)*.5;k=8;P=[P0+e*r*v+c*math.sin(v*PI)+Y*h*4*v*(1-v)*(1+.25*(.5-v)) for v in np.linspace(0,.80+.18*q.random(),k+1)];R=(.013+.007*q.random())*np.linspace(1,.32,k+1);ms.append(rtube(P,R,3))
        for j in range(11): v=.06+.9*q.random();f=v*k;g=min(k-1,int(f));c_=P[g]+(P[g+1]-P[g])*(f-g);tg=nz(P[g+1]-P[g]);o=nz(np.cross(tg,q.normal(size=3)));TH.append((c_-tg*.010,c_+tg*.012,c_+o*.040-tg*.008))
        if i%2==0: c_=P[3+i%4];o=nz(q.normal(size=3)+Y*.6);TW.append((c_,c_+o*.22,c_+o*.42-Y*.06,.004))
    P,N,U,I=merge(ms);add('twig',P,N,U/MATS['twig'][2],I,1,bias=.03);n=len(TH);T=np.array(TH).reshape(-1,3);add('twig',T,np.repeat(nz(np.cross(T[1::3]-T[0::3],T[2::3]-T[0::3])),3,0),np.zeros((3*n,2)),np.arange(3*n).reshape(-1,3),1,occ=0,bias=.03);twigs(TW,era=1);fluff('leaf',np.concatenate([np.array(m_[0]) for m_ in ms]),np.concatenate([np.array(m_[1]) for m_ in ms]),110,(.05,.10),.62,1,seed+5)
    A_=A3(a[0]-u[0]*.6,.42,a[1]-u[1]*.6);B_=A3(b[0]+u[0]*.5,1.45,b[1]+u[1]*.5);tt=np.linspace(0,1,8);Q=[A_+(B_-A_)*t+Y*.10*math.sin(t*PI)+A3(-u[1],0,u[0])*.09*math.sin(t*5+seed) for t in tt];R=.215*(1-.36*tt)*(1+.10*np.sin(tt*17+seed));P,N,U,I=rtube(Q,R,9,0,0);add('bark',P,N,U/MATS['bark'][2],I,1,bias=.03)
    for j in range(5):   # sterczące, połamane konary
        t=.12+.17*j;p=A_+(B_-A_)*t;o=nz(A3(-u[1],0,u[0])*(1 if j%2 else -1)*(.5+q.random())+Y*(.9*q.random()-.1)+A3(u[0],0,u[1])*.5);l=.35+.7*q.random();P,N,U,I=rtube([p,p+o*l*.5,p+o*l+Y*.08],np.array([.075,.05,.018]),5);add('bark',P,N,U/MATS['bark'][2],I,1,bias=.03);m1=p+o*l*.8;twigs([(m1,m1+nz(o+q.normal(size=3)*.5)*.25,m1+nz(o+q.normal(size=3)*.5)*.55,.007) for _ in range(4)],era=1)
    leafpile((a[0]+b[0])/2,0,(a[1]+b[1])/2,1.25,.20,seed=seed);c=(a+b)/2;osolid(c[0],c[1],L/2+.1,.5,math.atan2(-u[1],u[0]),-1,3,1)
def build():
    z=zone('gar',1536,12);z.snow=.85;z.keyN=.95;z.keyT=.62;q=np.random.default_rng(43);CY=13.3;ZB=-26.
    # ---- elewacja ogrodowa ----
    ops=[dict(u=13.2-p,w=2.0,h=6.2,y=G+.5,arch=1,kind='window') for p in(-9.2,-4.6,4.6,9.2)];O,U,N,L=fblock((13.2,ZB),(-13.2,ZB),0,CY,ops+[dict(u=13.2,w=2.4,h=4.6,y=G,arch=1,kind='door')],solid_=False);[solid(a,b,ZB,ZB+.8,-1,CY) for a,b in((-13.2,-1.2),(1.2,13.2))]
    for i,o in enumerate(ops): fwin(O,U,o['u'],o['y'],2.0,6.2,1,0,ny=7,seed=i,I=1.5)
    casing('trim',O,U,Y,13.2,G,2.4,4.6,1,[(a*1.6,b*1.6) for a,b in CAS]);cornice(O,U,L,CY-.7,1.15);cornice(O,U,L,9.6,.6,False);rect('flag',(-1.2,G,ZB+.7),X,-Zz,2.4,.7);floor(-1.2,1.2,ZB-.1,ZB+.8,G,3,'stone')
    for u in(.7,6.3,10.9,15.5,20.1,25.7): pilaster('trim',O,U,Y,u,1.6,1.05,CY-2.3,.20)
    parapet((13.2,ZB-.1),(-13.2,ZB-.1),CY+.15,1.05,6,1)
    for s in(-1,1): a,b=((13.2,-9.4),(13.2,ZB)) if s>0 else((-13.2,ZB),(-13.2,-9.4));O2,U2,_,L2=fblock(a,b,0,CY,[dict(u=(-9.4-p) if s>0 else (p-ZB),w=2.0,h=6.2,y=G+.5,arch=1,kind='window') for p in(-13.3,-17.75,-22.2)] if s<0 else [],q=.7);cornice(O2,U2,L2,CY-.7,1.15,False);[fwin(O2,U2,p-ZB,G+.5,2.,6.2,1,0,ny=7,seed=k+9,I=1.5) for k,p in enumerate((-13.3,-17.75,-22.2))] if s<0 else None
    poly('roof',(0,CY+.3,0),X,-Zz,sbox(-13.,9.6,13.,25.8),q=.3)
    for s in(-1,1):
        a,b=((22,-9.4),(13.2,-9.4)) if s>0 else((-13.2,-9.4),(-22,-9.4));ps=[(13.4,G+1.0,1.5,3.0),(18.,G+1.0,1.5,3.0),(13.4,U_+.75,1.4,2.8),(18.4 if s>0 else 18.,U_+.75,1.4,2.8)];W=[dict(u=(22-p) if s>0 else (-13.2+p),w=w,h=h,y=y,arch=1,kind='window') for p,y,w,h in ps];O3,U3,_,L3=fblock(a,b,0,CY,W,q=.8);[fwin(O3,U3,o['u'],o['y'],o['w'],o['h'],1,1 if o['y']>5 else 2,seed=i+20) for i,o in enumerate(W)];cornice(O3,U3,L3,CY-.7,1.15)
        a,b=((41.6,2.4),(22,2.4)) if s>0 else((-22,2.4),(-41.6,2.4));O4,U4,_,L4=fblock(a,b,0,8.5,[],q=.4);cornice(O4,U4,L4,7.7,.9,False);fblock((22*s,2.4) if s>0 else (-22,-9.4),(22*s,-9.4) if s>0 else (-22,2.4),0,CY,[],q=.4)
    roofs();tower()
    # ---- taras ----
    tx=20.;TZ=-33.4;poly('flag',(0,G,0),X,-Zz,sbox(-tx,26.,tx,33.4),q=.8);floor(-tx,tx,TZ,ZB,G,3,'stone');box('stone',0,0,(TZ+ZB)/2,2*tx,G-.02,ZB-TZ,sub=2.4,faces='xXz')
    flight(-4.5,4.5,TZ-3.4,TZ,0,G,10,2,'stone',ri='stone')
    for s in(-1,1):
        balustrade((s*4.7,G,TZ+.2),(s*tx,G,TZ+.2),'mwhite','stone',step=.3);balustrade((s*(tx-.2),G,TZ+.2),(s*(tx-.2),G,ZB),'mwhite','stone',step=.3);box('stone',s*5.2,0,TZ-1.7,1.3,G,3.4,sub=1.2,sol=True);urn(s*5.2,G,TZ-2.6,1.7,'mwhite');prop('lion_head_lo',s*5.2,.7,TZ-3.42,PI,1.4,3,'#8d877c','#e9e2d2');lamp(s*4.9,TZ-.5,G,2.6,2.6)
        for a in(9.,14.): lamp(s*a,TZ+.9,G,2.5,2.4)
        for a in(7.5,12.5,17.5): prop('gothic_statue_lo',s*a,G+1.05,TZ+.2,PI,1.05,3,'#7f8a86','#f0ead8');box('stone',s*a,G,TZ+.2,.7,1.05,.7)
        prop('Ottoman_01',s*16,G,ZB-1.0,PI,1.,2);solid(s*13-8,s*13+8,-9.4,2,0,5) if False else None
    for s in(-1,1): solid(min(s*20,s*62),max(s*20,s*62),-26,-24,0,5)
    # ---- parter i labirynt ----
    lawn_=sbox(-24.,36.8,24.,73.2);way=sbox(-2.6,36.8,2.6,42.);walk=wob(way.union(sbox(MX0,42.,-MX0,70.)),.12);poly('gravel',(0,0,0),X,-Zz,walk,q=.7);poly('ground',(0,0,0),X,-Zz,lawn_.difference(walk),q=.5);floor(-62,62,-140,TZ,0,3,'grass');poly('ground',(0,0,0),X,-Zz,sbox(-24,33.3,24,36.8),q=.4)
    for s in(-1,1): lathe('hedge',s*4.,0,-38.8,[(.9,0),(1.0,.4),(.8,1.6),(.45,3.),(0,4.2)],9);csolid(s*4.,-38.8,.9,0,3);box('stone',s*10,0,-38.8,1.2,.9,1.2,sol=True);urn(s*10,.9,-38.8,1.7)
    W,P,RT,sd_=maze();print('labirynt',sd_,len(P),len(RT));X_=lambda i:MX0+CS*i;Z_=lambda j:MZ0+CS*j;k=0
    for (i,j,d),e in W.items():
        k+=1
        if not e: continue
        a,b=((X_(i+1),Z_(j)),(X_(i+1),Z_(j+1))) if d==0 else((X_(i),Z_(j+1)),(X_(i+1),Z_(j+1)))
        if e==1: bramble(a,b,k)
        else: hedge(a,b,e,seed=k)
    for i in range(NX):
        if i!=5: hedge((X_(i),Z_(NZ)),(X_(i+1),Z_(NZ)),3,2.6,seed=900+i)
        if i!=4: hedge((X_(i),Z_(0)),(X_(i+1),Z_(0)),3,2.6,seed=920+i)
    for k_,zz in enumerate((MZ0,-MZ0*0+MZ0+CS*NZ)):
        for sg in(-1,1):
            for u in range(2): hedge((sg*(17.5+3.55*u),zz),(sg*(17.5+3.55*(u+1)),zz),3,2.6,seed=980+k_*8+u+(sg>0)*4)
    for j in range(NZ): hedge((X_(0),Z_(j)),(X_(0),Z_(j+1)),3,2.6,seed=940+j);hedge((X_(NX),Z_(j)),(X_(NX),Z_(j+1)),3,2.6,seed=960+j)
    cx=lambda c:(X_(c[0])+CS/2,Z_(c[1])+CS/2);z.extra.append(['maze',MX0,MZ0,CS,NX,NZ,[[*k_,v] for k_,v in W.items()],[list(p) for p in P],[list(p) for p in RT]])
    dead=[(i,j) for i in range(NX) for j in range(NZ) if (i,j) not in P and (i,j) not in RT and sum(W.get(e,3)==0 for e in((i,j,0),(i-1,j,0),(i,j,1),(i,j-1,1)))==1]
    for n_,c in enumerate(dead[:7]):
        a,b=cx(c);box('stone',a,0,b,.8,.95,.8,sol=True);(prop('gothic_statue_lo',a,.95,b,n_*1.3,1.1,3,'#7f8a86','#f0ead8') if n_%2==0 else urn(a,.95,b,1.4));mark('dead%d'%n_,a,0,b);lamp(a+1.1,b+1.1,0,2.2,2.) if n_%2 else None
    for n_,c in enumerate(P):
        if n_%4==1: a,b=cx(c);candle(a+1.2,2.24,b+1.2,5.);lathe('iron',a+1.2,0,b+1.2,[(.05,0),(.03,.1),(.03,2.),(.09,2.05)],5);lathe('paper',a+1.2,2.03,b+1.2,[(.05,0),(.12,.03),(.17,.12),(.17,.22),(.12,.31),(.05,.34)],12,2);flame(a+1.2,2.24,b+1.2,1.4)
    # ---- staw i altana ----
    px,pz,R=0.,-98.,23.5
    def bank(x,zz):
        d=math.hypot(x-px,zz-pz);s=min(1,max(0,(d-R+.8)/3.));return -1.5+1.5*s*s*(3-2*s)+(.25*math.sin(x*.21+zz*.13)+.18*math.sin(x*.09-zz*.17)-.1)*min(1,max(0,(d-R-6)/14.))
    terr('ground',-60,60,-140,-70,2.2,lambda x,zz:bank(x,zz) if zz<-73.3 else (0 if abs(x)<24 else .0),hole=lambda x,zz:False);bump=lambda x,zz:.25*math.sin(x*.21+zz*.13)+.18*math.sin(x*.09-zz*.17)-.1
    terr('ground',-130,-24,-70,-20,6.,lambda x,zz:bump(x,zz)*min(1,(-24-x)/14));terr('ground',24,130,-70,-20,6.,lambda x,zz:bump(x,zz)*min(1,(x-24)/14));terr('ground',-130,-60,-160,-70,9.,bump);terr('ground',60,130,-160,-70,9.,bump);terr('ground',-60,60,-160,-140,8.,bump)
    poly('water',(px,-.28,pz),X,-Zz,ellip(0,0,R+1.9,R+1.9,72),era=1,lit='V',occ=0);rr=[0,5,10,15,20,R+1.9];
    T=[(px,-.24,pz)];I=[];n=40
    for r in rr[1:]: T+=[(px+r*math.cos(a),-.24,pz-r*math.sin(a)) for a in np.linspace(0,2*PI,n,endpoint=False)]
    I=[(0,1+i,1+(i+1)%n) for i in range(n)]
    for j in range(len(rr)-2):
        for i in range(n): a=1+j*n+i;b=1+j*n+(i+1)%n;I+=[(a,a+n,b+n),(a,b+n,b)]
    poly('ink',(px,-.9,pz),X,-Zz,ellip(0,0,R-.6,R-.6,40),era=2,lit='V',occ=0);add('icet',T,[Y]*len(T),np.array(T)[:,[0,2]],I,2,occ=0);z.extra.append(['pond',px,pz,R,4.6])
    ix,iz=px,pz;terr('ground',ix-6,ix+6,iz-6,iz+6,.8,lambda x,zz:(lambda d:.55*max(0,1-(d/5.4)**4)-.9*max(0,(d-4.4)/1.5))(math.hypot(x-ix,zz-iz)),hole=lambda x,zz:math.hypot(x-ix,zz-iz)>5.9);z.extra.append(['isle',ix,iz,4.6,.5])
    for r,h in((3.1,.16),(2.8,.32),(2.5,.48)): lathe('mwhite',ix,.42+h-.16,iz,[(r,0),(r,.16),(0,.16)],24)
    F=.42+.48
    for i in range(8):
        a=i*PI/4+PI/8;x,zz=ix+2.15*math.cos(a),iz+2.15*math.sin(a);column(x,F,zz,3.7,.17,'trim','gold','mwhite',12)
    lathe('trim',ix,F+3.7,iz,[(2.05,0),(2.45,0),(2.45,.35),(2.65,.45),(2.65,.58),(2.45,.62)],32);lathe('stucco',ix,F+3.7,iz,[(0,1.55),(1.1,1.3),(1.85,.7),(2.05,0)],24);lathe('roof',ix,F+4.3,iz,[(2.55,0),(2.3,.6),(1.6,1.25),(.7,1.65),(.15,1.8),(.12,2.3),(0,2.4)],24)
    lathe('mwhite',ix,F,iz,[(.42,0),(.42,.08),(.30,.16),(.26,.75),(.36,.86),(.36,.94),(0,.94)],14);csolid(ix,iz,.42,0,3);mark('key',ix,F+1.02,iz);candle(ix,F+2.9,iz,5.);lathe('paper',ix,F+2.58,iz,[(.07,0),(.17,.04),(.25,.15),(.25,.29),(.17,.40),(.07,.44)],16,2);[lit(ix+1.7*math.cos(a),F+.12,iz+1.7*math.sin(a),1.3) for a in np.linspace(0,2*PI,8,endpoint=False)]
    # brzeg: trzciny, wierzby, łódka
    for i in range(90): a=q.random()*2*PI;r=R+.2+1.2*q.random();x,zz=px+r*math.cos(a),pz-r*math.sin(a);(None if abs(x)<4 and zz>pz else reeds(x,zz,7,900+i))
    for i,a in enumerate((.5,1.1,2.2,2.8,3.7,4.3,5.3,5.9)):
        x,zz=px+(R+4)*math.cos(a),pz-(R+4)*math.sin(a);tree(x,zz,0,9.5,500+i,.36,3,depth=3,sides=5,spread=.7,weep=.30,near=1);csolid(x,zz,.45,-1,4)
    c=(5.4,-72.6+.0);put('plank',lathe_mesh([(0,-.34),(.42,-.30),(.60,.0),(.63,.12),(.57,.12),(.40,-.22),(0,-.26)],12),c[0],.30,c[1]-1.4,.7,s=(2.6,1,1.),rz=.10,era=3);box('plank',0,-.12,-73.6,1.6,.14,3.6,era=3);[box('plank',s*.7,-1.2,-73.9+d,.12,1.15,.12) for s in(-1,1) for d in(-1.2,.8)]
    # las i mur ogrodu
    forest(0,-70,74,112,190,-.35,PI+.35,seed=9);forest(0,-70,70,100,40,PI+.35,2*PI-.35,seed=10) if False else None
    for i in range(18): s=(-1)**i;x=s*(27+q.random()*22);zz=-40-q.random()*52;tree(x,zz,0,9+5*q.random(),700+i,.3,3,depth=3,sides=4)
    for s in(-1,1): solid(s*62-2,s*62+2,-140,-24,-1,5);solid(min(s*24.5,s*25.5),max(s*24.5,s*25.5),-72,-33,-1,4);[hedge((s*25.,-33-6*i),(s*25.,-39.1-6*i),3,1.5,1.1,seed=1200+i+(s>0)*9) for i in range(6)]
    solid(-62,62,-142,-138,-1,5);z.chunks=[40,71,88]
    # trawa: pasy przy żywopłotach, trawniki, brzeg stawu; liście nawiane pod żywopłoty
    hg=[((X_(i+1),Z_(j)),(X_(i+1),Z_(j+1))) if d==0 else((X_(i),Z_(j+1)),(X_(i+1),Z_(j+1))) for (i,j,d),e in W.items() if e in(1,3)]+[((X_(0),Z_(0)),(X_(0),Z_(NZ))),((X_(NX),Z_(0)),(X_(NX),Z_(NZ)))]+[((X_(i),Z_(j)),(X_(i+1),Z_(j))) for j,g_ in((0,4),(NZ,5)) for i in range(NX) if i!=g_]
    from shapely.geometry import LineString as LS_,Point as Pt
    strip=unary_union([LS_(s).buffer(.62) for s in hg]);pond_=Pt(px,pz).buffer(R+9.5,64).difference(Pt(px,pz).buffer(R+1.35,64)).intersection(sbox(-60,-140,60,-73.6)).difference(sbox(-2.2,-76,2.2,-60))
    lawn(unary_union([mirz(lawn_.difference(walk)),sbox(-24,-36.8,24,-33.8).difference(sbox(-5.6,-40,5.6,-30)),strip,pond_]))
    for n_,(a,b) in enumerate(hg):
        if n_%3==0: s_=1 if n_%2 else -1;m_=((a[0]+b[0])/2,(a[1]+b[1])/2);dx,dz=b[0]-a[0],b[1]-a[1];l_=math.hypot(dx,dz);leafpile(m_[0]-dz/l_*s_*.78,0,m_[1]+dx/l_*s_*.78,.62,.05,seed=1300+n_)
    litter(0,0,1,900,521,box_=(-17,17,-69.5,-42.5));litter(0,0,1,320,522,box_=(-23,23,-41.5,-34));litter(0,0,1,260,523,box_=(-14,14,-79,-73.5))
    z.box=[-60,-2,-140,60,30,ZB];z.cam=[0,3.2,-40.];probes(-18,18,-72,-27,(1.2,),4.);mark('gdoor',0,G,ZB-.6);mark('pier',0,0,-71.6);return z
if __name__=='__main__':
    import sys;build();finish(float(sys.argv[1]) if len(sys.argv)>1 else .5,sky=.075,hor=.12)
