# elementy pałacu; współrzędne wg docs/PLAN.md
from kit import *
import kit
G,U_,B_=1.6,7.6,-2.6
RT={}   # materiały dla przeglądarki
def M(n,now,then,m=2.,aN=.25,aT=.6,flag=0,**k):
    mat(n,aN,aT,m,flag);f=lambda t:dict(zip('tcsrm',(t[0],t[1] if len(t)>1 else '#ffffff',t[2] if len(t)>2 else 1,t[3] if len(t)>3 else 1,t[4] if len(t)>4 else 0)));RT[n]=dict(n=f(now),t=f(then),**k);return n
W1='#ffffff'
M('stucco',('stucco_n',),('stucco',),2.6,.26,.70);M('trim',('trim_n','#d8d2c6'),('trim','#fff6e6'),2.2,.30,.74);M('gold',('gold_n',W1,1,1,.7),('gold',W1,1,1,1),1.2,.14,.55)
M('mwhite',('mwhite_n',),('mwhite',),1.8,.28,.70);M('mred',('mred_n','#c9b7ae'),('mred',),1.6,.10,.20);M('mgreen',('mgreen_n',),('mgreen',),1.6,.08,.12)
M('checker',('checker_n',),('checker',),3.2,.16,.40,gl=1);M('herr',('herr_n',),('herr','#e0c8b0'),2.4,.12,.26,gl=1);M('star',('star_n',),('star',),2.4,.11,.22,gl=1)
for q,a in(('damr',.12),('damg',.12),('damb',.14),('damy',.42),('nurs',.55)): M(q,(q+'_n',),(q,),1.42 if q!='nurs' else 1.7,.15,a)
M('zodiac',('zodiac_n',),('zodiac',),1.,.12,.12);M('books',('books_n','#a39a8e'),('books',),1.45,.06,.12);M('wood',('wood_n',),('wood','#b98f78'),1.6,.09,.14);M('panel',('panel_n',),('panel','#c9a38c'),2.0,.09,.14)
M('runner',('runner_n',),('runner',),1.,.05,.12);M('rug',('rug_n',),('rug',),1.,.05,.14);M('velvet',('velv0','#4a2622'),('velv0','#a01824'),1.6,.06,.12,ds=1);M('velvg',('velv0','#2c3a30'),('velv0','#285a42'),1.6,.06,.10,ds=1);M('velvb',('velv0','#2a3446'),('velv0','#2f5fa8'),1.6,.06,.10,ds=1)
M('filc',('velv0','#8f887c'),('velv0','#a19a8c'),1.6,.05,.10,ds=1)
M('brass',('brass_n',W1,1,1,.8),('brass',W1,1,1,1),.8,.14,.5);M('iron',('iron_n',W1,1,1,.3),('iron',W1,1,1,.6),1.,.06,.08)
M('fac',('fac_n',),('fac',),3.4,.28,.55);M('brick',('brick',),('brick','#dcb8a8'),2.2,.14,.2);M('stone',('stone','#c4c2bc'),('stone',),2.6,.20,.28);M('cellar',('cellar',),('cellar','#fff0dc'),2.4,.14,.2);M('roof',('roof',),('snow','#e6ecf6'),2.4,.08,.75)
M('gravel',('gravel','#a4a9ae'),('snow',),3.,.16,.8,u=3.);M('leaves',('leaves',),('snow',),2.4,.10,.8);M('snow',('snow',),('snow',),3.,.8,.8);M('cobble',('cobble',),('snow',W1,.6),2.2,.14,.8);M('flag',('flag',),('flag','#ece6da'),2.4,.22,.32,gl=1)
M('debris',('debris',),('debris',),1.8,.24,.24);M('mosaic',('mosaic',),('mosaic2',),2.2,.16,.3,gl=1);M('tiles',('tiles','#8d8a80'),('tiles',),1.8,.2,.55,gl=1);M('plank',('plank',),('plank2','#d8b48f'),2.,.10,.2);M('ground',('ground','#93a598'),('snow',),2.6,.09,.8,u=2.6);M('plaster',('plaster','#b9b4ab'),('stucco','#efe6d2'),2.4,.26,.6)
M('water',('trim','#05080c',1,.05),('trim','#0a1016',1,.1),1.,.02,.05,tr='water');M('icet',('trim','#05080c',1,.05),('trim','#9fb4c4',1,.2),1.,.02,.3,tr='ice');M('ice',('trim','#7a8c9a',1,.2),('trim','#b9cbd8',1,.25),3.,.1,.5,gl=1);M('leaf',('leafs','#54523a'),('leafs','#5f8a3e'),.8,.06,.14,ds=1);M('leafd',('leafs','#4a4632'),('leafs','#3f6a3a'),.8,.05,.10,ds=1);M('bark',('bark','#a8a094'),('bark','#c0a88c'),1.2,.10,.16);M('twig',('bark','#6f675c'),('bark','#8d7a66'),1.2,.08,.12,ds=1);M('trzcina',('leafs','#6b6240'),('leafs','#a8925e'),1.6,.08,.18,ds=1);M('palka',('bark','#5a3a22'),('bark','#6a4426'),.5,.05,.12);M('lisc',('leaves','#dcc6a8'),('snow',),2.4,.10,.8,ds=1);M('hedge',('hedge','#4d5a52',1,1),('hedge','#86a87c'),1.6,.05,.12,sn=1);M('spruce',('leafs','#1e241c'),('leafs','#26382c'),1.,.03,.06,ds=1,sn=1);M('paper',('velv0','#5a5248'),('velv0','#ffb060'),1.,.15,.5,em=1.6,ds=1);M('mirrorP',('mirror_n',W1,1,1,.9),('mirror',W1,1,1,1),1.,.1,.6,sp=1,pm=1);M('winlit',('mirror_n','#26303a',1,1,.6),('velv0','#ffc070'),1.,.04,.3,em=2.2,sp=1);M('candle',('trim_n','#8f8878'),('trim','#ffe9b8'),1.,.4,.8,em=.55);M('crystal',('trim_n','#5c646c',1,.3),('trim','#fff2d8',1,.05),.3,.3,.8,sp=1);M('black',('velv0','#000000'),('velv0','#000000'),1.,.0,.0);M('ink',('velv0','#282420'),('velv0','#30261c'),1.,.04,.04)
M('mirror',('mirror_n',W1,1,1,.9),('mirror',W1,1,1,1),1.,.12,.6,sp=1);M('szklo',('trim','#c8d4dc',1,.05),('trim','#fff2d8',1,.05),1.,.0,.0,tr='szk');M('glass',('trim_n','#6d7884',1,.4),('trim','#ffd9a0',1,.1),1.,.0,.0,2,tr='glass');M('web',('trim_n','#9aa0a8'),('trim_n','#9aa0a8'),1.,.0,.0,2,tr='web',ds=1);M('rose',('rose',),('rose',),1.,.05,.05,2,em=.9,ds=1)
M('gwiaz',('gwiaz_n',),('gwiaz',),3.0,.16,.34);M('coff',('coff_n',),('coff','#fff4e2'),2.4,.26,.70);M('dial',('dial_n',),('dial',),1.,.2,.6,em=.30)
M('sunf',('sunf_n',),('sunf',),1.,.1,.25)
M('starv',('starv_n',),('starv',),3.4,.10,.22);M('paint1',('paint1','#66625a'),('paint1',),1.,.10,.22);M('paint3',('paint3','#66625a'),('paint3',),1.,.10,.22);M('posk',('posk_n',),('posk',),1.8,.16,.34,gl=1);M('poch',('poch_n',),('poch',),1.5,.16,.34,gl=1);M('kotara',('kotara_n',),('kotara',),1.55,.12,.30);M('fresk',('fresk_n',),('fresk',),1.,.2,.4);M('plyta',('plyta_n','#8d8a86'),('plyta',),1.,.07,.18);M('chor',('chor_n',),('chor',),1.,.16,.34,ds=1);M('cyna',('iron_n','#c2c8cc',1,1,.6),('trim','#dcdde0',1,.42,1),.8,.2,.5,sp=1)
_pc={}
PIV_={'book_encyclopedia_set_01':(.256,.019)}   # model osadzony za róg, a nie za środek
DY_={'Rockingchair_01':-.103}   # model, którego płozy nie sięgają zera
STAT={};CNT={}
def sufit(x,z,y,era=2,mx=9.):
    """najniższa powierzchnia nad punktem (x,z) powyżej y: do niej sięga łańcuch"""
    b=None
    for p in cur().parts:
        if not p['era']&era or p['mode']=='H' or p.get('obj'): continue
        P=p['pos'];lo=P.min(0);hi=P.max(0)
        if x<lo[0]-1e-6 or x>hi[0]+1e-6 or z<lo[2]-1e-6 or z>hi[2]+1e-6 or hi[1]<y+.01 or lo[1]>y+mx: continue
        A,B,C=(P[p['idx'][:,k]] for k in(0,1,2));d=(B[:,0]-A[:,0])*(C[:,2]-A[:,2])-(C[:,0]-A[:,0])*(B[:,2]-A[:,2]);k=np.abs(d)>1e-9
        if not k.any(): continue
        A,B,C,d=A[k],B[k],C[k],d[k];u=((x-A[:,0])*(C[:,2]-A[:,2])-(C[:,0]-A[:,0])*(z-A[:,2]))/d;v=((B[:,0]-A[:,0])*(z-A[:,2])-(x-A[:,0])*(B[:,2]-A[:,2]))/d;q=(A[:,1]+u*(B[:,1]-A[:,1])+v*(C[:,1]-A[:,1]))[(u>=-1e-6)&(v>=-1e-6)&(u+v<=1+1e-6)];q=q[(q>y+.01)&(q<y+mx)]
        if len(q) and(b is None or q.min()<b): b=float(q.min())
    return b
