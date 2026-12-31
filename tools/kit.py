# Zestaw budowlany: geometria + próbki światła. Epoki: 1=TERAZ, 2=WTEDY, 3=obie.
import numpy as np, math, json, os, subprocess, io, zapis
import mapbox_earcut as ear
from shapely.geometry import Polygon, box as sbox
from shapely.ops import unary_union
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, distance_transform_edt
W='/home/user/w/'; OUT=os.environ.get('OUT','/home/user/noce/assets/z/'); TMP=W+'tmp/'; os.makedirs(TMP,exist_ok=True); os.makedirs(OUT,exist_ok=True)
PI=math.pi; A3=lambda *a:np.array(a,float)
X=A3(1,0,0);Y=A3(0,1,0);Zz=A3(0,0,1)
rng=np.random.default_rng(7)
def nz(v): v=np.asarray(v,float); return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-12)
MATS={}   # nazwa -> (albedo teraz, albedo wtedy, metry na powtórzenie, flagi)
def mat(name,aN=.45,aT=None,m=2.0,flag=0): MATS[name]=(aN,aT if aT is not None else aN,m,flag); return name
class Zone:
    def __init__(s,name,size=1024,dens=24):
        s.name=name;s.size=size;s.dens=dens;s.parts=[];s.charts=[];s.lights=[];s.beams=[];s.flames=[];s.solids=[];s.floors=[];s.marks={};s.objs={};s.cur=None;s.extra=[];s.box=None;s.cam=None;s.snow=0;s.rose=None;s.keyN=.85;s.keyT=1.05
Z=None
def zone(name,size=1024,dens=24):
    global Z; Z=Zone(name,size,dens); return Z
def cur(): return Z
class obj:   # osobny ruchomy obiekt w strefie (drzwi, wskazówka), ma własny układ i światło z sondy
    def __init__(s,name,x=0,y=0,z=0,ry=0): s.n=name;s.t=(x,y,z,ry)
    def __enter__(s): Z.cur=s.n; Z.objs[s.n]=list(s.t); return s
    def __exit__(s,*a): Z.cur=None
def add(mat,pos,nrm,uv,idx,era=3,mode='V',chart=None,cuv=None,occ=1,bias=.012):
    pos=np.asarray(pos,float).reshape(-1,3);nrm=np.asarray(nrm,float).reshape(-1,3);uv=np.asarray(uv,float).reshape(-1,2);idx=np.asarray(idx,int).reshape(-1,3)
    if len(idx)==0: return
    Z.parts.append(dict(mat=mat,pos=pos,nrm=nrm,uv=uv,idx=idx,era=era,mode='D' if Z.cur else mode,obj=Z.cur,chart=chart,cuv=cuv,occ=occ,bias=bias,tag=getattr(Z,'tag',None)))
def ringpts(g): return [np.array(g.exterior.coords)[:-1]]+[np.array(i.coords)[:-1] for i in g.interiors]
def poly(mat,O,U,V,shape,era=3,uvs=None,uvo=(0,0),q=1.,occ=1,uvr=0,lit='L',maxe=None):
    """płaski wielokąt (shapely albo lista pkt w metrach) w płaszczyźnie O+U*u+V*v, normalna U x V"""
    O=np.asarray(O,float);U=np.asarray(U,float);V=np.asarray(V,float);N=np.cross(U,V)
    if not hasattr(shape,'geom_type'): shape=Polygon(shape)
    gs=[shape] if shape.geom_type=='Polygon' else [g for g in getattr(shape,'geoms',[]) if g.geom_type=='Polygon']
    m=MATS[mat][2]
    for g in gs:
        if g.area<1e-5: continue
        g=g.simplify(1e-5);rs=ringpts(g);P=np.concatenate(rs);ends=np.cumsum([len(r) for r in rs]).astype(np.uint32)
        T=ear.triangulate_float64(P,ends).reshape(-1,3).astype(int)
        a,b,c=P[T[:,0]],P[T[:,1]],P[T[:,2]];ar=(b[:,0]-a[:,0])*(c[:,1]-a[:,1])-(b[:,1]-a[:,1])*(c[:,0]-a[:,0]);T=T[np.abs(ar)>1e-9];ar=ar[np.abs(ar)>1e-9];T[ar<0]=T[ar<0][:,::-1]
        pos=O+P[:,:1]*U+P[:,1:]*V;uv=P if uvs is None else P
        k=1/(uvs or m);uv=P*k+np.asarray(uvo)
        if uvr: uv=uv[:,::-1]
        mn,mx=P.min(0),P.max(0);ch=None;cuv=None
        if not Z.cur and lit=='L':
            ch=len(Z.charts);Z.charts.append(dict(mat=mat,O=O,U=U,V=V,N=N,mn=mn,mx=mx,g=g,era=era,q=q));cuv=P-mn
        add(mat,pos,np.repeat(N[None],len(P),0),uv,T,era,'L' if ch is not None else 'V',ch,cuv,occ)
def rect(mat,O,U,V,w,h,**k): poly(mat,O,U,V,[(0,0),(w,0),(w,h),(0,h)],**k)
def grid(mat,O,U,V,w,h,nu,nv,era=3,**k):  # siatka z oświetleniem w wierzchołkach
    O,U,V=map(lambda a:np.asarray(a,float),(O,U,V));u,v=np.meshgrid(np.linspace(0,w,nu+1),np.linspace(0,h,nv+1));u=u.ravel();v=v.ravel();P=O+u[:,None]*U+v[:,None]*V
    I=[];n=nu+1
    for j in range(nv):
        for i in range(nu): a=j*n+i;I+=[[a,a+1,a+n+1],[a,a+n+1,a+n]]
    add(mat,P,np.repeat(np.cross(U,V)[None],len(P),0),np.stack([u,v],1)/MATS[mat][2],I,era,**k)
