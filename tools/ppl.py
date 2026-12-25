# Postacie: ciało (MakeHuman, CC0) + ubrania, maski (SDF), pozy i eksport do assets/c
import numpy as np, json, math, gzip, os, sys, struct, zapis
from scipy.spatial import cKDTree
import fast_simplification as fs
PI=math.pi;D='/home/user/w/src/mpfb/mpfb2-master/src/mpfb/data/';OUT='/home/user/ostatki/assets/c/';os.makedirs(OUT,exist_ok=True);CA='/home/user/w/c/'
A=lambda *v:np.array(v,float)
def nz(v): v=np.asarray(v,float);return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
def rot(ax,a): x,y,z=nz(ax);c,s=math.cos(a),math.sin(a);t=1-c;return np.array([[t*x*x+c,t*x*y-s*z,t*x*z+s*y],[t*x*y+s*z,t*y*y+c,t*y*z-s*x],[t*x*z-s*y,t*y*z+s*x,t*z*z+c]])
def eul(p=0,y=0,r=0): return rot((0,1,0),y)@rot((1,0,0),p)@rot((0,0,1),r)
def minrot(a,b):
    a=nz(a);b=nz(b);c=np.cross(a,b);d=float(a@b);n=np.linalg.norm(c)
    if n<1e-7: return np.eye(3) if d>0 else rot((0,0,1),PI)
    return rot(c/n,math.atan2(n,d))
hexc=lambda h:tuple(int(h[i:i+2],16)/255 for i in(1,3,5))
def _base():
    p=CA+'base.npz'
    if not os.path.exists(p):
        V=[];F=[];J={};g='';
        for l in open(D+'3dobjs/base.obj'):
            if l[0]=='v' and l[1]==' ': V.append([float(x) for x in l.split()[1:4]])
            elif l.startswith('g '): g=l[2:].strip()
            elif l[0]=='f':
                i=[int(t.split('/')[0])-1 for t in l.split()[1:]]
                if g=='body': F.append(i if len(i)==4 else i+[i[-1]])
                elif g.startswith('joint'): J.setdefault(g,set()).update(i)
        np.savez(p,V=np.array(V),F=np.array(F),J=np.array(json.dumps({k:sorted(v) for k,v in J.items()})))
    z=np.load(p);return z['V'],z['F'],json.loads(str(z['J']))
BV,BF,BJ=_base();NB=13380
RIG=json.load(open(D+'rigs/standard/rig.cmu_mb.json'));RIG=RIG.get('bones',RIG);WG=json.load(open(D+'rigs/standard/weights.cmu_mb.json'))['weights']
BN=[];_t=[k for k,v in RIG.items() if not v['parent']]
while _t: k=_t.pop(0);BN.append(k);_t+=[c for c,v in RIG.items() if v['parent']==k]
BI={k:i for i,k in enumerate(BN)};PAR=[BI.get(RIG[k]['parent'],-1) for k in BN]
W0=np.zeros((NB,len(BN)))
for k,l in WG.items():
    for v,w in l:
        if v<NB: W0[v,BI[k]]=w
W0/=np.maximum(W0.sum(1,keepdims=True),1e-9);DOM=W0.argmax(1)
def target(n):
    o=np.zeros_like(BV)
    for l in gzip.open(D+'targets/'+n+'.target.gz','rt'):
        s=l.split()
        if len(s)>=4 and s[0]!='#': o[int(s[0])]=[float(x) for x in s[1:4]]
    return o