def wieszak(m,x,z,y0,y1,era,r=.018):
    """łańcuch od y0 do sufitu y1 z rozetą"""
    n=max(1,int((y1-y0)/.075));lathe(m,x,y0,z,[(r*.55,0),(r*.55,y1-y0)],5,era)
    for i in range(0,n): lathe(m,x,y0+(i+.5)*(y1-y0)/n-.022,z,[(r*.5,0),(r*1.25,.012),(r*1.25,.032),(r*.5,.044)],5,era)
    lathe(m,x,y1-.10,z,[(.012,0),(.03,.012),(.045,.045),(.10,.075),(.125,.10)],12,era)
def prop(n,x,y,z,ry=0,s=1.,era=3,tN='#a89f92',tT=W1,met=0,rx=0,rz=0,rN=1.3,rT=1.,sol=None,only=None,ds=0,key=None,clip=None):
    """model Poly Haven jako część strefy; sol=(pół-x,pół-z,wys)"""
    if n not in _pc: _pc[n]=np.load(W+'p/'+n+'.npz',allow_pickle=True)
    d=_pc[n];y=y+DY_.get(n,0)*s
    if n in PIV_: a_,b_=PIV_[n];x=x-s*(a_*math.cos(ry)+b_*math.sin(ry));z=z-s*(b_*math.cos(ry)-a_*math.sin(ry))
    for i in range(int(d['M'].max())+1):
        if only is not None and i not in only: continue
        t=d['I'][d['M']==i]
        if clip is not None: t=t[(d['P'][t][:,:,1]>clip).any(1)]
        if len(t)==0: continue
        STAT[n]=STAT.get(n,0)+len(t);CNT[n]=CNT.get(n,0)+(i==0);nb=n.replace('_lo','');k='p_%s_%d'%(nb,i)+(key or '')
        if k not in MATS: M(k,('p_%s_%d'%(nb,i),tN,1,rN,met),('p_%s_%d'%(nb,i),tT,1,rT,met),1.,.16,.3,pr=1,ds=ds)
        u,inv=np.unique(t,return_inverse=True);put(k,(d['P'][u],d['N'][u],d['U'][u],inv.reshape(-1,3)),x,y,z,ry,s,rx,rz,era,uvm=1.,bias=.02)
    if sol: osolid(x,z,sol[0]*s,sol[1]*s,ry,y,y+sol[2]*s,era)
def hidden(O,U,V,w,h,era=3): rect('black',O,U,V,w,h,era=era,lit='V');cur().parts[-1]['mode']='H'
# profile gzymsów: (do pokoju, w górę), z dołu do góry
CORN=[(0,0),(.03,0),(.03,.05),(.07,.09),(.10,.16),(.10,.19),(.16,.22),(.24,.32),(.34,.36),(.34,.44),(.38,.47),(.42,.55),(.42,.60),(0,.60)]
CORNs=[(a*.55,b*.55) for a,b in CORN];ARCH_=[(0,0),(.05,0),(.05,.10),(.07,.12),(.07,.24),(.10,.28),(.13,.30),(.13,.34),(0,.34)]
BASE=[(0,0),(.07,0),(.07,.26),(.05,.30),(.05,.34),(.02,.38),(0,.38)];DADO=[(0,0),(.03,.0),(.05,.03),(.05,.06),(.03,.08),(0,.10)]
FR=[(-.05,0),(-.05,.02),(-.03,.04),(-.01,.03),(.01,.045),(.03,.03),(.04,.0)]       # rama: (s w poprzek, wysokość)
CAS=[(-.10,0),(-.10,.05),(-.06,.07),(-.05,.05),(.04,.05),(.06,.08),(.10,.08),(.10,0)]     # opaska
def frame(m,O,U,V,x0,y0,w,h,pr=FR,era=3,maxs=1.2): sweep(m,O,U,V,[(x0,y0),(x0+w,y0),(x0+w,y0+h),(x0,y0+h)],[(-a,b) for a,b in pr][::-1],True,era,maxs)
def archpath(u,y,w,h,arch=1,n=14):
    r=w/2;rise=r if arch==1 else arch
    if not arch: return [(u-r,y),(u-r,y+h),(u+r,y+h),(u+r,y)]
    return [(u-r,y)]+arcpts(u,y+h-rise,-r,rise,0,PI,n)+[(u+r,y)]
def casing(m,O,U,V,u,y,w,h,arch=0,pr=CAS,era=3): sweep(m,O,U,V,archpath(u,y,w+.16,h+.08,(w+.16)/2 if arch==1 else arch and arch+.08),[(a,b) for a,b in pr],False,era,1.)
_cap=None
def cap_mesh(r,h):
    """kapitel koryncki: dzwon, dwa rzędy liści, abakus, woluty (r = promień trzonu, h = wysokość)"""
    ms=[lathe_mesh([(r*1.02,0),(r*1.10,h*.04),(r*1.0,h*.08),(r*.98,h*.55),(r*1.22,h*.80),(r*1.30,h*.86),(r*.6,h*.86)],12)]
    def leaf(a,y0,H,w,out):
        P=[];N=[];Uv=[];I=[];k=5
        for i in range(k+1):
            t=i/k;c=math.sin(PI*min(1,t*1.02)**1.2);rr=r*1.02+out*(t**3)*1.0+.012;yy=y0+H*(t-.24*max(0,t-.72)*3.2*t);ww=w*(.55+.75*math.sin(PI*(.15+.72*t)))*(1 if t<.95 else .35)
            for j,s in enumerate((-1,0,1)): aa=a+s*ww/r*.5;q=rr+(.022 if j==1 else 0)*r/.28;P.append((q*math.cos(aa),yy,-q*math.sin(aa)));N.append((math.cos(aa+s*.5),.15,-math.sin(aa+s*.5)));Uv.append((s*.1,t*.3))
        for i in range(k):
            for j in range(2): b=i*3+j;I+=[[b,b+1,b+4],[b,b+4,b+3]]
        return np.array(P),nz(np.array(N)),np.array(Uv),np.array(I)
    for i in range(8): ms.append(leaf(i*PI/4,h*.06,h*.42,r*.75,r*.36));ms.append(leaf(i*PI/4+PI/8,h*.10,h*.70,r*.70,r*.42))
    for i in range(4):
        a=i*PI/2+PI/4
        for sg in(-1,1):   # woluty narożne
            pr=[];n=11
            for j in range(n): t=j/(n-1);q=t*2.6*PI;R=h*.15*(1-t*.72);pr.append((r*1.28+h*.10+R*math.cos(q+PI/2+.3),h*.76+R*math.sin(q+PI/2+.3)))
            P=[];N=[];I=[];wd=r*.13
            for j,(q,y) in enumerate(pr):
                for s in(0,1): aa=a+sg*(.02+s*wd/r);P.append((q*math.cos(aa),y,-q*math.sin(aa)));v=nz([q-(r*1.28+h*.10),y-h*.76]);N.append((v[0]*math.cos(aa),v[1],-v[0]*math.sin(aa)))
            for j in range(n-1): b=j*2;I+=[[b,b+1,b+3],[b,b+3,b+2],[b,b+3,b+1],[b,b+2,b+3]]
            ms.append((np.array(P),nz(np.array(N)),np.array(P)[:,:2],np.array(I)))
    P,N,Q,I=box_mesh(r*3.1,h*.11,r*3.1,9);ms.append((P+A3(0,h*.945,0),N,Q,I));return merge(ms)