def arcpts(cx,cy,rx,ry,a0,a1,n): t=np.linspace(a0,a1,n+1); return [(cx+rx*math.cos(a),cy+ry*math.sin(a)) for a in t]
def hg(t,k=.45): t=min(1.,abs(t));return math.sqrt(max(0.,1-((t+k)/(1+k))**2))/math.sqrt(1-(k/(1+k))**2)
def opshape(o):  # obrys otworu w układzie ściany
    u,w,h,y=o['u'],o['w'],o['h'],o.get('y',0);a=o.get('arch',0);l,r=u-w/2,u+w/2
    if not a: return Polygon([(l,y),(r,y),(r,y+h),(l,y+h)])
    if o.get('pt'): top=y+h-a;n=9;return Polygon([(l,y),(r,y)]+[(u+w/2*(1-i/n),top+a*hg(1-i/n)) for i in range(n)]+[(u-w/2*i/n,top+a*hg(i/n)) for i in range(n+1)])
    if a==1: rise=w/2
    else: rise=a
    n=o.get('n',14);top=y+h-rise
    return Polygon([(l,y),(r,y)]+arcpts(u,top,w/2,rise,0,PI,n))
def outline(o):
    """obrys otworu zawsze zgodnie z zegarem, żeby ościeża patrzyły do środka"""
    R=np.array(opshape(o).exterior.coords)[:-1];x,y=R[:,0],R[:,1]
    return R[::-1] if np.sum(x*np.roll(y,-1)-np.roll(x,-1)*y)>0 else R
def wall(mat,a,b,y0,y1,ops=(),era=3,cut=None,solid_=True,rev=None,revmat=None,q=1.,extra=None,uvs=None,uvo=(0,0)):
    """ściana od a do b (x,z), patrząc z wnętrza od lewej do prawej; otwory z głębokością ościeża"""
    a=np.asarray(a,float);b=np.asarray(b,float);L=np.linalg.norm(b-a);d=(b-a)/L;U=A3(d[0],0,d[1]);O=A3(a[0],y0,a[1]);N=np.cross(U,Y)
    sh=sbox(0,0,L,y1-y0)
    if ops: sh=sh.difference(unary_union([opshape(o) for o in ops if not o.get('blind')]))
    if cut is not None: sh=sh.difference(cut)
    if extra is not None: sh=sh.union(extra)
    poly(mat,O,U,Y,sh,era=era,q=q,uvs=uvs,uvo=uvo)
    for o in ops:
        if o.get('blind'): continue
        dp=o.get('d',.5)
        if dp<=0: continue
        rm=o.get('rm',revmat or mat);e=o.get('era',era);R=outline(o);n=len(R)
        for i in range(n):
            p,r=R[i],R[(i+1)%n];l=np.linalg.norm(r-p)
            if o.get('y',0)<=1e-6 and abs(p[1])<1e-6 and abs(r[1])<1e-6: continue   # próg drzwi
            e1=(U*(r-p)[0]+Y*(r-p)[1])/l
            if l>.3: rect(rm,O+U*p[0]+Y*p[1]-N*dp,e1,N,l,dp,era=e,q=q)      # patrzy do środka otworu
        if o.get('arch'):  # łuk: siatka
            ar=[p for p in R if p[1]>=o.get('y',0)+o['h']-(o['w']/2 if o['arch']==1 else o['arch'])-1e-6]
            strip(rm,[O+U*p[0]+Y*p[1] for p in ar],-N*dp,era=e,inward=O+U*o['u']+Y*(o.get('y',0)+o['h']/3))
    if solid_:
        iv=[(0,L)]
        for o in ops:
            if o.get('y',0)<.7 and o['h']>1.6 and o.get('kind')!='window' and not o.get('blind'):
                l,r=o['u']-o['w']/2,o['u']+o['w']/2;nv=[]
                for s,t in iv:
                    if r<=s or l>=t: nv.append((s,t))
                    else:
                        if l>s: nv.append((s,l))
                        if r<t: nv.append((r,t))
                iv=nv
        for s,t in iv:
            p=a+d*s;q_=a+d*t;n2=np.array([N[0],N[2]]);c=[p,q_,p-n2*.4,q_-n2*.4];c=np.array(c);solid(c[:,0].min(),c[:,0].max(),c[:,1].min(),c[:,1].max(),y0,y1,era)
