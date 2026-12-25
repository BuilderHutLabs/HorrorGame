from arch import *
import arch
def sides(x0,x1,z0,z1): return dict(s=((x1,z1),(x0,z1)),e=((x1,z0),(x1,z1)),n=((x0,z0),(x1,z0)),w=((x0,z1),(x0,z0)))
def op(p,w,h,y=0,arch=0,kind='door',d=.35,**k): return dict(p=p,w=w,h=h,y=y,arch=arch,kind=kind,d=d,**k)
def win(p,w,h,y,arch=1,d=.45,**k): return op(p,w,h,y,arch,'window',d,**k)
def tou(side,x0,x1,z0,z1,o): p=o['p'];return dict(o,u=dict(s=x1-p,e=p-z0,n=p-x0,w=z1-p)[side])
def basis(side,x0,x1,z0,z1,y=0): a,b=sides(x0,x1,z0,z1)[side];a=np.array(a,float);b=np.array(b,float);d=(b-a)/np.linalg.norm(b-a);return A3(a[0],y,a[1]),A3(d[0],0,d[1]),float(np.linalg.norm(b-a))
def shell(x0,x1,z0,z1,y0,y1,ops,d=.5,top=None,bot=True,era=3):
    """szczelna skorupa dla światła: ściany w odległości d z otworami tylko na okna"""
    for s in 'senw':
        O,Uu,L=basis(s,x0,x1,z0,z1,y0);N=np.cross(Uu,Y);dd=max([d]+[o.get('d',.35)+.01 for o in ops.get(s,[]) if o['kind']=='window']);h=[opshape(dict(tou(s,x0,x1,z0,z1,o))) for o in ops.get(s,[]) if o['kind'] in('window','open')]
        sh=sbox(-dd,-.4,L+dd,y1-y0+.4);sh=sh.difference(unary_union(h)) if h else sh;poly('black',O-N*dd,Uu,Y,sh,era=era,lit='V');cur().parts[-1]['mode']='H'
    P=sbox(x0-.7,-z1-.7,x1+.7,-z0+.7)
    if top is not False:
        for e in(1,2): poly('black',(0,y1+.3,0),X,-Zz,P if (top is None or e==2) else P.difference(top),era=e,lit='V');cur().parts[-1]['mode']='H'
    if bot: poly('black',(0,y0-.3,0),X,-Zz,P,era=era,lit='V');cur().parts[-1]['mode']='H'
def segs(L,cuts):
    out=[];s=0
    for l,r in sorted(cuts):
        if l-s>.04: out.append((s,l))
        s=max(s,r)
    if L-s>.04: out.append((s,L))
    return out
def trimline(m,side,box,y,prof,ops,era=3,pad=.18,ya=0,yb=.4):
    x0,x1,z0,z1=box;O,Uu,L=basis(side,x0,x1,z0,z1,y);cuts=[(o['u']-o['w']/2-pad,o['u']+o['w']/2+pad) for o in ops if o.get('y',0)<yb and o.get('y',0)+o['h']>ya]
    for s,e in segs(L,cuts): sweep(m,O+Uu*s,-Uu,np.cross(Y,-Uu),[(-(e-s),0),(0,0)],prof,False,era)