class Body:
    def __init__(s,sex='female',mix={'young':1.},we='average',mu='average',H=1.7,ex={}):
        V=BV.copy()
        for a,k in mix.items(): V+=k*target(f'macrodetails/universal-{sex}-{a}-{mu}muscle-{we}weight')+k*target(f'macrodetails/caucasian-{sex}-{a}')
        for a,k in ex.items(): V+=k*target(a)
        y0=V[:NB,1].min();y1=V[:NB,1].max();sc=H/(y1-y0);V=(V-[0,y0,0])*sc;s.H=H;s.all=V;s.V=V[:NB];s.j={k:V[i].mean(0) for k,i in BJ.items()}
        jp=lambda e:s.j[e['cube_name']] if 'cube_name' in e else V[e['vertex_indices']].mean(0);s.h=np.array([jp(RIG[k]['head']) for k in BN]);s.t=np.array([jp(RIG[k]['tail']) for k in BN]);s.W=W0;s.E=(s.j['joint-l-eye']+s.j['joint-r-eye'])/2;s.sc=np.linalg.norm(s.j['joint-l-eye']-s.j['joint-r-eye'])/.0635
        s.N=vnorm(s.V,tri(BF))
    def fk(s,P={}):
        """P: LA/LF/LH/RA/RF/RH/LL/LK/RL/RK/LT/RT kierunki, sp/nk/hd eulery, tw skręty, root (R,t)"""
        nm=dict(LA='LeftArm',LF='LeftForeArm',LH='LeftHand',RA='RightArm',RF='RightForeArm',RH='RightHand',LL='LeftUpLeg',LK='LeftLeg',RL='RightUpLeg',RK='RightLeg',LT='LeftFoot',RT='RightFoot',LS='LeftShoulder',RS='RightShoulder');dr={nm[k]:np.asarray(v,float) for k,v in P.items() if k in nm};tw={nm[k]:v for k,v in P.get('tw',{}).items()};eu={}
        if 'sp' in P: e=np.array(P['sp'])/3;eu.update(LowerBack=e,Spine=e,Spine1=e)
        if 'nk' in P: eu['Neck']=P['nk']
        if 'hd' in P: eu['Head']=P['hd']
        G=[None]*len(BN);T=[None]*len(BN);R0=P.get('root',np.eye(3))
        for i,k in enumerate(BN):
            p=PAR[i];Gp=R0 if p<0 else G[p];g=Gp
            if k in eu: g=Gp@eul(*eu[k])
            if k in dr: d0=Gp@(s.t[i]-s.h[i]);tg=dr[k];tg=tg if k[:4]!='Left' and k[:5]!='Right' or P.get('abs',1) else tg;g=minrot(d0,tg)@Gp
            if k in tw: g=rot(g@(s.t[i]-s.h[i]),tw[k])@g
            G[i]=g;T[i]=(s.h[i]+P.get('t',np.zeros(3)) if p<0 else T[p]+G[p]@(s.h[i]-s.h[p]))
        return np.array(G),np.array([t-g@h for t,g,h in zip(T,G,s.h)])
def tri(F): F=np.asarray(F);t=np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]);return t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]
def vnorm(V,T): n=np.zeros_like(V);f=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);[np.add.at(n,T[:,k],f) for k in range(3)];return nz(n)
def skin(P,N,W,G,T): Q=np.einsum('vb,bij,vj->vi',W,G,P)+W@T;M=np.einsum('vb,bij,vj->vi',W,G,N);return Q,nz(M)
# --------- część postaci ---------
class Part:
    """P,N rest; T trójkąty; W wagi; uv na narożnik (nt,3,2); C na wierzchołek (r,g,b,rough); m metal/własny"""
    def __init__(s,P,N,T,uv,C,W=None,sway=None): s.P=np.asarray(P,float);s.N=np.asarray(N,float);s.T=np.asarray(T,int);s.uv=np.asarray(uv,float);s.C=np.asarray(C,float) if np.ndim(C)==2 else np.tile(np.asarray(C,float),(len(P),1));s.W=W;s.sway=np.zeros(len(P)) if sway is None else np.asarray(sway,float)