def column(x,y,z,h,r=.28,shaft='mred',cap='gold',base='mwhite',n=16,ped=0,era=3,sol=True,flute=0):
    if ped: box(base,x,y,z,r*3.5,ped*.12,r*3.5,era=era);box(base,x,y+ped*.12,z,r*3.05,ped*.76,r*3.05,era=era);box(base,x,y+ped*.88,z,r*3.5,ped*.12,r*3.5,era=era);y+=ped;h-=ped
    box(base,x,y,z,r*2.9,r*.32,r*2.9,era=era,faces='xXzZY');b=[(r*1.42,0),(r*1.45,r*.1),(r*1.42,r*.26),(r*1.24,r*.32),(r*1.16,r*.45),(r*1.22,r*.52),(r*1.28,r*.62),(r*1.22,r*.74),(r*1.04,r*.80),(r*1.02,r*.9)]
    lathe(base,x,y+r*.32,z,b,n,era);y0=y+r*1.2;hc=r*2.3;H=h-r*1.2-hc;k=6
    pr=[(r*(1-.14*(i/k)**1.8),H*i/k) for i in range(k+1)]
    lathe(shaft,x,y0,z,pr,n*3 if flute else n,era,**({'flute':(n*1.5//1,.09,H*.02,H*.98)} if flute else {}));put(cap,cap_mesh(r*.86,hc),x,y0+H,z,era=era)
    if sol: csolid(x,z,r*1.45,y-ped,y+h,era)
def pilaster(m,O,U,V,u,y,w,h,d=.09,cap='gold',base='mwhite',era=3,r0=None):
    """pilaster na ścianie O,U,V (V=Y)"""
    N=np.cross(U,V);O=np.asarray(O,float);p=lambda a,b,c:O+U*a+V*b+N*c;hb,hc=w*.55,w*1.15
    def bx(mm,u0,y0,ww,hh,dd,**k):
        rect(mm,p(u0-ww/2,y0,dd),U,V,ww,hh,era=era,**k)
        for s in(-1,1): grid(mm,p(u0+s*ww/2,y0,dd if s>0 else 0),-N*s,V,dd,hh,1,max(1,int(hh/.9)),era)
        grid(mm,p(u0-ww/2,y0+hh,dd),U,-N,ww,dd,1,1,era);grid(mm,p(u0-ww/2,y0,0),U,N,ww,dd,1,1,era)
    bx(base,u,y,w*1.22,hb*.62,d+.05,lit='V');bx(base,u,y+hb*.62,w*1.1,hb*.38,d+.03,lit='V');bx(m,u,y+hb,w,h-hb-hc,d);r=w*.44
    P,N_,Q,I=cap_mesh(r,hc);K=(P[:,2]>-.02)
    keep=K[I].all(1);I=I[keep];us,inv=np.unique(I,return_inverse=True);P=P[us]*A3(1.18,1,.62);N2=nz(N_[us]);R=np.stack([U,V,N]);add(cap,p(u,y+h-hc,d*.6)+P@R,N2@R,Q[us]/MATS[cap][2],inv.reshape(-1,3),era)
_bal=None
def baluster(m,x,y,z,h=.74,era=3,s=1.):
    global _bal
    if _bal is None: _bal=lathe_mesh([(.055,0),(.055,.05),(.03,.08),(.05,.15),(.072,.26),(.058,.38),(.027,.54),(.026,.60),(.045,.64),(.05,.70),(.05,.74)],7,60)
    put(m,_bal,x,y,z,s=(s,h/.74,s),era=era)
def balustrade(a,b,m='mwhite',rail='mwhite',era=3,gap=(),step=.25,h=1.,sol=True,posts=True,railera=None,bal=None):
    """a,b=(x,y,z) na poziomie posadzki; pochyłe też"""
    a=np.asarray(a,float);b=np.asarray(b,float);d=b-a;L=math.hypot(d[0],d[2]);n=max(1,int(L/step));ry=math.atan2(-d[2],d[0]);sl=math.atan2(d[1],L);le=math.sqrt(L*L+d[1]**2)
    for i in range(n):
        t=(i+.5)/n;p=a+d*t;e=2 if any(g0<t<g1 for g0,g1 in gap) else era
        baluster(bal or m,p[0],p[1]+.12,p[2],h-.12-.14+abs(math.tan(sl))*0,e)
    P=[(0,0),(.085,0),(.085,.10),(-.085,.10),(-.085,0),(0,0)];R=[(0,0),(.05,0),(.10,.05),(.10,.09),(.07,.14),(-.07,.14),(-.10,.09),(-.10,.05),(-.05,0),(0,0)];hx=d/le;up=np.cross(np.cross(hx,Y),hx);up=nz(up);sd=np.cross(hx,up)
    def bar(pr,y0,mm):
        segs=[(0,1)]
        for g0,g1 in gap: segs=[s for q in segs for s in((q[0],min(q[1],g0)),(max(q[0],g1),q[1])) if s[1]-s[0]>1e-3]
        for (s0,s1),e in [(s,era) for s in segs]+[(g,2) for g in gap]:
            O=a+Y*y0+d*s0;sweep(mm,O,hx,-sd,[(0,0),(le*(s1-s0),0)],[(-u,v) for u,v in pr][::-1],False,e,1.2)
    bar(P,.02,m);bar(R,h-.14,rail)
    if posts:
        for p in(a,b): box(m,p[0],p[1],p[2],.24,h+.02,.24,ry=ry,era=era);box(rail,p[0],p[1]+h+.02,p[2],.32,.06,.32,ry=ry,era=era)
    if sol:
        c=(a+b)/2;segs=[(0,1)]
        for g0,g1 in gap: segs=[s for q in segs for s in((q[0],min(q[1],g0)),(max(q[0],g1),q[1])) if s[1]-s[0]>1e-3]
        if abs(d[1])<.01:
            for s0,s1 in segs: q=a+d*(s0+s1)/2;osolid(q[0],q[2],L*(s1-s0)/2,.10,ry,a[1]-.2,a[1]+h+.3,era)
            for s0,s1 in gap: q=a+d*(s0+s1)/2;osolid(q[0],q[2],L*(s1-s0)/2,.10,ry,a[1]-.2,a[1]+h+.3,2)
        else:
            k=6
            for i in range(k): q=a+d*(i+.5)/k;osolid(q[0],q[2],L/k/2,.10,ry,q[1]-.5,q[1]+h+.4,era)
def flight(x0,x1,z0,z1,y0,y1,n,axis,m='mwhite',era=3,run=None,runw=1.6,fl=True,skip=(),under=True,ri='mwhite',side=(),kd='stone'):
    """bieg schodów; axis 2: wzdłuż z od z0 (y0) do z1 (y1); axis 1: wzdłuż x od x0 do x1. skip: numery stopni tylko WTEDY"""
    r=(y1-y0)/n
    for i in range(n):
        e=2 if i in skip and era==3 else era
        if axis==2:
            d=(z1-z0)/n;za=z0+d*i;zb=za+d;s=-1 if d<0 else 1;w=x1-x0;yt=y0+r*(i+1);za2=za-s*.03
            if s<0: rect(m,(x0,yt,za2),X,-Zz,w,abs(zb-za2),era=e);rect(ri,(x0,yt-r,za),X,Y,w,r-.04,era=e);box(m,(x0+x1)/2,yt-.04,za2+.012,w,.04,.024,era=e,faces='Zy')
            else: rect(m,(x0,yt,zb),X,-Zz,w,abs(zb-za2),era=e);rect(ri,(x1,yt-r,za),-X,Y,w,r-.04,era=e);box(m,(x0+x1)/2,yt-.04,za2-.012,w,.04,.024,era=e,faces='zy')
            if run:
                c=(x0+x1)/2;q=runw/2;t=.012;v0=i*(abs(d)+r)/1.6
                if s<0: add('runner',[(c-q,yt+t,za2-.0),(c+q,yt+t,za2),(c+q,yt+t,zb-t),(c-q,yt+t,zb-t)],[Y]*4,[(0,v0+r/1.6),(1,v0+r/1.6),(1,v0+(r+abs(d))/1.6),(0,v0+(r+abs(d))/1.6)],[[0,1,2],[0,2,3]],e if run==3 else 2);add('runner',[(c-q,yt-r+t,za2+.03),(c+q,yt-r+t,za2+.03),(c+q,yt+t,za2+.03),(c-q,yt+t,za2+.03)],[Zz]*4,[(0,v0),(1,v0),(1,v0+r/1.6),(0,v0+r/1.6)],[[0,1,2],[0,2,3]],e if run==3 else 2)
        else:
            d=(x1-x0)/n;xa=x0+d*i;xb=xa+d;s=-1 if d<0 else 1;w=z1-z0;yt=y0+r*(i+1);xa2=xa-s*.03;l,rr=min(xa2,xb),max(xa2,xb)
            rect(m,(l,yt,z1),X,-Zz,rr-l,w,era=e)
            if s>0: rect(ri,(xa,yt-r,z0),Zz,Y,w,r-.04,era=e);box(m,xa2-.012,yt-.04,(z0+z1)/2,.024,.04,w,era=e,faces='xy')
            else: rect(ri,(xa,yt-r,z1),-Zz,Y,w,r-.04,era=e);box(m,xa2+.012,yt-.04,(z0+z1)/2,.024,.04,w,era=e,faces='Xy')
            if run:
                c=(z0+z1)/2;q=runw/2;t=.012;v0=i*(abs(d)+r)/1.6;V=lambda *p:[p];I=[[0,1,2],[0,2,3]];f=1 if s>0 else -1;ee=e if run==3 else 2
                add('runner',[(xa2,yt+t,c-q*f),(xa2,yt+t,c+q*f),(xb-s*t,yt+t,c+q*f),(xb-s*t,yt+t,c-q*f)],[Y]*4,[(0,v0+r/1.6),(1,v0+r/1.6),(1,v0+(r+abs(d))/1.6),(0,v0+(r+abs(d))/1.6)],I,ee);add('runner',[(xa2-s*.03,yt-r+t,c-q*f),(xa2-s*.03,yt-r+t,c+q*f),(xa2-s*.03,yt+t,c+q*f),(xa2-s*.03,yt+t,c-q*f)],[A3(-s,0,0)]*4,[(0,v0),(1,v0),(1,v0+r/1.6),(0,v0+r/1.6)],I,ee)
    if fl:
        sk=[i for i in range(n) if i in skip] if era==3 else [];segs=[]
        i=0
        while i<n:
            j=i;t=i in sk
            while j<n and (j in sk)==t: j+=1
            segs.append((i,j,2 if t else era));i=j
        for i,j,e in segs:
            ya,yb=y0+r*i,y0+r*j
            if axis==2: a,b=z0+(z1-z0)*i/n,z0+(z1-z0)*j/n;ramp(x0,x1,min(a,b),max(a,b),ya if a<b else yb,yb if a<b else ya,2,e,kd)
            else: a,b=x0+(x1-x0)*i/n,x0+(x1-x0)*j/n;ramp(min(a,b),max(a,b),z0,z1,ya if a<b else yb,yb if a<b else ya,1,e,kd)
def candlestick(x,y,z,h=.24,era=2,I=1.,m='brass',c='candle',s=1.):
    lathe(m,x,y,z,[(.050*s,0),(.053*s,.004),(.052*s,.010),(.043*s,.014),(.024*s,.024),(.013*s,.040),(.011*s,.055),(.019*s,.064),(.011*s,.074),(.012*s,h*.45),(.018*s,h*.56),(.017*s,h*.62),(.010*s,h*.72),(.010*s,h-.022),(.017*s,h-.014),(.030*s,h-.004),(.031*s,h),(.014*s,h-.002)],14,era);lathe(c,x,y+h-.004,z,[(.0115,0),(.0110,.120),(.0095,.131),(.006,.133),(0,.131)],9,era)
    if era&2: lit(x,y+h+.16,z,I)
def candelabra(x,y,z,h=.55,arms=4,r=.17,era=2,I=1.,m='gold',ry=0,both=True):
    """kandelabr stołowy lub stojący (h>1.2)"""
    # toczona noga z gałkami, liście pod ramionami, miseczki z rantem; dość boków, żeby z bliska nie było kantów
    e=3 if both else era;k=max(1.,h*1.1);n=16 if h<1.2 else 20;f=lambda t:h*t
    lathe(m,x,y,z,[(.075*k,0),(.080*k,.005),(.080*k,.012),(.070*k,.018),(.058*k,.022),(.040*k,.034),(.024*k,.052),(.018*k,max(.075,f(.13))),(.026*k,max(.088,f(.155))),(.026*k,max(.096,f(.17))),(.015*k,max(.110,f(.20))),
        (.018*k,f(.27)),(.029*k,f(.35)),(.031*k,f(.39)),(.024*k,f(.45)),(.014*k,f(.50)),(.013*k,f(.60)),(.022*k,f(.65)),(.033*k,f(.70)),(.034*k,f(.735)),(.026*k,f(.78)),(.015*k,f(.82)),(.012*k,f(.88)),(.0125*k,h+.058)],n,e)
    P=[(x,z)]+[(x+r*math.cos(ry+i*2*PI/arms),z+r*math.sin(ry+i*2*PI/arms)) for i in range(arms)]
    for i,(a,b) in enumerate(P):
        t=y+h+(.06 if i==0 else 0)
        if i:
            put(m,tube_mesh(flora((x,y+h*.75,z),((x+a)/2,y+h*.80-r*.52,(z+b)/2),(a,y+h*.80-r*.38,b),(a,y+h+.004,b),13),.0105*k**.5,8,.0070*k**.5),era=e)
            # zawinięty listek na grzbiecie ramienia
            u,w=(a-x)/r,(b-z)/r;q_=A3(x+u*r*.52,y+h*.80-r*.285,z+w*r*.52);S=[q_+A3(u,0,w)*(.020*k**.5*math.cos(v)*(1-v/7.5))+Y*(.020*k**.5*math.sin(v)*(1-v/7.5)) for v in np.linspace(-.4,5.2,11)];put(m,tube_mesh(S,.0040*k**.5,5,.0026*k**.5),era=e)
        lathe(m,a,t-.006,b,[(.006,0),(.014,.004),(.029,.011),(.0355,.017),(.0360,.021),(.030,.0205),(.014,.018),(.0125,.024),(.0155,.036),(.0150,.046),(.0115,.047)],12,e);lathe('candle',a,t+.03,b,[(.0110,0),(.0106,.121),(.0092,.131),(.0055,.133),(0,.131)],8,era);lit(a,t+.205,b,I) if era&2 else None
def flora(P0,P1,P2,P3,n=14): t=np.linspace(0,1,n)[:,None];P=[np.asarray(p,float) for p in(P0,P1,P2,P3)];return (1-t)**3*P[0]+3*(1-t)**2*t*P[1]+3*(1-t)*t*t*P[2]+t**3*P[3]
def tube_mesh(P,r,n=6,r1=None):
    P=np.asarray(P,float);k=len(P);T=np.gradient(P,axis=0);T=nz(T);ref=A3(0,1,0) if abs(T[0][1])<.9 else A3(1,0,0);B=nz(np.cross(T,ref));N=np.cross(B,T);pos=[];nn=[];uv=[];I=[];R=np.linspace(r,r1 if r1 is not None else r,k)
    for i in range(k):
        for j in range(n+1): a=j*2*PI/n;v=N[i]*math.cos(a)+B[i]*math.sin(a);pos.append(P[i]+v*R[i]);nn.append(v);uv.append((j/n*.2,i/k*.6))
    for i in range(k-1):
        for j in range(n): a=i*(n+1)+j;I+=[[a,a+1,a+n+2],[a,a+n+2,a+n+1]]
    pos=np.array(pos);nn=np.array(nn);I=np.array(I);g=np.cross(pos[I[:,1]]-pos[I[:,0]],pos[I[:,2]]-pos[I[:,0]]);bad=np.sum(g*nn[I[:,0]],1)<0;I[bad]=I[bad][:,::-1];return pos,nn,np.array(uv),I
OCT=None
def drops(P,s=.02):   # kryształki: ośmiościany w punktach P
    p=[];nn=[];uv=[];I=[]
    base=np.array([(1,0,0),(0,0,1),(-1,0,0),(0,0,-1)],float)*.55
    for q in P:
        for j in range(4):
            a,b=base[j]*s,base[(j+1)%4]*s
            for top in((0,s*.8,0),(0,-s*1.5,0)):
                t=[np.array(a),np.array(b),np.array(top,float)];n=np.cross(t[1]-t[0],t[2]-t[0]);n=nz(n);c=(t[0]+t[1]+t[2])/3
                if n@c<0: t=[t[1],t[0],t[2]];n=-n
                k=len(p);p+=[q+v for v in t];nn+=[n]*3;uv+=[(0,0),(1,0),(0,1)];I.append((k,k+1,k+2))
    return np.array(p),np.array(nn),np.array(uv),np.array(I)
def chandelier(x,y,z,R=1.2,tiers=((1.,12),(.6,6)),era=2,I=1.,chain=1.5,tf=None,m='brass',lights=True,cr=1.):
    """y = dolny koniec trzonu; tf: funkcja przekształcenia siatki (rozbity żyrandol)"""
    ms=[];cs=[];kr=[];fl=[];H=R*1.35
    ms.append(lathe_mesh([(0,-R*.10),(R*.05,-R*.07),(R*.09,0),(R*.05,R*.08),(R*.03,R*.16),(R*.11,R*.26),(R*.13,R*.34),(R*.05,R*.46),(R*.03,R*.62),(R*.08,R*.72),(R*.08,R*.80),(R*.03,R*.90),(R*.025,H*.94),(R*.06,H),(0,H*1.02)],10))
    for ti,(rr,n) in enumerate(tiers):
        y0=R*(.30+.42*ti);rad=R*rr
        for i in range(n):
            a=i*2*PI/n+ti*PI/n;d=A3(math.cos(a),0,-math.sin(a));P=flora(d*R*(.08 if ti<2 else .035)+Y*y0,d*rad*.45+Y*(y0-R*.34),d*rad*1.02+Y*(y0-R*.30),d*rad+Y*(y0+R*.05),11);ms.append(tube_mesh(P,.016*R+.004,5,.010*R+.003))
            e=P[-1];ms.append(move(lathe_mesh([(.012,0),(.045,.012),(.050,.022),(.014,.028),(.016,.06)],7),*e));cs.append(move(lathe_mesh([(.011,.05),(.011,.17),(0,.175)],5),*e));fl.append(e+Y*.20)
            for k in range(3): kr.append(e-Y*(.05+.055*k))
            b=(i+1)*2*PI/n+ti*PI/n;e2=A3(math.cos(b),0,-math.sin(b))*rad+Y*(y0+R*.05)
            for k in range(1,6): t=k/6;q=e+(e2-e)*t;kr.append(q-Y*R*.17*4*t*(1-t))
            for k in range(1,6): t=k/6;q=e+Y*.0+(Y*(H*.86)-e)*t;q=q-Y*R*.16*4*t*(1-t);kr.append(q) if ti==0 else None
    for i in range(9): kr.append(Y*(-R*.16-.05*i) if i<3 else A3(R*.10*math.cos(i),-R*.05,R*.10*math.sin(i)))
    ms=merge(ms);cs=merge(cs);kr=drops(kr,.034*cr*(R/1.2)**.5) if cr else None;f=tf or(lambda q:q)
    put(m,f(ms),x,y,z,era=era);put('candle',f(cs),x,y,z,era=era)
    if kr is not None: put('crystal',f(kr),x,y,z,era=era)
    if chain: c_=sufit(x,z,y+H*1.04,era);wieszak(m,x,z,y+H,c_ if c_ and c_<y+H+chain+1.5 else y+H+chain,era)
    if lights and era&2:
        for e in fl: lit(x+e[0],y+e[1],z+e[2],I)
def sconce(O,N,era=2,arms=3,I=.8,m='gold',s=1.):
    """kinkiet na ścianie: O punkt mocowania, N normalna ściany"""
    O=np.asarray(O,float);N=nz(N);S=np.cross(Y,N);R=np.stack([S,Y,N]);pl=lathe_mesh([(0,-.02),(.05,0),(.075,.012),(.06,.03),(.03,.045),(0,.05)],10);P,Nn,Q,I_=pl;P=P[:,[0,2,1]]*A3(1,2.2,1);Nn=Nn[:,[0,2,1]];g=np.cross(P[I_[:,1]]-P[I_[:,0]],P[I_[:,2]]-P[I_[:,0]]);b=np.sum(g*Nn[I_[:,0]],1)<0;I_[b]=I_[b][:,::-1];add(m,O+(P*s)@R,Nn@R,Q,I_,era)
    for i in range(arms):
        a=(i-(arms-1)/2)*.75;d=S*math.sin(a)+N*math.cos(a);l=.24*s;T=flora(O+N*.03,O+d*l*.5-Y*.16*s,O+d*l*1.1-Y*.12*s,O+d*l+Y*.05*s,9);put(m,tube_mesh(T,.011*s,5,.008*s),era=era);e=T[-1];lathe(m,*e,[(.01,0),(.036*s,.012),(.04*s,.022),(.012,.026),(.014,.05)],7,era);lathe('candle',*(e+Y*.045),[(.010,0),(.010,.12),(0,.125)],5,era)
        if era&2: lit(*(e+Y*.20),I)
def curtain(O,U,w,h,m='velvet',era=3,folds=5,amp=.06,tie=None,nx=None,ny=8,gather=0,rag=0):
    """zasłona w płaszczyźnie U x Y od góry O (lewy górny róg); tie=wysokość wiązania 0..1, gather: w którą stronę -1/1"""
    O=np.asarray(O,float);U=np.asarray(U,float);N=np.cross(U,Y);nx=nx or folds*6;P=[];uv=[];r=np.random.default_rng(int(abs(O[0]*31+O[2]*17+w*7)*10)%99991);cut=r.random(nx+1)*rag
    for j in range(ny+1):
        t=j/ny;g=0 if tie is None else math.exp(-((t-tie)/.16)**2)*.62+(.22 if t>tie else 0)
        for i in range(nx+1):
            s=i/nx;ss=s*(1-g)+(g if gather>0 else 0);tt=t*(1-cut[i]);a=s*folds*2*PI;P.append(O+U*(ss*w)+Y*(-h*tt)+N*(amp*(1-g*.4)*math.sin(a)+.03*math.sin(a*.37+t*3)+.08));uv.append((s*w*1.7,-h*tt))
    P=np.array(P);n=nx+1;Q=P.reshape(ny+1,n,3);N3=nz(np.cross(np.gradient(Q,axis=1),-np.gradient(Q,axis=0))).reshape(-1,3);I=[]
    for j in range(ny):
        for i in range(nx): a=j*n+i;I+=[[a,a+n,a+n+1],[a,a+n+1,a+1]]
    add(m,P,N3,np.array(uv)/MATS[m][2],I,era)
def rock(r,seed=0,sq=(1,.7,1)):
    q=np.random.default_rng(abs(int(seed)));P,N,Q,I=box_mesh(1,1,1,.5);d=nz(P);P=P*(.55+.45*(1/np.maximum(np.abs(d).max(1),.6))[:,None]*.8);k=q.standard_normal((4,3));o=sum(np.sin(P@k[i]*2.4+i)[:,None]*d*.10 for i in range(4));P=(P+o)*r*np.array(sq);F=P[I];n=nz(np.cross(F[:,1]-F[:,0],F[:,2]-F[:,0]));k=np.abs(n).argmax(1);sel=np.array([[2,1],[0,2],[0,1]])[k];uv=np.take_along_axis(F,np.repeat(sel[:,None,:],3,1),2)+q.random(2)*3;return F.reshape(-1,3),np.repeat(n,3,0),uv.reshape(-1,2),np.arange(len(I)*3).reshape(-1,3)
def pebbles(m,x,y,z,n,s,seed=0,era=1,flat=.6):
    """drobny gruz: wiele nieregularnych ośmiościanów naraz; x,y,z,s to tablice"""
    q=np.random.default_rng(abs(int(seed))+5);D=np.array([X,-X,Y,-Y,Zz,-Zz]);F=np.array([(0,2,4),(4,2,1),(1,2,5),(5,2,0),(4,3,0),(1,3,4),(5,3,1),(0,3,5)]);V=D[None]*(.55+.75*q.random((n,6,1)));V[:,:,1]*=flat;a=q.random(n)*2*PI;c,k=np.cos(a),np.sin(a);V=np.stack([V[...,0]*c[:,None]+V[...,2]*k[:,None],V[...,1],-V[...,0]*k[:,None]+V[...,2]*c[:,None]],2)*np.asarray(s)[:,None,None]
    T=V[:,F].reshape(-1,3,3);C=np.repeat(np.stack([x,y,z],1),8,0)[:,None];N=nz(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]));bad=np.sum(N*T.mean(1),1)<0;T[bad]=T[bad][:,::-1];N[bad]*=-1;ax=np.abs(N).argmax(1);uv=np.take_along_axis(T,np.repeat(np.array([[2,1],[0,2],[0,1]])[ax][:,None,:],3,1),2)+np.repeat(q.random((n,1,2))*3,8,0);P=(T+C).reshape(-1,3);add(m,P,np.repeat(N,3,0),uv.reshape(-1,2)/MATS[m][2],np.arange(len(P)).reshape(-1,3),era,occ=0,bias=.02)
def slab(r,seed=0,th=.022):
    """odłupany płat tynku: nieregularny wielokąt o ukruszonych brzegach"""
    q=np.random.default_rng(abs(int(seed)));k=int(q.integers(5,9));a=np.sort(q.random(k)*.7+np.arange(k))/k*2*PI;R=r*(.62+.5*q.random(k));T=np.stack([R*np.cos(a),np.full(k,th),-R*np.sin(a)],1);B=T*A3(1.05,0,1.05);c=T.mean(0);P=[];N=[];U=[];I=[]
    for i in range(k):
        j=(i+1)%k;P+=[c,T[i],T[j]];N+=[Y]*3;U+=[c[[0,2]],T[i][[0,2]],T[j][[0,2]]];b=len(P);I.append((b-3,b-2,b-1));n=nz(np.cross(T[j]-T[i],Y));n=n if np.dot(n,T[i])>0 else -n;P+=[B[i],B[j],T[j],T[i]];N+=[n]*4;L=float(np.linalg.norm(T[j]-T[i]));U+=[(0,0),(L,0),(L,th),(0,th)];b=len(P);I+=[(b-4,b-3,b-2),(b-4,b-2,b-1)]
    P=np.array(P);N=np.array(N);I=np.array(I);g=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);w=np.sum(g*N[I[:,0]],1)<0;I[w]=I[w][:,::-1];return P,N,np.array(U)+q.random(2)*3,I
def rubble(x,y,z,r=1.,n=22,m='debris',m2='brick',era=1,h=.35,seed=1,mound=True):
    """rumowisko: usypany środek o postrzępionym brzegu, bryły, płaty tynku i drobiny rozsypane coraz rzadziej"""
    q=np.random.default_rng(abs(int(seed)));low=h<.2;mp='plaster' if low else m
    ra=lambda a:1+.20*np.sin(a*2+seed)+.13*np.sin(a*5+seed*2)+.07*np.sin(a*9+seed*3)
    if mound:
        k=30;rn=6;rr=r*(.62 if low else 1.);P=[(x,y+h,z)];I=[]
        for j in range(1,rn+1):
            t=j/rn
            for i in range(k):
                a=(i+.5*(j%2))*2*PI/k;R=rr*t*ra(a)*(1+(.22*(q.random()-.5) if j==rn else .05*(q.random()-.5)));P.append((x+R*math.cos(a),y+(-.03 if j==rn else max(.004,h*(1-t)**1.25*(1+.45*q.standard_normal()*(.3+t*.7)))),z-R*math.sin(a)))
        for i in range(k): I.append((0,1+i,1+(i+1)%k))
        for j in range(rn-1):
            for i in range(k): a=1+j*k+i;b=1+j*k+(i+1)%k;I+=[(a,a+k,b+k),(a,b+k,b)]
        P=np.array(P);I=np.array(I);n_=np.zeros_like(P);g=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);[np.add.at(n_,I[:,c],g) for c in range(3)];add(m,P,nz(n_),P[:,[0,2]]/MATS[m][2],I,era)
    hh=lambda d:np.maximum(0,h*np.clip(1-d/(r*(.62 if low else 1.)),0,1)**1.25)
    for i in range(n): a=q.random()*2*PI;d=r*q.random()**.6*1.15;s=(.045+.13*q.random()**2.4) if low else .07+.22*q.random()**2.2;put(mp if q.random()<.6 else m2,rock(s,int(q.integers(1e6)),(1,.45+.5*q.random(),.6+.5*q.random())),x+d*math.cos(a),y+float(hh(d))*.9+s*.16,z+d*math.sin(a),q.random()*6,1,q.random()*.6,q.random()*.6,era)
    for i in range(int(5+7*r)): a=q.random()*2*PI;d=r*(.25+1.0*q.random());s=.07+.17*q.random()**1.6;tl=.05+.30*q.random()**2;put('plaster',slab(s,int(q.integers(1e6)),.012+.016*q.random()),x+d*math.cos(a),y+float(hh(d))+s*math.sin(tl)*.55,z+d*math.sin(a),q.random()*6,1,tl*(1 if q.random()<.5 else -1),tl*.5*(q.random()-.5),era)
    k=int(60+150*r*r);a=q.random(k)*2*PI;d=r*ra(a)*np.where(q.random(k)<.6,.35+.75*q.random(k),1.+.9*q.random(k)**1.6);s=.008+.034*q.random(k)**2.6;px,pz=x+d*np.cos(a),z-d*np.sin(a);py=y+hh(d)+s*.25;u=q.random(k)<.62;[pebbles(mm,px[w],py[w],pz[w],int(w.sum()),s[w],seed+j,era) for j,(mm,w) in enumerate(((mp,u),(m2,~u))) if w.any()]