def room(x0,x1,z0,z1,y,h,ops={},wall_='damr',low='stucco',hd=1.0,fl='herr',ceil='stucco',corn='trim',cs=1.,base='trim',gold_='gold',floor_=True,kind='wood',ceil_=True,sh=True,cut=None,ceilcut=None,fcut=None,panels=True,wood='wood',head=True,era=3,q=1.,topcut=None,wuv=0,solid_=True,cornice=True,gl=True,door_cas='trim',crest=False,broken=.45,win_cas='trim'):
    box=(x0,x1,z0,z1);C=y+h;cs_=[(a*cs,b*cs) for a,b in CORN];R={}
    for s,(a,b) in sides(*box).items():
        L=[tou(s,*box,o) for o in ops.get(s,[])];R[s]=L
        if hd: wall(low,a,b,y,y+hd,[dict(o,h=min(o['h'],hd-o.get('y',0)),arch=0) for o in L if o.get('y',0)<hd],era,q=q,solid_=False,revmat='trim') if False else None
        LL=[dict(o,rm=o.get('rm','trim' if o['kind']=='window' else wood)) for o in L]
        if hd:
            # dolny pas osobnym materiałem: wycięcie wspólnych otworów
            O,Uu,Ln=basis(s,*box,y);S=sbox(0,0,Ln,hd);H=[opshape(o) for o in LL if not o.get('blind')];S=S.difference(unary_union(H)) if H else S;poly(low,O,Uu,Y,S,era=era,q=q)
            c2=sbox(0,-.01,Ln,hd);c2=c2 if cut is None or s not in cut else c2.union(cut[s])
            wall(wall_,a,b,y,C,LL,era,cut=c2,q=q,uvo=(0,wuv),solid_=solid_)
            trimline(gold_,s,box,y+hd-.03,DADO,L,era,ya=hd-.1,yb=hd+.1)
            if panels:
                O,Uu,Ln=basis(s,*box,y)
                for a0,b0 in segs(Ln,[(o['u']-o['w']/2-.2,o['u']+o['w']/2+.2) for o in L if o.get('y',0)<hd-.05]):
                    n=max(1,round((b0-a0)/1.5));w=(b0-a0)/n
                    for i in range(n):
                        if w>.5: frame(low if low in('trim','panel','wood') else 'trim',O,Uu,Y,a0+i*w+.12,.47,w-.24,hd-.62,[(p*.6,v*.7) for p,v in FR],era)
        else: wall(wall_,a,b,y,C,LL,era,cut=cut.get(s) if cut else None,q=q,uvo=(0,wuv),solid_=solid_)
        if base: trimline(base,s,box,y,BASE,L,era)
        O,Uu,Ln=basis(s,*box,y)
        for o in L:
            if o['kind']=='window':
                casing(win_cas,O,Uu,Y,o['u'],o['y'],o['w'],o['h'],o.get('arch',0),era=era)
                if gl: glazing(O,Uu,o['u'],o['y'],o['w'],o['h'],o.get('arch',0),seed=int(abs(o['u'])*7+x0*3),depth=o['d']*.6,broken=o.get('broken',broken),nx=o.get('nx',2),ny=o.get('ny',4),fm=o.get('fm','trim'))
                if o.get('y',0)<1.2 and o.get('y',0)>.2: c=O+Uu*o['u']+Y*(o['y']-.05)+np.cross(Uu,Y)*.09;box_(win_cas,c,Uu,o['w']+.36,.05,.24,era)
            elif o['kind'] in('door','pass') and not o.get('nocas'): doorway(O,Uu,o['u'],o['w'],o['h'],0,o.get('arch',0),door_cas,head=head and not o.get('arch'),crest=o.get('crest',crest),gold=gold_,era=era)
    if floor_: S=sbox(x0,-z1,x1,-z0);S=S if fcut is None else S.difference(fcut);poly(fl,(0,y,0),X,-Zz,S,era=era,q=q);floor(x0,x1,z0,z1,y,3,kind) if fcut is None else None
    if ceil_: S=sbox(x0,z0,x1,z1);poly(ceil,(0,C,0),X,Zz,S if ceilcut is None else S.difference(ceilcut),era=1 if ceilcut is not None else era,q=q*.8);poly(ceil,(0,C,0),X,Zz,S,era=2,q=q*.8) if ceilcut is not None else None
    if corn and cornice: hsweep(corn,C-.6*cs,room_loop(*box),cs_);hsweep(gold_,C-.6*cs-.14,room_loop(*box),[(a*.8,b*.8) for a,b in DADO])
    if sh: shell(*box,y,C,ops,.45,top=topcut)
    # progi drzwi
    for s in 'senw':
        for o in R[s]:
            if o['kind'] in('door','pass','open') and o.get('y',0)<.05 and not o.get('blind'):
                O,Uu,Ln=basis(s,*box,y);N=np.cross(Uu,Y);d=o.get('d',.35);p=O+Uu*(o['u']-o['w']/2);rect(fl if kind=='wood' else fl,p-N*d if False else p,Uu,-N,o['w'],d,era=era,q=.6);q2=p-N*d+Uu*o['w'];floor(min(p[0],q2[0]),max(p[0],q2[0]),min(p[2],q2[2]),max(p[2],q2[2]),y,3,kind)
    return R
