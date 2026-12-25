# Postacie ruchome: Zosia, Hrabia, Helenka, Turoń, dłoń z latarnią
from cast import *
SK='Hips LowerBack Spine Spine1 Neck Head LeftShoulder LeftArm LeftForeArm LeftHand LeftHandFinger1 RightShoulder RightArm RightForeArm RightHand RightHandFinger1 LeftUpLeg LeftLeg LeftFoot RightUpLeg RightLeg RightFoot'.split()
# ---------- ruch ----------
def bvh(f):
    L=open(f'/home/user/w/src/bvh_{f}.bvh').read().split('MOTION');T=L[0].split();J=[];st=[];i=0
    while i<len(T):
        w=T[i]
        if w in('ROOT','JOINT'): J.append(dict(n=T[i+1],p=st[-1] if st else -1,ch=[]));st.append(len(J)-1);i+=2;continue
        if w=='End': J.append(dict(n='_',p=st[-1],ch=[]));st.append(len(J)-1);i+=2;continue
        if w=='OFFSET': J[st[-1]]['o']=np.array([float(x) for x in T[i+1:i+4]]);i+=4;continue
        if w=='CHANNELS': n=int(T[i+1]);J[st[-1]]['ch']=T[i+2:i+2+n];i+=2+n;continue
        if w=='}': st.pop()
        i+=1
    ln=L[1].strip().split('\n');dt=float(ln[1].split()[-1]);M=np.array([[float(x) for x in l.split()] for l in ln[2:]]);return J,dt,M
def mocap(B,f,a,b,fps=30,loop=False,root='lock'):
    J,dt,M=bvh(f);st=max(1,round(1/fps/dt));M=M[a:b:st];nm={j['n']:i for i,j in enumerate(J)};of=0;R=[None]*len(J);F=len(M);pos=None
    def RX(ax,d): d=np.radians(d);c,s=np.cos(d),np.sin(d);o=np.zeros((F,3,3));i,j,k={'X':(0,1,2),'Y':(1,2,0),'Z':(2,0,1)}[ax];o[:,i,i]=1;o[:,j,j]=c;o[:,k,k]=c;o[:,j,k]=-s;o[:,k,j]=s;return o
    for i,j in enumerate(J):
        r=np.tile(np.eye(3),(F,1,1))
        for c in j['ch']:
            if c.endswith('position'): pos=np.zeros((F,3)) if pos is None else pos;pos[:,'XYZ'.index(c[0])]=M[:,of]
            else: r=r@RX(c[0],M[:,of])
            of+=1
        R[i]=r if j['p']<0 else R[j['p']]@r
    # osie: kierunek ciała -> +z
    d=pos[-1]-pos[0];hd=R[0][:,:,2].mean(0);v=d if np.hypot(d[0],d[2])>8 else hd;Y0=rot((0,1,0),-math.atan2(v[0],v[2]));ch={};[ch.setdefault(j['p'],i) for i,j in enumerate(J)]
    hb=abs(J[nm['LeftUpLeg']]['o'][1])+np.linalg.norm(J[nm['LeftLeg']]['o'])+np.linalg.norm(J[nm['LeftFoot']]['o']);hm=np.linalg.norm(B.h[BI['LeftLeg']]-B.h[BI['LeftUpLeg']])+np.linalg.norm(B.h[BI['LeftFoot']]-B.h[BI['LeftLeg']]);sc=hm/(np.linalg.norm(J[nm['LeftLeg']]['o'])+np.linalg.norm(J[nm['LeftFoot']]['o']));P=(pos@Y0.T)*sc;sp=np.hypot(P[-1,0]-P[0,0],P[-1,2]-P[0,2])/((F-1)/fps)
    G=np.zeros((F,len(BN),3,3))
    for k,b in enumerate(BN):
        i=nm.get(b);p=PAR[k]
        if i is None: G[:,k]=G[:,p] if p>=0 else np.eye(3);continue
        g=Y0@R[i]
        if any(s in b for s in('Arm','Leg','Hand')) and i in ch and 'Finger' not in b: g=g@minrot(B.t[k]-B.h[k],J[ch[i]]['o'] if np.linalg.norm(J[ch[i]]['o'])>.01 else B.t[k]-B.h[k])
        elif 'Finger' in b or 'Thumb' in b: g=G[:,p]
        G[:,k]=g
    hp=P.copy();hp[:,[0,2]]=0 if root=='lock' else hp[:,[0,2]]-hp[0,[0,2]];hp[:,1]+=.0
    return dict(G=G,H=hp,fps=fps,sp=float(sp))
def fkclip(B,c):
    G,H=c['G'],c['H'];F=len(G);T=np.zeros((F,len(BN),3))
    for k in range(len(BN)):
        p=PAR[k];T[:,k]=H if p<0 else T[:,p]+np.einsum('fij,j->fi',G[:,p],B.h[k]-B.h[p])
    foot=np.minimum(T[:,BI['LeftToeBase'],1],T[:,BI['RightToeBase'],1]).min()-B.h[BI['LeftToeBase'],1]*.95;T[:,:,1]-=foot if not c.get('nof') else 0;return T
def loopit(c,mn,mx,bl=5):
    G=c['G'];F=len(G);best=None;S=[BI[k] for k in('LeftUpLeg','RightUpLeg','LeftLeg','RightLeg','LeftArm','RightArm')]
    for a in range(0,F-mn-1):
        for n in range(mn,min(mx,F-a-1)):
            d=np.sum((G[a,S]-G[a+n,S])**2)+.6*np.sum((G[a+1,S]-G[min(F-1,a+n+1),S])**2)
            if best is None or d<best[0]: best=(d,a,n)
    d,a,n=best;H=c['H'];g=G[a:a+n].copy();h=H[a:a+n].copy()
    for i in range(bl):   # miękkie domknięcie
        w=(1-(i+1)/(bl+1))*.5;j=n-1-i;u=a-1-i
        if u>=0: g[j]=g[j]*(1-w)+G[u]*w;h[j]=h[j]*(1-w)+H[u]*w
    U,_,V=np.linalg.svd(g);g=U@V;print('   pętla',round(float(d),3),n,'klatek, prędkość',round(c['sp'],2));return dict(c,G=g,H=h)