def litter(x,z,r,n,seed=0,h=.0,era=1,y=0,skip=None,m='leaves',box_=None):
    """pojedyncze liście na ziemi: złamane wzdłuż nerwu, gęściej w środku. box_=(x0,x1,z0,z1): równomiernie w prostokącie"""
    q=np.random.default_rng(seed+77)
    if box_: px=box_[0]+(box_[1]-box_[0])*q.random(n);pz=box_[2]+(box_[3]-box_[2])*q.random(n);t=np.ones(n)
    else:
        a=q.random(n)*2*PI;k=q.random(n);w=1+.25*np.sin(a*2+seed)+.12*np.sin(a*5+seed*3)
        # część liści przykrywa brzeg kopczyka, reszta rozwiana dookoła
        t=np.where(k<.42,.58+.30*q.random(n),np.where(k<.70,np.sqrt(q.random(n))*.95,.85+.95*q.random(n)**1.6));px=x+r*t*np.cos(a)*w;pz=z-r*t*np.sin(a)*w
    if skip is not None: k=np.array([not skip(a,b) for a,b in zip(px,pz)],bool);px,pz,t=px[k],pz[k],t[k];n=len(px)
    if n==0: return
    py=y+h*np.clip(1-t*t,0,1)+.012+.022*q.random(n);yw=q.random(n)*2*PI;s=.034+.034*q.random(n);D=np.stack([np.cos(yw),(q.random(n)-.5)*.9,np.sin(yw)],1);E=nz(np.cross(D,Y))+np.stack([0*s,(q.random(n)-.5)*.7,0*s],1);C=np.stack([px,py,pz],1);f=(.10+.35*q.random(n))[:,None]*s[:,None]*Y
    A=C-D*s[:,None];B=C+D*s[:,None]*1.15;Lf=C-E*s[:,None]*.62+f;Rg=C+E*s[:,None]*.62+f;lo=np.minimum(np.minimum(A[:,1],B[:,1]),np.minimum(Lf[:,1],Rg[:,1]));dy=np.maximum(0,y+.006-lo)[:,None]*Y;A,B,Lf,Rg=A+dy,B+dy,Lf+dy,Rg+dy;nl=nz(np.cross(Lf-A,B-A));nl*=np.sign(nl[:,1:2]+1e-9);nr=nz(np.cross(B-A,Rg-A));nr*=np.sign(nr[:,1:2]+1e-9);P=np.concatenate([A,B,Lf,Rg]);N=nz(np.concatenate([nl+nr,nl+nr,nl,nr]));u0=q.random((n,2))*MATS[m][2];w=.045;Uv=np.concatenate([u0,u0+[w*2,0],u0+[w,w],u0+[w,-w]]);i=np.arange(n);I=np.concatenate([np.stack([i,i+n,i+2*n],1),np.stack([i,i+3*n,i+n],1)]);g=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);bad=g[:,1]<0;I[bad]=I[bad][:,::-1];add('lisc',P,N,Uv/MATS[m][2],I,era,occ=0,bias=.02)
