# Goście balu: użycie cast.py [nazwy...]
from ppl import *
from maski import *
import sys
_B={}
def body(k):
    if k not in _B: _B[k]={'f':lambda:Body('female',{'young':1.},H=1.70),'fo':lambda:Body('female',{'old':.7,'young':.3},'max','min',H=1.66),'ft':lambda:Body('female',{'young':1.},'min',H=1.80),'m':lambda:Body('male',{'young':1.},H=1.83),'mt':lambda:Body('male',{'young':.5,'old':.5},'min','min',H=1.96),'mb':lambda:Body('male',{'young':.6,'old':.4},'max','max',H=1.90),'c':lambda:Body('female',{'child':1.},H=1.22),'h':lambda:Body('female',{'child':1.},'min',H=1.30)}[k]()
    return _B[k]
LW='LowerBack Spine'.split();TOR=LW+['Spine1','LeftShoulder','RightShoulder'];ARM=['LeftArm','LeftForeArm','RightArm','RightForeArm'];LEG=['Hips','LHipJoint','RHipJoint','LeftUpLeg','RightUpLeg','LeftLeg','RightLeg'];FT=['LeftFoot','RightFoot','LeftToeBase','RightToeBase'];HND=SIDE(1)+SIDE(-1);DT=[BI[b] for b in BN if 'Arm' in b]
Cc=lambda h,r=.6:(*hexc(h),r)
def jy(B,k): return B.j['joint-'+k][1]
def levels(B): s=B.H/1.68;return dict(w=jy(B,'spine-2')-.015*s,n=jy(B,'neck'),sh=jy(B,'l-shoulder'),hip=jy(B,'pelvis'),s=s,zc=B.j['joint-spine-2'][2]+.05*s)
SKN='#cbb09a'
def gloves(B,c='#efe6d2',n=460,arm=True,r=.75,off=.003,sm=2):
    # rękawiczka wchodzi pod rękaw albo za łokieć; długa ma rąbek
    o=[];LG=[BI[b] for b in LEG]
    for s in(1,-1):
        b=SIDE(s)+[('Left' if s>0 else 'Right')+'ForeArm']+([('Left' if s>0 else 'Right')+'Arm'] if arm else []);cd=(lambda V:(np.abs(V[:,0])>.10)&~np.isin(DOM,LG)&(ramie(B,V,'elbow')>-.085*B.H/1.68)) if arm else (lambda V:(np.abs(V[:,0])>.10)&~np.isin(DOM,LG)&(ramie(B,V)>-.050));o.append(shell(B,b,off,n//2,tri_uv('plain',4),Cc(c,r),sm,cond=cd,grow=3 if arm else 2))
        if arm and off>=0: o+=hem(B,b,off,.0052,Cc(c,r),cond=cd,grow=3,sm=sm,sel=lambda m,q:len(q)>7 and np.linalg.norm(q-m,axis=1).mean()>.022)
    return o
def decol(B,c,n=420,top=None,sk=SKN):
    L=levels(B);y0=L['w']+.10*L['s'];return [shell(B,['Spine1','Spine','LeftShoulder','RightShoulder','Neck','Neck1','LeftArm','RightArm'],0.,n,tri_uv('skin',3),Cc(sk,.55),1,cond=lambda V:(V[:,1]>y0)|(np.abs(V[:,0])>.19*L['s'])&(ramie(B,V,'elbow')<-.040),grow=1)]
def face(B,n=520,sk=SKN,lip=None,lo=None):
    def uv(p,N,t):
        q=(p[t]-B.E)/B.sc;a=np.arctan2(q[...,0],q[...,2]+.070);a=np.where((a.max(1)-a.min(1)>PI)[:,None]&(a<0),a+2*PI,a);x,y,w,h=MC['face'];return ppl_cel(x,y,w,h,.5+a/3.8,(.12-q[...,1])/.30)
    return [shell(B,['Head','Neck1'],0.,n,uv,(1,1,1,.55),1,cond=None if lo is None else (lambda V:V[:,1]<B.E[1]+lo))]
def bodice(B,c,n=560,top=.215,r=.45,cor=.86,cell_=('bodF','bodB'),lace='#efe8da'):
    L=levels(B);s=L['s'];w=L['w'];yt=w+top*s
    def shp(P):
        k=1-(1-cor)*np.exp(-((P[:,1]-w)/(.085*s))**2);Q=P.copy();Q[:,0]*=k;Q[:,2]=(P[:,2]-L['zc'])*k+L['zc'];return Q
    cd=lambda V:(V[:,1]>w-.07*s)&(V[:,1]<yt+.018*s*np.cos(V[:,0]/s*16)-.03*s*(V[:,2]<L['zc']))
    return [shell(B,TOR+['Hips'],.014,n,fb_uv(*cell_,-.19*s,.19*s,w-.07*s,yt+.02*s),Cc(c,r),22,cond=cd,shape=shp)]+hem(B,TOR+['Hips'],.017,.0085,Cc(lace,.8),cond=cd,sel=lambda m,q:m[1]>w+.10*s,sm=22,shape=shp,wob=.0032,n=90,k=6)
def puffs(B,c,r=.40,k=1.):
    o=[]
    for s in(1,-1):
        i=BI['LeftArm' if s>0 else 'RightArm'];a,b=B.h[i],B.t[i];S_=S().ell((0,0,0),(.075*k,.07*k,.07*k),c,sym=False);p=S_.mesh((-.1,-.1,-.1),(.1,.1,.1),.007,110,'cloth',5.,r);xf(p,None,a+(b-a)*.22);o.append(rigid(B,p,'LeftArm' if s>0 else 'RightArm'))
    return o
def skirt(B,strip,c,R=.62,pw=.6,fold=.07,k=9,train=.0,r=.45,n=78,m=13,rep=2.,seed=0,hem=0.,wst=None,flat=.92,own=None,cut=None):
    L=levels(B);s=L['s'];y0=wst or L['w']-.045*s;q=np.random.default_rng(seed);ph=q.random(4)*6.28;th=np.linspace(0,2*PI,n*3,endpoint=False);T=np.linspace(0,1,m)**1.15;zc=L['zc']-.004;P=np.zeros((m,n*3,3))
    for i,t in enumerate(T):
        e=t**pw;f=1+fold*min(1,t*1.8)*(np.cos(k*th+ph[0])+.45*np.cos((k*2-1)*th+ph[1])+.3*np.cos((k-4)*th+ph[2]));rx=(.118*s*(1-e)+R*e)*f;rz=(.092*s*(1-e)+R*flat*e)*f;bk=np.maximum(0,-np.sin(th)*-1)*0+np.maximum(0,np.sin(th));P[i]=np.stack([rx*np.cos(th),np.full_like(th,y0*(1-t)+hem*t+.004),zc-rz*np.sin(th)-train*t*t*bk**1.5],1)
    F=sheet(P,lambda v,u:uvc(strip,u*rep,v),Cc(c,r) if own is None else own,True,sway=T**1.5);N=F.N.reshape(m,n*3,3)[:,::3].reshape(-1,3);G=sheet(P[:,::3],lambda v,u:uvc(strip,u*rep,v),Cc(c,r),True,sway=T**1.5);sg=np.sign(np.sum(N*G.N))or 1;G.N=N*sg
    if np.sum(G.N[:, [0,2]]*(G.P[:,[0,2]]-[0,zc]))<0: G.N=-G.N;G.T=G.T[:,::-1];G.uv=G.uv[:,::-1]
    return [rigid(B,G,'Hips')]
def cloak(B,strip,c,R=.55,open_=.55,r=.8,fold=.06,k=7,m=13,n=60,rep=1.5,coll=.0,y1=.02,seed=0,sh=1.,cin=None,wide=1.):
    L=levels(B);s=L['s'];q=np.random.default_rng(seed);ph=q.random(3)*6.28;a=np.linspace(-PI/2+open_,1.5*PI-open_,n*2);rows=[];ys=[];nk=L['n'];hs=L['sh'];zc=B.h[BI['Spine1']][2]-.012
    pr=[(.070,.066,nk+.03*s,0),(.105,.085,nk-.005*s,0),(.185*sh,.115,hs+.045*s,0),(.245*sh,.15,hs-.05*s,.2)]
    if coll: pr=[(.12,.13,nk+(.03+coll)*s,0),(.075,.07,nk+.035*s,0)]+pr[1:]
    for x,z_,y,f in pr: rows.append(((x*s,z_*s),y,f))
    for t in np.linspace(0,1,m-3)[1:]: rows.append((((.245*sh*s)*(1-t)+R*t*wide,(.15*s)*(1-t)+R*t),(hs-.05*s)*(1-t)+y1*t,.2+.8*t))
    P=[]
    for (rx,rz),y,f in rows: g=1+fold*f*(np.cos(k*a+ph[0])+.5*np.cos((k*2+1)*a+ph[1]));P.append(np.stack([rx*g*np.cos(a),np.full_like(a,y),zc-rz*g*np.sin(a)],1))
    P=np.array(P);v=np.linspace(0,1,len(P));sw=np.clip((hs-P[...,1])/hs,0,1)**1.5;H=sheet(P,lambda v,u:uvc(strip,u*rep,v),Cc(c,r),sway=sw);G=sheet(P[:,::2],lambda v,u:uvc(strip,u*rep,v),Cc(c,r),sway=sw[:,::2]);G.N=H.N.reshape(len(P),-1,3)[:,::2].reshape(-1,3)*(np.sign(np.sum(H.N.reshape(len(P),-1,3)[:,::2].reshape(-1,3)*G.N)))
    if np.sum(G.N*(G.P-[0,0,zc])*[1,0,1])<0: G.N=-G.N;G.T=G.T[:,::-1];G.uv=G.uv[:,::-1]
    w=np.zeros((len(G.P),len(BN)));f=np.clip((G.P[:,1]-L['hip'])/(hs-L['hip']),0,1);w[:,BI['Spine1']]=f;w[:,BI['Hips']]=1-f;G.W=w;I=ds(G);I.C=I.C*[.55,.55,.55,1];return [G,I]
def coat(B,c,n=1000,front=('coatF','coatB'),r=.7,off=.016,slv='cloth',low=.13,sm=12,sc=None,fat=0.,ml=-.012,cuff=0.,shape=None):
    L=levels(B);s=L['s'];y0=L['w']-low*s;yt=L['n']+.012*s
    def uv(p,N,t):
        a=fb_uv(*front,-.27*s,.27*s,y0,yt)(p,N,t);b=tri_uv(slv,2.2)(p,N,t);d=cKDTree(B.V).query(p)[1];m=np.isin(DOM[d],DT)[t].sum(1)>=2;a[m]=b[m];return a
    o=lambda P,N:off*(1-cuff*np.exp(-((ramie(B,P)-ml)/.032)**2))+fat*np.exp(-((P[:,1]-L['w']-.02)/(.15*s))**2)*(N[:,2]>-.2);col=(lambda p,N:np.where(np.isin(DOM[cKDTree(B.V).query(p)[1]],DT)[:,None],Cc(sc,r),Cc(c,r))) if sc else Cc(c,r)
    return [shell(B,TOR+ARM+['Hips'],o,n,uv,col,sm,cond=lambda V:(V[:,1]>y0)&(V[:,1]<yt)&(ramie(B,V)<ml),grow=2,shape=shape)]
def plask(B,off=.016):
    """prosty przód: tkanina wisi płasko na klatce"""
    L=levels(B);s=L['s'];fz=B.V[(np.abs(B.V[:,0])<.012)&(B.V[:,2]>L['zc'])&np.isin(DOM,[BI[b] for b in TOR])];fz=fz[np.argsort(fz[:,1])];sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
    def f(P):
        Q=P.copy();y=P[:,1];x=np.abs(P[:,0]);z0=np.interp(y,fz[:,1],fz[:,2])-L['zc']+off;pr=L['zc']+z0*np.sqrt(np.clip(1-(x/(.185*s))**2,.04,1));w=(P[:,2]>L['zc'])*sm(.150*s,.105*s,x)*sm(L['w']-.09*s,L['w']+.02*s,y)*sm(L['sh']+.035*s,L['sh']-.03*s,y);Q[:,2]=P[:,2]*(1-w)+pr*w;return Q
    return f
def trousers(B,c='#1d1c22',n=460,off=.013,strip='cloth',sm=10,wide=.020): L=levels(B);return [shell(B,LEG+LW+['LeftFoot','RightFoot'],lambda P,N:off+wide*np.clip((L['w']-.12*L['s']-P[:,1])/(L['w']*.8),0,1)**.7,n,tri_uv(strip,2.),Cc(c,.8),sm,cond=lambda V:(V[:,1]<L['w']+.02)&(V[:,1]>.058*L['s'])&~((V[:,2]>B.j['joint-l-ankle'][2]+.075*L['s'])&(V[:,1]<.2)))]
def shoes(B,c='#0c0b0c',n=300,r=.28,boot=0.,trim=None,sole='#050505'):
    # but z brył: nosek, śródstopie, zapiętek, podeszwa z obcasem; boot = wysokość cholewki
    o=[]
    for s,nm in((1,'Left'),(-1,'Right')):
        a=B.h[BI[nm+'Foot']];m=np.isin(DOM,[BI[nm+'Foot'],BI[nm+'ToeBase']])&(B.V[:,0]*s>0);V=B.V[m];d=B.t[BI[nm+'ToeBase']]-a if hasattr(B,'t') else B.h[BI[nm+'ToeBase']]-a;d=nz(d*[1,0,1]);yy=np.array([0,1.,0]);x=np.cross(yy,d);R=np.stack([x,yy,d],1);q=(V-a*[1,0,1])@R;lo=q[q[:,1]<.07*B.H/1.8];z0,z1=lo[:,2].min(),lo[:,2].max();w=(lo[:,0].max()-lo[:,0].min())/2;xc=(lo[:,0].max()+lo[:,0].min())/2;ay=a[1];b=.010 if boot else .003;w=w+b;z0-=b;z1+=b*1.2;l=z1-z0;h=.10*l+.02
        S_=S().ell((xc,h*.72,z1-.20*l),(w*.86,h*.78,.21*l),c,sym=False).ell((xc,h*.80,z1-.36*l),(w*.98,h*.98,.26*l),c,.03,sym=False).cap((xc*.6,h*.95,z1-.42*l),(0,ay*.98,.0),w*.66,w*.62,c,.035,sym=False).ell((xc*.3,ay*.52,z0+.17*l),(w*.74,ay*.62,.18*l),c,.03,sym=False)
        if boot: S_.cap((0,ay*.9,0),(0,boot,-.006),w*.74,w*.82,c,.02,sym=False)
        else: S_.cap((0,ay*.8,-.004),(0,ay*1.18,-.006),w*.60,w*.56,c,.02,sym=False)
        S_.box((xc,-.10,z0+l/2),(.3,.10,.4),.0,sole,.003,op=-1,sym=False).ell((xc*.9,.004,z1-.30*l),(w*1.02,.011,.31*l),sole,.003,sym=False).box((xc*.3,.010,z0+.14*l),(w*.70,.012,.125*l),.008,sole,.003,sym=False).box((xc,-.10,z0+l/2),(.3,.10,.4),.0,sole,.002,op=-1,sym=False)
        if trim: S_.ell((0,boot,-.006),(w*1.06,.024,w*1.06),trim,.006,sym=False)
        g=S_.mesh((-w*2.2,-.01,z0-.03),(w*2.2,max(boot,ay*1.2)+.06,z1+.03),.0055 if B.H<1.5 else .0068,n//2,'plain',4.,r);o.append(rigid(B,xf(g,R,a*[1,0,1]),nm+'Foot'))
    return o
def tails(B,c,r=.7,l=.52,rows=9):
    L=levels(B);s=L['s'];o=[]
    for g in(1,-1):
        P=[]
        for i in range(rows): t=i/(rows-1);w=.125*(1-.45*t)*s;y=L['w']-.02-l*s*t;z=L['zc']-(.115+.02*math.sin(t*2.6)+.03*t)*s;P.append([(g*(.004+w*u),y,z-.012*math.sin(u*PI)+.028*u*u) for u in np.linspace(0,1,7)])
        p=sheet(np.array(P),lambda v,u:uvc('cloth',u*.3,v),Cc(c,r),sway=np.linspace(0,1,rows));p=p if p.N[:,2].mean()<0 else ds(p);o+=[rigid(B,p,'Hips'),rigid(B,ds(p),'Hips')]
    return o
def collar(B,c='#f2ede0',bow='#f6f2e8',h=.045,brooch=None):
    L=levels(B);s=L['s'];n=B.h[BI['Neck']];q=lathe([(.063,0),(.0625,h*.5),(.060,h),(.057,h),(.056,h*.5)],24,C=Cc(c,.7),sx=s,sz=1.02*s);xf(q,rot((1,0,0),.36),n+A(0,.012,.012)*s);o=[rigid(B,q,'Neck')]
    if bow: b=S().ell((.030,0,0),(.030,.017,.010),bow,.004).ell((0,0,.004),(.010,.012,.010),bow,.003).mesh((-.07,-.03,-.02),(.07,.03,.02),.003,90,rough=.5);xf(b,rot((1,0,0),-.2),n+A(0,.018,.075)*s,s);o.append(rigid(B,b,'Neck'))
    return o
def cuffs(B,c='#f2ede0',r=.036,l=.035):
    o=[]
    for g in('Left','Right'):
        i=BI[g+'Hand'];d=nz(B.t[BI[g+'ForeArm']]-B.h[BI[g+'ForeArm']]);a=B.h[i]-d*.050;o.append(rigid(B,tube([a,a+d*l*.5,a+d*l],[r*.98,r*1.03,r*1.02],16,C=Cc(c,.7)),g+'ForeArm'))
    return o
def hair(B,c,style='updo',n=330):
    k=B.sc;h=S().ell((0,.040,-.062),(.090,.095,.105),c,.01)
    if style=='updo': h.ell((0,.115,-.105),(.052,.050,.050),c,.02).ell((.055,.02,-.10),(.045,.055,.06),c,.03).ell((0,.02,-.135),(.055,.05,.04),c,.03);[h.ell((.082,-.045-.03*i,-.02),(.010,.017,.010),c,.004) for i in range(3)]
    if style=='short': h.ell((.074,-.01,-.03),(.014,.04,.022),c,.01)
    if style=='wig': [h.ell((.088,-.012-.034*i,-.03),(.018,.0165,.034),c,.004) for i in range(3)];h.cap((0,-.04,-.15),(0,-.20,-.155),.024,.012,c,.02).ell((0,-.075,-.158),(.034,.018,.018),'#1a1618',.004)
    if style=='long': h.ell((0,-.05,-.115),(.088,.13,.055),c,.04).ell((0,-.24,-.118),(.095,.17,.040),c,.05).ell((.078,-.08,-.03),(.022,.12,.032),c,.03)
    if style=='pony': h.cap((0,.055,-.16),(0,-.10,-.20),.032,.012,c,.02).ell((.074,-.01,-.03),(.016,.05,.022),c,.012)
    h.ell((0,-.06,.03),(.070,.092,.085),c,.008,op=-1);f=h.q[:];g=S();g.q=f
    def w(p): return .0016*np.sin(np.arctan2(p[:,0],-(p[:,2]+.03))*34+p[:,1]*60)
    e0=S.ev;g.ev=lambda p,col=False:(lambda r:(r[0]+w(p),r[1]) if col else r+w(p))(e0(g,p,col));p=g.mesh((-.14,-.46 if style=='long' else -.24,-.24),(.14,.19,.08),.0052 if style!='long' else .007,n,'hair',2.5,.5);xf(p,None,B.E,k);return [rigid(B,p,'Head')]
def tophat(B,c='#0d0c0e',h=.155,band='#5a1218',tilt=.06): k=B.sc;p=lathe([(.150,-.002),(.158,.006),(.150,.010),(.098,.006),(.094,.02)],30,('cloth',1.),Cc(c,.5),.94,1.1);q=lathe([(.0945,.008),(.0945,.035)],30,('plain',1.),Cc(band,.4),.95,1.1);t=lathe([(.093,.03),(.089,h*.6),(.098,h),(.092,h+.006),(0,h+.008)],30,('cloth',1.),Cc(c,.45),.95,1.1);return [rigid(B,xf(x,rot((1,0,0),-.12)@rot((0,0,1),tilt),B.E+A(0,.078,-.055)*k,k),'Head') for x in(p,q,t)]
def rope(B,P,r,c,bone,ro=.25,n=5): return [rigid(B,tube(P,r,n,C=Cc(c,ro)),bone)]
def feathers(B,n=11,l=.62,c=('#0f5a52','#1a7a5a','#c98a1c','#123c9a'),bone='Spine1',at=(0,.02,-.13),spread=1.25,w=.055):
    o=[];L=levels(B);b=A(0,L['sh'],L['zc'])+A(*at)*L['s']
    for i in range(n):
        a=(i/(n-1)-.5)*2*spread;d=A(math.sin(a),math.cos(a),-.18);sd=nz(np.cross(d,(0,0,1)));ll=l*(1-.12*abs(a));tip=b+d*ll
        def ell_(cx,rx,ry,z,col,k=22): P=[cx]+[cx+sd*rx*math.cos(t)+nz(d)*ry*math.sin(t) for t in np.linspace(0,2*PI,k,endpoint=False)];P=np.array(P)+A(0,0,z);T=np.array([(0,1+j,1+(j+1)%k) for j in range(k)]);u=uvc('feath',np.full((k,3),.1+i*.07)+[[0,.02,.02]],np.full((k,3),.4)+[[0,.3,.3]]);q=Part(P,np.tile(A(0,.1,1),(k+1,1)),T,u,Cc(col,.4),sway=np.full(k+1,.5));return q if np.cross(P[2]-P[0],P[1]-P[0])[2]<0 else Part(P,q.N,T[:,::-1],u,q.C,sway=q.sway)
        o+=[tube([b,b+d*ll*.5,tip],.004,4,C=Cc(c[1],.5)),ell_(b+d*ll*.62,w*.5,ll*.36,0,c[0]),ell_(tip,w,w*1.35,.004,c[1]),ell_(tip-nz(d)*.006,w*.62,w*.85,.008,c[2]),ell_(tip-nz(d)*.012,w*.36,w*.5,.012,c[3])]
    for q in o[:]:
        if len(q.P)==23: o.append(ds(q))
    return [rigid(B,q,bone) for q in o]
def tuft(q,o,d,v,L_,wd,c,n=6,grav=.62,cur_=.10,fold=.35,sway=1.4,tex='fur',ro=.95,lo=.62):
    """kosmyk futra: zwijający się pas o wypukłym przekroju, od razu z drugą stroną"""
    pr=[];p=np.array(o,float);v=nz(v)
    for i in range(n): pr.append(p.copy());v=nz(v+A(0,-grav,0)+q.normal(size=3)*cur_);p=p+v*L_/(n-1)
    pr=np.array(pr);tg=nz(np.gradient(pr,axis=0));sd=nz(np.cross(tg,np.tile(d+A(0,0,.01),(n,1))));nn=nz(np.cross(sd,tg));nn*=np.sign(np.sum(nn*d,1,keepdims=True)+1e-6);ww=wd*np.interp(np.linspace(0,1,n),[0,.25,.6,.85,1],[.75,1.,.95,.62,.06]);thin=wd<.013;G=np.stack([pr-sd*ww[:,None],pr+sd*ww[:,None]] if thin else [pr-sd*ww[:,None],pr+nn*(ww*fold)[:,None],pr+sd*ww[:,None]],1);nc=G.shape[1];u0=q.random();s_=sheet(G,lambda v_,u:uvc(tex,u*.055+u0,v_),Cc(c,ro),sway=np.linspace(0,1,n)**sway)
    s_.N=nz(np.repeat(nn,nc,0)+np.repeat(sd,nc,0)*np.tile([-.55,.55] if thin else [-.55,0,.55],n)[:,None]);C=s_.C.copy();C[:,:3]*=np.repeat(np.interp(np.linspace(0,1,n),[0,.4,1],[lo,1.,1.12]),nc)[:,None];s_.C=np.clip(C,0,1);zwrot(s_);r=ds(s_);r.C=r.C*[.6,.6,.6,1];return [s_,r]
def kolnierz(B,c='#efe9dc',R=(.215,.125),y=(-.045,-.035),n=54,rows=4,bone='Spine1',tail='#17130f',l=.075,wd=.026,span=.42,seed=3):
    """kołnierz z gronostajów: rzędy kosmyków i czarne ogonki"""
    L=levels(B);s=L['s'];h=B.h[BI['Neck']];q=np.random.default_rng(seed);o=[];f=lambda a,k:h+A((R[0]*.62+R[0]*.42*k)*math.sin(a)*s,y[0]+.050-(.062*k)-.035*abs(math.sin(a))*k,-.01+(R[1]*.70+R[1]*.42*k)*math.cos(a))
    for r in range(rows):
        k=r/(rows-1)
        for i in range(n):
            a=span+(2*PI-2*span)*(i+.5*(r%2)+.3*q.random())/n;p=f(a,k);d=nz(A(math.sin(a),.55,math.cos(a)));T=tuft(q,p,d,nz(d*A(1,.35,1)+A(0,-.35,0)),l*(.85+.3*q.random()),wd,c,n=4,grav=.45,cur_=.06,tex='plain',ro=.92,lo=.70);o+=T
            if tail and r in(1,3) and i%6==(r//2)*3: o+=tuft(q,p+d*.016,d,nz(d*A(1,.35,1)+A(0,-.35,0)),l*.85,.0125,tail,n=4,grav=.45,cur_=.03,tex='plain',ro=.8)
    return [rigid(B,x,bone) for x in o]
def szarfa(B,c='#1f4f9a',w=.040,r=.42,off=.021):
    """wstęga orderowa przez pierś"""
    L=levels(B);s=L['s'];a0=A(-.13*s,L['sh']+.02*s);a1=A(.15*s,L['w']-.01*s);d=nz(a1-a0);nn=A(-d[1],d[0]);o=[shell(B,TOR+['Hips','LeftShoulder','RightShoulder'],off,260,tri_uv('plain',3),Cc(c,r),16,cond=lambda V:(np.abs((V[:,:2]-a0)@nn)<w*s)&(V[:,2]>L['zc']-.02)&(V[:,1]>L['w']-.03*s)&(V[:,1]<L['sh']+.07*s))];return o
def fan(B,side='Right',c='#b9a27a'):
    i=BI[side+'HandFinger1'];o=B.h[i];o_=[];n=9
    P=np.array([[tuple(rr*A(math.sin(a),math.cos(a),0)+A(0,0,.004*(j%2))) for j,a in enumerate(np.linspace(-1.15,1.15,n))] for rr in(.05,.24)]);p=sheet(P,lambda v,u:uvc('damask',u*.3,v*.3),Cc(c,.6));xf(p,None,o);return [rigid(B,p,side+'HandFinger1'),rigid(B,ds(p),side+'HandFinger1')]
def pole(B,side,P,r,c,ro=.5,n=6): return [rigid(B,tube(P,r,n,C=Cc(c,ro)),side+'Hand')]
# ---------------- pozy ----------------
clasp=dict(LA=(.36,-.92,.10),LF=(-.60,-.32,.72),LH=(-.75,-.25,.6),RA=(-.36,-.92,.10),RF=(.60,-.30,.74),RH=(.75,-.2,.6),hd=(.05,0,0))
fanp=dict(LA=(.30,-.94,.02),LF=(-.35,-.70,.62),RA=(-.42,-.80,.42),RF=(.12,.62,.78),RH=(.2,.8,.55),hd=(.03,-.12,-.08))
curt=dict(LA=(.62,-.78,-.05),LF=(.45,-.72,.50),LH=(.7,-.35,.5),RA=(-.62,-.78,-.05),RF=(-.45,-.72,.50),RH=(-.7,-.35,.5),hd=(.22,0,.0),sp=(.10,0,0))
stand=dict(LA=(.20,-.97,-.06),LF=(.06,-.98,.18),RA=(-.20,-.97,-.06),RF=(-.06,-.98,.18),hd=(.04,0,0))
hold=dict(LA=(.20,-.95,-.20),LF=(-.55,-.55,-.60),RA=(-.26,-.93,.20),RF=(.10,-.10,.98),RH=(.1,.15,.98),hd=(.02,.1,.05))
bow=dict(sp=(.62,0,0),LA=(.72,-.60,-.30),LF=(.80,-.55,.15),RA=(-.30,-.72,.62),RF=(.86,-.12,.50),hd=(.10,0,0))
reach=dict(sp=(.30,-.10,0),RA=(-.22,-.12,.97),RF=(-.02,.05,1.),RH=(.02,-.30,.95),LA=(.32,-.86,.38),LF=(.02,-.20,.98),LH=(0,-.4,.9),hd=(-.12,.05,.42),nk=(.1,0,0))
reach2=dict(sp=(.36,.12,0),LA=(.20,-.05,.98),LF=(.03,.12,.99),LH=(0,-.25,.95),RA=(-.24,-.30,.92),RF=(-.03,.10,1.),RH=(0,-.3,.95),hd=(-.18,0,-.36),nk=(.1,0,0))
dance_m=dict(LA=(.78,-.18,.60),LF=(.42,.30,.86),LH=(.4,.35,.85),RA=(-.50,-.52,.70),RF=(.52,.02,.86),RH=(.9,.05,.4),hd=(0,-.25,0))
dance_f=dict(RA=(-.80,-.20,.52),RF=(-.46,.22,.86),RH=(-.4,.2,.9),LA=(.48,-.12,.86),LF=(-.10,.22,.97),LH=(-.3,-.2,.95),hd=(-.10,.35,.12),sp=(-.10,0,0))
def lady(B,c,strip='damask',bc=None,top=.215,gl='#efe6d2',**k): return skirt(B,strip,c,**k)+bodice(B,bc or c,top=top)+puffs(B,bc or c)+decol(B,c)+gloves(B,gl)
def gent(B,c,front=('coatF','coatB'),tl=True,tr='#17161a',gl='#efe6d2',fat=0.,sc=None): return coat(B,c,front=front,fat=fat,sc=sc)+(tails(B,c) if tl else [])+trousers(B,tr)+shoes(B)+collar(B)+cuffs(B)+gloves(B,gl,300,False)+neck(B)
def neck(B,sk=SKN): return [shell(B,['Neck','Neck1','Head'],0.,150,tri_uv('skin',3),Cc(sk,.55),2,cond=lambda V:V[:,1]<B.E[1]-.055)]
CAST={}
def cast(f): CAST[f.__name__]=f;return f
SK='Hips LowerBack Spine Spine1 Neck Head LeftShoulder LeftArm LeftForeArm LeftHand LeftHandFinger1 RightShoulder RightArm RightForeArm RightHand RightHandFinger1 LeftUpLeg LeftLeg LeftFoot RightUpLeg RightLeg RightFoot'.split()
def rig(B):
    """szkielet do liczenia póz w grze (src/chars.js, Guest): głowy kości, rodzice, kierunki, oczy"""
    par=[]
    for k in SK:
        y=RIG[k]['parent']
        while y and y not in SK: y=RIG[y]['parent']
        par.append(SK.index(y) if y else -1)
    r=lambda v:[round(float(x),4) for x in v]
    return dict(b=SK,p=par,h=[r(B.h[BI[k]]) for k in SK],d=[r(nz(B.t[BI[k]]-B.h[BI[k]])) for k in SK],e=[r(B.j['joint-l-eye']),r(B.j['joint-r-eye'])],s=round(float(B.sc),4))
def out(n,B,parts,poses,**k):
    # jedna siatka ze szkieletem; pozy to same kierunki kości, a cienie w zagięciach są policzone w pozie „a”
    assert all(p.W is not None for p in parts),n
    J={q:{a:([round(float(x),4) for x in v] if not isinstance(v,dict) else {i:round(float(x),4) for i,x in v.items()}) for a,v in P.items()} for q,P in poses};pack(n,[('a',merge(parts),SK)],dict(h=B.H,rig=rig(B),poses=J,aop=B.fk(poses[0][1]),**k))
@cast
def stork(): B=body('mt');out('stork',B,cloak(B,'cloth','#16141a',R=.46,open_=.42,coll=.0,seed=3)+coat(B,'#1b181c',front=('plain','plain'),low=.3,shape=plask(B))+trousers(B)+shoes(B)+gloves(B,'#3a2418',300,False)+mask(B,m_stork())+[rigid(B,xf(lathe([(.225,-.004),(.232,.004),(.225,.010),(.105,.012),(.100,.11),(.088,.128),(0,.132)],32,('cloth',1.),Cc('#121014',.6),1,1.05),rot((1,0,0),-.14),B.E+A(0,.082,-.055)),'Head')]+pole(B,'Right',[B.h[BI['RightHandFinger1']]+A(-.02,-1.02,.45),B.h[BI['RightHandFinger1']],B.h[BI['RightHandFinger1']]+A(.004,.12,-.05)],.011,'#2a1a10'),(('a',dict(stand,RA=(-.30,-.86,.42),RF=(-.10,-.42,.90),RH=(0,-.9,.4),hd=(.18,.15,.10))),('b',dict(reach,hd=(.30,.1,.30)))))
@cast
def goat(): B=body('m');out('goat',B,gent(B,'#7a1a1c')+mask(B,m_goat()),(('a',hold),('b',reach)))
@cast
def bear():
    B=body('mb');F='#4a301d';o=[shell(B,TOR+ARM+LEG+['LeftFoot','RightFoot'],lambda P,N:(.045+.03*np.exp(-((P[:,1]-1.1)/.2)**2))*(1-.55*np.exp(-(ramie(B,P)/.05)**2)),1500,tri_uv('fur',1.6),Cc(F,.95),18,cond=lambda V:(V[:,1]<levels(B)['n']+.05)&(V[:,1]>.06)&(ramie(B,V)<-.004),grow=1)]+[shell(B,SIDE(s)+['LeftForeArm' if s>0 else 'RightForeArm'],.024,260,tri_uv('fur',2.),Cc('#3a2414',.95),10,cond=lambda V:(ramie(B,V)>-.075)&(np.abs(V[:,0])>.2),grow=1) for s in(1,-1)]+[shell(B,FT,.026,200,tri_uv('fur',2.),Cc('#3a2414',.95),14,grow=2)];n=B.h[BI['Neck']];o+=[rigid(B,tube([n+A(.155*math.sin(a),-.035-.05*math.cos(a),.02+.150*math.cos(a)) for a in np.linspace(0,2*PI,17)],.016,5,C=Cc('#5a1a14',.6)),'Spine1'),rigid(B,tube([n+A(.012*math.sin(i*2.4),-.10-.045*i,.18+.006*i) for i in range(12)],.009,4,C=Cc('#b8a070',.2)),'Spine1')];out('bear',B,o+mask(B,m_bear(),s=1.12),(('a',dict(stand,LA=(.42,-.90,.05),RA=(-.42,-.90,.05),LF=(.18,-.93,.32),RF=(-.18,-.93,.32),hd=(.12,0,.08))),('b',dict(reach,LA=(.5,.1,.85),RA=(-.5,.15,.85),LF=(.1,.35,.93),RF=(-.1,.4,.9)))))
@cast
def crow(): B=body('ft');out('crow',B,skirt(B,'feath','#15161e',R=.52,pw=.75,train=.55,rep=1.,seed=5)+bodice(B,'#14151c',cell_=('bodF','bodB'))+cloak(B,'feath','#12131a',R=.36,open_=.75,y1=1.02,m=7,sh=1.12,fold=.03,rep=.7)+decol(B,'')+gloves(B,'#0c0c10',r=.4)+mask(B,m_crow()),(('a',fanp),('b',reach2)))
@cast
def moon(): B=body('f');out('moon',B,lady(B,'#1c2c66','stars',R=.70,pw=.55,train=.3,rep=2,seed=7,gl='#c9d2e2')+hair(B,'#b9bcc6')+mask(B,m_moon()),(('a',clasp),('b',reach)))
@cast
def cat(): B=body('mt');out('cat',B,gent(B,'#26262c',tr='#26262c')+mask(B,m_cat()),(('a',bow),('b',reach2)))
@cast
def fox():
    B=body('m');L=levels(B);out('fox',B,gent(B,'#4e3a22',tr='#2c2620')+mask(B,m_fox())+rope(B,[(.02,L['w']+.05,L['zc']+.175),(.05,L['w']+.02,L['zc']+.172),(.09,L['w']+.035,L['zc']+.155)],.0035,'#e0b050','Spine')+[rigid(B,xf(lathe([(0,.006),(.024,.006),(.027,0),(.024,-.006),(0,-.006)],12,C=Cc('#e0b050',.18)),None,B.h[BI['RightHandFinger1']]+A(0,.03,.0)),'RightHandFinger1')],(('a',hold),('b',reach)))
@cast
def owl(): B=body('fo');out('owl',B,skirt(B,'feath','#6a4c2c',R=.60,pw=.6,rep=1.,seed=8)+cloak(B,'feath','#7a5a36',R=.50,open_=.6,y1=.45,m=9,sh=1.18,rep=.8)+bodice(B,'#6a4c2c')+decol(B,'')+gloves(B,'#3a2a1a')+mask(B,m_owl()),(('a',clasp),('b',reach2)))
@cast
def peacock(): B=body('f');out('peacock',B,lady(B,'#0f5f66',R=.58,pw=.62,train=.7,seed=9,gl='#e8dfc8')+hair(B,'#2a1812')+face(B)+feathers(B)+mask(B,m_domino('t')),(('a',curt),('b',reach)))
@cast
def swan():
    B=body('f');L=levels(B);v=cloak(B,'cloth','#e9e6de',R=.42,open_=1.15,y1=.10,sh=.9,fold=.05,k=9,r=.6);out('swan',B,skirt(B,'damask','#e6e0d2',R=.60,pw=.72,train=.8,seed=11,r=.55)+coat(B,'#e6e0d2',front=('bodF','bodB'),low=.05,off=.008,r=.55,n=900)+v+gloves(B,'#efe9dc',300,False)+neck(B)+mask(B,m_swan())+[rigid(B,xf(lathe([(.075,-.01),(.092,.014),(.082,.035),(.066,.03)],16,C=Cc('#f1ece0',.6)),None,B.E+A(0,.098,-.05)),'Head')],(('a',dict(clasp,hd=(.30,0,0))),('b',reach2)))
@cast
def butterfly(): B=body('f');out('butterfly',B,lady(B,'#d9a94e',R=.66,pw=.52,seed=13)+hair(B,'#7a4a22')+face(B)+mask(B,m_butterfly()),(('a',fanp),('b',reach)))
@cast
def death():
    B=body('mt');n=B.h[BI['RightHandFinger1']];hood=S().ell((0,.015,-.06),(.125,.150,.135),'#14110f').ell((0,-.02,.07),(.085,.115,.12),'#14110f',.02,op=-1).ell((0,-.16,-.06),(.15,.08,.13),'#14110f',.05).ell((0,-.14,.10),(.08,.12,.12),'#14110f',.02,op=-1).mesh((-.2,-.26,-.22),(.2,.19,.12),.0066,420,'cloth',2.,.9);o=cloak(B,'cloth','#15120f',R=.42,open_=.28,seed=17,fold=.09)+coat(B,'#181410',front=('plain','plain'),low=.3,shape=plask(B))+skirt(B,'cloth','#15120f',R=.36,pw=.9,seed=3,rep=2,r=.95)+gloves(B,'#cfc4a4',420,False,off=-.002)+mask(B,m_death())+mask(B,hood);P=[n+A(-.03,-1.0,.55),n,n+A(.02,.62,-.36)];o+=pole(B,'Right',P,.013,'#4a3826',.8);t=nz(P[2]-P[1]);e=P[2];bl=[];
    for i in range(9): a=i/8;bl.append([e+A(.62*a,.0,0)+t*(-.02-.34*a*a),e+A(.62*a,0,0)+t*(-.02-.34*a*a)-t*(.075*(1-a)**.7+.002)])
    q=sheet(np.array(bl),lambda v,u:uvc('plain',v,u),Cc('#9aa0a6',.24));o+=[rigid(B,q,'RightHand'),rigid(B,ds(q),'RightHand')];out('death',B,o,(('a',dict(stand,RA=(-.36,-.80,.48),RF=(-.10,-.28,.95),RH=(0,-.5,.85),hd=(.22,0,.1))),('b',dict(reach2,RA=(-.36,-.6,.6)))))
@cast
def vol1(): B=body('f');out('vol1',B,lady(B,'#8e1820',R=.66,pw=.52,seed=1)+hair(B,'#1c120e')+neck(B)+mask(B,m_volto()),(('a',fanp),('b',reach)))
@cast
def vol2(): B=body('m');out('vol2',B,gent(B,'#16161b')+hair(B,'#1a1210','short')+tophat(B)+mask(B,m_volto('b')),(('a',hold),('b',reach2)))
@cast
def vol3(): B=body('fo');out('vol3',B,lady(B,'#3a5a3a',R=.68,pw=.5,seed=21)+hair(B,'#a9a4a0')+neck(B)+mask(B,m_volto('c')),(('a',clasp),('b',reach2)))
@cast
def vol4(): B=body('mb');out('vol4',B,gent(B,'#22283a',fat=.03)+hair(B,'#6a6460','short')+mask(B,m_volto('b')),(('a',stand),('b',reach)))
@cast
def dom1(): B=body('f');out('dom1',B,lady(B,'#c9b48a',R=.62,pw=.55,train=.35,seed=31)+hair(B,'#8a5a2a')+face(B)+mask(B,m_domino('c')),(('a',curt),('b',reach)))
@cast
def dom2(): B=body('m');out('dom2',B,gent(B,'#3a1c2c')+hair(B,'#3a2414','short')+face(B)+mask(B,m_domino('b')),(('a',bow),('b',reach2)))
def couple(n,fm,ff):
    M,om=fm();F_,of=ff();a=merge(pose_all(M,om,dict(dance_m,t=A(0,0,0))));b=merge(pose_all(F_,of,dance_f));R=rot((0,1,0),PI);P,N,U,C,X,W,T=b;P=P@R.T+A(.10,0,.46);N=N@R.T;a=(a[0]+A(.0,0,-.10),*a[1:]);q=(np.concatenate([a[0],P]),np.concatenate([a[1],N]),*[np.concatenate([a[i],b[i]]) for i in(2,3,4,5)],np.concatenate([a[6],T+len(a[0])]));pack(n,[('a',q,None)],dict(h=1.85))
@cast
def pair1(): couple('pair1',lambda:(lambda B:(B,gent(B,'#16161b')+hair(B,'#1a1210','short')+mask(B,m_volto('b'))))(body('m')),lambda:(lambda B:(B,lady(B,'#a8202a',R=.60,pw=.55,seed=41)+hair(B,'#2a1812')+neck(B)+mask(B,m_volto())))(body('f')))
@cast
def pair2(): couple('pair2',lambda:(lambda B:(B,gent(B,'#6a1c20')+mask(B,m_goat())))(body('m')),lambda:(lambda B:(B,lady(B,'#1f4a7a','stars',R=.62,pw=.55,seed=43)+hair(B,'#c9b48a')+face(B)+mask(B,m_domino('s'))))(body('f')))
@cast
def pair3(): couple('pair3',lambda:(lambda B:(B,gent(B,'#4e3a22')+mask(B,m_fox())))(body('m')),lambda:(lambda B:(B,lady(B,'#d8cba8',R=.62,pw=.55,seed=47)+hair(B,'#6a4a2a')+face(B)+mask(B,m_butterfly())))(body('f')))
if __name__=='__main__':
    for n in sys.argv[1:] or list(CAST): CAST[n]()