def keys(B,K,fps=30,loop=True,breath=.012):
    """K: [(czas, poza)] -> klip; pozy mieszane sferycznie"""
    from scipy.spatial.transform import Rotation as Ro,Slerp
    Gs=[];Hs=[];t=[k[0] for k in K]
    for _,P in K: g,T=B.fk(P);Gs.append(g);Hs.append(B.h[0]+P.get('t',np.zeros(3)))
    Gs=np.array(Gs);Hs=np.array(Hs);n=int(round((t[-1])*fps));tt=np.arange(n+(0 if loop else 1))/fps
    e=np.interp(tt,t,np.arange(len(t)));f=np.floor(e);fr=e-f;e=f+fr*fr*(3-2*fr);G=np.zeros((len(tt),len(BN),3,3))
    for b in range(len(BN)): G[:,b]=Slerp(np.arange(len(t)),Ro.from_matrix(Gs[:,b]))(np.clip(e,0,len(t)-1)).as_matrix()
    H=np.stack([np.interp(e,np.arange(len(t)),Hs[:,i]) for i in range(3)],1)
    if breath:
        for b,a in(('Spine1',.6),('LeftArm',-.4),('RightArm',-.4),('Head',-.3)):
            for i,x in enumerate(tt): G[i,BI[b]]=rot((1,0,0),-breath*a*math.sin(2*PI*x/t[-1]*max(1,round(t[-1]/3.4))))@G[i,BI[b]]
    return dict(G=G,H=H,fps=fps,sp=0,nof=1)
def clips(B,C):
    from scipy.spatial.transform import Rotation as Ro
    b=b'';J={};ix=[BI[k] for k in SK]
    for n,c in C.items():
        T=fkclip(B,c);G=c['G'][:,ix];F=len(G);q=Ro.from_matrix(G.reshape(-1,3,3)).as_quat().reshape(F,len(ix),4);
        for f in range(1,F): s=np.sum(q[f]*q[f-1],1)<0;q[f][s]*=-1
        t=T[:,ix]-np.einsum('fbij,bj->fbi',G,B.h[ix]);J[n]=dict(o=len(b),f=F,fps=c['fps'],sp=round(c['sp'],3));b+=np.round(np.concatenate([q*32767,np.clip(t*8000,-32767,32767)],2)).astype('<i2').tobytes()
    return J,b
def ship(n,B,parts,C,**k): J,b=clips(B,C);pack(n,[('a',merge(parts),SK)],dict(h=B.H,clips=J,nb=len(SK),bin=b,**k))
@cast
def zosia():
    B=body('c');L=levels(B);s=L['s'];E=B.E;k=B.sc;R_='#b8161a'
    hat=S().ell((0,.055,-.055),(.098,.085,.112),R_).ell((0,-.04,.02),(.090,.080,.09),R_,.008,op=-1).ell((0,-.07,-.06),(.2,.085,.2),R_,.006,op=-1).ell((0,.155,-.065),(.036,.034,.036),'#efe6d4',.004).mesh((-.13,-.03,-.19),(.13,.20,.08),.0052,420,'fur',4.,.9)
    br=[];n=B.h[BI['Neck']]
    for g in(1,-1): br+=[rigid(B,tube([E+A(g*.068,-.02,-.04)*k,E+A(g*.088,-.08,-.01)*k,E+A(g*.080,-.14,.045)*k,E+A(g*.072,-.20,.062)*k],[.014,.017,.015,.008],6,'hair',Cc('#7a4a26',.5)),'Head'),rigid(B,xf(S().ell((0,0,0),(.014,.010,.014),'#efe6d4',sym=False).mesh((-.03,)*3,(.03,)*3,.005,40),None,E+A(g*.073,-.195,.062)*k),'Head')]
    sc=rigid(B,tube([n+A(.074*math.sin(a),.012+.016*math.cos(a)+.004*math.sin(3*a),.018+.072*math.cos(a)) for a in np.linspace(0,2*PI,27)],[.025+.0035*math.sin(i*2.1) for i in range(27)],11,'cloth',Cc('#e9dfca',.95)),'Spine1');sc1=rigid(B,tube([n+A(.030,-.004,.108),n+A(.040,-.020,.122),n+A(.040,-.044,.128)],[.030,.034,.024],10,'cloth',Cc('#e9dfca',.95)),'Spine1')
    qs=np.random.default_rng(8);m_=13;pr=np.array([n+A(.040+.012*t,-.030-.200*t,.128+.018*math.sin(t*2.2)) for t in np.linspace(0,1,m_)]);G=np.stack([pr+A(x,0,.006*(1-abs(x)/.034)) for x in(-.034,-.012,.012,.034)],1);e_=sheet(G,lambda v,u:uvc('cloth',u*.10,v),Cc('#e9dfca',.95),sway=np.linspace(0,.35,m_));C_=e_.C.copy();st_=np.repeat([(i in(8,9)) or i==11 for i in range(m_)],4);C_[st_,:3]=hexc('#a8201c');e_.C=C_;fr=[rigid(B,x,'Spine1') for i in range(9) for x in tuft(qs,pr[-1]+A(-.031+.0078*i,0,.003),A(0,0,1),A(0,-1,.05),.038,.0050,'#e9dfca',n=3,grav=.2,cur_=.05,tex='plain')];sc2=[rigid(B,e_,'Spine1'),rigid(B,ds(e_),'Spine1'),sc1]+fr
    parts=coat(B,R_,n=900,front=('jackF','jackB'),off=.030,low=.17,sm=10,r=.42,cuff=.62)+trousers(B,'#4a6696',380,.012,'denim',8)+shoes(B,'#4a2c18',420,.55,boot=.165*s,trim='#efe6d4',sole='#1c130c')+gloves(B,'#efe6d4',260,False,.9,.007,4)+face(B,300)+mask(B,m_hare())+[rigid(B,xf(hat,None,E,k),'Head'),sc]+sc2+br
    run=loopit(mocap(B,'16_35',0,10**6),16,26);walk=loopit(mocap(B,'02_01',0,10**6),26,40);st=dict(LA=(.28,-.95,.05),LF=(.10,-.95,.30),RA=(-.28,-.95,.05),RF=(-.10,-.95,.30))
    bk=lambda a:dict(st,RA=(-.35,-.15,.92),RF=(-.10,.55+.4*a,.80-.5*a),RH=(0,.9*a,1-a),hd=(-.10,-.1,.10*a),sp=(.05,-.12,0))
    C=dict(idle=keys(B,[(0,dict(st,hd=(-.12,.05,.05))),(1.7,dict(st,hd=(-.10,-.10,-.06),t=A(.012,0,0))),(3.4,dict(st,hd=(-.12,.05,.05)))]),run=run,walk=walk,wave=keys(B,[(0,bk(0)),(.35,bk(1)),(.7,bk(0)),(1.05,bk(1)),(1.4,bk(0))]),
        dance=keys(B,[(0,dict(LA=(.35,.30,.88),LF=(.05,.62,.78),RA=(-.35,.30,.88),RF=(-.05,.62,.78),hd=(-.42,.10,.08),t=A(.03,.0,0),LL=(.10,-.97,.22),LK=(.03,-.96,-.28))),(.95,dict(LA=(.45,.22,.86),LF=(.05,.62,.78),RA=(-.25,.34,.88),RF=(-.05,.66,.74),hd=(-.42,-.10,-.08),t=A(-.03,.012,0),RL=(-.10,-.97,.22),RK=(-.03,-.96,-.28))),(1.9,dict(LA=(.35,.30,.88),LF=(.05,.62,.78),RA=(-.35,.30,.88),RF=(-.05,.62,.78),hd=(-.42,.10,.08),t=A(.03,0,0),LL=(.10,-.97,.22),LK=(.03,-.96,-.28)))]),
        look=keys(B,[(0,dict(st,hd=(-.35,0,.10))),(2.,dict(st,hd=(-.35,.08,.16))),(4.,dict(st,hd=(-.35,0,.10)))]),
        hug=keys(B,[(0,dict(LA=(.42,-.05,.90),LF=(-.35,.12,.92),RA=(-.42,-.05,.90),RF=(.35,.12,.92),hd=(.05,.35,.12),sp=(.06,0,0))),(2.,dict(LA=(.42,-.03,.90),LF=(-.38,.12,.92),RA=(-.42,-.05,.90),RF=(.36,.12,.92),hd=(.06,.38,.14),sp=(.07,0,0))),(4.,dict(LA=(.42,-.05,.90),LF=(-.35,.12,.92),RA=(-.42,-.05,.90),RF=(.35,.12,.92),hd=(.05,.35,.12),sp=(.06,0,0)))]))
    ship('zosia',B,parts,C)