def leafpile(x,y,z,r=1.,h=.10,era=1,seed=0,m='leaves'):
    """kopczyk liści: miękki środek o poszarpanym brzegu i liście rozsypane dookoła"""
    k=22;q=np.random.default_rng(abs(int(seed)));P=[(x,y+h,z)];I=[]
    for j in range(1,4):
        t=j/3
        for i in range(k): a=i*2*PI/k;rr=r*t*(1+.25*math.sin(a*2+seed)+.12*math.sin(a*5+seed*3)+(.26*(q.random()-.5) if j==3 else 0))*(.70 if j==3 else .74);P.append((x+rr*math.cos(a),y+h*(1-t*t)*(1+.25*q.standard_normal())+(.004 if j<3 else -.006),z-rr*math.sin(a)))
    for i in range(k): I.append((0,1+i,1+(i+1)%k))
    for j in range(2):
        for i in range(k): a=1+j*k+i;b=1+j*k+(i+1)%k;I+=[(a,a+k,b+k),(a,b+k,b)]
    P=np.array(P);add(m,P,np.repeat(Y[None],len(P),0)+.0*P,P[:,[0,2]]/MATS[m][2],np.array(I),era)
    if era==1 and m=='leaves': litter(x,z,r,int(70*r+74*r*r),seed,h,era,y)