def strip(mat,pts,ext,era=3,inward=None,uvm=None):
    """pas z punktów pts wyciągnięty o wektor ext; gładki"""
    P=np.asarray(pts,float);n=len(P);ext=np.asarray(ext,float);m=uvm or MATS[mat][2];l=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))])
    sg=np.diff(P,axis=0);fn=nz(np.cross(sg,ext));vn=np.zeros_like(P);vn[:-1]+=fn;vn[1:]+=fn;vn=nz(vn);k=max(1,int(np.linalg.norm(ext)/.5));flip=False
    if inward is not None and np.sum(vn[n//2]*(np.asarray(inward)-P[n//2]))<0: vn=-vn;flip=True
    pos=[];nn=[];uv=[];I=[]
    for j in range(k+1): pos.append(P+ext*j/k);nn.append(vn);uv.append(np.stack([l,np.full(n,np.linalg.norm(ext)*j/k)],1)/m)
    for j in range(k):
        for i in range(n-1):
            a=j*n+i;b=a+1;c=a+n;e=c+1;t=[[a,b,e],[a,e,c]]
            I+= t if not flip else [[x[0],x[2],x[1]] for x in t]
    pos=np.concatenate(pos);nn=np.concatenate(nn)
    # sprawdź zwrot trójkątów
    I=np.array(I);g=np.cross(pos[I[:,1]]-pos[I[:,0]],pos[I[:,2]]-pos[I[:,0]]);bad=np.sum(g*nn[I[:,0]],1)<0;I[bad]=I[bad][:,::-1]
    add(mat,pos,nn,np.concatenate(uv),I,era)
def profnorm(pr,closed=False,ang=38):
    """profil 2D -> punkty z normalnymi (powielone na ostrych krawędziach); normalna = prawa strona kierunku"""
    P=np.asarray(pr,float);S=np.diff(P,axis=0);n=nz(np.stack([S[:,1],-S[:,0]],1));out=[];seg=[];ca=math.cos(math.radians(ang))
    for i in range(len(S)):
        a=n[i].copy();b=n[i].copy()
        if i>0 and n[i]@n[i-1]>ca: a=n[i]+n[i-1]
        if i<len(S)-1 and n[i]@n[i+1]>ca: b=n[i]+n[i+1]
        k=len(out);out+=[(P[i],nz(a)),(P[i+1],nz(b))];seg.append((k,k+1))
    return np.array([o[0] for o in out]),np.array([o[1] for o in out]),seg
def sweep(mat,O,U,V,pts,prof,closed=False,era=3,maxs=.8,cap=True,uvm=None,flip=False,mode='V'):
    """przeciąga profil (s: w lewo od ścieżki w płaszczyźnie, t: wzdłuż normalnej UxV) po łamanej pts w płaszczyźnie O,U,V"""
    pr_=np.asarray(prof,float)
    if not flip and len(pr_)>2 and abs(pr_[0,1])<.051 and abs(pr_[-1,1])<.051 and pr_[:,1].min()>=-1e-6 and pr_[-1,0]-pr_[0,0]>.015: prof=[tuple(v) for v in pr_[::-1]]   # listwa na płaszczyźnie zawsze patrzy wzdłuż UxV
    O,U,V=map(lambda a:np.asarray(a,float),(O,U,V));N=np.cross(U,V);P=np.asarray(pts,float);n=len(P);m=uvm or MATS[mat][2]
    if closed: E=np.roll(P,-1,0)-P
    else: E=np.diff(P,axis=0)
    L=np.linalg.norm(E,axis=1);D=E/L[:,None];lf=np.stack([-D[:,1],D[:,0]],1);pp,pn,sg=profnorm(prof)
    if flip: pn=-pn
    nseg=len(E);pos=[];nn=[];uv=[];I=[];base=0;run=0;pl=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(pp,axis=0),axis=1))])
    def off(i,s):  # przesunięcie węzła i na odległość s z ukosem
        if closed: a=lf[(i-1)%nseg];b=lf[i%nseg]
        elif i==0: a=b=lf[0]
        elif i==nseg: a=b=lf[-1]
        else: a=lf[i-1];b=lf[i]
        q=a+b;q=q/max(q@q,1e-6)*2;return P[i%n]+np.outer(s,q)
    for i in range(nseg):
        a=off(i,pp[:,0]);b=off(i+1,pp[:,0]);k=max(1,int(math.ceil(L[i]/maxs)))
        nl=pn[:,:1]*lf[i][None];n3=nl[:,:1]*U+nl[:,1:]*V+pn[:,1:]*N
        for j in range(k+1):
            q=a+(b-a)*j/k;pos.append(O+q[:,:1]*U+q[:,1:]*V+pp[:,1:]*N);nn.append(n3);uv.append(np.stack([np.full(len(pp),run+L[i]*j/k),pl],1)/m)
        for j in range(k):
            for (s,t) in sg: a0=base+j*len(pp);I+=[[a0+s,a0+len(pp)+s,a0+len(pp)+t],[a0+s,a0+len(pp)+t,a0+t]]
        base+=(k+1)*len(pp);run+=L[i]
    pos=np.concatenate(pos);nn=np.concatenate(nn);I=np.array(I);g=np.cross(pos[I[:,1]]-pos[I[:,0]],pos[I[:,2]]-pos[I[:,0]]);bad=np.sum(g*nn[I[:,0]],1)<0;I[bad]=I[bad][:,::-1]
    add(mat,pos,nn,np.concatenate(uv),I,era,mode)
    if cap and not closed:
        for i,sn in((0,-1),(nseg,1)):
            q=off(i,np.asarray(prof)[:,0]);ps=np.asarray(prof,float);pp3=O+q[:,:1]*U+q[:,1:]*V+ps[:,1:]*N;dd=D[0] if i==0 else D[-1];nd=(U*dd[0]+V*dd[1])*sn
            try: T=ear.triangulate_float64(ps,np.array([len(ps)],np.uint32)).reshape(-1,3).astype(int)
            except Exception: continue
            if len(T)==0: continue
            g=np.cross(pp3[T[:,1]]-pp3[T[:,0]],pp3[T[:,2]]-pp3[T[:,0]]);bad=g@nd<0;T[bad]=T[bad][:,::-1];add(mat,pp3,np.repeat(nd[None],len(ps),0),ps/m,T,era)
def hsweep(mat,y,pts,prof,closed=True,**k):
    """gzyms: pts (x,z) w kolejności tak, by wnętrze pokoju było po lewej od kierunku marszu patrząc z góry (oś x w prawo, z w dół)"""
    # płaszczyzna pozioma: U=x, V=-z => N=y
    sweep(mat,(0,y,0),X,-Zz,[(p[0],-p[1]) for p in pts],prof,closed,**k)
def room_loop(x0,x1,z0,z1): return [(x0,z1),(x1,z1),(x1,z0),(x0,z0)]     # przeciwnie do zegara w (x,-z): wnętrze po lewej
def rot(P,rx=0,ry=0,rz=0):
    P=np.asarray(P,float)
    if rz: c,s=math.cos(rz),math.sin(rz);P=P@np.array([[c,s,0],[-s,c,0],[0,0,1]])
    if rx: c,s=math.cos(rx),math.sin(rx);P=P@np.array([[1,0,0],[0,c,s],[0,-s,c]])
    if ry: c,s=math.cos(ry),math.sin(ry);P=P@np.array([[c,0,-s],[0,1,0],[s,0,c]])
    return P