@cast
def helena():
    B=body('h');L=levels(B);s=L['s'];st=dict(LA=(.24,-.96,.12),LF=(-.35,-.10,.92),LH=(-.6,.1,.75),RA=(-.20,-.97,.0),RF=(-.05,-.96,.28));q=B.h[BI['LeftHand']];W='#ece6da'
    dl=S().ell((0,.055,0),(.030,.034,.030),'#e6cdb8').ell((0,.066,-.006),(.034,.032,.032),'#5a2c18',.004).ell((0,.050,.022),(.024,.026,.014),'#e6cdb8',.002).ell((.010,.054,.032),(.0045,.0045,.004),BK,.001).cap((0,.02,0),(0,-.10,0),.018,.052,'#8a1a24',.006).cap((.03,.005,0),(.055,-.06,.01),.010,.008,'#e6cdb8',.004).cap((.014,-.10,0),(.018,-.17,.01),.010,.009,'#e6cdb8',.004).mesh((-.08,-.19,-.06),(.08,.11,.06),.0044,420)
    i=B.h[BI['LeftHandFinger1']];xf(dl,rot((0,0,1),-.35),i+A(-.02,-.02,.03));RB='#8fa9c4';kc=lambda V:(V[:,1]>L['n']-(.040+.010*np.cos(V[:,0]/s*30))*s)&(V[:,1]<L['n']+.012*s)&(np.abs(V[:,0])<.11*s);karczek=[shell(B,TOR+ARM+['Neck'],.026,260,tri_uv('plain',3),Cc('#f6f0e2',.85),30,cond=kc,grow=1)]+hem(B,TOR+ARM+['Neck'],.028,.0060,Cc('#f6f0e2',.85),cond=kc,grow=1,sm=30,wob=.0040,n=84,k=6)
    u,T=region(B,TOR+['Hips']);V_=B.V[u];ring=lambda y,o:[(lambda P:P+nz(A(P[0],0,P[2]-L['zc']))*o)(max(V_[np.abs(V_[:,1]-y)<.02],key=lambda p:p[0]*math.sin(a)+(p[2]-L['zc'])*math.cos(a))*A(1,0,1)+A(0,y,0)) for a in np.linspace(0,2*PI,41)]
    wb=np.array(ring(L['w']+.012*s,.019));[wb.__setitem__(slice(0,40),(wb[:40]*2+np.roll(wb[:40],1,0)+np.roll(wb[:40],-1,0))/4) for _ in range(4)];wb[40]=wb[0];wst=[]
    for g in(0,): e_=sheet(np.stack([wb+A(0,-.017*s,0),wb*A(1.02,1,1.02)+A(0,0,-.02*L['zc']),wb+A(0,.017*s,0)],0),lambda v,u:uvc('plain',u,v),Cc(RB,.4));wst+=[rigid(B,e_,'Spine'),rigid(B,ds(e_),'Spine')]
    zb=wb[20]+A(0,0,-.012)
    for g in(1,-1):
        lp=np.array([zb+A(g*(.010+.058*math.sin(t*PI)**.8*(1 if t<.5 else 1)),.034*math.sin(t*2*PI),-.006-.016*math.sin(t*PI)) for t in np.linspace(0,1,13)]);wst.append(rigid(B,tube(lp,[.004+.007*math.sin(t*PI) for t in np.linspace(0,1,13)],6,'plain',Cc(RB,.4)),'Spine'));tl=np.array([zb+A(g*(.012+.045*t),-.26*t*s,-.012-.05*t) for t in np.linspace(0,1,7)]);e_=sheet(np.stack([tl-A(.013,0,0),tl+A(.013,0,0)],1),lambda v,u:uvc('plain',u,v),Cc(RB,.4),sway=np.linspace(0,.8,7));wst+=[rigid(B,e_,'Hips'),rigid(B,ds(e_),'Hips')]
    parts=skirt(B,'cloth',W,R=.30,pw=.85,fold=.05,k=8,hem=.10,rep=2,r=.85,n=64,m=12)+coat(B,W,n=800,front=('plain','plain'),slv='plain',off=.018,low=.08,r=.85,sm=46,shape=plask(B))+karczek+hem(B,TOR+ARM+['Hips'],.019,.0070,Cc('#f6f0e2',.85),cond=lambda V:(V[:,1]>L['w']-.08*s)&(V[:,1]<L['n']+.012*s)&(ramie(B,V)<-.012),grow=2,sm=46,sel=lambda m,q:m[1]>L['w']+.10*s or abs(m[0])>.12,wob=.0035,k=6)+wst+gloves(B,'#e6cdb8',260,False,.5,.0,1)+face(B,300,'#e6cdb8')+hair(B,'#2c1a10','long',420)+mask(B,m_star())+[rigid(B,dl,'LeftHand')]+[shell(B,FT+['LeftLeg','RightLeg'],.004,260,tri_uv('plain',3),Cc('#e8e4dc',.9),8,cond=lambda V:V[:,1]<.3)]
    for p in parts[:1]:   # spódnica idzie za nogami
        w=np.zeros((len(p.P),len(BN)));t=np.clip((L['w']-p.P[:,1])/L['w'],0,1);x=np.clip(.5+p.P[:,0]/.16,0,1);w[:,BI['Hips']]=1-t*.75;w[:,BI['LeftUpLeg']]=t*.75*x;w[:,BI['RightUpLeg']]=t*.75*(1-x);p.W=w
    pt=dict(st,RA=(-.30,-.10,.95),RF=(-.12,.10,.98),RH=(0,.1,1),hd=(0,-.12,0));C=dict(idle=keys(B,[(0,dict(st,hd=(.06,.05,.04))),(2.,dict(st,hd=(.02,-.06,-.03))),(4.,dict(st,hd=(.06,.05,.04)))]),point=keys(B,[(0,pt),(2.,dict(pt,hd=(0,-.2,.05))),(4.,pt)]),walk=loopit(mocap(B,'02_01',0,10**6),26,40),look=keys(B,[(0,dict(st,hd=(-.30,0,.08))),(2.,dict(st,hd=(-.32,.06,.12))),(4.,dict(st,hd=(-.30,0,.08)))]));ship('helena',B,parts,C)