# atlas ppl 2048: (u0,v0,u1,v1) od góry; paski powtarzalne w u
def cell(x,y,w,h,p=3): return ((x+p)/2048,(y+p)/2048,(x+w-p)/2048,(y+h-p)/2048)
CELL=dict(damask=cell(0,0,2048,512,0),stars=cell(0,512,2048,384,0),feath=cell(0,896,2048,256,0),fur=cell(0,1152,2048,192,0),cloth=cell(0,1344,2048,96,0),hair=cell(0,1440,2048,96,0),coatF=cell(0,1536,512,512),coatB=cell(512,1536,512,512),bodF=cell(1024,1536,256,512),bodB=cell(1280,1536,256,512),jackF=cell(1536,1536,256,256),jackB=cell(1792,1536,256,256),plain=cell(1536,1792,256,128,20),skin=cell(1792,1792,256,128,20),denim=cell(1536,1920,256,128,8),wood=cell(1792,1920,256,128,8))
def uvc(c,u,v,rep=1.): a=CELL[c];w=c in('damask','stars','feath','fur','cloth','hair');return np.stack([u*rep if w else a[0]+(a[2]-a[0])*np.clip(u,0,1),a[1]+(a[3]-a[1])*np.clip(v,.012,.988)],-1)
def smooth(V,T,n,fix=None,lam=.5):
    E=np.unique(np.sort(np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]),1),axis=0);V=V.copy();c=np.bincount(E.ravel(),minlength=len(V))[:,None].clip(1)
    for _ in range(n):
        s=np.zeros_like(V);np.add.at(s,E[:,0],V[E[:,1]]);np.add.at(s,E[:,1],V[E[:,0]]);d=s/c-V
        if fix is not None: d[fix]=0
        V+=lam*d
    return V
LOD=float(os.environ.get('LOD','2.1'))   # mnożnik liczby trójkątów
def deci(P,T,n,raw=0):
    n=int(n if raw else n*LOD)
    if len(T)<=n: return P,T
    p,t=fs.simplify(P.astype('f4'),T.astype('u4'),target_count=int(n),agg=4);t=np.asarray(t,int);a=np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]]);t=t[np.linalg.norm(a,axis=1)>1e-10];u,i=np.unique(t,return_inverse=True);return np.asarray(p[u],float),i.reshape(-1,3)
def region(B,bones,cond=None,grow=0):
    m=np.isin(DOM,[BI[b] for b in bones]);
    for _ in range(grow): k=m[BF].any(1);m=m.copy();m[BF[k].ravel()]=True
    if cond is not None: m&=cond(B.V)
    f=BF[m[BF].sum(1)>=3];T=tri(f);u,i=np.unique(T,return_inverse=True);return u,i.reshape(-1,3)
def border(T):
    E=np.sort(np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]),1);u,c=np.unique(E,axis=0,return_counts=True);return np.unique(u[c==1])
SIDE=lambda s:[('Left' if s>0 else 'Right')+k for k in('Hand','FingerBase','HandFinger1')]+[('L' if s>0 else 'R')+'Thumb']
_AR=None
def ramie(B,V,k='hand'):
    """odległość wzdłuż ręki od stawu (hand = nadgarstek, elbow = łokieć); ujemna = bliżej barku, -9 poza ręką"""
    global _AR
    if _AR is None: _AR=[i for i,b in enumerate(BN) if any(t in b for t in('Arm','Hand','Finger','Thumb'))]
    V=np.asarray(V,float);d_=DOM if len(V)==len(B.V) else DOM[cKDTree(B.V).query(V)[1]];a={'hand':'elbow','elbow':'shoulder'}[k];o=np.full(len(V),-9.);ar=np.isin(d_,_AR)
    for sd,g in(('l',1),('r',-1)): p=B.j[f'joint-{sd}-{a}'];q=B.j[f'joint-{sd}-{k}'];d=nz(q-p);m=(V[:,0]*g>0)&ar;o[m]=(V[m]-q)@d
    return o
def shell(B,bones,off,n,uvf,C,sm=8,cond=None,V=None,shape=None,grow=0):
    """tkanina z powierzchni ciała: wygładzona, odsunięta o off, uproszczona do n trójkątów; uvf(P,N)->uv na wierzchołek/narożnik"""
    V=B.V if V is None else V;u,T=region(B,bones,cond,grow);P=V[u];P=gladz(P,T,sm);N=vnorm(P,T);o=off(P,N) if callable(off) else off;P=P+N*(np.asarray(o)[...,None] if np.ndim(o) else o)
    if shape is not None: P=shape(P)
    N=vnorm(P,T);p,t=deci(P,T,n);k=cKDTree(P);d,i=k.query(p,k=3);w=1/(d+1e-5);w/=w.sum(1,keepdims=True);nn=nz((N[i]*w[...,None]).sum(1));W=(B.W[u][i]*w[...,None]).sum(1);c=C(p,nn) if callable(C) else C;return Part(p,nn,t,uvf(p,nn,t),c,W)