def lathe_mesh(prof,n=12,ang=38,a0=0,a1=2*PI,flute=None):
    pp,pn,sg=profnorm(prof,ang=ang);full=abs(a1-a0-2*PI)<1e-6;t=np.linspace(a0,a1,n+1);pos=[];nn=[];uv=[];I=[];k=len(pp)
    pl=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(pp,axis=0),axis=1))])
    for i,a in enumerate(t):
        c,s=math.cos(a),math.sin(a);r=pp[:,0]
        if flute: r=r*(1-flute[1]*(0.5+0.5*math.cos(a*flute[0]))*((pp[:,1]>flute[2])&(pp[:,1]<flute[3])))
        pos.append(np.stack([r*c,pp[:,1],-r*s],1));nn.append(np.stack([pn[:,0]*c,pn[:,1],-pn[:,0]*s],1));uv.append(np.stack([np.full(k,a*max(.05,np.abs(pp[:,0]).mean())),pl],1))
    for i in range(n):
        for(s,e)in sg: a=i*k;I+=[[a+s,a+k+s,a+k+e],[a+s,a+k+e,a+e]]
    pos=np.concatenate(pos);nn=np.concatenate(nn);I=np.array(I);g=np.cross(pos[I[:,1]]-pos[I[:,0]],pos[I[:,2]]-pos[I[:,0]]);ok=np.linalg.norm(g,axis=1)>1e-10;I=I[ok];g=g[ok]
    # normalna na zewnątrz profilu: profil z dołu do góry => prawa strona
    nn=-nn if np.sum(nn[:, 0]*pos[:,0]+nn[:,2]*pos[:,2])<0 else nn
    bad=np.sum(g*nn[I[:,0]],1)<0;I[bad]=I[bad][:,::-1];return pos,nn,np.concatenate(uv),I
def put(mat,mesh,x=0,y=0,z=0,ry=0,s=1.,rx=0,rz=0,era=3,uvm=None,occ=1,bias=.012):
    P,N,UV,I=mesh;s=np.asarray(s,float)*np.ones(3);add(mat,rot(P*s,rx,ry,rz)+A3(x,y,z),nz(rot(N/s,rx,ry,rz)),UV/(uvm or MATS[mat][2]),I,era,occ=occ,bias=bias)
def lathe(mat,x,y,z,prof,n=12,era=3,**k): put(mat,lathe_mesh(prof,n,**{q:k.pop(q) for q in('ang','a0','a1','flute') if q in k}),x,y,z,era=era,**k)
def box_mesh(sx,sy,sz,sub=.9,faces='xXyYzZ'):
    P=[];N=[];UV=[];I=[];b=0
    for f,(n,u,v,w,h,d) in dict(X=(X,-Zz,Y,sz,sy,sx),x=(-X,Zz,Y,sz,sy,sx),Y=(Y,X,-Zz,sx,sz,sy),y=(-Y,X,Zz,sx,sz,sy),Z=(Zz,X,Y,sx,sy,sz),z=(-Zz,-X,Y,sx,sy,sz)).items():
        if f not in faces: continue
        nu,nv=max(1,math.ceil(w/sub)),max(1,math.ceil(h/sub));a,c=np.meshgrid(np.linspace(-w/2,w/2,nu+1),np.linspace(-h/2,h/2,nv+1));a=a.ravel();c=c.ravel();P.append(n*d/2+a[:,None]*u+c[:,None]*v);N.append(np.repeat(n[None],len(a),0));UV.append(np.stack([a+w/2,c+h/2],1))
        for j in range(nv):
            for i in range(nu): q=b+j*(nu+1)+i;I+=[[q,q+1,q+nu+2],[q,q+nu+2,q+nu+1]]
        b+=len(a)
    return np.concatenate(P),np.concatenate(N),np.concatenate(UV),np.array(I)
def box(mat,x,y,z,sx,sy,sz,ry=0,era=3,rx=0,rz=0,sub=.9,faces='xXyYzZ',sol=False,**k):
    """środek podstawy w (x,y,z)"""
    P,N,UV,I=box_mesh(sx,sy,sz,sub,faces);put(mat,(P+A3(0,sy/2,0),N,UV,I),x,y,z,ry,1,rx,rz,era,**k)
    if sol: osolid(x,z,sx/2,sz/2,ry,y,y+sy,era)
def merge(ms):
    P=[];N=[];UV=[];I=[];b=0
    for p,n,u,i in ms: P.append(p);N.append(n);UV.append(u);I.append(np.asarray(i)+b);b+=len(p)
    return np.concatenate(P),np.concatenate(N),np.concatenate(UV),np.concatenate(I)
def move(m,x=0,y=0,z=0,ry=0,s=1.,rx=0,rz=0):
    P,N,U,I=m;s=np.asarray(s,float)*np.ones(3);return rot(P*s,rx,ry,rz)+A3(x,y,z),nz(rot(N/s,rx,ry,rz)),U,I
def solid(x0,x1,z0,z1,y0,y1,era=3,tag=None): Z.solids.append([round(float(v),3) for v in(x0,x1,z0,z1,y0,y1)]+[era,tag or 0])
def osolid(cx,cz,hx,hz,ry,y0,y1,era=3,tag=None):
    if abs(math.sin(2*ry))<.02:
        if abs(math.cos(ry))<.5: hx,hz=hz,hx
        return solid(cx-hx,cx+hx,cz-hz,cz+hz,y0,y1,era,tag)
    Z.solids.append([round(float(v),3) for v in(cx,cz,hx,hz,y0,y1)]+[era,tag or 0,round(float(ry),4)])