@cast
def count():
    B=Body('male',{'young':.6,'old':.4},H=1.92);L=levels(B);s=L['s'];n=B.h[BI['Neck']];cl=cloak(B,'cloth','#6e0f18',R=.62,open_=.80,y1=.03,sh=1.10,fold=.07,m=10,n=36,r=.75);er=kolnierz(B)
    med=[rigid(B,xf(S().ell((0,0,0),(.026,.026,.006),'#e2a83a',sym=False).mesh((-.04,)*3,(.04,)*3,.004,60,rough=.17),None,A(.085,L['w']+.21,L['zc']+.168)),'Spine1')]
    st=dict(LA=(.24,-.96,-.08),LF=(-.30,-.80,-.42),RA=(-.24,-.95,.12),RF=(-.02,-.62,.78),RH=(0,-.5,.85),hd=(.05,0,0));of=dict(st,RA=(-.34,-.62,.70),RF=(-.16,.10,.98),RH=(-.1,.05,1),tw=dict(RF=-1.3),hd=(.10,0,-.08),sp=(.10,0,0));op=dict(st,LA=(.72,-.45,.40),LF=(.62,.25,.72),LH=(.6,.2,.75),RA=(-.72,-.45,.40),RF=(-.62,.25,.72),RH=(-.6,.2,.75),hd=(-.08,0,0),sp=(-.06,0,0));bw=dict(st,sp=(.62,0,0),RA=(-.30,-.72,.62),RF=(.86,-.12,.50),LA=(.70,-.60,-.35),LF=(.85,-.5,.1),hd=(.12,0,0));sh=dict(st,RA=(-.30,-.55,.78),RF=(.26,.75,.60),RH=(.3,.9,.3),hd=(.08,0,.10));K=lambda P,Q,T=4.:keys(B,[(0,P),(T/2,Q),(T,P)])
    C=dict(idle=K(st,dict(st,hd=(.05,.06,.03))),offer=K(of,dict(of,hd=(.12,.04,-.12))),open=K(op,dict(op,hd=(-.05,.10,.04))),bow=K(bw,dict(bw,hd=(.16,0,0))),hush=K(sh,dict(sh,hd=(.10,.05,.14))),walk=loopit(mocap(B,'02_01',0,10**6),26,40),reach=K(reach,dict(reach,hd=(-.12,.05,.30)),2.))
    ship('count',B,gent(B,'#e9e0cb',tr='#1b1720')+hair(B,'#efeae0','wig')+face(B,300)+mask(B,m_sun())+cl+er+szarfa(B)+med,C)