def box_(m,c,Uu,w,h,d,era=3): box(m,c[0],c[1],c[2],w,h,d,ry=math.atan2(-Uu[2],Uu[0]),era=era)
def wallbasis(side,box,y): return basis(side,*box,y)
def onwall(side,bx,p,y,d=0.):  # punkt na ścianie (współrzędna świata p), normalna do wnętrza
    x0,x1,z0,z1=bx;return dict(s=(A3(p,y,z1-d),-Zz),n=(A3(p,y,z0+d),Zz),e=(A3(x1-d,y,p),-X),w=(A3(x0+d,y,p),X))[side]
RY=dict(s=PI,n=0,e=-PI/2,w=PI/2)     # obrót przedmiotu stojącego plecami do ściany (przód modelu +z)
def wscon(side,bx,p,y,**k): O,N=onwall(side,bx,p,y);sconce(O,N,**k)
def drapes(side,bx,o,m='velvet',y=0,top=.35,both=3,w=.95,rag=.6):
    """para zasłon przy oknie o (z room(ops)), lambrekin tylko WTEDY"""
    O,Uu,L=basis(side,*bx,y);N=np.cross(Uu,Y);u=tou(side,*bx,o)['u'];H=o.get('y',0)+o['h']+top;W_=o['w']/2+.45
    for t in(-1,1):
        a=u-W_ if t<0 else u+W_-w
        curtain(O+Uu*a+Y*H+N*.10,Uu,w,H-.06 if o.get('y',0)<1.3 else o['h']+top+.5,m,era=2,folds=6,tie=.62,gather=-t);curtain(O+Uu*a+Y*H+N*.10,Uu,w,(H-.06)*.86,m,era=1,folds=5,tie=.6,gather=-t,rag=rag,ny=7)
    c=O+Uu*u+Y*H+N*.14;box_('gold',c,Uu,2*W_+.2,.12,.22);curtain(O+Uu*(u-W_-.05)+Y*(H+.10)+N*.18,Uu,2*W_+.1,.5,m,era=2,folds=int(o['w']*5),amp=.045,ny=2,nx=int(o['w']*18))
def pquad(m,O,A,B,N,uv,era=3,nx=5,ny=8):
    """płótno z gęstą siatką: światło świec liczone w wierzchołkach nie może zależeć od samych rogów przy ramie"""
    u0,v0,u1,v1=uv;g=[(i/nx,j/ny) for j in range(ny+1) for i in range(nx+1)];I=[]
    for j in range(ny):
        for i in range(nx): k=j*(nx+1)+i;I+=[(k,k+1,k+nx+2),(k,k+nx+2,k+nx+1)]
    add(m,[np.asarray(O)+np.asarray(A)*a+np.asarray(B)*b for a,b in g],[N]*len(g),[(u0+(u1-u0)*a,-v1+(v1-v0)*b) for a,b in g],I,era)
def painting(side,bx,p,y,w,h,m,uv=(0,0,1,1),era=3,fr='gold',fw=.09,tilt=0,d=.02,empty=0):
    """obraz w ramie; uv = wycinek atlasu (u0,v0,u1,v1; v od góry)"""
    O,N=onwall(side,bx,p,y,d);Uu=np.cross(Y,N);c,s=math.cos(tilt),math.sin(tilt);A=Uu*c+Y*s;B=-Uu*s+Y*c;u0,v0,u1,v1=uv;q=[O-A*w/2-B*h/2+N*.03,O+A*w/2-B*h/2+N*.03,O+A*w/2+B*h/2+N*.03,O-A*w/2+B*h/2+N*.03]
    pquad(m,q[0],A*w,B*h,N,uv,era);sweep(fr,O,A,B,[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],[(fw,0),(fw,.03),(fw*.7,.07),(fw*.3,.05),(0,.07),(-.02,.03),(-.02,.03)][::-1] if False else [(-fw,0),(-fw,.03),(-fw*.7,.07),(-fw*.3,.05),(0,.065),(.02,.03)],True,era,1.6)