def gladz(P,T,sm,bs=12):
    """wygładza płat, a jego brzeg osobno, wzdłuż pętli, żeby krój nie był poszarpany"""
    b=border(T);LL=loops(T);P=P.copy()
    for r in range(3):
        for L in LL:
            q=P[L]
            for _ in range(bs//3): q=(q*2+np.roll(q,1,0)+np.roll(q,-1,0))/4
            P[L]=q
        P=smooth(P,T,max(1,round(sm/3)),b)
    return P
def loops(T):
    E=np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]);k=np.sort(E,1);u,i,c=np.unique(k,axis=0,return_inverse=True,return_counts=True);E=E[c[i.ravel()]==1];nx={};[nx.setdefault(a,b) for a,b in E];o=[]
    while nx:
        a,b=nx.popitem();L=[a]
        while b!=a and b in nx: L.append(b);b=nx.pop(b)
        if b==a and len(L)>5: o.append(np.array(L))
    return o
def hem(B,bones,off,r,C,cond=None,grow=0,sel=None,sm=6,n=None,uv='plain',k=5,shape=None,wob=0.,V=None):
    """rąbek, koronka albo mankiet: rurka wzdłuż brzegu płata tkaniny; sel(środek pętli, punkty) wybiera brzeg"""
    V=B.V if V is None else V;u,T=region(B,bones,cond,grow);P=gladz(V[u],T,sm);N=vnorm(P,T);P=P+N*(off if np.ndim(off)==0 else 0);o=[]
    if shape is not None: P=shape(P)
    for L in loops(T):
        q=P[L]
        if sel is not None and not sel(q.mean(0),q): continue
        m=n or max(10,int(np.linalg.norm(q-np.roll(q,1,0),axis=1).sum()/.012));s=np.r_[0,np.cumsum(np.linalg.norm(np.roll(q,-1,0)-q,axis=1))];t=np.linspace(0,s[-1],m,endpoint=False);Q=np.stack([np.interp(t,s,np.r_[q[:,i],q[:1,i]]) for i in range(3)],1)
        if wob: Q=Q+np.outer(np.sin(np.arange(m)*PI*.9)*wob,(0,1,0))
        c=np.concatenate([Q,Q[:1]]);p=tube(c,r,k,uv,C);d,i=cKDTree(B.V).query(p.P);p.W=B.W[i];o.append(p)
    return o
def rigid(B,part,bone): w=np.zeros((len(part.P),len(BN)));w[:,BI[bone]]=1;part.W=w;return part
def cyl_uv(c,ax,o,ru=1.,rv=.25,u0=0.):
    """obwód -> u, długość -> v w pasku (odbicie lustrzane)"""
    def f(p,n,t):
        a=nz(ax);q=(p-o)@a;r=p-o-q[:,None]*a;e=nz(np.cross(a,(0,0,1.) if abs(a[2])<.9 else (1.,0,0)));h=np.cross(a,e);g=np.arctan2(r@h,r@e)/(2*PI);U=g[t];U=np.where(U-U[:,:1]>.5,U-1,U);U=np.where(U-U[:,:1]<-.5,U+1,U);v=np.abs((q*rv+.0)%2-1);return uvc(c,U*ru+u0,v[t])
    return f
def tri_uv(c,s=1.,vs=None):
    def f(p,n,t):
        fn=np.abs(np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]]));k=fn.argmax(1);vv=vs or s;q=p[t];U=np.where((k==0)[:,None],q[...,2],q[...,0]);Q=np.where((k==1)[:,None],q[...,2],q[...,1]);return uvc(c,U*s if CELL[c][0]==0 and CELL[c][2]==1 else np.abs((U*s)%2-1),np.abs((Q*vv)%2-1))
    return f
def fb_uv(F,Bk,x0,x1,y0,y1):
    """rzut z przodu / z tyłu na dwie komórki atlasu"""
    def f(p,n,t):
        g=np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]])[:,2]>0;q=p[t];u=(q[...,0]-x0)/(x1-x0);v=1-(q[...,1]-y0)/(y1-y0);return np.where(g[:,None,None],uvc(F,1-u,v),uvc(Bk,u,v))
    return f