def csolid(cx,cz,r,y0,y1,era=3,tag=None): Z.solids.append([round(float(v),3) for v in(cx,cz,r,-1,y0,y1)]+[era,tag or 0])
def floor(x0,x1,z0,z1,y,era=3,kind='wood'): Z.floors.append([x0,x1,z0,z1,y,y,0,era,kind])
def ramp(x0,x1,z0,z1,ya,yb,axis,era=3,kind='wood'): Z.floors.append([x0,x1,z0,z1,ya,yb,axis,era,kind])   # axis 1: ya przy x0; 2: ya przy z0
def mark(n,x,y,z,ry=0): Z.marks[n]=[round(float(v),3) for v in(x,y,z,ry)]
def candle(x,y,z,I=1.,flame=1,size=1.): Z.lights.append((x,y,z,.02,I));
def flame(x,y,z,s=1.): Z.flames.append([round(float(v),3) for v in(x,y,z,s)])
def lit(x,y,z,I=1.,s=1.): candle(x,y+.02,z,I);flame(x,y,z,s)
def beam(x,y,z,r,d,spread=.05,I=1.): d=nz(d);Z.beams.append((x,y,z,r,*d,spread,I))
# ---------- pieczenie i eksport ----------
MOON=nz(A3(-.52,.74,.42))
def pack(ch,size,dens):
    """pakowanie prostokątów metodą linii horyzontu; zwraca skalę, przy której się mieszczą"""
    for k in range(40):
        R=[];ok=True
        for i,c in enumerate(ch):
            w,h=(c['mx']-c['mn'])*dens*c['q'];w,h=int(math.ceil(w))+4,int(math.ceil(h))+4;R.append((max(w,h),min(w,h),i,w<h))
        R.sort(key=lambda r:(-r[1],-r[0]));sk=[(0,0,size)];pos={}
        for L,H,i,tr in R:
            best=None
            for (w,h,t) in((L,H,tr),(H,L,not tr)):
                if w>size or h>size: continue
                for a in range(len(sk)):
                    x=sk[a][0]
                    if x+w>size: break
                    y=0;b=a;r=w
                    while r>0 and b<len(sk): y=max(y,sk[b][1]);r-=sk[b][2]-(0);b+=1
                    if y+h<=size and(best is None or (y+h,x)<best[0]): best=((y+h,x),x,y,w,h,t)
            if best is None: ok=False;break
            _,x,y,w,h,t=best;pos[i]=(x,y,w,h,t);ns=[]
            for(sx,sy,sw)in sk:
                if sx+sw<=x or sx>=x+w: ns.append((sx,sy,sw))
                else:
                    if sx<x: ns.append((sx,sy,x-sx))
                    if sx+sw>x+w: ns.append((x+w,sy,sx+sw-x-w))
            ns.append((x,y+h,w));ns.sort();m=[ns[0]]
            for s in ns[1:]:
                if s[1]==m[-1][1]: m[-1]=(m[-1][0],s[1],m[-1][2]+s[2])
                else: m.append(s)
            sk=m
        if ok: return dens,pos
        dens*=.955
    raise Exception('lightmapa za mała')