def mirror(side,bx,p,y,w,h,arch_=1,era=3,fr='gold',fw=.10,m='mirror',crest=True):
    """lustro w złoconej ramie; y = dół tafli"""
    O,N=onwall(side,bx,p,y,.02);Uu=np.cross(Y,N);sh=opshape(dict(u=0,w=w,h=h,y=0,arch=arch_ and min(w/2,.42*w)))
    poly(m,O+N*.03,Uu,Y,sh,era=era,lit='V',uvs=1.6);R=outline(dict(u=0,w=w,h=h,y=0,arch=arch_ and min(w/2,.42*w)))
    sweep(fr,O,Uu,Y,[tuple(v) for v in R],[(-fw,0),(-fw,.04),(-fw*.6,.09),(-fw*.2,.06),(0,.075),(.03,.035)],True,era,1.6)
    if crest: put(fr,move(lathe_mesh([(0,0),(.13,.03),(.17,.10),(.10,.20),(0,.24)],10),0,h-.02,0),*(O+N*.05),ry=math.atan2(N[0],N[2]),s=(w/1.3,1,.45),era=era)
def table(x,z,y,L,W_,h=.76,m='wood',ry=0,legs=4,era=3,cloth=None,sol=True):
    if cloth:
        box(cloth,x,y+h-.03,z,L+.06,.03,W_+.06,ry,era=2 if era==3 else era,sub=.5);c,s=math.cos(ry),math.sin(ry)
        P=lambda a,b:(x+a*c+b*s,z-a*s+b*c);cs=[(-L/2-.03,-W_/2-.03),(L/2+.03,-W_/2-.03),(L/2+.03,W_/2+.03),(-L/2-.03,W_/2+.03)]
        for i in range(4): a=P(*cs[(i+1)%4]);b=P(*cs[i]);l=math.dist(a,b);curtain((a[0],y+h,a[1]),A3((b[0]-a[0])/l,0,(b[1]-a[1])/l),l,h-.16,cloth,era=2 if era==3 else era,folds=max(3,int(l*4)),amp=.018,ny=2,nx=max(6,int(l*14)))
    box(m,x,y+h-.06,z,L,.045,W_,ry,era=era if not cloth else 1,sub=.6);box(m,x,y+h-.15,z,L-.16,.09,W_-.16,ry,era=era if not cloth else 1,sub=1.2)
    c,s=math.cos(ry),math.sin(ry);n=max(2,int(L/2.2)+1)
    for i in range(n):
        for t in(-1,1): a=(-L/2+.16)+(L-.32)*i/(n-1);b=t*(W_/2-.14);lathe(m,x+a*c+b*s,y,z-a*s+b*c,[(.03,0),(.045,.05),(.03,.12),(.05,.3),(.065,.42),(.04,.52),(.055,.58),(.055,h-.1)],8,era if not cloth else 1)
    if sol: osolid(x,z,L/2,W_/2,ry,y,y+h,era)