@cast
def ty():   # tylko do portretu „Ty”: postać od tyłu z latarnią (nie trafia do gry)
    B=body('m');L=levels(B);k=B.sc;C='#2b3138';h=S().ell((0,.025,-.030),(.118,.150,.135),C).ell((0,-.02,.10),(.080,.115,.12),C,.02,op=-1).ell((0,-.115,-.045),(.135,.07,.115),C,.03).mesh((-.17,-.22,-.21),(.17,.20,.14),.0060,900,'cloth',4.,.85);fr=rigid(B,tube([B.E+A(.088*math.sin(a),.005+.122*math.cos(a),.050) for a in np.linspace(.35,2*PI-.35,17)],.022,6,'fur',Cc('#3a322a',.95)),'Head')
    out('ty',B,coat(B,C,n=1200,front=('plain','plain'),off=.034,low=.34,sm=9,r=.8)+trousers(B,'#23262c',420,.014,'denim',8)+[shell(B,FT+['LeftLeg','RightLeg'],.018,320,tri_uv('plain',3),Cc('#2a1f18',.6),12,cond=lambda V:V[:,1]<.22*L['s'])]+gloves(B,'#6a5140',300,False,.9,.008,4)+[rigid(B,xf(h,None,B.E,k),'Head'),fr],(('a',dict(LA=(.24,-.96,.04),LF=(.10,-.97,.20),RA=(-.86,-.34,.10),RF=(-.62,.70,.22),RH=(-.3,.8,.3),hd=(-.04,.12,0),LL=(.07,-1,.10),LK=(.03,-1,-.05))),))
