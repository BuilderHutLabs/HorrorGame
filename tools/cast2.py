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
    """pusty kożuch, który chodzi sam: łeb jak czaszka wołu, zmoknięte kudły, otwarte żebra z obręczy, nogi ze słomy, palce z gałęzi na kosturach"""
    TB=['body','neck','head','jaw','al','fl','ar','fr','tl','sl','tr','sr'];q=np.random.default_rng(5);parts=[];ST=['#6c5632','#554326','#7f6a42','#3f3220']
    def w(p,b,b2=None,f=None):
        W=np.zeros((len(p.P),len(BN)));W[:,TB.index(b)]=1 if b2 is None else 1-f
        if b2: W[:,TB.index(b2)]=f
        p.W=W;return p
    def two(p,b,b2=None,f=None): r=ds(p);r.C=r.C*[.55,.55,.55,1];parts.extend([w(p,b,b2,f),w(r,b,b2,f)])
    def limb(P,r,n,uv,c,ro=.95,wob=0,sd=0):
        """kończyna z zaokrąglonymi końcami, które zachodzą na sąsiednią część"""
        P=np.array(P,float);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];z=np.random.default_rng(sd);m=max(7,int(L[-1]/.045));t=np.linspace(0,L[-1],m);Q=np.stack([np.interp(t,L,P[:,i]) for i in range(3)],1);R=np.interp(t,L,r)*(1+wob*(z.random(m)-.5));d0=nz(Q[0]-Q[1]);d1=nz(Q[-1]-Q[-2]);e=[(.86,.50),(.60,.80),(.15,.985)]
        Q=np.concatenate([[Q[0]+d0*R[0]*b for a,b in e[::-1]],Q,[Q[-1]+d1*R[-1]*b for a,b in e]]);R=np.r_[[R[0]*a for a,b in e[::-1]],R,[R[-1]*a for a,b in e]];return tube(Q,R,n,uv,Cc(c,ro))
    def lock(o,d,v,L_,wd,c,b,b2=None,f=None,n=6,grav=.62,cur_=.10,k=0,fold=.35,sway=1.4,tex='fur',th=.013,pro=(.75,1.,.95,.62,.06)):
        """kudeł: zwijający się pas o wypukłym przekroju"""
        pr=[];p=np.array(o,float);v=nz(v)
        for i in range(n): pr.append(p.copy());v=nz(v+A(0,-grav,0)+q.normal(size=3)*cur_);p=p+v*L_/(n-1)
        pr=np.array(pr);tg=nz(np.gradient(pr,axis=0));sd=nz(np.cross(tg,np.tile(d+A(0,0,.01),(n,1))));nn=nz(np.cross(sd,tg));nn*=np.sign(np.sum(nn*d,1,keepdims=True)+1e-6);ww=wd*np.interp(np.linspace(0,1,n),[0,.25,.6,.85,1],pro);thin=wd<th;G=np.stack([pr-sd*ww[:,None],pr+sd*ww[:,None]] if thin else [pr-sd*ww[:,None],pr+nn*(ww*fold)[:,None],pr+sd*ww[:,None]],1);nc=G.shape[1];u0=q.random();s_=sheet(G,lambda v_,u:uvc(tex,u*.055+u0,v_),Cc(c,.95),sway=np.linspace(0,1,n)**sway)
        g=np.repeat(nn,nc,0);g=g+np.repeat(sd,nc,0)*np.tile([-.55,.55] if thin else [-.55,0,.55],n)[:,None];s_.N=nz(g);C=s_.C.copy();C[:,:3]*=np.repeat(np.interp(np.linspace(0,1,n),[0,.4,1],[.62,1.,1.12]),nc)[:,None];s_.C=C;zwrot(s_);ff=None if b2 is None else np.full(len(s_.P),f);two(s_,b,b2,ff)
    HO=A(0,1.95,.62);h,j=m_turon();parts.append(w(xf(h,None,HO),'head'));parts.append(w(xf(j,None,HO+A(0,-.165,.055)),'jaw'))
    from maski import OCZY
    for g in(1,-1): parts.append(w(lathe([(0,.0190),(.0095,.0165),(.0165,.0095),(.0190,0),(.0165,-.0095),(.0095,-.0165),(0,-.0190)],10,('plain',1.),Cc('#ff8a30',.02),at=tuple(HO+A(*OCZY)*A(g,1,1))),'head'))   # żar
    # przepaska na oczach, jak w ciuciubabce: napięta na kościach, z tyłu węzeł; przesiąkła tam, gdzie były oczy
    from scipy.spatial import ConvexHull
    al_=.27;e2=A(0,math.sin(al_),math.cos(al_));nn_=A(0,math.cos(al_),-math.sin(al_));O_=A(0,.005,-.04);hp=h.P-HO;E3=hp[h.T];kr_=np.concatenate([E3[:,[0,1]],E3[:,[1,2]],E3[:,[2,0]]]);KF,KW=132,13;fi=np.linspace(0,2*PI,KF,endpoint=False);fe=math.atan2(OCZY[0],float((A(*OCZY)-O_)@e2));ve=float((A(*OCZY)-O_)@nn_)
    odl=np.abs(np.arctan2(np.sin(fi),np.cos(fi)));polw=np.interp(odl,[0,.22,fe,1.15,2.2,PI],[.024,.034,.055,.050,.036,.026]);sr_=np.interp(odl,[0,fe,1.2,PI],[.004,ve,.004,-.006]);VV=np.linspace(-1,1,KW);G_=np.zeros((KW,KF,3));RR=np.zeros((KW,KF));LV=np.linspace(-.085,.085,35);TB_=[]
    for v0 in LV:   # przekrój łba na tej wysokości i jego otoczka
        s0=(kr_[:,0]-O_)@nn_-v0;s1=(kr_[:,1]-O_)@nn_-v0;m_=s0*s1<0;t_=(s0/(s0-s1))[m_][:,None];q_=kr_[m_,0]*(1-t_)+kr_[m_,1]*t_-O_;xy=np.stack([q_[:,0],q_@e2],1);H_=xy[ConvexHull(xy).vertices];r_=[]
        for f in fi:
            d_=np.array([math.sin(f),math.cos(f)]);b_=0.
            for i in range(len(H_)):
                p0,p1=H_[i],H_[(i+1)%len(H_)];M_=np.array([[d_[0],p0[0]-p1[0]],[d_[1],p0[1]-p1[1]]]);D_=np.linalg.det(M_)
                if abs(D_)<1e-12: continue
                t0_=(p0[0]*M_[1,1]-p0[1]*M_[0,1])/D_;u0_=(d_[0]*p0[1]-d_[1]*p0[0])/D_
                if t0_>0 and -1e-9<=u0_<=1+1e-9: b_=max(b_,t0_)
            r_.append(b_)
        TB_.append(r_)
    TB_=np.array(TB_);zw=np.random.default_rng(3);gu=zw.random(8)*6
    for j,v in enumerate(VV):
        for i,f in enumerate(fi):
            hv=sr_[i]+v*polw[i]*(1+.05*math.sin(9*f+2*v));r=float(np.interp(hv,LV,TB_[:,i]))+.0045+.0030*math.sin(5.2*v+2.*f+gu[0])*math.sin(3*f+gu[1])+.0022*math.sin(11*v+7*f*.5+gu[2])-.0025*abs(v)**4;RR[j,i]=r;G_[j,i]=O_+nn_*hv+(A(1,0,0)*math.sin(f)+e2*math.cos(f))*r
    for _ in range(2): G_[:,:]=G_*.6+.2*(np.roll(G_,1,1)+np.roll(G_,-1,1))
    pa=sheet(G_,lambda v_,u:uvc('cloth',u*2.2,v_*.7+.1),Cc('#5c1511',.90),True);cc=pa.C.copy();dl=np.stack([np.linalg.norm(pa.P-A(OCZY[0]*g*1.32,OCZY[1]+.002,OCZY[2]+.052),axis=1) for g in(1,-1)],1).min(1);k=np.clip((.050-dl)/.030,0,1)[:,None];cc[:,:3]*=1-.86*k**.8;cc[:,:3]*=(.62+.55*zw.random((KW,KF)).ravel()[:,None]*.5+.18*np.sin(np.tile(fi,KW)*13+np.repeat(VV,KF)*4)[:,None]);cc[:,3]=np.where(dl<.0215,np.interp(dl,[0,.012,.0215],[.030,.044,.088]),.90);pa.C=np.clip(cc,0,1);zwrot(pa);cen=pa.P.mean(0)
    if np.sum(pa.N*(pa.P-cen))<0: pa.N=-pa.N;pa.T=pa.T[:,::-1];pa.uv=pa.uv[:,::-1]
    print('przepaska: oczy',round(fe,2),round(ve,3),'promień przy oku',RR[KW//2,int(fe/(2*PI)*KF)].round(3));two(xf(pa,None,HO),'head')
    for g,l_,sk in((1,.52,0),(1,.37,1)):   # węzeł na skroni i dwa postrzępione końce
        f=1.95;b0=O_+nn_*(-.004-.010*sk)+(A(1,0,0)*math.sin(f)+e2*math.cos(f))*(float(np.interp(0,LV,TB_[:,int(f/(2*PI)*KF)]))+.012);n=12;pr=np.array([b0+A(.018*math.sin(2.2*k_/11+sk)+.030*min(1,k_/3),-l_*k_/11-.0*k_,-.020*(k_/11)+.022*sk*(k_/11)+.010*math.sin(k_*.9+sk*2)) for k_ in range(n)]);tw=np.array([(math.cos(.6*math.sin(k_*.55+sk*2)+.9),0,math.sin(.6*math.sin(k_*.55+sk*2)+.9)) for k_ in range(n)]);we=np.interp(np.linspace(0,1,n),[0,.12,.5,1],[.010,.020,.027,.022])*(.86+.28*zw.random(n));wl=np.interp(np.linspace(0,1,n),[0,.12,.5,1],[.010,.020,.026,.018])*(.86+.28*zw.random(n));we[-1]*=.25;wl[-1]*=.8
        two(xf(sheet(np.stack([pr-tw*wl[:,None],pr+np.cross(tw,(0,1,0))*.004,pr+tw*we[:,None]],1),lambda v_,u:uvc('cloth',v_*.9,u*.6+.2),Cc('#5c1511',.9),sway=np.linspace(0,1,n)**1.3*1.6),None,HO),'head')
    f=1.95;b0=O_+(A(1,0,0)*math.sin(f)+e2*math.cos(f))*(float(np.interp(0,LV,TB_[:,int(f/(2*PI)*KF)]))+.012);parts.append(w(xf(S().ell((0,0,0),(.017,.022,.020),'#4a100d',sym=False).cap((-.004,.016,-.010),(.006,-.018,.012),.012,.011,'#5c1511',.006,sym=False).mesh((-.04,-.04,-.04),(.04,.04,.04),.0055,130,'cloth',6.,.9),rot((0,0,1),.3),b0+HO),'head'))
    # rogi: karby u nasady, jasny środek, czarny czubek
    H0=[(.085,.120,-.07),(.19,.175,-.10),(.32,.21,-.10),(.44,.29,-.06),(.51,.42,.0),(.51,.56,.06),(.46,.67,.10)];rr=[.054,.051,.045,.038,.029,.018,.004];t0=np.linspace(0,1,7);t=np.linspace(0,1,42)
    from scipy.interpolate import CubicSpline
    P=CubicSpline(t0,np.array(H0))(t);R=np.interp(t,t0,rr)+np.where(t<.62,.0034*np.maximum(0,np.sin(t*92))**2*(1-t),0)
    for g in(1,-1):
        c=lambda p,k=None:None
        ko=42 if g>0 else 31;Pk=(P*[g,1,1])[:ko].copy();Rk=R[:ko].copy()
        if g<0: Rk[-1]*=.30;Rk[-2]*=.84;Pk[-1]+=A(.010,.012,-.006)   # ułamany czubek
        o=tube(Pk,Rk,14,'wood',Cc('#ffffff',.42));z=np.repeat(t[:ko],14);A0,A1,A2=np.array(hexc('#1b140f')),np.array(hexc('#4d4031')),np.array(hexc('#0b0806'));k=np.clip((z-.12)/.38,0,1)[:,None];k2=np.clip((z-.62)/.25,0,1)[:,None];col_=(A0*(1-k)+A1*k)*(1-k2)+A2*k2;col_*=(1-.35*np.maximum(0,-np.sin(z*92))*(z<.6))[:,None];o.C=np.concatenate([col_,np.full((len(z),1),.42)],1);parts.append(w(xf(o,None,HO),'head'))
        parts.append(w(xf(tube([(g*(.115+.028*math.cos(a)),.137+.052*math.sin(a),-.078+.040*math.cos(a+1.2)) for a in np.linspace(0,2*PI,15)],.0085,6,'cloth',Cc('#4c3f28',.9)),None,HO),'head'))
        # uszy ze skóry
        E=np.array([[(g*(.128+.030*u+ (0 if k_==1 else 0)),.060-.010*u*u+(k_-1)*.040*math.sin(PI*min(1,.18+u*.80)),-.075-.022*u+(.018 if k_==1 else 0)*(1-u)) for k_ in range(3)] for u in np.linspace(0,5,8)/1.6]);two(xf(sheet(E,lambda v_,u:uvc('fur',u*.10,v_),Cc('#17100c',.9)),None,HO),'head')
        for i,cl in enumerate(('#43130f','#4f483b','#17221c','#3f3219','#2f0e0c')):   # wstążki: wypłowiałe, postrzępione, nierównej długości
            if g<0 and i>3: continue
            b0=HO+A(g*(.27+.050*i),.200+.032*i,-.095);n=12;l=(.095,.060,.083,.047,.072)[i]*(1. if g>0 else .84);pr=np.array([b0+A(g*(.010*k_+.012*math.sin(k_*1.1+i)),-l*k_-.0022*k_*k_,-.020*k_+.012*math.sin(k_*1.3+i*2)) for k_ in range(n)]);tw=np.array([(math.cos(.5*math.sin(k_*.9+i)),0,math.sin(.5*math.sin(k_*.9+i))) for k_ in range(n)]);we=.0135*(.55+.65*q.random(n));we[0]=.012;we[-2:]*=[.55,.15];wl=.0135*(.55+.65*q.random(n));wl[0]=.012;wl[-2:]*=[.5,.1]
            two(sheet(np.stack([pr-tw*wl[:,None],pr+tw*we[:,None]],1),lambda v_,u:uvc('cloth',u*.1,v_),Cc(cl,.85),sway=np.linspace(0,1,n)),'head')
        for i in range(13):   # mokre kudły spod rogów, przyklejone do skroni
            o_=HO+A(g*(.075+.050*q.random()),.112+.030*q.random(),-.120+.110*i/12);lock(o_,A(g,.25,.1),A(g*1.2,.10,.25-.5*q.random()),.26+.30*q.random(),.0075+.004*q.random(),('#17110d','#221913','#2e241c','#3c342b')[i%4],'head',n=7,grav=.62,cur_=.09,pro=(1.,.9,.7,.42,.04))
    for i in range(9):   # rzadkie strąki przewieszone przez czoło
        x=(i-4)*.020+q.normal()*.004;lock(HO+A(x,.150-.4*abs(x),-.030),A(x*3,.8,.6),A(x*5,.36,1.),.30+.13*q.random(),.0058,('#17110d','#261c15','#322821')[i%3],'head',n=8,grav=.24+.10*q.random(),cur_=.06,pro=(1.,.9,.7,.42,.04),sway=2.4)
    # tułów: garb, pusta pierś
    core=S().ell((0,1.62,.0),(.245,.29,.285),'#0a0705').ell((0,1.60,-.20),(.265,.30,.30),'#0a0705',.12).ell((0,1.34,-.32),(.25,.27,.27),'#0a0705',.12).cap((0,1.74,.20),(0,1.93,.56),.150,.118,'#0a0705',.06).mesh((-.36,1.0,-.68),(.36,2.12,.75),.022,460,'fur',2.,.95);parts.append(w(core,'body','head',np.clip((core.P[:,2]-.30)/.30,0,1)))
    def zeb(P,r,c='#867454',n=7,ro=.62): return w(tube(P,r,n,'wood',Cc(c,ro)),'body')
    for i in range(7):   # żebra: gięte obręcze, kilka pękniętych
        y0=1.735-.083*i;rx=.292-.004*i-.0032*i*i;rz=.372-.010*i-.0045*i*i
        for g in(1,-1):
            a0=.17+.05*q.random();a1=2.35
            if (g,i) in((1,2),(-1,4)): a0=.92+.15*q.random()
            an=np.linspace(a0,a1,13);P_=np.array([(g*rx*math.sin(x)+q.normal()*.002,y0-.135*math.cos(x)-.012*math.sin(3*x+i),.045+rz*math.cos(x)) for x in an]);r_=np.interp(np.linspace(0,1,13),[0,.12,.5,1],[.0085 if a0<.5 else .0035,.0145,.0150,.0120])*(.93+.14*q.random(13));parts.append(zeb(P_,r_,('#8a7858','#76654a','#978566')[i%3]))
    mo=np.array([(q.normal()*.004,1.640-.074*i,.424-.0035*i*i-.004*i) for i in range(8)]);parts.append(zeb(mo,[.0165,.0205,.0170,.0200,.0165,.0190,.0150,.0070],'#7a694c'))
    for i in range(6):   # wiązania na mostku
        c_=mo[i+1];parts.append(w(tube([c_+A(.026*math.cos(x),.006*math.sin(2*x),.024*math.sin(x)) for x in np.linspace(0,2*PI,11)],.0052,5,'cloth',Cc('#2c2015',.9)),'body'))
    for i in range(24):   # słoma sterczy spomiędzy żeber
        an=(q.random()*2-1)*1.15;y=1.28+.42*q.random();d=A(math.sin(an),-.10,math.cos(an));lock(A(.20*math.sin(an),y,.04+.27*math.cos(an)),d,d+q.normal(size=3)*.35,.13+.17*q.random(),.0060,ST[i%4],'body',n=4,grav=.20,cur_=.10,fold=.5)
    PAL=['#241a14','#2f231b','#1a1310','#372a21','#281f1a','#1f1814'];LG=['#5b5247','#494138','#6a6054'];sp=lambda t:(A(0,1.36,-.60)*(1-t)**2+2*t*(1-t)*A(0,2.02,-.18)+t*t*A(0,1.90,.52));rad=lambda t:.27+.10*math.sin(PI*min(1,t*1.1))-.13*t**3
    PR=(1.,.92,.72,.44,.04)
    for i in range(150):   # spód: szerokie, prawie czarne kudły, żeby nie było prześwitów
        t=((i+.5)/150)**.85;an=((i*.618034)%1*2-1)*2.0;c=sp(t);r=rad(t)*.97;d=A(math.sin(an),math.cos(an),0);o=c+d*r*A(1.02,.92,1);side=abs(an)>1.;L_=min((.40+.40*q.random())*(1.12-.42*t)*(1.12 if side else .9),o[1]-.30);lock(o,d,A(d[0]*.70,.22,(q.random()-.5)*.5-.14),L_,.044+.026*q.random(),PAL[(2,4,5)[i%3]],'body','head',float(np.clip((t-.72)/.28,0,1)*.9),n=5)
    for i in range(170):   # wierzch: pozlepiane strąki po dwa, trzy
        t=q.random()**.85;an=(q.random()*2-1)*2.12;c=sp(t);r=rad(t);side=abs(an)>1.;fl=q.random()<.16;c_=LG[int(q.integers(3))] if fl else PAL[int(q.integers(6))];v0=A(math.sin(an)*.80,.34,(q.random()-.5)*.6-.12);L0=(.44+.62*q.random())*(1.14-.42*t)*(1.18 if side else .92);b_=float(np.clip((t-.72)/.28,0,1)*.9)
        for k in range(3 if i%2 else 2):
            a2=an+q.normal()*.070;d=A(math.sin(a2),math.cos(a2),0);o=c+d*r*A(1.03,.94,1)+A(0,0,q.normal()*.020);lock(o,d,v0+q.normal(size=3)*.10,min(L0*(.72+.42*q.random()),o[1]-.10),.0085+.0050*q.random(),c_,'body','head',b_,n=7,grav=.56,cur_=.085,th=.02,pro=PR,sway=1.6)
    for i in range(20):   # grzebień sztywnej szczeciny na garbie
        t=.30+.60*i/19;d=A(q.normal()*.16,1,0);lock(sp(t)+d*rad(t)*A(1,.93,1),A(0,.4,1),d+A(q.normal()*.18,.5,-.55),.16+.13*q.random(),.0080,PAL[i%6],'body','head',float(np.clip((t-.72)/.28,0,1)*.9),n=5,grav=.10,cur_=.05,th=.02,pro=(1.,.8,.5,.25,.03),sway=2.4)
    for i in range(15):   # strzępy płótna, którym kiedyś był przykryty
        t=.06+.74*i/14;g=1 if i%2 else -1;an=g*(1.05+.65*q.random());d=A(math.sin(an),math.cos(an),0);o=sp(t)+d*rad(t)*1.04;n=9;L_=min(.62+.55*q.random(),o[1]-.05);p0=[];v=nz(d+A(0,.1,q.normal()*.2));x=o.copy()
        for k in range(n): p0.append(x.copy());v=nz(v+A(0,-.85,0)+q.normal(size=3)*.09);x=x+v*L_/(n-1)
        p0=np.array(p0);sd=nz(np.cross(np.gradient(p0,axis=0),d));wa=(.020+.022*q.random())*np.interp(np.linspace(0,1,n),[0,.3,1],[.8,1,.55]);l1=wa*(.45+.75*q.random(n));l2=wa*(.45+.75*q.random(n));l1[-1]*=.2;l2[-1]*=.5;two(sheet(np.stack([p0-sd*l1[:,None],p0+d*.006,p0+sd*l2[:,None]],1),lambda v_,u:uvc('cloth',u*.2,v_),Cc(('#4d4639','#3b352c','#575040')[i%3],.95),sway=np.linspace(0,1,n)**1.2),'body')
    for i in range(26):   # słoma wyłazi ze szwów kożucha
        t=.10+.85*q.random();an=(q.random()*2-1)*1.9;d=A(math.sin(an),math.cos(an),0);o=sp(t)+d*rad(t)*A(1.0,.9,1)
        for k in range(3): lock(o+q.normal(size=3)*.012,d,d*.9+q.normal(size=3)*.45,.16+.16*q.random(),.0075,ST[int(q.integers(4))],'body','head',float(np.clip((t-.72)/.28,0,1)*.9),n=4,grav=.16,cur_=.06,fold=.5)
    for i in range(46):   # kryza ze słomy i futra pod łbem
        an=(i/46)*2*PI;d=A(math.sin(an),math.cos(an),-.15);o=A(0,1.895,.455)+d*A(.135,.150,1)*A(1,1,.2);st=i%3==0;lock(o,d,d*.8+A(0,0,-.62),.17+.13*q.random(),.030 if not st else .010,ST[int(q.integers(4))] if st else LG[int(q.integers(3))] if i%3==1 else PAL[int(q.integers(6))],'neck','head',.6,n=5,grav=.30)
    ch=[A(.235*math.sin(a),1.80-.155*math.cos(a),.345+.155*math.cos(a)) for a in np.linspace(-1.9,1.9,23)];parts.append(w(tube(ch,.0125,6,'cloth',Cc('#1c110b',.7)),'neck'))
    for i in range(9):   # mosiężne dzwonki
        a=(i/8-.5)*2.9;p=A(.250*math.sin(a),1.765-.155*math.cos(a),.360+.165*math.cos(a));z=[(.0,.036),(.013,.034),(.026,.022),(.033,.006),(.036,-.012),(.043,-.030),(.040,-.032),(.0,-.014)] if i%2==0 else [(0,.033),(.018,.027),(.031,.008),(.032,-.008),(.019,-.027),(0,-.033)];parts.append(w(xf(lathe(z,14,('plain',1.),Cc('#4e3d20',.36)),rot((0,0,1),a*.25)@rot((1,0,0),.18),p),'neck'))
    # ręce: rękawy z kożucha, skórzane rękawice wypchane słomą, kostury; nogi: snopki na drewnianych kopytach
    AL=A(.24,1.62,.22);EL=A(.36,1.12,.30);HL=A(.30,.98,.56);TL=A(.17,1.18,-.32);KL=A(.24,.66,-.12);NL=A(.20,.30,-.42);GL='#4a3b2c'
    for g,(a,f,t_,s) in((1,('al','fl','tl','sl')),(-1,('ar','fr','tr','sr'))):
        m=A(g,1,1);parts.append(w(limb([AL*m,(AL+EL)/2*m,EL*m],[.100,.092,.080],12,'fur','#1d1511',wob=.1,sd=1),a));CF=(EL*.42+HL*.58)*m;parts.append(w(limb([EL*m,CF],[.080,.070],12,'fur','#1d1511',wob=.08,sd=2),f));fd=nz((HL-EL)*m)
        for i in range(13):   # mankiet z futra i słoma
            an=i/13*2*PI;u=nz(np.cross(fd,(0,1,0)));v=np.cross(fd,u);d=u*math.cos(an)+v*math.sin(an);lock(CF+d*.050,d,d*.9+fd*.55,.085+.03*q.random(),.026,LG[i%3],f,n=4,grav=.12,sway=2.)
            if i%2==0: lock(CF+d*.040+fd*.02,d,d*.45+fd*1.,.10+.06*q.random(),.006,ST[i%4],f,n=4,grav=.10,fold=.5)
        for i in range(12): an=i/12*2*PI;d=A(math.cos(an),0,math.sin(an));o=(AL*.45+EL*.55)*m+d*.075;lock(o,d,d*.6+A(0,-.4,0),.24+.16*q.random(),.034,PAL[i%6],a,n=5,grav=.5)
        hd=S().ell((-.004,0,-.022),(.036,.050,.021),GL,sym=False).cap((-.006,-.012,-.024),(0,-.03,-.100),.023,.021,GL,.018,sym=False).cap((.014,.012,-.030),(.010,-.01,-.100),.010,.012,GL,.010,sym=False)
        for i in range(4):   # sękate palce owinięte wokół kostura, końce jak pazury
            y=.040-.027*i;m_=.004*(i in(1,2));e=(.0,.010,.006,-.004)[i];hd.cur([(-.026,y,-.016),(-.046,y+.003,.006),(-.050,y-.002,.034+m_),(-.030,y-.006,.058+m_),(-.002,y-.010,.066+m_),(.026,y-.018,.054),(.046+e,y-.034,.034),(.052+e,y-.056,.020)],[.0120,.0092,.0118,.0082,.0104,.0072,.0052,.0012],GL,.005,sym=False).cap((.026,y-.018,.054),(.053+e,y-.058,.019),.0060,.0010,'#0e0a08',.004,op=0,sym=False)
        hd.cur([(.024,.034,-.020),(.050,.042,.000),(.054,.040,.030),(.034,.044,.056),(.004,.050,.064)],[.0125,.0090,.0108,.0068,.0012],GL,.006,sym=False);hm=hd.mesh((-.080,-.125,-.135),(.080,.080,.090),.0050,640,'wood',7.,.66)
        if g<0: hm=Part(hm.P*[-1,1,1],hm.N*[-1,1,1],hm.T[:,::-1],hm.uv[:,::-1],hm.C)
        yw=math.atan2(fd[0],fd[2]);parts.append(w(xf(hm,rot((0,1,0),yw)@rot((1,0,0),.18),HL*m+A(0,0,-.018)),f))
        kz=np.random.default_rng(7+g);kp=np.array([HL*m+A(0,.40,-.045)+A(0,-.115,.0)*i+A(0,0,.013)*i+A(g*.004*i,0,0)+kz.normal(size=3)*A(.010,0,.010)*(i not in(3,4)) for i in range(13)]);kp=kp[kp[:,1]>-.005];kp[-1,1]=0;parts.append(w(tube(kp,[.0205+.0045*kz.random()+(.010 if i==0 else 0) for i in range(len(kp))],9,'wood',Cc('#3b2d20',.80)),f));parts.append(w(tube([HL*m+A(0,.41,-.045),HL*m+A(g*.055,.475,-.030),HL*m+A(g*.040,.55,-.070)],[.021,.017,.006],7,'wood',Cc('#3b2d20',.80)),f))
        for i,cl in enumerate(('#43130f','#4f483b')): b0=HL*m+A(0,.345-.02*i,-.045);parts.append(w(tube([b0+A(.027*math.cos(x),.004*math.sin(3*x),.027*math.sin(x)) for x in np.linspace(0,2*PI,11)],.007,5,'plain',Cc(cl,.6)),f));pr=np.array([b0+A(g*(.028+.004*k_),-.045*k_,.018+.006*math.sin(k_+i*2)) for k_ in range(6)]);two(sheet(np.stack([pr-A(.010,0,0),pr+A(.010,0,0)],1),lambda v_,u:uvc('plain',u,v_),Cc(cl,.55),sway=np.linspace(0,1,6)*.7),f)
        TK=(TL*.5+KL*.5+A(.01,0,-.02));parts.append(w(limb([TL*m,TK*m,KL*m],[.150,.138,.104],14,'fur',ST[1],wob=.10,sd=3),t_));AN=A(.212,.115,-.285);parts.append(w(limb([KL*m,(KL*.55+NL*.45)*m,NL*m,AN*m],[.102,.074,.056,.060],14,'fur',ST[0],wob=.12,sd=4),s))
        def ring_(c,ax,r,b,k=2):   # sznur
            u=nz(np.cross(ax,(1,0,.2)));v=np.cross(ax,u)
            for i in range(k): parts.append(w(tube([c+ax*.017*i+r*(u*math.cos(x)+v*math.sin(x)) for x in np.linspace(0,2*PI,15)],.0095,5,'cloth',Cc('#2a1d13',.9)),b))
        def snop(c,ax,r,b,n,L_,dn=1.):   # rozczapierzone końce słomy
            u=nz(np.cross(ax,(1,0,.2)));v=np.cross(ax,u)
            for i in range(n): x=i/n*2*PI+q.random()*.2;d=u*math.cos(x)+v*math.sin(x);lock(c+d*r,d,d*(.55+.5*q.random())+ax*dn,L_*(.7+.6*q.random()),.0115,ST[int(q.integers(4))],b,n=4,grav=.06,cur_=.07,fold=.5,sway=2.5)
        dT=nz((KL-TL)*m);dS=nz((NL-KL)*m);dN=nz((AN-NL)*m);ring_((TL*.42+KL*.58)*m,dT,.128,t_);snop((TL*.40+KL*.60)*m,dT,.112,t_,22,.17);ring_((KL*.52+NL*.48)*m,dS,.077,s);snop((KL*.50+NL*.50)*m,dS,.066,s,18,.14);ring_((NL*.35+AN*.65)*m,dN,.064,s);snop((NL*.30+AN*.70)*m,dN,.050,s,18,.085);snop((KL*.9+NL*.1)*m,-dS,.09,s,14,.11)
        for i in range(16): an=i/16*2*PI;d=A(math.cos(an),0,math.sin(an));lock((TL*.86+KL*.14)*m+d*.135,d,d*.5+A(0,-.5,0),.30+.22*q.random(),.040,PAL[i%6] if i%5 else LG[i%3],t_,n=5,grav=.5)
        hf=S().cap((0,.090,-.012),(0,.014,.034),.046,.068,'#1c1511',.012).ell((0,.0,.100),(.0085,.12,.070),'#0a0604',.006,op=-1).ell((0,-.06,.02),(.2,.06,.2),'#1c1511',.002,op=-1).cap((-.08,.070,.0),(.08,.070,.0),.012,.012,'#4c3f28',.004,op=0).mesh((-.09,-.02,-.09),(.09,.15,.13),.0070,300,'wood',5.,.5);parts.append(w(xf(hf,None,A(g*.21,0,-.26)),s))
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