def plate(x,y,z,m='trim',era=2,s=1.): lathe(m,x,y,z,[(0,.004),(.07*s,.004),(.13*s,.018),(.128*s,.022),(.07*s,.010),(0,.010)],20,era)
def glassw(x,y,z,era=2,s=1.): lathe('crystal',x,y,z,[(0,0),(.034*s,.002),(.006*s,.01),(.006*s,.075*s),(.03*s,.10*s),(.036*s,.15*s),(.03*s,.19*s)],12,era)
def bookrow(x,y,z,L,ry=0,h=.32,d=.22,era=3,r=0,fall=0):
    """rząd książek: przednia ścianka z teksturą grzbietów"""
    c,s=math.cos(ry),math.sin(ry);Uu=A3(c,0,-s);N=A3(s,0,c);O=A3(x,y,z)-Uu*L/2+N*d/2;m=1.45;q=np.random.default_rng(int(abs(x*97+y*31+z*57)*10)%9999);row=int(q.integers(4));u0=q.random()*4;v0=-(1-(row+1)*.25)
    P=[O,O+Uu*L,O+Uu*L+Y*h,O+Y*h];v1=(row+1)*.25;add('books',P,[N]*4,[(u0,-v1),(u0+L/1.45,-v1),(u0+L/1.45,-v1+.25),(u0,-v1+.25)],[(0,1,2),(0,2,3)],era);grid('ink',O+Y*h*.86,Uu,-N,L,d,max(1,int(L/.9)),1,era)
def bookcase(x,z,y,w,h,ry=0,d=.36,m='wood',era=3,shelves=None,gap=.12,corn=True,empty=.12,sol=True,first=.42):
    c,s=math.cos(ry),math.sin(ry);Uu=A3(c,0,-s);N=A3(s,0,c);at=lambda a,b:(x+Uu[0]*a+N[0]*b,z+Uu[2]*a+N[2]*b);q=np.random.default_rng(int(abs(x*31+z*17+y*7)*10)%9999)
    for t in(-1,1): px,pz=at(t*(w/2-.03),0);box(m,px,y,pz,.06,h,d,ry,era,sub=1.2,faces='xXZ')
    px,pz=at(0,-d/2+.02);box(m,px,y,pz,w,h,.03,ry,era,sub=1.4,faces='Z');px,pz=at(0,.02);box(m,px,y,pz,w-.1,first,d,ry,era,sub=1.,faces='ZY');k=shelves or max(2,int((h-first)/.42));st=(h-first-.08)/k
    for i in range(k+1): px,pz=at(0,0);box(m,px,y+first+i*st-.02,pz,w-.1,.03,d-.03,ry,era,sub=1.,faces='ZYy')
    for i in range(k):
        a=-w/2+.09
        while a<w/2-.2:
            l=min(w/2-.09-a,.5+q.random()*1.2);px,pz=at(a+l/2,.0)
            if q.random()>empty: bookrow(px,y+first+i*st+.012,pz,l-.02,ry,min(st-.06,.33),d-.12,era if q.random()>.14 else 2)
            a+=l+.01
    if corn: px,pz=at(0,.04);box(m,px,y+h,pz,w+.10,.10,d+.10,ry,era,sub=1.2);box(m,px,y+h+.10,pz,w+.2,.05,d+.2,ry,era,sub=1.2)
    if sol: osolid(x,z,w/2,d/2+.02,ry,y,y+h,era)
def polki(h,first=.42,shelves=None):
    """górne powierzchnie półek regału bookcase o tych samych parametrach"""
    k=shelves or max(2,int((h-first)/.42));st=(h-first-.08)/k;return [first+i*st+.010 for i in range(k+1)]
def debrisroom(x0,x1,z0,z1,y,n=7,seed=1,leaf=True,r=1.):
    q=np.random.default_rng(seed)
    for i in range(n):
        a=x0+.8+q.random()*(x1-x0-1.6);b=z0+.8+q.random()*(z1-z0-1.6)
        if leaf and i%2==0: leafpile(a,y,b,(.6+q.random()*.8)*r,.05,seed=seed*10+i)
        else: rubble(a,y,b,.35+.5*q.random(),8,h=.08,seed=seed*10+i)