def bake(rays=64,nd=16,quality=1.,occl=(),moonI=1.,skyTop=.05,skyHor=.1,skyGround=.02,skyThen=.5,moonSize=.018,moon=None,only=None,verbose=1):
    z=Z;
    if getattr(z,'lawn',None): lawn_grid()
    size=int(z.size*quality)//4*4;dens,pos=pack(z.charts,size,z.dens*quality) if z.charts else (1,{})
    SP=[];SN=[];SE=[];SB=[];cm=[]
    for i,c in enumerate(z.charts):
        x,y,w,h,t=pos[i];cw,chh=(h,w) if t else (w,h);d=dens*c['q'];im=Image.new('L',(cw,chh),0);dr=ImageDraw.Draw(im);g=c['g']
        f=lambda r:[tuple((np.array(p)-c['mn'])*d+1.5) for p in r.coords]
        dr.polygon(f(g.exterior),fill=1,outline=1)
        for r in g.interiors: dr.polygon(f(r),fill=0)
        M=np.array(im)>0;jj,ii=np.nonzero(M);uv=(np.stack([ii,jj],1)-1.5)/d;uv=np.clip(uv,.004,(c['mx']-c['mn'])-.004)+c['mn']
        SP.append(c['O']+uv[:,:1]*c['U']+uv[:,1:]*c['V']);SN.append(np.repeat(c['N'][None],len(uv),0));SE.append(np.full(len(uv),c['era']));SB.append(np.full(len(uv),.004));cm.append((M,ii,jj,x,y,cw,chh,t))
    nl=sum(map(len,SP));vs=[]
    for p in z.parts:
        if p['mode'] not in('V','G'): continue
        SP.append(p['pos']);SN.append(p['nrm']);SE.append(np.full(len(p['pos']),p['era']));SB.append(np.full(len(p['pos']),p['bias']));vs.append(p)
    # sondy: siatka co 1.5 m w obrysie strefy
    pr=getattr(z,'probes',None);np_=0
    if pr is not None:
        for n in(Y,-Y,X,-X,Zz,-Zz): SP.append(pr);SN.append(np.repeat(n[None],len(pr),0));SE.append(np.full(len(pr),3));SB.append(np.zeros(len(pr)));np_+=len(pr)
    SP=np.concatenate(SP).astype('f4');SN=np.concatenate(SN).astype('f4');SE=np.concatenate(SE).astype('i4');SB=np.concatenate(SB).astype('f4')
    tri=[]
    for src in [z,*occl]:
        for p in src.parts:
            if not p['occ'] or p['obj'] or p['mat']=='paper': continue   # papier lampionu przepuszcza światło swojej świecy
            a=MATS[p['mat']];q=np.zeros(len(p['idx']),dtype=[('p','f4',9),('n','u1'),('t','u1'),('e','u1'),('f','u1')]);q['p']=p['pos'][p['idx']].reshape(-1,9);q['n']=int(a[0]*255);q['t']=int(a[1]*255);q['e']=p['era'];q['f']=a[3];tri.append(q)
    tri=np.concatenate(tri);L=np.array([(*l[:3],l[3],l[4],0,0,0,0) for l in z.lights],'f4').reshape(-1,9);B=np.array(z.beams,'f4').reshape(-1,9)
    smp=np.zeros(len(SP),dtype=[('p','f4',3),('n','f4',3),('b','f4'),('e','i4')]);smp['p']=SP;smp['n']=SN;smp['b']=SB;smp['e']=SE
    m=MOON if moon is None else nz(moon);fn=TMP+z.name
    with open(fn+'.bin','wb') as f:
        f.write(np.array([len(tri),len(smp),len(L),len(B)],'i4').tobytes()+np.array([*m,moonSize,moonI,skyTop,skyHor,skyGround,skyThen],'f4').tobytes()+np.array([0],'i4').tobytes());f.write(tri.tobytes()+L.tobytes()+B.tobytes()+smp.tobytes())
    r=subprocess.run([W+'bake',fn+'.bin',fn+'.out',str(rays),str(nd)],capture_output=True,text=True)
    if verbose: print(z.name,r.stderr.strip(),'dens %.1f/m'%dens,flush=True)
    O=np.fromfile(fn+'.out','f4').reshape(-1,6);os.remove(fn+'.bin');os.remove(fn+'.out')
    if os.environ.get('DIAG'):   # powierzchnie bez światła: zwykle odwrócone ściany albo coś schowanego w murze
        kk=0;nz_=[];A_=[]
        for i,(M,ii,jj,*_r) in enumerate(cm):
            o=O[kk:kk+len(ii)];kk+=len(ii);c=z.charts[i];A_.append((c,float(np.median(o[:,0]+o[:,1]+o[:,2])),float(np.median(o[:,3]+o[:,4]+o[:,5]*.6)),len(ii)/c['d']**2 if 'd' in c else 0))
        m1=np.median([a[1] for a in A_ if a[0]['era']&1]);m2=np.median([a[2] for a in A_ if a[0]['era']&2]);print('  DIAG mediana TERAZ %.4f WTEDY %.4f'%(m1,m2))
        for c,l1,l2,ar in A_:
            e=c['era'];w_=(c['mx']-c['mn']);S_=float(w_[0]*w_[1]);b1=bool(e&1) and l1<m1*.015;b2=bool(e&2) and l2<m2*.015
            if S_>.6 and (b2 if e&2 else b1 and m1>1e-3): p_=c['O']+c['U']*(c['mn'][0]+w_[0]/2)+c['V']*(c['mn'][1]+w_[1]/2);print("  CZARNE",c.get("mat"),'era',e,'środek',p_.round(1),'rozmiar',w_.round(1),'normalna',np.round(c['N'],1),'%.5f %.5f'%(l1,l2))
        raise SystemExit
    img=np.zeros((size,size,3),'f4');msk=np.zeros((size,size),bool);k=0
    for i,(M,ii,jj,x,y,cw,chh,t) in enumerate(cm):
        o=O[k:k+len(ii)];k+=len(ii);T=np.zeros((chh,cw,3),'f4');mk=M.astype('f4');bl=gaussian_filter(mk,1.3)+1e-6
        for c,(dc,ic) in enumerate(((0,1),(None,2),(3,4))):
            q=np.zeros((chh,cw),'f4');q[jj,ii]=o[:,ic]+(o[:,5]*.6 if c==2 else 0);q=gaussian_filter(q,1.3)/bl*mk
            if dc is not None: e=np.zeros((chh,cw),'f4');e[jj,ii]=o[:,dc];q=q+e
            T[:,:,c]=q
        if t: T=T.transpose(1,0,2);M=M.T
        hh,ww=M.shape;s=img[y:y+hh,x:x+ww];s[M]=T[M];msk[y:y+hh,x:x+ww]|=M;z.charts[i]['at']=(x,y,t)
    if z.charts:
        _,(iy,ix)=distance_transform_edt(~msk,return_indices=True);img=img[iy,ix]
    for p in vs:
        o=O[k:k+len(p['pos'])];k+=len(o);v=np.stack([o[:,0]+o[:,1],o[:,2],o[:,3]+o[:,4]+o[:,5]*.6],1)
        # wygładzenie szumu: wspólne pozycje o zbliżonej normalnej
        key=np.round(np.concatenate([p['pos']*200,p['nrm']*2.2],1)).astype(int);_,inv=np.unique(key,axis=0,return_inverse=True);inv=inv.ravel();s=np.zeros((inv.max()+1,3));np.add.at(s,inv,v);cn=np.bincount(inv);p['light']=(s/cn[:,None])[inv];p['light'][:,2]=3.2*(1-np.exp(-p['light'][:,2]/3.2))
        if 'lf' in p: p['light']=p['light'][p['lf']]   # nasady gałęzi tkwią w pniu: biorą światło z następnego pierścienia
    if np_:
        o=O[k:].reshape(6,-1,6);z.probeL=np.stack([o[:,:,0]+o[:,:,1],o[:,:,2],o[:,:,3]+o[:,:,4]+o[:,:,5]*.6],2)
    img[...,2]=3.2*(1-np.exp(-img[...,2]/3.2));z.img=img;z.msk=msk;z.dens_=dens;z.sz=size;return z
def lawn(poly_,hf=None,terr=None,ytop=.16,step=.5):
    """trawnik do obsadzenia trawą w grze (src/trawa.js) i do zmieszania trawy ze żwirem na brzegach ścieżek. hf: wysokość terenu, terr: jej zapis dla shadera"""
    Z.lawn=dict(g=poly_,step=step,y=ytop,hf=hf,terr=terr)