# --------- siatki parametryczne ---------
def sheet(P,uv,C,closed=False,sway=None,flip=False):
    """P (m,n,3) siatka"""
    m,n=P.shape[:2];I=[];k=n if closed else n-1;J=[]
    for i in range(m-1):
        for j in range(k): a,b=i*n+j,i*n+(j+1)%n;c,d=a+n,b+n;I+=[(a,c,d),(a,d,b)];J+=[((i,j),(i+1,j),(i+1,j+1)),((i,j),(i+1,j+1),(i,j+1))]
    I=np.array(I);V=P.reshape(-1,3);N=vnorm(V,I);J=np.array(J);U=uv(J[...,0]/(m-1),J[...,1]/k)
    if flip: I=I[:,::-1];U=U[:,::-1];N=-N
    return Part(V,N,I,U,C,sway=None if sway is None else np.repeat(np.asarray(sway),n) if np.ndim(sway)==1 else np.asarray(sway).ravel())
def lathe(prof,n,uv=('plain',1.),C=(1,1,1,.6),sx=1.,sz=1.,at=(0,0,0)):
    a=np.linspace(0,2*PI,n,endpoint=False);P=np.array([[(r*math.cos(t)*sx+at[0],y+at[1],-r*math.sin(t)*sz+at[2]) for t in a] for r,y in prof]);return sheet(P,lambda v,u:uvc(uv[0],u*uv[1],v),C,True)
def tube(P,r,n=6,uv='plain',C=(1,1,1,.6),r1=None):
    P=np.asarray(P,float);T=nz(np.gradient(P,axis=0));u=nz(np.cross(T[0],(0,1,0) if abs(T[0][1])<.9 else (1,0,0)));Q=[];m=len(P)
    for i in range(m):
        u=nz(u-T[i]*(u@T[i]));w=np.cross(T[i],u);rr=r[i] if np.ndim(r) else r+((r1 if r1 is not None else r)-r)*i/(m-1);Q.append([P[i]+rr*(u*math.cos(a)+w*math.sin(a)) for a in np.linspace(0,2*PI,n,endpoint=False)])
    p=sheet(np.array(Q),lambda v,q:uvc(uv,q,v),C,True);c=np.sum(p.N*(p.P-np.repeat(P,n,0)),1).mean()
    if c<0: p.N=-p.N;p.T=p.T[:,::-1];p.uv=p.uv[:,::-1]
    return p
def xf(p,R=None,t=(0,0,0),s=1.):
    R=np.eye(3) if R is None else R;p.P=(p.P*s)@R.T+t;p.N=nz((p.N/np.asarray(s))@R.T);return p
def zwrot(p):
    """kolejność wierzchołków trójkątów zgodna z normalnymi"""
    t=p.T;g=np.cross(p.P[t[:,1]]-p.P[t[:,0]],p.P[t[:,2]]-p.P[t[:,0]])
    if np.sum(g*p.N[t].mean(1))<0: p.T=t[:,::-1];p.uv=p.uv[:,::-1]
    return p