def glazing(O,U,u,y,w,h,arch=0,era=3,nx=2,ny=4,bar=.045,fm='trim',broken=.45,depth=.12,seed=0,glass=True):
    """stolarka okna w głębi ościeża: rama, szprosy, szyby"""
    O=np.asarray(O,float);N=np.cross(U,Y);O=O-N*depth;pr=[(-.045,-.03),(-.045,.03),(.045,.03),(.045,-.03)];q=np.random.default_rng(abs(int(seed)))
    sweep(fm,O,U,Y,archpath(u,y,w-.06,h-.03,arch if arch!=1 else (w-.06)/2),[(a,b) for a,b in [(-.05,.0),(-.05,.05),(.05,.05),(.05,0)]],False,era,1.4)
    ya=y+h-(w/2 if arch==1 else arch or 0)
    def b(x0,y0,x1,y1,t=bar): L=math.hypot(x1-x0,y1-y0);D=U*(x1-x0)/L+Y*(y1-y0)/L;S=np.cross(N,D);P0=O+U*x0+Y*y0;grid(fm,P0-S*t/2+N*.035,D,S,L,t,max(1,int(L/.9)),1,era);[grid(fm,P0+S*s*t/2+(N*.035 if s>0 else 0),D,-N*s,L,.035,1,1,era) for s in(1,-1)]
    b(u-w/2,y+.03,u+w/2,y+.03,.09);b(u,y,u,ya,.07);b(u-w/2,ya,u+w/2,ya,.08) if arch else None
    for i in range(1,nx):
        for s in(-1,1): b(u+s*(w/2)*i/nx,y,u+s*(w/2)*i/nx,ya)
    k=max(1,round((ya-y)/((ya-y)/ny)))
    for j in range(1,k): b(u-w/2,y+(ya-y)*j/k,u+w/2,y+(ya-y)*j/k)
    if arch==1:
        for i in range(1,5): a=i*PI/5;b(u,ya,u+math.cos(a)*w/2,ya+math.sin(a)*w/2,.035)
    if glass:
        cw=w/(2*nx);chh=(ya-y)/k
        for i in range(2*nx):
            for j in range(k):
                x0=u-w/2+cw*i;y0=y+chh*j
                if q.random()<broken:
                    a=[(0,0),(cw,0),(cw,chh),(0,chh)];c=(cw*(.3+.4*q.random()),chh*(.3+.4*q.random()));hole=[(c[0]+(.18+.30*q.random())*cw*math.cos(t),c[1]+(.18+.30*q.random())*chh*math.sin(t)) for t in np.sort(q.random(9)*2*PI)]
                    try: s=Polygon(a).difference(Polygon(hole).buffer(0));poly('glass',O+U*x0+Y*y0+N*.01,U,Y,s,era=1,lit='V',occ=0)
                    except Exception: pass
                    rect('glass',O+U*x0+Y*y0+N*.01,U,Y,cw,chh,era=2,lit='V',occ=0)
                else: rect('glass',O+U*x0+Y*y0+N*.01,U,Y,cw,chh,era=era,lit='V',occ=0)
        if arch==1: poly('glass',O+U*u+Y*ya+N*.01,U,Y,[(w/2*math.cos(a),w/2*math.sin(a)) for a in np.linspace(0,PI,15)],era=2,lit='V',occ=0)