M('fruit',('trim_n','#4a3a2a'),('trim','#b8241c',1,.5),1.,.1,.2);M('fruit2',('trim_n','#4a3a2a'),('trim','#d9a02c',1,.5),1.,.1,.4);M('roast',('trim_n','#3a2a1e'),('brass','#8a6a4c',1,.9),.35,.1,.25);M('soot',('velv0','#201d1a'),('velv0','#2a2420'),1.,.03,.04);M('ember',('velv0','#201c1a'),('trim','#ff6a1c'),1.,.03,.3,em=1.1)
def fireplace(side,bx,p,y,w=1.8,h=1.3,m='mred',top='mwhite',d=.36,fire=True):
    O,N=onwall(side,bx,p,y);Uu=np.cross(Y,N);ry=math.atan2(N[0],N[2]);at=lambda a,c,dd:O+Uu*a+Y*c+N*dd
    for s in(-1,1): c=at(s*(w/2+.02),0,d/2);box(m,c[0],y,c[2],.34,h,d,ry);c=at(s*(w/2+.02),0,d/2+.06);box(top,c[0],y,c[2],.40,.14,d+.12,ry);c=at(s*(w/2+.02),h*.80,d);put('gold',lathe_mesh([(.092,0),(.095,.008),(.088,.016),(.080,.012),(.074,.011)],28),c[0],c[1],c[2],ry,1.,PI/2,0,3);put('gold',lathe_mesh([(.074,.008),(.070,.022),(.050,.030),(.030,.022),(.024,.022),(.026,.032),(.018,.041),(0,.044)],48,flute=(8,.34,.015,.0305)),c[0],c[1],c[2],ry,1.,PI/2,0,3)
    c=at(0,h-.28,d/2);box(m,c[0],y+h-.28,c[2],w-.28,.28,d,ry);c=at(0,h,d/2+.03);box(top,c[0],y+h,c[2],w+.60,.08,d+.14,ry,sol=False);osolid(c[0],c[2],w/2+.3,d/2+.08,ry,y,y+h)
    o=at(-w/2+.18,0,.02);rect('soot',o,Uu,Y,w-.36,h-.28,lit='V');c=at(0,.10,d*.55);
    for i in range(4): put('wood' if False else 'soot',tube_mesh([(-.32,0,0),(.32,.02,0)],.05,6),c[0],y+.10+.05*(i%2),c[2],ry+.5*(i-1.5))
    if fire:
        q=np.random.default_rng(int(p*10)%99)
        for i in range(9): a=(q.random()-.5)*.7;v=at(a,.12,d*.45+q.random()*.12);flame(v[0],v[1]+.08+q.random()*.10,v[2],1.9+q.random()*1.6)
        for i in range(3): v=at((i-1)*.24,.30,d*.75);candle(v[0],v[1],v[2],3.2)
        put('ember',lathe_mesh([(0,.12),(.22,.07),(.36,0)],10),c[0],y+.01,c[2],s=(1.,1,.45),ry=ry,era=2)

def groin(m,x0,x1,z0,z1,y,rise,na=4,nb=12,era=3,rib='stone',r=.07,f=hg,edges=True):
    """sklepienie krzyżowe: 4 wysklepki + żebra"""
    cx,cz,hx,hz=(x0+x1)/2,(z0+z1)/2,(x1-x0)/2,(z1-z0)/2;df=lambda v:(f(min(1,v+.03))-f(max(-1,v-.03)))/(min(1,v+.03)-max(-1,v-.03))
    for ax in(0,1):
        for s in(-1,1):
            P=[];N=[];Uv=[];I=[]
            for i in range(na+1):
                a=max(i/na,.015)
                for j in range(nb+1):
                    v=a*(-1+2*j/nb);h=y+rise*f(v)
                    if ax==0: p=(cx+s*a*hx,h,cz+v*hz);n=(0,-1,rise*df(v)/hz)
                    else: p=(cx+v*hx,h,cz+s*a*hz);n=(rise*df(v)/hx,-1,0)
                    P.append(p);N.append(n);Uv.append((p[0] if ax==0 else p[2],v*(hz if ax==0 else hx)*1.35))
            for i in range(na):
                for j in range(nb): b=i*(nb+1)+j;I+=[(b,b+1,b+nb+2),(b,b+nb+2,b+nb+1)]
            P=np.array(P);N=nz(np.array(N));I=np.array(I);g=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);bad=np.sum(g*N[I[:,0]],1)<0;I[bad]=I[bad][:,::-1];add(m,P,N,np.array(Uv)/MATS[m][2],I,era,bias=.03)
    if rib:
        T=np.linspace(-1,1,15)
        for s in(-1,1): put(rib,tube_mesh([(cx+t*hx,y+rise*f(t)-.02,cz+s*t*hz) for t in T],r,5),era=era)
        if edges:
            for x in(x0,x1): put(rib,tube_mesh([(x,y+rise*f(t)-.02,cz+t*hz) for t in T],r*1.15,5),era=era)