def ds(p): q=Part(p.P,-p.N,p.T[:,::-1],p.uv[:,::-1],p.C,p.W,p.sway);return q
# --------- SDF ---------
class S:
    def __init__(s): s.q=[]
    def add(s,f,c,k=.02,op=1,sym=True): s.q.append((f,np.array(hexc(c) if isinstance(c,str) else c,float),k,op,sym));return s
    def ell(s,c,r,col,k=.02,R=None,op=1,sym=True):
        c=A(*c);r=A(*r);R=np.eye(3) if R is None else R
        def f(p): q=(p-c)@R;k0=np.linalg.norm(q/r,axis=1);k1=np.linalg.norm(q/(r*r),axis=1);return k0*(k0-1)/np.maximum(k1,1e-6)
        return s.add(f,col,k,op,sym)
    def cap(s,a,b,ra,rb,col,k=.02,op=1,sym=True,fl=None):
        a=A(*a);b=A(*b);ba=b-a;L=ba@ba
        def f(p):
            q=p-a;t=np.clip(q@ba/L,0,1);e=q-t[:,None]*ba
            if fl is not None: x=e@nz(fl[0]);e=e+np.outer(x*(fl[1]-1),nz(fl[0]))
            return np.linalg.norm(e,axis=1)-(ra+(rb-ra)*t)
        return s.add(f,col,k,op,sym)
    def cur(s,P,r,col,k=.012,op=1,sym=True):
        for i in range(len(P)-1): s.cap(P[i],P[i+1],r[i],r[i+1],col,k if i else k,op,sym)
        return s
    def box(s,c,h,r,col,k=.01,R=None,op=1,sym=True):
        c=A(*c);h=A(*h);R=np.eye(3) if R is None else R
        def f(p): q=np.abs((p-c)@R)-h+r;return np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0)-r
        return s.add(f,col,k,op,sym)
    def ev(s,p,col=False):
        d=None;px=p*[1,1,1];pa=p.copy();pa[:,0]=np.abs(pa[:,0])
        for f,c,k,op,sym in s.q:
            e=f(pa if sym else px)
            if d is None: d=e.copy();C=np.tile(c,(len(p),1)) if col else None;continue
            if op>0:
                h=np.clip(.5+.5*(d-e)/k,0,1);d=d+(e-d)*h-k*h*(1-h)
                if col: hh=np.clip(.5+.5*(d*0+ (h-.5)*2*6),0,1)[:,None];C=C*(1-hh)+c*hh
            elif op<0:
                h=np.clip(.5-.5*(d+e)/k,0,1);d=d+(-e-d)*h+k*h*(1-h)
                if col: hh=np.clip((h-.35)*6,0,1)[:,None];C=C*(1-hh)+c*hh
            else:   # samo malowanie
                if col: hh=np.clip(.5-e/k,0,1)[:,None];C=C*(1-hh)+c*hh
        return (d,C) if col else d
    def mesh(s,lo,hi,h,n,uv='plain',us=6.,rough=.6,ds_=0,raw=0):
        from skimage.measure import marching_cubes
        lo=A(*lo);hi=A(*hi);g=[np.arange(a,b+h,h) for a,b in zip(lo,hi)];sh=tuple(map(len,g));P=np.stack(np.meshgrid(*g,indexing='ij'),-1).reshape(-1,3);d=np.concatenate([s.ev(P[i:i+400000]) for i in range(0,len(P),400000)]).reshape(sh);v,f,_,_=marching_cubes(d,0.,spacing=(h,)*3);v=v+lo;f=np.asarray(f,int);c=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])
        p,t=deci(v,f,n,raw);e=h*.6;N=nz(np.stack([s.ev(p+np.eye(3)[k]*e)-s.ev(p-np.eye(3)[k]*e) for k in range(3)],1));g=np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]])
        if np.sum(g*N[t].mean(1))<0: t=t[:,::-1]
        _,C=s.ev(p,True);C=np.concatenate([C,np.full((len(p),1),rough)],1);return Part(p,N,t,tri_uv(uv,us)(p,N,t),C)