def leafdoor(O,U,w,h,m='wood',era=3,ang=0.,hinge=0,both=True,t=.055,gold='gold',arch=0,sol=False):
    """skrzydło drzwi: O dolny lewy róg otworu, hinge 0 lewa,1 prawa, ang kąt otwarcia do wnętrza"""
    O=np.asarray(O,float);N=np.cross(U,Y);H=O if hinge==0 else O+U*w;c,s=math.cos(ang),math.sin(ang);D=(U*c+N*s) if hinge==0 else (-U*c+N*s);F=np.cross(D,Y)
    for sg in((1,-1) if both else (1,)):
        P0=H+F*sg*t/2;d1=D if sg>0 else -D;P1=P0 if sg>0 else P0+D*w;grid(m,P1,d1,Y,w,h,2,5,era)
        for(a,b)in((.06,.27),(.36,.58)) if h<3 else((.05,.22),(.27,.50),(.55,.62)): frame(gold,P1,d1,Y,w*.14,h*a,w*.72,h*(b-a)+h*.02,[(q*.55,v*.6) for q,v in FR],era)
        frame(gold,P1,d1,Y,w*.14,h*.66,w*.72,h*.28,[(q*.55,v*.6) for q,v in FR],era)
        kp=P0+D*w*.92+Y*1.05;lathe('brass',*(kp+F*sg*.03-Y*.03),[(0,0),(.028,.01),(.032,.03),(.02,.055),(0,.06)],8,era)
    grid(m,H+D*w+F*t/2,-F,Y,t,h,1,4,era);grid(m,H-F*t/2,F,Y,t,h,1,4,era);grid(m,H+Y*h-F*t/2 ,D,-F,w,t,1,1,era) if False else grid(m,H+Y*h+F*t/2,D,-F,w,t,2,1,era)
    if sol: c_=H+D*w/2;osolid(c_[0],c_[2],w/2,.06,math.atan2(-D[2],D[0]),O[1],O[1]+h,era)