LW=1.2   # mapa trzyma odległość od brzegu trawnika w granicach +-LW metra
def lawn_grid():
    L=Z.lawn;g=L['g'];x0,z0,x1,z1=[f(v) for f,v in zip((math.floor,math.floor,math.ceil,math.ceil),g.buffer(1.).bounds)];st=L['step'];nx=int((x1-x0)/st);nzz=int((z1-z0)/st);L.update(box=(x0,z0,x1,z1),nx=nx,nz=nzz);xs=x0+(np.arange(nx)+.5)*st;zs=z0+(np.arange(nzz)+.5)*st;gx,gz=np.meshgrid(xs,zs)
    k=4;im=Image.new('L',(nx*2*k,nzz*2*k),0);d=ImageDraw.Draw(im);u=st/2/k;f=lambda r:[((a-x0)/u-.5,(b-z0)/u-.5) for a,b in r.coords]
    for q in ([g] if g.geom_type=='Polygon' else list(g.geoms)):
        if q.geom_type!='Polygon': continue
        t=Image.new('L',im.size,0);td=ImageDraw.Draw(t);td.polygon(f(q.exterior),fill=255)
        for r in q.interiors: td.polygon(f(r),fill=0)
        im=Image.fromarray(np.maximum(np.asarray(im),np.asarray(t)))
    m=np.asarray(im)>127;sd=(np.where(m,distance_transform_edt(m)-.5,.5-distance_transform_edt(~m))*u).astype('f4');sd=np.clip(sd,-LW,LW).reshape(nzz*2,k,nx*2,k).mean((1,3));L['sd']=sd
    P=np.stack([gx.ravel(),np.full(gx.size,L['y']),gz.ravel()],1);h=L.get('hf')
    if h: P[:,1]+=np.array([h(a,c) for a,_,c in P])
    Z.parts.append(dict(mat='black',pos=P,nrm=np.repeat(Y[None],len(P),0),uv=P[:,[0,2]]*0,idx=np.zeros((1,3),int),era=1,mode='G',obj=None,chart=None,cuv=None,occ=0,bias=.02))