# ---------- Turoń ----------
@cast
def turon():
    """pusty kożuch, który chodzi sam: drewniany łeb, kudły, nogi ze słomy, rękawice na kosturach"""
    TB=['body','neck','head','jaw','al','fl','ar','fr','tl','sl','tr','sr'];q=np.random.default_rng(5);parts=[];ST=['#a8864a','#8e6e38','#bf9d5c','#74582c']
    def w(p,b,b2=None,f=None):
        W=np.zeros((len(p.P),len(BN)));W[:,TB.index(b)]=1 if b2 is None else 1-f
        if b2: W[:,TB.index(b2)]=f
        p.W=W;return p
    def two(p,b,b2=None,f=None): r=ds(p);r.C=r.C*[.55,.55,.55,1];parts.extend([w(p,b,b2,f),w(r,b,b2,f)])
    def limb(P,r,n,uv,c,ro=.95,wob=0,sd=0):
        """kończyna z zaokrąglonymi końcami, które zachodzą na sąsiednią część"""
        P=np.array(P,float);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];z=np.random.default_rng(sd);m=max(7,int(L[-1]/.045));t=np.linspace(0,L[-1],m);Q=np.stack([np.interp(t,L,P[:,i]) for i in range(3)],1);R=np.interp(t,L,r)*(1+wob*(z.random(m)-.5));d0=nz(Q[0]-Q[1]);d1=nz(Q[-1]-Q[-2]);e=[(.86,.50),(.60,.80),(.15,.985)]
        Q=np.concatenate([[Q[0]+d0*R[0]*b for a,b in e[::-1]],Q,[Q[-1]+d1*R[-1]*b for a,b in e]]);R=np.r_[[R[0]*a for a,b in e[::-1]],R,[R[-1]*a for a,b in e]];return tube(Q,R,n,uv,Cc(c,ro))
    def lock(o,d,v,L_,wd,c,b,b2=None,f=None,n=6,grav=.62,cur_=.10,k=0,fold=.35,sway=1.4,tex='fur'):
        """kudeł: zwijający się pas o wypukłym przekroju"""
        pr=[];p=np.array(o,float);v=nz(v)
        for i in range(n): pr.append(p.copy());v=nz(v+A(0,-grav,0)+q.normal(size=3)*cur_);p=p+v*L_/(n-1)
        pr=np.array(pr);tg=nz(np.gradient(pr,axis=0));sd=nz(np.cross(tg,np.tile(d+A(0,0,.01),(n,1))));nn=nz(np.cross(sd,tg));nn*=np.sign(np.sum(nn*d,1,keepdims=True)+1e-6);ww=wd*np.interp(np.linspace(0,1,n),[0,.25,.6,.85,1],[.75,1.,.95,.62,.06]);thin=wd<.013;G=np.stack([pr-sd*ww[:,None],pr+sd*ww[:,None]] if thin else [pr-sd*ww[:,None],pr+nn*(ww*fold)[:,None],pr+sd*ww[:,None]],1);nc=G.shape[1];u0=q.random();s_=sheet(G,lambda v_,u:uvc(tex,u*.055+u0,v_),Cc(c,.95),sway=np.linspace(0,1,n)**sway)
        g=np.repeat(nn,nc,0);g=g+np.repeat(sd,nc,0)*np.tile([-.55,.55] if thin else [-.55,0,.55],n)[:,None];s_.N=nz(g);C=s_.C.copy();C[:,:3]*=np.repeat(np.interp(np.linspace(0,1,n),[0,.4,1],[.62,1.,1.12]),nc)[:,None];s_.C=C;zwrot(s_);ff=None if b2 is None else np.full(len(s_.P),f);two(s_,b,b2,ff)
    HO=A(0,1.95,.62);h,j=m_turon();parts.append(w(xf(h,None,HO),'head'));parts.append(w(xf(j,None,HO+A(0,-.165,.055)),'jaw'))
    # rogi: karby u nasady, jasny środek, czarny czubek
    H0=[(.085,.120,-.07),(.19,.175,-.10),(.32,.21,-.10),(.44,.29,-.06),(.51,.42,.0),(.51,.56,.06),(.46,.67,.10)];rr=[.054,.051,.045,.038,.029,.018,.004];t0=np.linspace(0,1,7);t=np.linspace(0,1,42)
    from scipy.interpolate import CubicSpline
    P=CubicSpline(t0,np.array(H0))(t);R=np.interp(t,t0,rr)+np.where(t<.62,.0034*np.maximum(0,np.sin(t*92))**2*(1-t),0)
    for g in(1,-1):
        c=lambda p,k=None:None
        o=tube(P*[g,1,1],R,14,'wood',Cc('#ffffff',.34));z=np.repeat(t,14);A0,A1,A2=np.array(hexc('#4a3826')),np.array(hexc('#b39a72')),np.array(hexc('#1c1510'));k=np.clip((z-.12)/.38,0,1)[:,None];k2=np.clip((z-.62)/.25,0,1)[:,None];col_=(A0*(1-k)+A1*k)*(1-k2)+A2*k2;col_*=(1-.35*np.maximum(0,-np.sin(z*92))*(z<.6))[:,None];o.C=np.concatenate([col_,np.full((len(z),1),.34)],1);parts.append(w(xf(o,None,HO),'head'))
        parts.append(w(xf(tube([(g*(.115+.028*math.cos(a)),.137+.052*math.sin(a),-.078+.040*math.cos(a+1.2)) for a in np.linspace(0,2*PI,15)],.0085,6,'cloth',Cc('#8a7040',.9)),None,HO),'head'))
        # uszy ze skóry
        E=np.array([[(g*(.128+.030*u+ (0 if k_==1 else 0)),.060-.010*u*u+(k_-1)*.040*math.sin(PI*min(1,.18+u*.80)),-.075-.022*u+(.018 if k_==1 else 0)*(1-u)) for k_ in range(3)] for u in np.linspace(0,5,8)/1.6]);two(xf(sheet(E,lambda v_,u:uvc('fur',u*.10,v_),Cc('#2a1c14',.9)),None,HO),'head')
        for i,cl in enumerate(('#a81c1c','#e4dcc8','#1f5a3a','#c08a24')):   # wstążki
            b0=HO+A(g*(.30+.045*i),.215+.030*i,-.095);n=9;pr=np.array([b0+A(g*(.012*k_+.010*math.sin(k_*1.1+i)),-.085*k_-.004*k_*k_,-.030*k_+.012*math.sin(k_*1.3+i*2)) for k_ in range(n)]);tw=np.array([(math.cos(.35*math.sin(k_*.9+i)),0,math.sin(.35*math.sin(k_*.9+i))) for k_ in range(n)]);two(sheet(np.stack([pr-tw*.017,pr+tw*.017],1),lambda v_,u:uvc('plain',u,v_),Cc(cl,.55),sway=np.linspace(0,1,n)),'head')
    # tułów: garb, pusta pierś
    core=S().ell((0,1.60,.08),(.29,.31,.34),'#120d0a').ell((0,1.60,-.18),(.27,.30,.30),'#120d0a',.12).ell((0,1.34,-.32),(.25,.27,.27),'#120d0a',.12).cap((0,1.72,.25),(0,1.93,.56),.18,.125,'#120d0a',.08).mesh((-.36,1.0,-.68),(.36,2.12,.75),.022,460,'fur',2.,.95);parts.append(w(core,'body','head',np.clip((core.P[:,2]-.30)/.30,0,1)))
    PAL=['#4a3424','#5c4330','#3a2a1e','#6a4e36','#523a2c','#443022'];LG=['#b8ac96','#a2967f','#c9bda6'];sp=lambda t:(A(0,1.36,-.60)*(1-t)**2+2*t*(1-t)*A(0,2.02,-.18)+t*t*A(0,1.90,.52));rad=lambda t:.27+.10*math.sin(PI*min(1,t*1.1))-.13*t**3
    for i in range(300):
        t=(i+.5)/300;t=t**.85;a=(q.random()*2-1);an=a*2.15;c=sp(t);r=rad(t);d=A(math.sin(an),math.cos(an),0);o=c+d*r*A(1.02,.92,1);side=abs(an)>1.;L_=min((.42+.50*q.random())*(1.12-.42*t)*(1.15 if side else .9),o[1]-.16);fl=math.sin(t*9.+1)*math.cos(an*1.7+.6)+.35*(q.random()-.5)>.52;c_=LG[int(q.integers(3))] if fl else PAL[int(q.integers(len(PAL)))]
        lock(o,d,A(d[0]*.75,.05+.25,(q.random()-.5)*.5-.14),L_*(.62 if fl else 1),(.040+.034*q.random())*(1.15 if fl else 1),c_,'body','head',float(np.clip((t-.72)/.28,0,1)*.9))
    for i in range(34):   # słoma wyłazi ze szwów kożucha
        t=.10+.85*q.random();an=(q.random()*2-1)*1.9;d=A(math.sin(an),math.cos(an),0);o=sp(t)+d*rad(t)*A(1.0,.9,1)
        for k in range(3): lock(o+q.normal(size=3)*.012,d,d*.9+q.normal(size=3)*.45,.16+.16*q.random(),.0075,ST[int(q.integers(4))],'body','head',float(np.clip((t-.72)/.28,0,1)*.9),n=4,grav=.16,cur_=.06,fold=.5)
    for i in range(46):   # kryza ze słomy i futra pod łbem
        an=(i/46)*2*PI;d=A(math.sin(an),math.cos(an),-.15);o=A(0,1.895,.455)+d*A(.135,.150,1)*A(1,1,.2);st=i%3==0;lock(o,d,d*.8+A(0,0,-.62),.17+.13*q.random(),.030 if not st else .010,ST[int(q.integers(4))] if st else LG[int(q.integers(3))] if i%3==1 else PAL[int(q.integers(6))],'neck','head',.6,n=5,grav=.30)
    ch=[A(.235*math.sin(a),1.80-.155*math.cos(a),.345+.155*math.cos(a)) for a in np.linspace(-1.9,1.9,23)];parts.append(w(tube(ch,.0125,6,'cloth',Cc('#3a2014',.6)),'neck'))
    for i in range(9):   # mosiężne dzwonki
        a=(i/8-.5)*2.9;p=A(.250*math.sin(a),1.765-.155*math.cos(a),.360+.165*math.cos(a));z=[(.0,.036),(.013,.034),(.026,.022),(.033,.006),(.036,-.012),(.043,-.030),(.040,-.032),(.0,-.014)] if i%2==0 else [(0,.033),(.018,.027),(.031,.008),(.032,-.008),(.019,-.027),(0,-.033)];parts.append(w(xf(lathe(z,14,('plain',1.),Cc('#c89438',.16)),rot((0,0,1),a*.25)@rot((1,0,0),.18),p),'neck'))
    # ręce: rękawy z kożucha, skórzane rękawice wypchane słomą, kostury; nogi: snopki na drewnianych kopytach
    AL=A(.24,1.62,.22);EL=A(.36,1.12,.30);HL=A(.30,.98,.56);TL=A(.17,1.18,-.32);KL=A(.24,.66,-.12);NL=A(.20,.30,-.42);GL='#5a3d26'
    for g,(a,f,t_,s) in((1,('al','fl','tl','sl')),(-1,('ar','fr','tr','sr'))):
        m=A(g,1,1);parts.append(w(limb([AL*m,(AL+EL)/2*m,EL*m],[.100,.092,.080],12,'fur','#3c2a1e',wob=.1,sd=1),a));CF=(EL*.42+HL*.58)*m;parts.append(w(limb([EL*m,CF],[.080,.070],12,'fur','#3c2a1e',wob=.08,sd=2),f));fd=nz((HL-EL)*m)
        for i in range(13):   # mankiet z futra i słoma
            an=i/13*2*PI;u=nz(np.cross(fd,(0,1,0)));v=np.cross(fd,u);d=u*math.cos(an)+v*math.sin(an);lock(CF+d*.050,d,d*.9+fd*.55,.085+.03*q.random(),.026,LG[i%3],f,n=4,grav=.12,sway=2.)
            if i%2==0: lock(CF+d*.040+fd*.02,d,d*.45+fd*1.,.10+.06*q.random(),.006,ST[i%4],f,n=4,grav=.10,fold=.5)
        for i in range(12): an=i/12*2*PI;d=A(math.cos(an),0,math.sin(an));o=(AL*.45+EL*.55)*m+d*.075;lock(o,d,d*.6+A(0,-.4,0),.24+.16*q.random(),.034,PAL[i%6],a,n=5,grav=.5)
        kj=nz(A(g*.05,.98,-.10));hd=S().ell((0,0,-.012),(.043,.052,.030),GL,sym=False).cap((0,-.01,-.02),(0,-.03,-.095),.034,.036,GL,.02,sym=False)
        for i in range(4): y=.036-.024*i;x0=(-.030,.010+.004*(i in(1,2)));hd.cur([(-.034,y,-.004),(-.040,y-.002,.030+.004*(i in(1,2))),(-.012,y-.005,.054+.003*(i in(1,2))),(.018,y-.007,.044)],[.0155,.0150,.0138,.0118],GL,.006,sym=False)
        hd.cur([(.030,.030,-.016),(.047,.034,.012),(.034,.030,.044)],[.017,.0155,.0130],GL,.008,sym=False).cap((-.045,.030,.012),(-.045,-.045,.012),.0022,.0022,'#1a0f08',.003,op=0,sym=False);hm=hd.mesh((-.075,-.075,-.14),(.075,.075,.085),.0052,520,'plain',5.,.62)
        if g<0: hm=Part(hm.P*[-1,1,1],hm.N*[-1,1,1],hm.T[:,::-1],hm.uv[:,::-1],hm.C)
        yw=math.atan2(fd[0],fd[2]);parts.append(w(xf(hm,rot((0,1,0),yw)@rot((1,0,0),.18),HL*m+A(0,0,-.018)),f))
        kz=np.random.default_rng(7+g);kp=np.array([HL*m+A(0,.40,-.045)+A(0,-.115,.0)*i+A(0,0,.013)*i+A(g*.004*i,0,0)+kz.normal(size=3)*A(.010,0,.010)*(i not in(3,4)) for i in range(13)]);kp=kp[kp[:,1]>-.005];kp[-1,1]=0;parts.append(w(tube(kp,[.0205+.0045*kz.random()+(.010 if i==0 else 0) for i in range(len(kp))],9,'wood',Cc('#6e5236',.75)),f));parts.append(w(tube([HL*m+A(0,.41,-.045),HL*m+A(g*.055,.475,-.030),HL*m+A(g*.040,.55,-.070)],[.021,.017,.006],7,'wood',Cc('#6e5236',.75)),f))
        for i,cl in enumerate(('#a81c1c','#e4dcc8')): b0=HL*m+A(0,.345-.02*i,-.045);parts.append(w(tube([b0+A(.027*math.cos(x),.004*math.sin(3*x),.027*math.sin(x)) for x in np.linspace(0,2*PI,11)],.007,5,'plain',Cc(cl,.6)),f));pr=np.array([b0+A(g*(.028+.004*k_),-.045*k_,.018+.006*math.sin(k_+i*2)) for k_ in range(6)]);two(sheet(np.stack([pr-A(.010,0,0),pr+A(.010,0,0)],1),lambda v_,u:uvc('plain',u,v_),Cc(cl,.55),sway=np.linspace(0,1,6)*.7),f)
        TK=(TL*.5+KL*.5+A(.01,0,-.02));parts.append(w(limb([TL*m,TK*m,KL*m],[.150,.138,.104],14,'fur',ST[1],wob=.10,sd=3),t_));AN=A(.212,.115,-.285);parts.append(w(limb([KL*m,(KL*.55+NL*.45)*m,NL*m,AN*m],[.102,.074,.056,.060],14,'fur',ST[0],wob=.12,sd=4),s))
        def ring_(c,ax,r,b,k=2):   # sznur
            u=nz(np.cross(ax,(1,0,.2)));v=np.cross(ax,u)
            for i in range(k): parts.append(w(tube([c+ax*.017*i+r*(u*math.cos(x)+v*math.sin(x)) for x in np.linspace(0,2*PI,15)],.0095,5,'cloth',Cc('#4a3420',.9)),b))
        def snop(c,ax,r,b,n,L_,dn=1.):   # rozczapierzone końce słomy
            u=nz(np.cross(ax,(1,0,.2)));v=np.cross(ax,u)
            for i in range(n): x=i/n*2*PI+q.random()*.2;d=u*math.cos(x)+v*math.sin(x);lock(c+d*r,d,d*(.55+.5*q.random())+ax*dn,L_*(.7+.6*q.random()),.0115,ST[int(q.integers(4))],b,n=4,grav=.06,cur_=.07,fold=.5,sway=2.5)
        dT=nz((KL-TL)*m);dS=nz((NL-KL)*m);dN=nz((AN-NL)*m);ring_((TL*.42+KL*.58)*m,dT,.128,t_);snop((TL*.40+KL*.60)*m,dT,.112,t_,22,.17);ring_((KL*.52+NL*.48)*m,dS,.077,s);snop((KL*.50+NL*.50)*m,dS,.066,s,18,.14);ring_((NL*.35+AN*.65)*m,dN,.064,s);snop((NL*.30+AN*.70)*m,dN,.050,s,18,.085);snop((KL*.9+NL*.1)*m,-dS,.09,s,14,.11)
        for i in range(16): an=i/16*2*PI;d=A(math.cos(an),0,math.sin(an));lock((TL*.86+KL*.14)*m+d*.135,d,d*.5+A(0,-.5,0),.30+.22*q.random(),.040,PAL[i%6] if i%5 else LG[i%3],t_,n=5,grav=.5)
        hf=S().cap((0,.090,-.012),(0,.014,.034),.046,.068,'#3a2a1c',.012).ell((0,.0,.100),(.0085,.12,.070),'#0a0604',.006,op=-1).ell((0,-.06,.02),(.2,.06,.2),'#3a2a1c',.002,op=-1).cap((-.08,.070,.0),(.08,.070,.0),.012,.012,'#8a7040',.004,op=0).mesh((-.09,-.02,-.09),(.09,.15,.13),.0070,300,'wood',5.,.5);parts.append(w(xf(hf,None,A(g*.21,0,-.26)),s))
    m=merge(parts);import ppl;print('trójkąty',len(m[-1]))
    PV=dict(body=(0,1.45,-.1),neck=(0,1.72,.30),head=(0,1.90,.55),jaw=(0,1.86,.66),al=AL,fl=EL,ar=AL*A(-1,1,1),fr=EL*A(-1,1,1),tl=TL,sl=KL,tr=TL*A(-1,1,1),sr=KL*A(-1,1,1));old=ppl.BN;ppl.BN=TB+['_%d'%i for i in range(len(BN)-len(TB))];pack('turon',[('a',m,TB)],dict(h=2.6,nb=len(TB),pv=[[round(float(x),4) for x in PV[k]] for k in TB],bones=TB));ppl.BN=old