def doorway(O,U,u,w,h,y=0,arch=0,cm='trim',head=True,era=3,gold='gold',crest=True):
    """obramienie drzwi z naczółkiem"""
    O=np.asarray(O,float);casing(cm,O,U,Y,u,y,w,h,arch,era=era);N=np.cross(U,Y)
    if head:
        yy=y+h+.16;hw=w/2+.26;sweep(cm,O+U*(u-hw)+Y*(yy+.16)-N*0,U,-N if False else N*-1,[(0,0),(2*hw,0)],[],False) if False else None
        box_w=lambda a,b,c,d,dd,mm:[rect(mm,O+U*(u-a/2+c)+Y*b+N*dd,U,Y,a,d,era=era,lit='V'),grid(mm,O+U*(u-a/2+c)+Y*(b+d)+N*dd,U,-N,a,dd,2,1,era),grid(mm,O+U*(u-a/2+c)+Y*b,U,N,a,dd,2,1,era),grid(mm,O+U*(u+a/2+c)+Y*b+N*dd,-N,Y,dd,d,1,1,era),grid(mm,O+U*(u-a/2+c)+Y*b,N,Y,dd,d,1,1,era)]
        box_w(2*hw-.1,yy,0,.26,.06,cm);box_w(2*hw+.1,yy+.26,0,.07,.16,cm);box_w(2*hw+.2,yy+.33,0,.06,.22,cm)
        if crest:
            T=[(-hw-.1,0),(hw+.1,0),(0,.42*w/1.6)];sweep(cm,O+U*u+Y*(yy+.39),U,Y,[T[1],T[2],T[0]],[(-.0,.05),(-.0,.20),(.06,.20),(.09,.10),(.09,.05)],False,era);poly(cm,O+U*u+Y*(yy+.39)+N*.05,U,Y,T,era=era,lit='V');lathe(gold,*(O+U*u+Y*(yy+.42)+N*.06),[(0,0),(.10,.03),(.13,.10),(.10,.18),(0,.21)],10,era)
def dentils(m,O,U,L,y,d=.10,s=.09,step=.18,h=.10,era=3):
    N=np.cross(U,Y);n=int(L/step);O=np.asarray(O,float);o=(L-(n-1)*step)/2;ry=math.atan2(-U[2],U[0]);bm=box_mesh(s,h,d,9,'xXZy')
    ms=[]
    for i in range(n): ms.append(move((bm[0]+A3(0,h/2,d/2),bm[1],bm[2],bm[3]),o+i*step,0,0))
    P,N_,Q,I=merge(ms);R=np.stack([U,Y,N]);add(m,O+Y*y+P@R,N_@R,Q,I,era)
def ellip(cx,cy,rx,ry,n=40): return [(cx+rx*math.cos(a),cy+ry*math.sin(a)) for a in np.linspace(0,2*PI,n,endpoint=False)]
def jag(cx,cy,r,n=16,seed=0,k=.35): q=np.random.default_rng(abs(int(seed)));return [(cx+r*(1-k+2*k*q.random())*math.cos(a),cy+r*(1-k+2*k*q.random())*math.sin(a)) for a in np.linspace(0,2*PI,n,endpoint=False)]
def cone_flame(): pass
def shaft(p,q,w,h,i=1.): cur().extra.append(['shaft',*[round(float(v),2) for v in(*p,*q,w,h,i)]])
def facez(x,y):
    """relief twarzy słońca na kole jednostkowym: czoło, brwi, przymknięte oczy, nos, policzki, uśmiech"""
    g=lambda u:np.exp(-u*u);ax=abs(x);r2=x*x+y*y;h=.30*np.sqrt(np.clip(1.04-r2,0,None))
    yb=.27+.09*np.cos((ax-.32)*4.2);h+=.060*g((y-yb)/.050)*g((ax-.32)/.24);h-=.085*g((ax-.30)/.17)*g((y-.115)/.105);h+=.070*g((ax-.31)/.125)*g((y-.095)/.062);yl=.050+.35*(ax-.31)**2;h-=.050*g((y-yl)/.020)*g((ax-.31)/.15)
    n=np.clip((.30-y)/.42,0,1);h+=g(x/(.050+.045*n))*.150*n*(y>-.16)+0;h+=.075*g(x/.080)*g((y+.115)/.060);h+=.045*g((ax-.095)/.045)*g((y+.135)/.045);h-=.040*g((y+.185)/.030)*g(x/.11)
    h+=.060*g((ax-.44)/.17)*g((y+.17)/.16);y2=y+.375-.55*x*x;h+=.055*g((y2-.045)/.034)*g(x/.20)+.060*g((y2+.045)/.038)*g(x/.16);h-=.055*g(y2/.016)*g(x/.24);h-=.035*g((ax-.285)/.045)*g((y2)/.050);h+=.055*g(x/.17)*g((y+.62)/.10);return h
def sun(c,U,V,N,r=.5,m='gold',half=0):
    """słońce z twarzą: herb Zawilskich. half=-1/1: tylko lewa/prawa połowa"""
    c=np.asarray(c,float);R=.80*r;nr=15;na=21 if half else 40;an=np.linspace(-PI/2,PI/2,na) if half else np.linspace(0,2*PI,na+1)[:-1];rr=np.linspace(0,1,nr+1)[1:]**.92;x=np.concatenate([[0]]+[q*np.cos(an) for q in rr])*(half or 1);y=np.concatenate([[0]]+[q*np.sin(an) for q in rr]);H=facez(x,y);e=.004;gx=(facez(x+e,y)-facez(x-e,y))/(2*e);gy=(facez(x,y+e)-facez(x,y-e))/(2*e);gx,gy=np.clip(gx,-2.2,2.2),np.clip(gy,-2.2,2.2);n_=len(an);J=range(n_-1) if half else range(n_);I=[(0,1+j,1+(j+1)%n_) for j in J]+[t for i in range(nr-1) for j in J for t in((1+i*n_+j,1+(i+1)*n_+j,1+(i+1)*n_+(j+1)%n_),(1+i*n_+j,1+(i+1)*n_+(j+1)%n_,1+i*n_+(j+1)%n_))];I=np.array(I)
    for s in(1,-1):
        P=c+U*(x*R)[:,None]+V*(y*R)[:,None]+N*s*((H+.02)*R)[:,None];Q=nz(N*s-U*gx[:,None]-V*gy[:,None]);g=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);J_=I.copy();bad=np.sum(g*(N*s),1)<0;J_[bad]=J_[bad][:,::-1];add(m,P,Q,np.stack([x,y],1)*R/MATS[m][2],J_)
        for i in range(16):   # promienie: na przemian proste i faliste, z grzbietem
            a=i*PI/8+PI/16;ca,sa=math.cos(a),math.sin(a)
            if half and ca*half<.05: continue
            d=U*ca+V*sa;t=U*-sa+V*ca;L=(1.42 if i%2 else 1.26)*r-R*.97;k=6 if i%2 else 2;T=[];Nn=[];Uv=[];Ix=[]
            for j in range(k+1):
                v=j/k;w=.115*r*(1-v)**.8*(1.12 if j==0 else 1);o=c+d*(R*.97+L*v)+t*((.050*r*math.sin(v*5.4)*(v if i%2 else 0)));T+=[o-t*w,o+N*s*.075*r*(1-v),o+t*w];Nn+=[nz(N*s*.7-t),nz(N*s),nz(N*s*.7+t)];Uv+=[(0,L*v),(w,L*v),(2*w,L*v)]
            for j in range(k):
                for q in(0,1): u=j*3+q;Ix+=[(u,u+3,u+4),(u,u+4,u+1)]
            T=np.array(T);Ix=np.array(Ix);g=np.cross(T[Ix[:,1]]-T[Ix[:,0]],T[Ix[:,2]]-T[Ix[:,0]]);bad=g@(N*s)<0;Ix[bad]=Ix[bad][:,::-1];add(m,T,Nn,np.array(Uv)/MATS[m][2],Ix)