def enc16(a,lo,hi): return np.clip(np.round((a-lo)/np.maximum(hi-lo,1e-6)*65535),0,65535).astype('u2')
def export(q=88):
    z=Z;P=np.concatenate([p['pos'] for p in z.parts if not p['obj']]) if z.parts else np.zeros((1,3));lo=P.min(0)-.01;hi=P.max(0)+.01
    sc=[max(1e-3,float(np.percentile(z.img[...,c],99.8))) for c in range(3)] if z.charts else [1,1,1]
    for p in z.parts:
        if 'light' in p and len(p['light']) and p['mode']!='G': sc=[max(sc[c],float(np.percentile(p['light'][:,c],97))) for c in range(3)]
    # wyrównanie ekspozycji między strefami
    lv=[z.img[z.msk]] if z.charts else [p['light'] for p in z.parts if 'light' in p and p['mode']!='G']
    lv=np.concatenate(lv);mN=float(np.minimum(5.5*lv[:,0]+13*lv[:,1],2.5).mean());mT=float(np.minimum(lv[:,2],6).mean());kN=np.clip((z.keyN/max(mN,1e-3))**.8,.3,getattr(z,'capN',15));kT=np.clip((z.keyT/max(mT,1e-3))**.8,.1,9);print('  jasność TERAZ %.3f x%.2f  WTEDY %.3f x%.2f'%(mN,kN,mT,kT));SC=[sc[0]*max(1.,kN**.5),sc[1]*kN,sc[2]*kT]
    if z.charts:
        im=np.clip(np.sqrt(np.clip(z.img/np.array(sc),0,1))*255+rng.random(z.img.shape)-.5,0,255).astype('u1');Image.fromarray(im).save(OUT+z.name+'.jpg',quality=q,subsampling=0,optimize=True)
    if getattr(z,'lawn',None):
        L=z.lawn;p=[p for p in z.parts if p['mode']=='G'][0];c=np.sqrt(np.clip(p['light'][:,:2]/np.array(sc[:2]),0,1)).reshape(L['nz'],L['nx'],2);up=lambda a:np.asarray(Image.fromarray(a.astype('f4')).resize((L['nx']*2,L['nz']*2),Image.BICUBIC));im=np.stack([.5+L['sd']/(2*LW),np.clip(up(c[...,0]),0,1),np.clip(up(c[...,1]),0,1)],2);Image.fromarray(np.round(im*255).astype('u1')).save(OUT+z.name+'_trawa.jpg',quality=93,subsampling=0,optimize=True);S=4.;x0,z0,x1,z1=L['box'];cells=[]
        for j in range(int(math.floor(z0/S)),int(math.ceil(z1/S))):
            for i in range(int(math.floor(x0/S)),int(math.ceil(x1/S))):
                a=L['sd'][max(0,int((j*S-z0)/L['step']*2)):max(0,int(((j+1)*S-z0)/L['step']*2)),max(0,int((i*S-x0)/L['step']*2)):max(0,int(((i+1)*S-x0)/L['step']*2))]
                if a.size and a.max()>-.35: cells.append([i,j])
        z.extra.append(['trawa',[x0,z0,x1,z1],S,cells,L.get('terr') or 0]);print('  trawa',im.shape,'%.0fk'%(os.path.getsize(OUT+z.name+'_trawa.jpg')/1e3),'kratek',len(cells))
    G={}
    cz=getattr(z,'chunks',None);ck=lambda p:0 if cz is None or p['obj'] else int(np.searchsorted(cz,-float(p['pos'][:,2].mean())))
    for p in z.parts: G.setdefault((p['mat'],p['era'],p['mode'],p['obj'],ck(p)),[]).append(p) if p['mode'] not in('H','G') else 0
    groups=[];streams=[];off=0;tot=0
    for(m,era,mode,ob,_c),ps in sorted(G.items(),key=lambda k:str(k[0])):
        pos=np.concatenate([p['pos'] for p in ps]);nr=np.concatenate([p['nrm'] for p in ps]);uvs=[];l2=[]
        for p in ps:
            u=p['uv']*np.array([1.,-1.]);u=u-np.floor(u.min(0)) if len(u) else u;uvs.append(u)
            if mode=='L':
                c=z.charts[p['chart']];x,y,t=c['at'];q2=p['cuv']*z.dens_*c['q']+2.0;q2=q2[:,::-1] if t else q2;l2.append((q2+np.array([x,y]))/z.sz)
            elif mode=='V': l2.append(np.sqrt(np.clip(p['light']/np.array(sc),0,1)))
        uv=np.concatenate(uvs);b=0;I=[]
        for p in ps: I.append(p['idx']+b);b+=len(p['pos'])
        I=np.concatenate(I);
        if ob: l0,h0=pos.min(0)-.001,pos.max(0)+.001
        else: l0,h0=lo,hi
        nv=len(pos);um=max(1.,float(np.abs(uv).max()));
        # kolejność wierzchołków wg użycia -> lepsza kompresja i pamięć podręczna
        u_,fi=np.unique(I.ravel(),return_index=True);o=u_[np.argsort(fi)];rm=np.full(nv,-1);rm[o]=np.arange(len(o));I=rm[I];pos=pos[o];nr=nr[o];uv=uv[o]
        A=[enc16(pos,l0,h0),np.round(np.clip(nz(nr),-1,1)*127).astype('i1'),np.round(uv/um*32767).astype('i2')]
        if mode=='L': A.append(np.round(np.clip(np.concatenate(l2)[o],0,1)*65535).astype('u2'))
        elif mode=='V':
            A.append(np.round(np.concatenate(l2)[o]*255).astype('u1'))
            # numer okrycia na wieszaku: po nim karta graficzna wie, które się kołysze
            tg=any(p.get('tag') is not None for p in ps)
            if tg: A.append(np.concatenate([np.full(len(p['pos']),p.get('tag') if p.get('tag') is not None else 255) for p in ps])[o].astype('u1')[:,None])
        idx=I.ravel().astype('i8');wide=len(o)>65535
        buf=b''
        for a in A:
            for c in range(a.shape[1]):
                w=a[:,c].astype('i8');dl=np.diff(w,prepend=0)
                if a.dtype.itemsize==2: dl=(dl&0xffff).astype('u2');buf+=(dl&255).astype('u1').tobytes()+(dl>>8).astype('u1').tobytes()
                else: buf+=(dl&255).astype('u1').tobytes()
        # indeksy: różnice względem największego dotąd
        mx=np.maximum.accumulate(np.concatenate([[-1],idx]))[:-1]+1;d=(mx-idx).astype('u4')
        for sh in((0,8,16) if wide else (0,8)): buf+=((d>>sh)&255).astype('u1').tobytes()
        g=dict(m=m,e=era,l=mode,v=len(o),i=len(idx),um=round(um,5),w=int(wide))
        if mode=='V' and tg: g['k']=1
        if ob: g['o']=ob;g['lo']=[round(float(v),4) for v in l0];g['hi']=[round(float(v),4) for v in h0]
        else: bb=[pos.min(0),pos.max(0)];g['b']=[round(float(v),2) for v in(*bb[0],*bb[1])]
        groups.append(g);streams.append(buf);tot+=len(I)
    J=dict(name=z.name,lo=[round(float(v),4) for v in lo],hi=[round(float(v),4) for v in hi],sc=[round(s,5) for s in SC],lm=z.sz if z.charts else 0,groups=groups,objs=z.objs,flames=z.flames,solids=z.solids,floors=z.floors,marks=z.marks,extra=z.extra,box=z.box,cam=z.cam,snow=z.snow,rose=z.rose)
    if getattr(z,'probes',None) is not None and hasattr(z,'probeL'): J['probe']=z.pgrid;pl=np.round(np.sqrt(np.clip(z.probeL/np.array(sc),0,1))*255).astype('u1').tobytes()
    else: pl=b''
    js=json.dumps(J,separators=(',',':')).encode();raw=np.array([len(js),len(pl)],'u4').tobytes()+js+pl+b''.join(streams);gz=zapis.gz(raw)
    zapis.put(OUT+z.name+'.json',gz,f'Ostatki, pomieszczenie: {z.name}. Siatka i wypieczone światło (tools/kit.py), gzip, base64.')
    if os.environ.get('STAT'): d={};[d.__setitem__(g['m'],d.get(g['m'],0)+g['i']//3) for g in groups];print('   ',sorted(d.items(),key=lambda t:-t[1])[:14])
    print(z.name,'tris',tot,'gz %.0fk'%(len(gz)/1e3),'grup',len(groups),'jpg %.0fk'%(os.path.getsize(OUT+z.name+'.jpg')/1e3) if z.charts else '',flush=True)
    try:
        import arch;print('  PROPY',' '.join('%s:%d×%d'%(k,v,arch.CNT.get(k,0)) for k,v in sorted(arch.STAT.items(),key=lambda e:-e[1])[:9]),flush=True)
    except Exception as e: print(e)
def probes(x0,x1,z0,z1,ys,step=1.6):
    nx=max(2,int((x1-x0)/step)+1);nzz=max(2,int((z1-z0)/step)+1);xs=np.linspace(x0+.4,x1-.4,nx);zs=np.linspace(z0+.4,z1-.4,nzz)
    Z.probes=np.array([(x,y,z) for y in ys for z in zs for x in xs]);Z.pgrid=dict(x=[round(xs[0],3),round(xs[-1],3),nx],z=[round(zs[0],3),round(zs[-1],3),nzz],y=[round(float(y),3) for y in ys])