@cast
def hand():
    """prawa dłoń gracza na uchwycie latarni; układ: uchwyt w (0,0,0), palce zaciśnięte wokół osi x"""
    B=body('m');sd='Right';j=lambda k:B.j['joint-r-'+k];V=B.V.copy();fg=np.isin(DOM,[BI['RightHandFinger1'],BI['RightFingerBase']]);SEG=[]
    for f in range(2,6): SEG.append([j(f'finger-{f}-{k}') for k in(1,2,3,4)])
    c0=j('hand');kn=nz(SEG[3][0]-SEG[0][0]);fd=nz((SEG[1][0]+SEG[2][0])/2-c0);up=nz(np.cross(kn,fd))
    pd=np.stack([np.min([np.linalg.norm(np.cross(V-s[k],nz(s[k+1]-s[k])),axis=1)+10*np.maximum(0,-(V-s[k])@nz(s[k+1]-s[k])-.012)+10*np.maximum(0,(V-s[k+1])@nz(s[k+1]-s[k])-.02) for k in range(3)],0) for s in SEG],1);fi=pd.argmin(1);cu=[1.15,1.35,.85]
    pal=-up if (B.V[np.isin(DOM,[BI['RThumb']])].mean(0)-c0)@(-up)>0 else up
    for f,s in enumerate(SEG):
        id_=np.where(fg&(fi==f)&((V-s[0])@nz(s[1]-s[0])>-.004))[0];p=V[id_].copy();q0=B.V[id_];ax=nz(np.cross(nz(s[1]-s[0]),pal));off=np.zeros(3);R=np.eye(3)
        for k in range(3):
            sd_=nz(s[k+1]-s[k]);t=(q0-s[k])@sd_;wt=np.clip(t/.010+.5,0,1)[:,None];Rk=rot(ax,cu[k]);piv=s[k]
            # pivot w aktualnej pozie
            pv=(piv if k==0 else pvn);pn=(p-pv)@Rk.T+pv;p=p*(1-wt)+pn*wt
            nx=s[k+1];
            if k==0: pvn=(nx-pv)@Rk.T+pv;acc=Rk
            else: pvn=pv+(acc:=Rk@acc)@(s[k+1]-s[k])
        V[id_]=p
    th=np.isin(DOM,[BI['RThumb']]);t0=j('finger-1-1');ax=nz(np.cross(nz(j('finger-1-3')-t0),pal));wt=np.clip(((V-t0)@nz(j('finger-1-3')-t0))/.02,0,1)[:,None];V=np.where(th[:,None],V*(1-wt)+((V-t0)@rot(ax,.75).T+t0)*wt,V)
    old=B.V;B.V=V;p=shell(B,SIDE(-1),.0015,1100,tri_uv('cloth',9),Cc('#6a5140',.9),1);sl=shell(B,['RightForeArm'],.016,420,tri_uv('cloth',4),Cc('#2b3138',.9),12,V=V);sl2=rigid(B,tube([c0-nz(c0-j('elbow'))*.045,c0-nz(c0-j('elbow'))*.004],[.045,.043],12,'fur',Cc('#1d2126',.95)),'RightHand');B.V=old
    g=(SEG[1][1]+SEG[2][1])/2+pal*.012;Z_=fd;X_=nz(np.cross(-pal*-1,Z_));R=np.stack([nz(kn),nz(np.cross(fd,kn)),fd],0);R=np.stack([nz(kn-fd*(kn@fd)),nz(np.cross(fd,nz(kn-fd*(kn@fd)))),fd],0)
    L=[xf(x,R,-R@g) for x in(p,sl,sl2)];pack('hand',[('a',merge(L),None)],dict(h=1,pal=[round(float(v),3) for v in R@pal]))
if __name__=='__main__':
    for n in sys.argv[1:]: CAST[n]()