def barrel(m,x0,x1,z0,z1,y,rise,ax=0,nb=10,na=None,era=3,k=.94):
    """sklepienie kolebkowe wzdłuż osi ax (0=x, 1=z)"""
    L=(x1-x0) if ax==0 else (z1-z0);w=(z1-z0) if ax==0 else (x1-x0);na=na or max(2,int(L/.9));a0=math.sqrt(1-k*k);f=lambda v:(math.sqrt(1-(v*k)**2)-a0)/(1-a0);P=[];N=[];Uv=[];I=[]
    for i in range(na+1):
        for j in range(nb+1):
            v=-1+2*j/nb;d=(f(min(1,v+.03))-f(max(-1,v-.03)))/(min(1,v+.03)-max(-1,v-.03));h=y+rise*f(v);l=L*i/na;c=(v+1)/2*w
            P.append((x0+l,h,z0+c) if ax==0 else (x0+c,h,z0+l));N.append((0,-1,rise*d/w*2) if ax==0 else (rise*d/w*2,-1,0));Uv.append((l,c*1.1))
    for i in range(na):
        for j in range(nb): b=i*(nb+1)+j;I+=[(b,b+1,b+nb+2),(b,b+nb+2,b+nb+1)]
    P=np.array(P);N=nz(np.array(N));I=np.array(I);g=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);bad=np.sum(g*N[I[:,0]],1)<0;I[bad]=I[bad][:,::-1];add(m,P,N,np.array(Uv)/MATS[m][2],I,era,bias=.03)
def arcade(m,a,b,y0,y1,ops,th=.6,rm=None,sol=True):
    """dwustronna ściana z arkadami; a->b lewa->prawa patrząc od strony normalnej"""
    a=np.array(a,float);b=np.array(b,float);L=np.linalg.norm(b-a);d=(b-a)/L;N=np.cross(A3(d[0],0,d[1]),Y);n=np.array([N[0],N[2]])*th/2
    wall(m,a+n,b+n,y0,y1,[dict(o,d=th,rm=rm or m) for o in ops],solid_=False);wall(m,b-n,a-n,y0,y1,[dict(o,u=L-o['u'],d=0) for o in ops],solid_=False)
    if sol:
        s=0;iv=[]
        for l,r in sorted((o['u']-o['w']/2,o['u']+o['w']/2) for o in ops if o.get('y',0)<.7 and o['h']>1.6): iv.append((s,l));s=r
        for s,e in iv+[(s,L)]:
            if e-s>.02: c=a+d*(s+e)/2;osolid(c[0],c[1],(e-s)/2,th/2,math.atan2(-d[1],d[0]),y0,y1)
def cask(x,y,z,r=.42,L=1.,ry=0,era=3,lying=True):
    ms=lathe_mesh([(r*.82,0),(r*.96,L*.25),(r,L*.5),(r*.96,L*.75),(r*.82,L),(r*.74,L),(r*.74,L*.96),(0,L*.96)],12);hs=[lathe_mesh([(r*(k+.012),h-.03),(r*(k+.03),h-.02),(r*(k+.03),h+.02),(r*(k+.012),h+.03)],12) for k,h in((.86,L*.09),(.965,L*.27),(.965,L*.73),(.86,L*.91))]
    for m,q in(('wood',ms),('iron',merge(hs))): put(m,move(q,0,0,-L/2,rx=PI/2) if lying else q,x,y+(r if lying else 0),z,ry,era=era)