# --------- maski: własny atlas 2048x3072 (24 pola po 512), malowany w maski.py ---------
MW,MH=2048,3072;MC={k:(i%4*512,i//4*512,512,512) for i,k in enumerate('volto_a volto_b volto_c moon sun hare star butterfly cat fox owl bear crow swan goat stork death face'.split())}
MC.update(domino_b=(1024,2048,512,256),domino_c=(1024,2304,512,256),domino_t=(1536,2048,512,256),domino_s=(1536,2304,512,256),turon=(0,2560,1024,512),jaw=(1024,2560,512,512),palec=(1536,2560,512,512));MREG={}
FG=.80   # rozkład pikseli w rzucie F: więcej na przód twarzy
def _cel(x,y,w,h,u,v): e=3.;return np.stack([(x+e+np.clip(u,0,1)*(w-2*e))/MW,1+(y+e+np.clip(v,0,1)*(h-2*e))/MH],-1)
ppl_cel=_cel
def muv(nm,P,q):
    """rzut na pole atlasu: F = rybie oko, P = z przodu, S = z boku; v>1 znaczy drugi atlas"""
    x,y,w,h=MC[nm]
    if q['m']=='F':   # rybie oko: środek pola to czubek nosa, brzeg to tył głowy
        d=P-np.array([0,q.get('yc',0.),q['zc']]);r=np.maximum(np.linalg.norm(d,axis=-1),1e-9);f=np.arccos(np.clip(d[...,2]/r,-1,1));h_=np.maximum(np.hypot(d[...,0],d[...,1]),1e-9);k=.5*np.minimum(f/q['th'],1.)**FG;return _cel(x,y,w,h,.5+k*d[...,0]/h_,.5-k*d[...,1]/h_)
    if q['m']=='S': u=(P[...,2]-q['x0'])/(q['x1']-q['x0'])
    else: u=(P[...,0]-q['x0'])/(q['x1']-q['x0'])
    return _cel(x,y,w,h,u,(q['y1']-P[...,1])/(q['y1']-q['y0']))
def MM(nm,s,lo,hi,h=.0026,n=1700,m='F',zc=-.05,th=PI,yc=0.):
    q=dict(m=m,zc=zc,yc=yc,th=th,x0=lo[0],x1=hi[0],y0=lo[1],y1=hi[1],z0=lo[2],z1=hi[2]);
    if m=='S': q['xa'],q['x0'],q['x1']=hi[0],lo[2],hi[2]
    MREG[nm]=(s,q)
    if os.environ.get('MREG'): return None
    p=s.mesh(lo,hi,h,n,raw=1);p.uv=muv(nm,p.P[p.T],q);p.C[:]=(1,1,1,.6);return p
# --------- składanie i eksport ---------
def merge(L):
    """łączy części w jedną siatkę (narożniki -> unikalne wierzchołki)"""
    P=[];N=[];U=[];C=[];X=[];W=[]
    for p in L: t=p.T;P.append(p.P[t].reshape(-1,3));N.append(p.N[t].reshape(-1,3));U.append(p.uv.reshape(-1,2));C.append(p.C[t].reshape(-1,4));X.append(p.sway[t].reshape(-1));W.append(p.W[t].reshape(-1,len(BN)) if p.W is not None else np.zeros((t.size,len(BN))))
    P,N,U,C,X,W=map(np.concatenate,(P,N,U,C,X,W));K=np.round(np.concatenate([P*5000,N*60,U*4096,C*200,X[:,None]*50],1)).astype(np.int64);_,fi,inv=np.unique(K,axis=0,return_index=True,return_inverse=True);return P[fi],N[fi],U[fi],C[fi],X[fi],W[fi],inv.reshape(-1,3)
def ao(P,N,T,n=72,floor=True):
    import trimesh
    V=P;F=T
    if floor: k=len(V);V=np.concatenate([V,A(-3,-.004,-3,3,-.004,-3,3,-.004,3,-3,-.004,3).reshape(-1,3)]);F=np.concatenate([F,[[k,k+2,k+1],[k,k+3,k+2]]])
    m=trimesh.Trimesh(V,F,process=False);from trimesh.ray.ray_pyembree import RayMeshIntersector as R;ri=R(m,scale_to_box=False);q=np.random.default_rng(1);a=q.random((n,2));r=np.sqrt(a[:,0]);th=2*PI*a[:,1];L=np.stack([r*np.cos(th),r*np.sin(th),np.sqrt(1-a[:,0])],1);u=nz(np.cross(N,np.where(np.abs(N[:,1:2])<.9,A(0,1,0),A(1,0,0))));w=np.cross(N,u);dr=(L[None,:,0,None]*u[:,None]+L[None,:,1,None]*w[:,None]+L[None,:,2,None]*N[:,None]).reshape(-1,3);o=np.repeat(P+N*.004,n,0);h=ri.intersects_any(o,dr);return 1-h.reshape(-1,n).mean(1)
def pose_all(B,parts,P):
    G,T=B.fk(P) if P is not None else (None,None);o=[]
    for p in parts:
        q=Part(p.P,p.N,p.T,p.uv,p.C,p.W,p.sway)
        if p.W is not None and G is not None: q.P,q.N=skin(p.P,p.N,p.W,G,T)
        o.append(q)
    return o
def d16(a): a=np.asarray(a).astype('u2');return np.diff(a.astype(int),prepend=0).astype('u2')
def d8(a): a=np.asarray(a).astype('u1');return np.diff(a.astype(int),prepend=0).astype('u1').tobytes()
def s16(a): a=d16(a);return (a&255).astype('u1').tobytes()+(a>>8).astype('u1').tobytes()
def vorder(T,nv):
    """kolejność trójkątów i wierzchołków pod kompresję"""
    f=np.full(nv,-1);k=0;o=[]
    for v in T.ravel():
        if f[v]<0: f[v]=k;k+=1;o.append(v)
    return f,np.array(o)
def pack(name,meshes,extra={}):
    """meshes: [(nazwa,(P,N,U,C,X,W,T),bones|None)]"""
    H=[];Bf=[]
    for nm,(P,N,U,C,X,W,T),bl in meshes:
        c=P[T].mean(1);T=T[np.lexsort((c[:,0].round(1),c[:,1].round(1)))];f,o=vorder(T,len(P));T=f[T];P,N,U,C,X,W=P[o],N[o],U[o],C[o],X[o],W[o];amb=ao(*(skin(P,N,W,*extra['aop']) if 'aop' in extra else (P,N)),T) if not extra.get('noao') else np.ones(len(P));lo=P.min(0);hi=P.max(0);sz=np.maximum(hi-lo,1e-5);um=float(max(1,np.abs(U).max()));nv=len(P);b=b''
        for k in range(3): b+=s16(np.round((P[:,k]-lo[k])/sz[k]*65535))
        for k in range(3): b+=d8(np.round(np.clip(N[:,k],-1,1)*127).astype(int)&255)
        for k in range(2): b+=s16(np.round(U[:,k]/um*32767).astype(int)&65535)
        for k in range(4): b+=d8(np.round(np.clip(C[:,k],0,1)*255))
        b+=d8(np.round(np.clip(amb,0,1)*255))+d8(np.round(np.clip(X,0,1)*255))
        h=dict(n=nm,v=nv,i=int(T.size),lo=[round(float(v),4) for v in lo],hi=[round(float(v),4) for v in hi],um=um);fq=P[(P[:,1]<.30)&(X<.9)];fq=P if len(fq)<8 else fq;fl,fh=np.percentile(fq,3,0),np.percentile(fq,97,0);h['fp']=[round(float(v),3) for v in((fl[0]+fh[0])/2,(fl[2]+fh[2])/2,(fh[0]-fl[0])/2,(fh[2]-fl[2])/2)]
        if bl is not None:
            M=np.zeros((nv,len(bl)));bi={x:i for i,x in enumerate(bl)}
            for i,x in enumerate(BN):
                y=x
                while y not in bi and y in RIG: y=RIG[y]['parent']
                if y in bi: M[:,bi[y]]+=W[:,i]
            q=np.argsort(-M,1)[:,:4];w=np.take_along_axis(M,q,1);w/=np.maximum(w.sum(1,keepdims=True),1e-6);wi=np.round(w*255).astype(int);wi[:,0]+=255-wi.sum(1)
            for k in range(4): b+=d8(q[:,k])
            for k in range(4): b+=d8(wi[:,k])
            h['sk']=1
        mx=-1;d=np.empty(T.size,int);r=T.ravel()
        hw=np.maximum.accumulate(np.concatenate([[-1],r]))[:-1];d=hw+1-r;b+=(d&255).astype('u1').tobytes()+(d>>8).astype('u1').tobytes();Bf.append(b);H.append(h)
    J=dict(name=name,m=H,**{k:v for k,v in extra.items() if k not in('bin','noao','aop')});bb=extra.get('bin',b'');J['bin']=len(bb);j=json.dumps(J,separators=(',',':')).encode();j+=b' '*(-len(j)%4);raw=struct.pack('<I',len(j))+j+b''.join(Bf)+bb;gz=zapis.gz(raw);zapis.put(OUT+name+'.json',gz,f'Ostatki, postać: {name}. Siatka i kości (tools/ppl.py), gzip, base64.');print(name,'tris',sum(h['i'] for h in H)//3,'v',sum(h['v'] for h in H),'gz %.1fk'%(len(gz)/1000),flush=True)