def pan(x,y,z,s=1.,m='brass',era=3,ry=0): put(m,merge([move(lathe_mesh([(0,0),(.13,0),(.15,.02),(.155,.07),(.145,.07),(.14,.025),(0,.02)],12),0,-.34,0,rx=PI/2),tube_mesh([(0,0,.02),(0,-.19,.03)],.011,5)]),x,y,z,ry,s,era=era)
def spiral(cx,cz,y0,y1,r=1.05,n=20,a0=PI*.5,tot=2*PI*.93,m='iron',rail='wood'):
    """kręcone schody, schodzą się kątem malejąco od a0; z = cz - r sin a"""
    lathe(m,cx,y0,cz,[(.05,0),(.05,y1-y0+1.0),(.08,y1-y0+1.03),(0,y1-y0+1.12)],8)
    for i in range(n):
        a=a0-tot*i/n;b=a0-tot*(i+1.15)/n;y=y0+(y1-y0)*(i+1)/n;P=[(.05*math.cos(a),.05*math.sin(a)),(r*math.cos(a),r*math.sin(a)),(r*math.cos((a+b)/2),r*math.sin((a+b)/2)),(r*math.cos(b),r*math.sin(b)),(.05*math.cos(b),.05*math.sin(b))]
        poly(m,(cx,y,cz),X,-Zz,P if Polygon(P).exterior.is_ccw else P[::-1],lit='V');poly(m,(cx,y-.035,cz),X,Zz,[(p[0],-p[1]) for p in P],lit='V');g=(a+b)/2;lathe(m,cx+r*.96*math.cos(g),y,cz-r*.96*math.sin(g),[(.012,0),(.012,.92)],5)
        q0=A3(cx+r*.97*math.cos(a),y-.035,cz-r*.97*math.sin(a));q1=A3(cx+r*.97*math.cos(b),y-.035,cz-r*.97*math.sin(b));d=q1-q0;rect(m,q0,nz(d),Y,float(np.linalg.norm(d)),.05,lit='V')
    put(rail,tube_mesh([(cx+r*.96*math.cos(a0-tot*t),y0+(y1-y0)*t+1.05,cz-r*.96*math.sin(a0-tot*t)) for t in np.linspace(0,1,int(tot*6))],.026,6));cur().extra.append(['spiral',round(cx,3),round(cz,3),r,round(y0,3),round(y1,3),round(a0,4),round(tot,4)]);csolid(cx,cz,.10,y0,y1+1)
def gear(r,n=24,w=.08,m='brass'):
    """koło zębate w płaszczyźnie XY, oś Z"""
    ms=[];f=lambda q:(q[0][:,[0,2,1]]*A3(1,1,1),q[1][:,[0,2,1]],q[2],q[3][:,::-1]);ms.append(f(lathe_mesh([(r*.80,-w/2),(r*.94,-w/2),(r*.94,w/2),(r*.80,w/2),(r*.80,-w/2)],28,20)));ms.append(f(lathe_mesh([(0,-w*.8),(r*.16,-w*.8),(r*.16,w*.8),(0,w*.8)],12,20)))
    for i in range(5): ms.append(move(box_mesh(r*.72,r*.09,w*.6,9),r*.48*math.cos(i*2*PI/5),r*.48*math.sin(i*2*PI/5),0,rz=i*2*PI/5))
    for i in range(n): a=i*2*PI/n;ms.append(move(box_mesh(r*.12,r*3.0/n,w,9,'XYyZz'),r*.98*math.cos(a),r*.98*math.sin(a),0,rz=a))
    return merge(ms)
def noise(x,z,r): cur().extra.append(['noise',round(x,2),round(z,2),r])
def hide(x,y,z,ry,k='szafa'): cur().extra.append(['hide',round(x,3),round(y,3),round(z,3),round(ry,3),k])
def finish(q=.5,sky=.06,hor=.11,**k):
    import mats
    bake(int(16+48*q),int(6+10*q),q,skyTop=sky,skyHor=hor,**k);export();mats.write(RT)
