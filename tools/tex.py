# Tekstury: skany Poly Haven + własne (marmur, adamaszek, zodiak...) i ich zniszczone odpowiedniki dla TERAZ
import numpy as np, math, os, sys, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.ndimage import gaussian_filter as gf, map_coordinates as mc, zoom, distance_transform_edt as edt
sys.path.insert(0,'/home/user/noce/tools'); import etc
T='/home/user/w/t/'; O='/home/user/noce/assets/t/'; os.makedirs(O,exist_ok=True)
G=lambda a,s:gf(a,s,mode='wrap')
def fn(n,b=1.6,s=0,lo=0,ax=(1,1)):
    r=np.random.default_rng(s);f=np.fft.fftfreq(n)*n;fy,fx=np.meshgrid(f*ax[1],f*ax[0],indexing='ij');q=np.hypot(fx,fy);q[0,0]=1;a=q**(-b/1.);a[q<lo]=0;a[0,0]=0
    z=np.fft.ifft2(np.fft.fft2(r.standard_normal((n,n)))*a).real;return z/z.std()
def warp(a,dx,dy):
    n=a.shape[0];y,x=np.meshgrid(np.arange(n),np.arange(n),indexing='ij');f=lambda c:mc(c,[y+dy,x+dx],order=1,mode='wrap');return f(a) if a.ndim==2 else np.stack([f(a[...,i]) for i in range(a.shape[2])],2)
sst=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
mix=lambda a,b,k:a+(b-a)*(k[...,None] if np.ndim(k)==2 and np.ndim(a+b)==3 else k)
col=lambda h:np.array([int(h[i:i+2],16)/255 for i in(1,3,5)])
def ph(n,sz=1024,k='d'): return np.asarray(Image.open(f'{T}{n}_{k}.jpg').convert('RGB').resize((sz,sz),Image.LANCZOS),float)/255
def phs(n,sz=1024):   # albedo z AO, normalna, chropowatość
    a=ph(n,sz);N=ph(n,sz,'n')[...,:2]*2-1;r=ph(n,sz,'a');return a*(.35+.65*r[...,:1]),N,r[...,1]
def h2n(h,k=2.): gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k;l=1/np.sqrt(1+gx*gx+gy*gy);return np.stack([-gx*l,gy*l],2)
def lum(a): return a@np.array([.3,.59,.11])
def sat(a,k): l=lum(a)[...,None];return np.clip(l+(a-l)*k,0,1)
def save(name,alb,N=None,R=.6,sz=1024,ns=512,q=190):
    alb=np.clip(np.nan_to_num(alb),0,1);im=Image.fromarray((alb*255+.5).astype('u1'));im=im if im.size[0]==sz else im.resize((sz,sz),Image.LANCZOS)
    b=etc.save(im,O+name+'.json',q);n=alb.shape[0]
    if N is None: N=np.zeros((n,n,2))
    R=np.ones((n,n))*R;nr=np.concatenate([N*.5+.5,np.clip(R,0,1)[...,None]],2);nr=Image.fromarray((np.clip(nr,0,1)*255+.5).astype('u1')).resize((ns,ns),Image.BOX if n%ns==0 else Image.LANCZOS)
    nr.save(O+name+'.jpg',quality=84,subsampling=0,optimize=True);im.resize((256,256)).save(f'/home/user/w/tmp/pv_{name}.png');print(name,b//1000,os.path.getsize(O+name+'.jpg')//1000,flush=True)
S=1024
def marble(base,vein,s=0,dens=1.,sz=S,thin=1.):
    w1,w2=fn(sz,2.2,s+1),fn(sz,2.2,s+2);n1=warp(fn(sz,1.9,s+3,2),w1*46*sz/1024,w2*46*sz/1024);n2=warp(fn(sz,1.7,s+4,4),w2*26*sz/1024,w1*26*sz/1024);cl=fn(sz,2.0,s+5)
    v=np.exp(-np.abs(n1)*22*thin)*sst(-.8,1.2,cl)+.55*np.exp(-np.abs(n2)*30*thin)*sst(-.2,1.6,-cl);v=np.clip(v*dens,0,1);b=np.asarray(base)*(1+.05*cl[...,None]+.02*fn(sz,1.2,s+6)[...,None]);b=mix(b,np.asarray(vein)*np.ones(3),v*.85+.10*sst(0,2,G(np.abs(n1),6)<.35)*1.)
    return np.clip(b,0,1),v
def dirt(s,n=S): return sst(-.6,1.6,fn(n,1.7,s))*.6+sst(0,2.2,fn(n,1.1,s+9,6))*.4
def aged(a,h,base='worn_plaster_wall',cover=.35,s=0,stain='#3a2f22',st=.5,dk=.62,sa=.45,k=2.,edge=1.,streak=.35,btint=1.,bias=0.):
    """zdarte płaty odsłaniające podłoże, zacieki, kurz"""
    n=a.shape[0];ba,bn,br=phs(base,n);ba=ba*np.asarray(btint);m=fn(n,1.75,s+20)+.32*fn(n,.9,s+21,8)+bias;t=np.quantile(m,1-cover);M=sst(-.02,.03,m-t);
    Dn=edt(M<=.5);rim=np.exp(-Dn/2.2)*(M<=.5)*edge;
    inn=edt(M>.5);shd=np.where(M>.5,np.exp(-inn/7.),0)
    c=sat(a,sa)*dk;zz=dirt(s+30,n);c=mix(c,col(stain)*np.ones_like(c)*.8,zz*st);sk=sst(.3,2.4,fn(n,1.3,s+33,2,(.3,3.2)));c=c*(1-streak*sk[...,None]);c=mix(c,np.ones_like(c)*.62,np.clip(rim*.55,0,1))
    o=mix(c,ba*(1-.55*shd[...,None])*(1-.35*zz[...,None]),M);H=G(np.where(M>.5,0,1.)+0.,.9)*.8+h*.35*(1-M);N=h2n(H+fn(n,1.2,s+40,10)*.012,k);N=mix(N,N*.6+bn*.9,M);return o,N,np.clip(.72+.2*zz+.1*M,0,1)
# ---------- wzory ----------
def flower(d,cx,cy,r,f,petals=6,rot=0.,inner=None):
    for i in range(petals):
        a=rot+i*2*math.pi/petals;P=[]
        for t in np.linspace(0,1,15): w=math.sin(math.pi*t**.75)*.30*r;P.append((t*r,w))
        for t in np.linspace(1,0,15): w=math.sin(math.pi*t**.75)*.30*r;P.append((t*r,-w))
        d.polygon([(cx+x*math.cos(a)-y*math.sin(a),cy+x*math.sin(a)+y*math.cos(a)) for x,y in P],fill=f)
    d.ellipse([cx-r*.2,cy-r*.2,cx+r*.2,cy+r*.2],fill=inner if inner is not None else f)
def curl(d,P,w0,w1,f):
    P=np.array(P,float);t=np.linspace(0,1,60)[:,None]
    if len(P)==4: B=(1-t)**3*P[0]+3*(1-t)**2*t*P[1]+3*(1-t)*t*t*P[2]+t**3*P[3]
    else: B=(1-t)**2*P[0]+2*(1-t)*t*P[1]+t*t*P[2]
    for i,(x,y) in enumerate(B): w=(w0+(w1-w0)*i/59)*(1 if i<55 else 1.35);d.ellipse([x-w,y-w,x+w,y+w],fill=f)
def damask_mask(n=1024,ss=2):
    N=n*ss;C=Image.new('L',(N,N),0);W=N/2.;H=N/1.   # komórka: pół szerokości x pełna wysokość, przesunięcie o pół
    def motif(d,cx,cy,k):
        s=N/1024*k;f=255
        for sx in(-1,1):
            q=lambda x,y:(cx+sx*x*s,cy+y*s)
            curl(d,[q(0,250),q(150,170),q(215,40),q(120,-70)],10*s,17*s,f);curl(d,[q(120,-70),q(60,-120),q(20,-60),q(66,-28)],17*s,7*s,f)
            curl(d,[q(0,250),q(70,120),q(100,60),q(50,10)],8*s,12*s,f);curl(d,[q(120,-70),q(190,-170),q(120,-280),q(0,-330)],15*s,8*s,f)
            curl(d,[q(158,-190),q(230,-190),q(226,-110),q(182,-122)],11*s,6*s,f);curl(d,[q(176,60),q(238,70),q(236,146),q(190,128)],11*s,6*s,f)
            for t in np.linspace(.1,.9,7): x,y=q(30+150*math.sin(math.pi*t),-300+t*560);
            for i in range(4): x,y=q(34+i*17,-196-i*20);d.ellipse([x-9*s,y-9*s,x+9*s,y+9*s],fill=f)
            curl(d,[q(20,170),q(60,150),q(70,190),q(40,205)],9*s,5*s,f)
        flower(d,cx,cy-120*s,92*s,f,6,math.pi/2,0);d.ellipse([cx-9*s,cy-129*s,cx+9*s,cy-111*s],fill=f);flower(d,cx,cy+96*s,46*s,f,6,math.pi/2,0);d.polygon([(cx,cy-290*s),(cx+26*s,cy-238*s),(cx,cy-214*s),(cx-26*s,cy-238*s)],fill=f)
    d=ImageDraw.Draw(C)
    for ox in(-1,0,1,2):
        for oy in(-1,0,1): motif(d,ox*W,oy*H+H*.5+(H/2 if ox%2 else 0),1.42)
    return np.asarray(C.resize((n,n),Image.LANCZOS),float)/255
def fabric(n=1024): y,x=np.meshgrid(np.arange(n),np.arange(n),indexing='ij');return .5+.25*np.sin(x*math.pi*2/4)+.25*np.sin(y*math.pi*2/4)
def damask(c0,c1,s=0): m=damask_mask();f=fabric();b=mix(col(c0)*np.ones((S,S,3)),col(c1)*np.ones((S,S,3)),m*(.86+.14*f));b=b*(.93+.07*f[...,None]+.03*fn(S,1.4,s)[...,None]);return b,G(m,1.1)*.8+f*.05,m
def planks(src,sz=1024): return ph(src,sz)
F=lambda n,s:ImageFont.truetype(n,s)
DV='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def zodiac(n=2048):
    r=np.random.default_rng(5);im=Image.new('RGB',(n,n),(16,30,66));d=ImageDraw.Draw(im,'RGB');c=n/2;g=(214,170,86);g2=(158,122,60);k=n/2048
    neb=fn(1024,2.,71);neb=zoom(neb,n/1024,order=1)[:n,:n];b=np.asarray(im,float)/255;b=b*(1+.35*np.clip(neb,-1.4,2)[...,None])+np.array([.05,.06,.09])*sst(.3,2,neb)[...,None];yy,xx=np.meshgrid(np.arange(n)-c,np.arange(n)-c,indexing='ij');rr=np.hypot(xx,yy)/c;b=mix(b,np.array([.32,.36,.46])*np.ones_like(b),np.exp(-rr*3.2)*.8);im=Image.fromarray((np.clip(b,0,1)*255).astype('u1'));d=ImageDraw.Draw(im)
    C=lambda R,w,f=g:d.ellipse([c-R*k,c-R*k,c+R*k,c+R*k],outline=f,width=max(1,int(w*k)))
    for R,w in((965,10),(940,3),(770,8),(748,3),(420,6),(404,2),(180,6)): C(R,w)
    L=lambda a,R0,R1,w,f=g:d.line([c+R0*k*math.cos(a),c+R0*k*math.sin(a),c+R1*k*math.cos(a),c+R1*k*math.sin(a)],fill=f,width=max(1,int(w*k)))
    for i in range(12): L(i*math.pi/6+math.pi/12,748,965,6)
    for i in range(360): L(i*math.pi/180,940,956 if i%5 else 965,2)
    ft=F(DV,int(120*k));fr=F('/home/user/w/f/cinzel-700.ttf',int(76*k)) if os.path.exists('/home/user/w/f/cinzel-700.ttf') else ft
    def glyph(t,a,R,ft,f=g,up=True):
        t2=Image.new('L',(int(260*k),int(260*k)),0);q=ImageDraw.Draw(t2);q.text((130*k,130*k),t,font=ft,fill=255,anchor='mm');t2=t2.rotate(-math.degrees(a)-90 if up else 0,resample=Image.BICUBIC);im.paste(Image.new('RGB',t2.size,f),(int(c+R*k*math.cos(a)-130*k),int(c+R*k*math.sin(a)-130*k)),t2)
    for i in range(12): glyph(chr(0x2648+i)+'\ufe0e' if False else chr(0x2648+i),i*math.pi/6-math.pi/2,856,ft);glyph(['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI'][i],i*math.pi/6-math.pi/2,470,fr,g2)
    pts=[]
    for i in range(900):
        a=r.random()*6.283;R=(r.random()**.6)*745;R=max(R,190);m=r.random()**6;q=(1.2+5*m)*k;x,y=c+R*k*math.cos(a),c+R*k*math.sin(a);d.ellipse([x-q,y-q,x+q,y+q],fill=(255,236,190) if m>.2 else (190,190,190))
        if m>.32:
            pts.append((x,y));q*=3.4
            for z in range(4): b2=z*math.pi/2;d.polygon([(x+q*math.cos(b2),y+q*math.sin(b2)),(x+q*.14*math.cos(b2+.785),y+q*.14*math.sin(b2+.785)),(x+q*.14*math.cos(b2-.785),y+q*.14*math.sin(b2-.785))],fill=(246,214,140))
    pts=np.array(pts)
    for i in range(12):
        a0=i*math.pi/6-math.pi/2;P=[(c+k*R*math.cos(a0+da),c+k*R*math.sin(a0+da)) for R,da in zip(560+r.random(6)*170,np.linspace(-.2,.2,6))]
        for u,v in zip(P,P[1:]): d.line([*u,*v],fill=g2,width=max(1,int(3*k)))
        for u in P: q=7*k;d.ellipse([u[0]-q,u[1]-q,u[0]+q,u[1]+q],fill=(255,226,160))
    for i in range(32):
        a=i*math.pi/16;R=390 if i%2==0 else 320;w=.052;d.polygon([(c+R*k*math.cos(a),c+R*k*math.sin(a)),(c+182*k*math.cos(a+w),c+182*k*math.sin(a+w)),(c+182*k*math.cos(a-w),c+182*k*math.sin(a-w))],fill=g if i%2==0 else g2)
    q=172*k;d.ellipse([c-q,c-q,c+q,c+q],fill=(226,180,92));q=150*k;d.ellipse([c-q,c-q,c+q,c+q],outline=(150,108,48),width=int(4*k))
    for sx in(-1,1): d.arc([c+sx*58*k-30*k,c-52*k,c+sx*58*k+30*k,c-4*k],200,340,fill=(120,82,36),width=int(7*k));d.arc([c+sx*58*k-26*k,c-24*k,c+sx*58*k+26*k,c+16*k],20,160,fill=(120,82,36),width=int(6*k))
    d.line([c,c-20*k,c-12*k,c+38*k],fill=(120,82,36),width=int(6*k));d.line([c-12*k,c+38*k,c+10*k,c+40*k],fill=(120,82,36),width=int(6*k));d.arc([c-46*k,c+34*k,c+46*k,c+96*k],15,165,fill=(120,82,36),width=int(8*k))
    for(ax,ay)in((0,0),(n,0),(0,n),(n,n)): flower(d,ax,ay,250*k,g2,12,0,(200,160,84));d.ellipse([ax-70*k,ay-70*k,ax+70*k,ay+70*k],fill=g)
    return np.asarray(im,float)/255
def checker(n=1024,k=4,ca='#d9d4c8',cb='#1b1a1d',s=0,gap=1.5):
    A,_=marble(col(ca),col('#8d8a86'),s+50,.7);B,_=marble(col(cb),col('#8a8580'),s+60,.42,thin=1.6);y,x=np.meshgrid(np.arange(n),np.arange(n),indexing='ij');t=n/k;i,j=(x//t).astype(int),(y//t).astype(int);r=np.random.default_rng(s);sh=(r.random((k,k,2))*n).astype(int)
    o=np.zeros((n,n,3))
    for a in range(k):
        for b in range(k): M=(i==a)&(j==b);src=np.roll(A if (a+b)%2==0 else B,tuple(sh[a,b]),(0,1));src=src if (a*3+b)%4<2 else src[::-1,::-1];o[M]=src[M]*(.93+.12*r.random())
    fx=np.minimum(x%t,t-x%t);fy=np.minimum(y%t,t-y%t);g=np.minimum(fx,fy);h=sst(0,gap*2,g);return o*(.35+.65*h[...,None]),h,(i+j)%2
def woodpiece(src,sz=1024): return ph(src,sz)
def star_parquet(n=1024):
    W=[ph('walnut_veneer',n)*np.array([.95,.78,.60]),ph('rosewood_veneer1',n)*np.array([.75,.62,.55]),ph('dark_wood',n)*np.array([.55,.45,.42])];o=np.zeros((n,n,3));h=np.ones((n,n));r=np.random.default_rng(3);c=n/2;id_=np.full((n,n),-1);prs=[]
    P=lambda R,a:(c+R*math.cos(a),c+R*math.sin(a));R0=n*.5;pc=[]
    def add(poly,w,ang): pc.append((poly,w,ang))
    e=n;add([(0,0),(e,0),(e,e),(0,e)],1,0);b=n*.035
    for q in range(4):
        a=q*math.pi/2;m=lambda x,y:(c+x*math.cos(a)-y*math.sin(a),c+x*math.sin(a)+y*math.cos(a))
        for i in range(6): t0=-R0+b+i*(R0*2-2*b)/6;add([m(R0-b,t0),m(R0-b,t0+(R0*2-2*b)/6),m(R0*.02,0)],0 if (i+q)%2 else 1,a+math.pi/2*(i%2))
    for i in range(8):
        a=i*math.pi/4;R=R0*.94 if i%2==0 else R0*.86;add([P(R,a),P(R0*.36,a+math.pi/8),P(0,0)],0,a);add([P(R,a),P(R0*.36,a-math.pi/8),P(0,0)],2,a)
    for i in range(8): a=i*math.pi/4+math.pi/8;add([P(R0*.34,a),P(R0*.13,a+math.pi/8),P(0,0)],1,a);add([P(R0*.34,a),P(R0*.13,a-math.pi/8),P(0,0)],0,a)
    for(poly,w,ang)in pc:
        M=Image.new('L',(n,n),0);ImageDraw.Draw(M).polygon([tuple(p) for p in poly],fill=255);M=np.asarray(M)>0;im=Image.fromarray((np.clip(W[w],0,1)*255).astype('u1')).rotate(-math.degrees(ang)+90,resample=Image.BICUBIC);t=np.asarray(Image.fromarray(np.tile(np.asarray(im)[n//5:-n//5,n//5:-n//5],(2,2,1))[:n,:n]),float)/255;o[M]=np.roll(t,int(r.integers(n)),0)[M]*(.9+.2*r.random())
        D=np.minimum(edt(M),6);h=np.where(M,sst(0,2.2,D),h)
    return o*(.45+.55*h[...,None]),h
def carpet(n=1024,c0='#6d1019',c1='#c39a4a',c2='#1d2740',runner=False):
    ss=2;N=n*ss;im=Image.new('RGB',(N,N),tuple(int(v*255) for v in col(c0)));d=ImageDraw.Draw(im);g=tuple(int(v*255) for v in col(c1));b=tuple(int(v*255) for v in col(c2));k=N/1024
    if runner:   # u: szerokość 0..1, v powtarzalne
        for a,w,f in((0,46,b),(46,8,g),(62,3,g),(966,8,g),(978,46,b),(959,3,g)): d.rectangle([a*k,0,(a+w)*k,N],fill=f)
        for i in range(16): y=(i+.5)*64*k; [flower(d,x*k,y,17*k,g,6,0,b) for x in(23,1001)]
        for i in range(-1,3):
            for sx in(-1,1):
                q=lambda x,y:((512+sx*x)*k,(i*512+y)*k);curl(d,[q(0,0),q(330,60),q(330,200),q(0,256)],5*k,9*k,g);curl(d,[q(0,256),q(330,310),q(330,450),q(0,512)],9*k,5*k,g);curl(d,[q(200,60),q(330,30),q(370,130),q(290,140)],7*k,4*k,g);curl(d,[q(200,452),q(330,482),q(370,382),q(290,372)],7*k,4*k,g)
            flower(d,512*k,(i*512+128)*k,92*k,g,6,0,b);flower(d,512*k,(i*512+384)*k,64*k,g,12,0,b)
    else:
        for a,f in((0,g),(10,b),(120,g),(128,tuple(int(v*255) for v in col(c0)))): d.rectangle([a*k,a*k,N-a*k,N-a*k],fill=f)
        for i in range(14):
            t=(65+i*68.8)*k
            for p in((t,65*k),(t,N-65*k),(65*k,t),(N-65*k,t)): flower(d,*p,27*k,g if i%2 else tuple(int(v*255) for v in col(c0)),6,0,b)
        c=N/2
        for q in range(4):
            a=q*math.pi/2;m=lambda x,y:(c+(x*math.cos(a)-y*math.sin(a))*k,c+(x*math.sin(a)+y*math.cos(a))*k)
            for s in(-1,1): curl(d,[m(120,s*20),m(300,s*40),m(330,s*200),m(200,s*230)],14*k,8*k,g);curl(d,[m(200,s*230),m(250,s*330),m(350,s*350),m(352,s*250)],10*k,5*k,g);curl(d,[m(80,s*80),m(140,s*140),m(220,s*120),m(240,s*60)],9*k,5*k,g);flower(d,*m(335,s*330) ,36*k,g,6,0,b)
            flower(d,*m(255,0),58*k,g,6,0,b);flower(d,*m(350,0),34*k,b,6,0,g)
        d.ellipse([c-150*k,c-150*k,c+150*k,c+150*k],fill=b,outline=g,width=int(8*k));flower(d,c,c,138*k,g,12,0,b);flower(d,c,c,80*k,tuple(int(v*255) for v in col(c0)),6,0,g)
    a=np.asarray(im.resize((n,n),Image.LANCZOS),float)/255;f=fabric(n);return a*(.80+.20*f[...,None]+.05*fn(n,1.,8)[...,None]),lum(a)*.25+f*.5
def nursery(n=1024):
    ss=2;N=n*ss;im=Image.new('L',(N,N),0);d=ImageDraw.Draw(im);k=N/1024
    def hare(cx,cy,s,f=255):
        e=lambda x,y,a,b:d.ellipse([cx+(x-a)*s,cy+(y-b)*s,cx+(x+a)*s,cy+(y+b)*s],fill=f);e(0,0,46,30);e(44,-30,20,17);e(-46,-8,11,10)
        for dx,r in((38,-14),(52,6)): P=Image.new('L',(int(120*s),int(120*s)),0);ImageDraw.Draw(P).ellipse([50*s,10*s,66*s,72*s],fill=f);P=P.rotate(r);im.paste(f,(int(cx+(dx-58)*s),int(cy-104*s)),P)
        d.line([cx+30*s,cy+10*s,cx+72*s,cy+34*s],fill=f,width=int(9*s));d.line([cx-26*s,cy+14*s,cx-64*s,cy+36*s],fill=f,width=int(13*s))
    for i in range(4):
        for j in range(4):
            x,y=(i*256+128+(128 if j%2 else 0))*k%N,(j*256+128)*k
            for ox in(0,N,-N): (hare(x+ox,y,1.*k) if (i+j)%2==0 else flower(d,x+ox,y,54*k,255,6,.3,0));flower(d,(x+128*k+ox),y+4*k,17*k,150,5,0,0)
            curl(d,[(x-90*k,y+78*k),(x,y+110*k),(x+90*k,y+78*k)],3*k,3*k,120)
    return np.asarray(im.resize((n,n),Image.LANCZOS),float)/255
def books(n=1024,rows=4,s=3):
    r=np.random.default_rng(s);im=np.zeros((n,n,3))+.02;h=np.zeros((n,n));R=np.full((n,n),.7);rh=n//rows;pal=['#5a1e16','#2c3a2a','#1f2b45','#6b4a22','#3b2418','#7a6a4a','#43202c','#262320','#8a7250','#52341c']
    for q in range(rows):
        x=0
        while x<n:
            w=int(r.integers(16,44));w=min(w,n-x) if n-x<60 else w
            if n-x-w<16: w=n-x
            H=int(rh*(.66+.28*r.random()));y0=(q+1)*rh-H;c=col(pal[r.integers(len(pal))])*(.7+.6*r.random());t=np.linspace(-1,1,w);b=np.sqrt(np.clip(1-t*t*.85,0,1));im[y0:(q+1)*rh,x:x+w]=c*(.35+.65*b)[None,:,None];h[y0:(q+1)*rh,x:x+w]=.4+.6*b
            g=np.array([.75,.56,.26])
            if r.random()<.75:
                for f in(.1,.16,.34,.4,.82,.88)[:int(r.integers(2,7))]: y=int(y0+H*f);im[y:y+2,x+2:x+w-2]=g*(.4+.6*b[2:-2])[None,:,None];h[y-2:y+3,x+1:x+w-1]+=.18;R[y:y+2,x+2:x+w-2]=.3
                if r.random()<.6: y=int(y0+H*.21);im[y:y+int(H*.09),x+4:x+w-4]=(c*.35);[im.__setitem__((slice(y+3+z*5,y+5+z*5),slice(x+6,x+w-6)),g*.8) for z in range(2) if w>20]
            x+=w
    return im*(1+.12*fn(n,1.,9)[...,None]),h,R
def glass_rose(n=1024):   # witraż: zawilec w rozecie
    ss=2;N=n*ss;im=Image.new('RGB',(N,N),(8,8,10));d=ImageDraw.Draw(im);c=N/2;r=np.random.default_rng(2);pal=[(26,52,140),(30,84,160),(120,18,30),(196,140,40),(24,98,72),(84,30,110)]
    def seg(R0,R1,a0,a1,f):
        P=[(c+R1*math.cos(a),c+R1*math.sin(a)) for a in np.linspace(a0,a1,12)]+[(c+R0*math.cos(a),c+R0*math.sin(a)) for a in np.linspace(a1,a0,12)];v=.75+.5*r.random();d.polygon(P,fill=tuple(int(min(255,q*v)) for q in f));d.line(P+[P[0]],fill=(6,6,8),width=9)
    for ring,(R0,R1,m) in enumerate(((.80,.98,36),(.62,.80,24),(.44,.62,18),(.40,.44,36))):
        for i in range(m): seg(R0*c,R1*c,i*2*math.pi/m,(i+1)*2*math.pi/m,pal[(i*(ring+1)+ring)%len(pal)] if ring<3 else pal[3])
    for i in range(12): a=i*math.pi/6;x,y=c+.71*c*math.cos(a),c+.71*c*math.sin(a);d.ellipse([x-c*.075]+[y-c*.075]+[x+c*.075,y+c*.075],fill=(230,226,214),outline=(6,6,8),width=9);flower(d,x,y,c*.06,(150,40,60),6,a,(220,170,60))
    d.ellipse([c-.4*c,c-.4*c,c+.4*c,c+.4*c],fill=(20,40,96),outline=(6,6,8),width=12)
    for q,(R,f,p) in enumerate((( .37,(34,104,60),6),(.34,(236,232,222),6))): flower(d,c,c,R*c,(6,6,8),p,q*math.pi/6);flower(d,c,c,R*c*.95,f,p,q*math.pi/6,(226,168,50))
    for i in range(6): a=i*math.pi/3+math.pi/6;d.line([c+.07*c*math.cos(a),c+.07*c*math.sin(a),c+.31*c*math.cos(a),c+.31*c*math.sin(a)],fill=(170,150,150),width=5)
    a=np.asarray(im.resize((n,n),Image.LANCZOS),float)/255;return a*(1+.14*fn(n,1.2,4)[...,None])
def rust(c,s,k=.5):
    n=512;b=np.ones((n,n,3))*col(c);d=dirt(s,n);return mix(b*(1+.08*fn(n,1.,s)[...,None]),col('#4a2a16')*np.ones((n,n,3))*(1+.2*fn(n,1.,s+1)[...,None]),sst(.55,.8,d)*k)
J={}
def job(f): J[f.__name__[2:]]=f;return f
@job
def j_stucco(): b=col('#d8cfbb')*(1+.022*fn(S,1.5,1)[...,None]);save('stucco',b,h2n(fn(S,1.,2,20)*.035),.62,512,256);a,N,R=aged(b,fn(S,1.,2,20)*.03,'damaged_plaster',.30,4,st=.55,dk=.60,sa=.6);save('stucco_n',a,N,R)
@job
def j_trim(): b=col('#e2dccd')*(1+.02*fn(S,1.5,11)[...,None]);save('trim',b,h2n(fn(S,1.,12,20)*.03),.5,512,256);z=dirt(13);a=mix(b*.60,col('#3b3226')*np.ones_like(b),z*.62);m=fn(S,1.6,14)+.4*fn(S,.8,15,8);M=sst(1.15,1.22,m);a=mix(a,ph('worn_cracked_plaster')*.62,M);save('trim_n',a,h2n(G(1-M,1)*.7+fn(S,1.1,16,10)*.03),.8,512,256)
@job
def j_gold(): d=dirt(21);b=col('#e6b455')*(1+.10*fn(S,1.4,22)[...,None]);b=mix(b,col('#a86a24')*np.ones_like(b),d*.35);save('gold',b,h2n(fn(S,1.2,23,8)*.03),.26+.18*d,512,256);c=mix(col('#6b5230')*np.ones_like(b),col('#1f1a14')*np.ones_like(b),sst(.25,.75,d));c=mix(c,col('#9a7436')*np.ones_like(b),sst(.62,.8,dirt(27))*.7);save('gold_n',c,h2n(fn(S,1.2,23,8)*.05),.55+.3*d,512,256)
@job
def j_mwhite(): b,v=marble(col('#dcd8d0'),col('#7d7c80'),100,.8);save('mwhite',b,None,.16+.1*v);d=dirt(101);a=mix(sat(b,.5)*.62,col('#3a352b')*np.ones_like(b),d*.62);ck=np.exp(-np.abs(warp(fn(S,1.5,102,3),fn(S,1.8,103)*20,fn(S,1.8,104)*20))*60)*sst(.3,1,fn(S,2,105));a=a*(1-.7*ck[...,None]);save('mwhite_n',a,h2n(-ck*.8+fn(S,1.,106,20)*.03),.55+.35*d)
@job
def j_mred(): b,v=marble(col('#6e2a22'),col('#d9c4ae'),120,.75,thin=1.2);b=b*(1+.10*fn(S,1.6,121)[...,None]);save('mred',b,None,.14+.1*v);d=dirt(122);save('mred_n',mix(sat(b,.55)*.62,col('#2e2a24')*np.ones_like(b),d*.62),h2n(fn(S,1.,123,20)*.05),.5+.35*d)
@job
def j_mgreen(): b,v=marble(col('#1d3a30'),col('#a9bfae'),140,.7,thin=1.3);b=b*(1+.14*fn(S,1.6,141)[...,None]);save('mgreen',b,None,.14+.1*v);d=dirt(142);save('mgreen_n',mix(sat(b,.55)*.75,col('#2a2822')*np.ones_like(b),d*.6),h2n(fn(S,1.,143,20)*.05),.5+.35*d)
@job
def j_checker():
    b,h,q=checker();save('checker',b,h2n(h*.4),.10+.10*q+.03*fn(S,1.2,161),1024,512,200);d=dirt(162);a=mix(sat(b,.5)*.66+.02,col('#4a4234')*np.ones_like(b),d*.66);w=fn(S,1.6,163,3);ck=np.exp(-np.abs(warp(w,fn(S,1.8,164)*24,fn(S,1.8,165)*24))*70)*sst(-.2,.8,fn(S,2,166));a=a*(1-.78*ck[...,None]);lv=ph('leaves_forest_ground');m=sst(1.0,1.25,fn(S,1.7,167)+.35*fn(S,.7,168,10));a=mix(a,lv*.62,m*.85);save('checker_n',a,mix(h2n(h*.6-ck*.7+fn(S,1.,169,20)*.04),phs('leaves_forest_ground')[1],m),np.clip(.42+.5*d+m*.3,0,1),1024,512,200)
def dm(name,c0,c1,s,base='worn_plaster_wall',cover=.34):
    b,h,m=damask(c0,c1,s);save(name,b,h2n(h*.7),.62-.24*m,1024,512,150);a,N,R=aged(b,h,base,cover,s,st=.42,dk=.70,sa=.9);save(name+'_n',a,N,R)
@job
def j_damr(): dm('damr','#6a121b','#a8412f',200)
@job
def j_damg(): dm('damg','#173a31','#a08a4c',220,'damaged_plaster')
@job
def j_damb(): dm('damb','#2a3f63','#7d93b0',240)
@job
def j_damy(): dm('damy','#8f7748','#d9c79c',250)
@job
def j_nurs(): m=nursery();b=mix(col('#a9bccb')*np.ones((S,S,3)),col('#f0ead8')*np.ones((S,S,3)),m)*(1+.02*fn(S,1.3,260)[...,None]);save('nurs',b,h2n(m*.15+fn(S,1.,261,20)*.02),.8,1024,256,150);a,N,R=aged(b,m*.2,'worn_plaster_wall',.33,262,st=.45,dk=.66,sa=.95);save('nurs_n',a,N,R)
@job
def j_zodiac(): b=zodiac();save('zodiac',b,None,.7,2048,64,190);a=np.asarray(Image.fromarray((np.clip(b,0,1)*255).astype('u1')).resize((S,S),Image.LANCZOS),float)/255;a,N,R=aged(a,lum(a)*.1,'worn_plaster_wall',.22,280,st=.4,dk=.75,sa=.95,streak=.2);save('zodiac_n',a,N,R,1024,512)
@job
def j_star():
    b,h=star_parquet();save('star',b,h2n(h*.5),.13+.06*fn(S,1.4,300),1024,512,200);d=dirt(301);a=mix(sat(b,.5)*.62,col('#473e31')*np.ones_like(b),d*.7);ck=np.exp(-np.abs(fn(S,1.5,302,3))*55)*sst(0,1,fn(S,2,303));save('star_n',a*(1-.6*ck[...,None]),h2n(h*.9-ck*.6+fn(S,1.,304,20)*.05),.5+.4*d,1024,512,200)
@job
def j_herr():
    a,N,r=phs('herringbone_parquet');b=sat(a,1.)*np.array([.80,.62,.48]);save('herr',b,N*.6,.15+.08*r);d=dirt(310);save('herr_n',mix(sat(a,.45)*.50,col('#453d31')*np.ones_like(a),d*.68),N*1.2+h2n(fn(S,1.,311,20)*.05),.55+.35*d)
@job
def j_runner(): b,h=carpet(runner=True);save('runner',b,h2n(h*.35),.92,1024,256,170);a=mix(sat(b,.5)*.5,col('#2c271d')*np.ones_like(b),dirt(320)*.75);save('runner_n',a,h2n(h*.35+fn(S,1.4,321,4)*.1),.95,512,256)
@job
def j_rug(): b,h=carpet();save('rug',b,h2n(h*.35),.92,1024,256,190);a=mix(sat(b,.5)*.5,col('#2c271d')*np.ones_like(b),dirt(330)*.75);save('rug_n',a,h2n(h*.35+fn(S,1.4,331,4)*.1),.95,512,256)
@job
def j_books():
    b,h,R=books();save('books',b,h2n(h*1.4),R,1024,512,200);d=dirt(340);a=mix(sat(b,.4)*.75,col('#5a5142')*np.ones_like(b),d*.5);save('books_n',a,h2n(h*1.6+fn(S,1.,341,20)*.06),.9)
@job
def j_wood():
    a,N,r=phs('dark_wood');b=sat(a,.9)*np.array([.80,.62,.52]);save('wood',b,N*.4,.24+.16*r,1024,256);d=dirt(350);w=phs('wood_cabinet_worn_long');save('wood_n',mix(sat(w[0],.5)*.52,col('#4a4338')*np.ones_like(a),d*.6),w[1],.6+.3*d)
@job
def j_panel():
    a,N,r=phs('wooden_panels');b=sat(a,.85)*np.array([.95,.72,.60]);save('panel',b,N,.26+.2*r);d=dirt(360);save('panel_n',mix(sat(a,.4)*.72,col('#4a4338')*np.ones_like(a),d*.62),N*1.1,.6+.3*d)
@job
def j_velvet(): f=fn(S,1.5,370);b=col('#7c0f1c')*(1+.07*f[...,None]);save('velvet',b,h2n(fn(S,1.,371,30)*.05),.95,512,256);save('velvet_n',mix(col('#33251f')*np.ones((S,S,3)),col('#5a4f41')*np.ones((S,S,3)),dirt(372)),h2n(fn(S,1.,371,20)*.09),1.,512,256)
@job
def j_glassrose(): save('rose',glass_rose(),None,.2,1024,64,200)
@job
def j_brass(): save('brass',rust('#c79a4c',380,.15),None,.3,256,64);save('brass_n',rust('#54432a',381,.8),None,.6,256,64)
@job
def j_mirror():
    save('mirror',np.ones((256,256,3))*.93,None,.05,256,64);d=dirt(395);sp=sst(.55,.8,d+.25*fn(S,1.,396));ck=np.exp(-np.abs(warp(fn(S,1.6,397,2),fn(S,1.8,398)*20,fn(S,1.8,399)*20))*95)*sst(-.1,.6,fn(S,2,394));a=mix(np.ones((S,S,3))*np.array([.46,.48,.50]),col('#1a1612')*np.ones((S,S,3)),sp);a=a*(1-.8*ck[...,None]);save('mirror_n',a,h2n(-ck*.9),np.clip(.10+.55*sp+.10*d,0,1),1024,512)
@job
def j_globe():
    n=1024;r=fn(n,2.1,600);y,x=np.meshgrid(np.linspace(-1,1,n),np.linspace(0,1,n),indexing='ij');m=sst(.15,.22,r-.35*np.abs(y));b=mix(col('#b9a878')*np.ones((n,n,3)),col('#8a6a34')*np.ones((n,n,3))*(1+.1*fn(n,1.5,601)[...,None]),m);e=np.abs(G(m,1)-.5);b=b*(1-.6*np.exp(-e*8))[...,None]
    for i in range(24): b[:,int(i*n/24)]*=.6
    for i in range(12): b[int(i*n/12)]*=.6
    save('globe',b,None,.35,512,64,170)
@job
def j_draw():
    # osiem rysunków Zosi (te same co roku, coraz staranniejsze?): atlas 4x2
    n=1024;im=Image.new('RGB',(n,n),(236,230,214));d=ImageDraw.Draw(im);r=np.random.default_rng(12);C=dict(r=(196,52,44),b=(52,92,170),k=(40,36,40),y=(226,176,40),g=(70,130,70),v=(120,70,140),o=(214,120,50))
    def L(P,c,w=5):
        P=np.array(P,float);Q=[]
        for a,b in zip(P,P[1:]):
            m=max(2,int(np.hypot(*(b-a))/7));[Q.append(a+(b-a)*t/m+r.normal(0,1.2,2)) for t in range(m)]
        Q.append(P[-1]);d.line([tuple(q) for q in Q],fill=C[c],width=w,joint='curve')
    O=lambda x,y,a,b,c,w=5:L([(x+a*math.cos(t),y+b*math.sin(t)) for t in np.linspace(0,6.5,22)],c,w)
    def fig(x,y,s,c,skirt=True,ears=False,crown=False,horn=False):
        O(x,y,17*s,18*s,'k',4);d.point((x,y));[d.ellipse([x+t*6*s-2,y-3*s-2,x+t*6*s+2,y-3*s+2],fill=C['k']) for t in(-1,1)];L([(x-6*s,y+6*s),(x,y+9*s),(x+6*s,y+6*s)],'r',3)
        if skirt: [L([(x+k*2*s,y+18*s),(x+k*7*s,y+66*s)],c,5) for k in(-4,-3,-2,-1,0,1,2,3,4)]
        else: L([(x,y+18*s),(x,y+56*s)],c,12)
        for t in(-1,1): L([(x,y+28*s),(x+t*26*s,y+44*s)],c,4);L([(x+t*6*s,y+64*s),(x+t*8*s,y+88*s)],'k',4)
        if ears: [O(x+t*9*s,y-34*s,5*s,18*s,'k',4) for t in(-1,1)]
        if crown: [L([(x,y),(x+34*s*math.cos(a),y+34*s*math.sin(a))],'y',4) for a in np.linspace(0,6.28,13)]
        if horn: [L([(x+t*10*s,y-14*s),(x+t*26*s,y-30*s),(x+t*20*s,y-46*s)],'k',6) for t in(-1,1)]
    cx=lambda i:(i%4)*256+128;cy=lambda i:(i//4)*512+256
    for i in range(8): x,y=(i%4)*256,(i//4)*512;d.rectangle([x+3,y+3,x+252,y+508],fill=tuple(int(v) for v in np.array([238,232,216])-r.integers(0,18)))
    x,y=cx(0),cy(0);fig(x-36,y,1.1,'r',ears=True);fig(x+46,y-24,1.4,'b',skirt=False);L([(x-110,y+110),(x+110,y+112)],'g');O(x+70,y-150,24,24,'y')
    x,y=cx(1),cy(1-1);L([(x-90,y+90),(x-90,y-40),(x+90,y-40),(x+90,y+90),(x-90,y+90)],'k');L([(x-100,y-40),(x,y-90),(x+100,y-40)],'r');L([(x-18,y-80),(x-18,y-170),(x+18,y-170),(x+18,y-80)],'k');O(x,y-140,13,13,'y');[L([(x+a,y),(x+a+22,y),(x+a+22,y+26),(x+a,y+26),(x+a,y)],'y') for a in(-74,-30,12,52)]
    x,y=cx(2),cy(0);fig(x,y-20,1.7,'k',skirt=True,horn=True);L([(x-24,y+20),(x+24,y+20)],'r',6);[O(x+a,y+66+abs(a)*.2,6,6,'y',4) for a in(-40,-14,14,40)]
    x,y=cx(3),cy(0);fig(x-50,y,1.1,'r',ears=True);fig(x+40,y,1.1,'v');[O(x+a,y+130,8,14,'y') for a in(-80,-30,30,80)]
    x,y=cx(4),cy(4);L([(x-80,y+60),(x+80,y+60),(x+80,y+10),(x-80,y+10),(x-80,y+60)],'k');fig(x-20,y-34,.9,'b');O(x+66,y-60,14,30,'g',4);L([(x+66,y-30),(x+40,y+20)],'g',3);L([(x-100,y-130),(x-60,y-130)],'r',8);L([(x-80,y-150),(x-80,y-110)],'r',8)
    x,y=cx(5),cy(5);fig(x,y,1.6,'y',crown=True);fig(x-74,y+50,.8,'r',ears=True)
    x,y=cx(6),cy(6);[flower(d,x+a,y+b,24,(250,248,240),6,0,C['y']) or L([(x+a,y+b+22),(x+a+4,y+130)],'g',4) for a,b in((-70,30),(-26,0),(24,26),(70,-8))];L([(x-110,y+130),(x+110,y+130)],'g',8);O(x+60,y-140,28,28,'y')
    x,y=cx(7),cy(7);fig(x-58,y,1.1,'r',ears=True);fig(x+4,y-26,1.4,'b',skirt=False);fig(x+74,y-10,1.,'k',horn=True);L([(x-110,y+118),(x+110,y+118)],'g')
    a=np.asarray(im,float)/255;save('draw',a*(1+.03*fn(n,1.2,9)[...,None])*np.array([1,.97,.9]),None,.95,1024,64,170)
@job
def j_velv0(): f=fn(S,1.5,370);save('velv0',np.ones((S,S,3))*(.92*(1+.06*f[...,None])),h2n(fn(S,1.,371,30)*.05),.95,512,256)
@job
def j_leafs():
    n=512;y,x=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,n),indexing='ij');v=np.abs(((x*8+y*0)%1)-.5);b=np.ones((n,n,3))*.72*(1+.25*fn(n,1.3,620)[...,None]);b*=(1-.35*np.exp(-v*18))[...,None];save('leafs',b,h2n(np.exp(-v*14)*.5),.5,512,256)
@job
def j_hedge():
    r=np.random.default_rng(6);n=1024;im=Image.new('RGB',(n,n),(6,7,5));d=ImageDraw.Draw(im)
    for l in range(8):
        for i in range(2300):
            x,y=r.random(2)*n;a=r.random()*6.28;s=8+r.random()*10;k=.10+.90*(l/7)**1.5+.12*r.random();u=r.random();b=(82,90,60) if u<.52 else (58,76,54) if u<.84 else (112,90,60);c=tuple(int(v*k*(.88+.24*r.random())) for v in b)
            for ox in(0,-n,n) if (x<24 or x>n-24) else (0,):
                for oy in(0,-n,n) if (y<24 or y>n-24) else (0,): d.polygon([(x+ox+s*math.cos(a),y+oy+s*math.sin(a)),(x+ox+s*.42*math.cos(a+1.5),y+oy+s*.42*math.sin(a+1.5)),(x+ox-s*math.cos(a),y+oy-s*math.sin(a)),(x+ox+s*.42*math.cos(a-1.5),y+oy+s*.42*math.sin(a-1.5))],fill=c)
    a=np.asarray(im,float)/255;save('hedge',np.clip(a*1.05,0,1),h2n(G(lum(a),1)*3.4),.85)
@job
def j_bark(): a,N,r=phs('bark_brown_02');save('bark',sat(a,.6),N,r,1024)
@job
def j_sunf():
    # fresk: obłoki i słońce w masce (twarz cieniowana z reliefu)
    n=1024;y,x=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n),indexing='ij');r=np.hypot(x,y);th=np.arctan2(y,x);sk=mix(col('#f0d8a0')*np.ones((n,n,3)),col('#3f6c9c')*np.ones((n,n,3)),sst(.18,1.05,r));c=warp(fn(n,1.9,640),fn(n,2,641)*30,fn(n,2,642)*30);cl=sst(-.3,1.3,c)*sst(.36,.75,r);sh=sst(-.5,1.,c-np.roll(c,14,0));b=mix(sk,mix(col('#a87c6c')*np.ones((n,n,3)),col('#fff0dc')*np.ones((n,n,3)),sh),cl)
    g=lambda cx,cy,sx,sy,a=0:np.exp(-(((x-cx)*math.cos(a)+(y-cy)*math.sin(a))/sx)**2-((-(x-cx)*math.sin(a)+(y-cy)*math.cos(a))/sy)**2)
    k=np.floor((th/np.pi*12)%2);f=(th/np.pi*12)%1-.5;wv=np.sin((r-.2)*34)*.10*(r-.17)*6;ff=np.where(k==0,f,f+wv);L=np.where(k==0,.50,.43);w=np.clip((L-r)/(L-.17),0,1)*.46;ray=sst(w+.03,w-.03,np.abs(ff))*(r>.15)*(r<L-.012);rs=.55+.45*np.sign(ff)*np.clip(np.abs(ff)/np.maximum(w,.02),0,1)*-1
    gold=lambda v:mix(mix(col('#5a3510')*np.ones((n,n,3)),col('#d99a34')*np.ones((n,n,3)),np.clip(v*1.6,0,1)),col('#ffeab0')*np.ones((n,n,3)),np.clip(v*1.6-.75,0,1));b=mix(b,gold(np.clip(rs,0,1)*.9+.1),ray)
    R=.20;u,v=x/R,y/R;q=r/R;H=facez(u,-v);gy,gx=np.gradient(H,2/n/R);nn=np.sqrt(1+gx**2+gy**2);l=np.clip((gx*.42+gy*.52+.80)/nn/1.06,0,1);ao=np.clip(1-1.6*np.clip(G(H,9)-H,0,1),.4,1);F=gold(np.clip(l*1.10-.16,0,1)*ao)
    b=mix(b,F,sst(1.0,.965,q));b=b*(1-.5*np.exp(-((q-1.0)/.035)**2))[...,None]
    a=b*(1+.05*fn(n,1.1,643)[...,None])*np.array([1,.97,.92]);save('sunf',a,None,.7,1024,64,180);z,N,R_=aged(a,lum(a)*.1,'worn_plaster_wall',.30,650,st=.45,dk=.72,sa=.85);save('sunf_n',z,N,R_,512,256)
@job
def j_starv():
    n=1024;b=np.ones((n,n,3))*col('#16356e')*(1+.16*fn(n,1.8,660)[...,None]);im=Image.new('L',(n*2,n*2),0);d=ImageDraw.Draw(im);q=np.random.default_rng(3)
    for j in range(6):
        for i in range(6):
            x=(i+.5*(j%2)+.5)*n/3;y=(j+.5)*n/3;R=(46 if (i+j)%3 else 74);a0=q.random()
            for ox in(0,-2*n,2*n): d.polygon([(x+ox+(R if k%2==0 else R*.36)*math.cos(a0+k*math.pi/8),y+(R if k%2==0 else R*.36)*math.sin(a0+k*math.pi/8)) for k in range(16)],fill=255)
    m=np.asarray(im.resize((n,n),Image.LANCZOS),float)/255;g=col('#d9ab4a')*(1+.12*fn(n,1.3,661)[...,None]);b=mix(b,g*np.ones((n,n,3)),m);ro=np.where(m>.5,.32,.85);save('starv',b,h2n(m*1.2+fn(n,1.4,662)*.1),ro,1024,256);z,N,R=aged(b,m*.3,'worn_plaster_wall',.36,663,st=.5,dk=.8,sa=.7);save('starv_n',z,N,R,1024,256)
def _plq(name,L,w,h,cols,rows,big=1.):
    b,_=marble(col('#b9b4a8'),col('#8f8a80'),670,.5) if False else (np.ones((1024,1024,3))*col('#b3ada0')*(1+.09*fn(1024,1.7,671)[...,None]),0);im=Image.new('L',(1024,1024),0);d=ImageDraw.Draw(im);cw,ch=1024//cols,1024/rows
    for i,(a,c) in enumerate(L):
        x=(i%cols)*cw+cw/2;y=(i//cols)*ch;f1=ImageFont.truetype('/home/user/w/f/cinzel-700.ttf',int(ch*.24*big));f2=ImageFont.truetype('/home/user/w/f/cormi.ttf',int(ch*.20*big));d.rectangle([x-cw/2+7,y+7,x+cw/2-7,y+ch-7],outline=90,width=3);d.text((x,y+ch*.36),a,font=f1,fill=255,anchor='mm');d.text((x,y+ch*.70),c,font=f2,fill=235,anchor='mm')
    m=np.asarray(im,float)/255;b=b*(1-.72*m[...,None]);save(name,b,h2n(-m*2.5+fn(1024,1.3,672)*.12),.7,1024,512)
@job
def j_plq(): _plq('plq',[('Franciszek Dudek','został 1914'),('Eleonora Zawilska','została 1914'),('Jadwiga Morwa','została 1914'),('Ignacy Bielak','został 1914'),('Rozalia i Jan','zostali 1914'),('Teodor Lis','został 1914'),('Marianna Sowa','została 1914'),('Adam Kruk','został 1914'),('Anna Paw','została 1914'),('Piotr, lat 11','został 1914'),('Bezimienny','przychodzi sam'),('','1934')],0,0,2,6)
@job
def j_plqz():
    b=np.ones((1024,1024,3))*col('#a59f92')*(1+.10*fn(1024,1.7,671)[...,None]);im=Image.new('L',(2048,1024),0);d=ImageDraw.Draw(im);f=lambda n,s:ImageFont.truetype('/home/user/w/f/'+n,s)
    d.rectangle([44,44,2004,980],outline=120,width=7);d.rectangle([70,70,1978,954],outline=80,width=3);d.text((1024,420),'ZOFIA',font=f('cinzel-700.ttf',360),fill=255,anchor='mm');d.text((1024,730),'lat 7',font=f('cormi.ttf',210),fill=255,anchor='mm')
    m=np.asarray(im.resize((1024,1024),Image.LANCZOS),float)/255;save('plqz',b*(1-.80*m[...,None]),h2n(-m*2.5+fn(1024,1.3,672)*.12),.7,1024,512)
@job
def j_ppl():
    PI=math.pi
    n=2048;al=np.ones((n,n,3))*.9;hh=np.zeros((n,n));ro=np.ones((n,n))*.78   # ro: >.4 barwione, .2-.4 własny kolor, <.2 metal
    q=np.random.default_rng(77);yy,xx=np.meshgrid(np.arange(n),np.arange(n),indexing='ij');GD=np.array([.86,.60,.24]);f1=fn(1024,1.6,501);f2=fn(1024,.9,502,6);t2=lambda a,h:np.tile(a,(1,2))[:h]
    def folds(h,k=1.,s=0): r=np.random.default_rng(s);x=np.arange(n)/n*2*PI;w=sum(np.cos(x*int(m)+r.random()*6.28)*a for m,a in((7,1.),(13,.8),(22,.7),(31,.5),(47,.35)));y=np.arange(h)[:,None]/h;sh=np.sin(y*3+x*2)*.25;return (w[None]*(.35+.65*y)+sh)*k
    from PIL import ImageDraw as ID
    def im_(w,h): m=Image.new('L',(w,h),0);return m,ID.Draw(m)
    # 1. adamaszek sukni 2048x512
    H=512;P=256;m,d=im_(P*4,P*4);
    def orn(cx,cy,s):
        for sg in(-1,1):
            for k,(a0,l,w) in enumerate(((.35,.62,.10),(.95,.50,.09),(1.6,.40,.08),(2.35,.42,.08))):
                pts=[];x,y=cx,cy+s*.20-k*s*.10
                for i in range(18): t=i/17;a=PI/2-sg*a0*(1-.0*t)-sg*t*2.2*(1 if k%2 else -1);x+=math.cos(a)*s*l/17;y-=math.sin(a)*s*l/17;pts.append((x,y,w*s*(math.sin(PI*min(1,t*1.1+.05)))**.7*.5))
                [d.ellipse((a-r,b-r,a+r,b+r),fill=255) for a,b,r in pts]
        d.ellipse((cx-s*.09,cy-s*.46,cx+s*.09,cy-s*.16),fill=255);d.ellipse((cx-s*.05,cy+s*.22,cx+s*.05,cy+s*.42),fill=255)
        for a in np.linspace(0,2*PI,8,endpoint=False): d.ellipse((cx+s*.13*math.cos(a)-s*.045,cy+s*.02+s*.13*math.sin(a)-s*.045,cx+s*.13*math.cos(a)+s*.045,cy+s*.02+s*.13*math.sin(a)+s*.045),fill=255)
    for ox in(-1,0,1):
        for oy in(-1,0,1): orn(P*2+ox*P*4,P*2+oy*P*4,P*1.75);orn(ox*P*4+P*4,oy*P*4+P*4,P*1.75)
    D=np.asarray(m.resize((P,P),Image.LANCZOS),float)/255;D=np.tile(D,(2,8));al[:H]=(.60+.26*D+.05*t2(f2,H)*.4)[...,None];ro[:H]=.92-.42*D;hh[:H]=folds(H,.9,1)*2.2+D*.35
    # haft złoty przy rąbku i koronka
    b0=H-104;m,d=im_(512*2,96*2)
    for i in range(4):
        cx=i*256+128
        for sg in(-1,1):
            x,y=cx,170;a=PI/2;pts=[]
            for k in range(60): t=k/59;a=PI/2-sg*(t*4.6);x+=math.cos(a)*3.1*(1.1-t);y-=math.sin(a)*3.1*(1.1-t);pts.append((x,y))
            d.line(pts,fill=255,width=7);x,y=cx+sg*70,176;pts=[]
            for k in range(60): t=k/59;a=PI/2+sg*(t*4.2);x+=math.cos(a)*2.4*(1.1-t);y-=math.sin(a)*2.4*(1.1-t);pts.append((x,y))
            d.line(pts,fill=255,width=6)
        for a in np.linspace(0,2*PI,6,endpoint=False): d.ellipse((cx+22*math.cos(a)-11,60+22*math.sin(a)-11,cx+22*math.cos(a)+11,60+22*math.sin(a)+11),fill=255)
    d.line((0,8,1024,8),fill=255,width=9);d.line((0,186,1024,186),fill=255,width=9);E=np.tile(np.asarray(m.resize((512,96),Image.LANCZOS),float)/255,(1,4));s=slice(b0,b0+96);al[s]=mix(al[s],GD*np.ones(3),E);ro[s]=np.where(E>.5,.1,ro[s]);hh[s]+=E*1.2
    # 2. suknia nocy 2048x384
    o=512;H=384;g=np.linspace(1,.62,H)[:,None];al[o:o+H]=(.80*g+.05*t2(f2,H))[...,None];ro[o:o+H]=.70;hh[o:o+H]=folds(H,1.,2)*2.4;m,d=im_(n,H)
    for i in range(300):
        x,y=q.random()*n,H*(1-q.random()**.6);r=1.2+3.4*q.random()**3;pts=[]
        for k in range(8): a=k*PI/4;rr=r*(1.9 if k%2==0 else .55);pts.append((x+rr*math.cos(a),y+rr*math.sin(a)))
        d.polygon(pts,fill=255)
    for i in range(4): x=i*512+256;d.ellipse((x-34,H-92,x+34,H-24),fill=255);d.ellipse((x-14,H-98,x+48,H-36),fill=0)
    d.rectangle((0,H-14,n,H-7),fill=255);E=np.asarray(m,float)/255;al[o:o+H]=mix(al[o:o+H],np.array([.88,.76,.48])*np.ones(3),E);ro[o:o+H]=np.where(E>.4,.1,ro[o:o+H]);hh[o:o+H]+=E
    # 3. pióra 2048x256
    o=896;H=256;F=np.zeros((H,n));Hh=np.zeros((H,n));rw=32;cw=32
    for r in range(-1,H//rw+2):
        for c in range(-1,n//cw+1):
            cx=(c+.5*(r%2))*cw+cw/2+q.normal()*2;cy=r*rw;x0=int(cx-cw);ys=np.arange(max(0,cy-6),min(H,cy+rw*2));
            if len(ys)==0: continue
            xs=np.arange(x0,x0+2*cw);X_,Y_=np.meshgrid(xs-cx,ys-cy);t=np.clip((Y_+6)/(rw*2+2),0,1);w=cw*.66*np.sqrt(np.clip(1-t**3,0,1));M=(np.abs(X_)<w)&(t<1);v=(.42+.5*t+.10*np.sin((np.abs(X_)*.9+Y_*1.2)*1.1)-.30*(np.abs(X_)<1.1)+q.normal()*.04)*(1-.55*(np.abs(X_)/np.maximum(w,1))**5);ix=xs%n;sub=F[np.ix_(ys,ix)];sub[M]=v[M];F[np.ix_(ys,ix)]=sub;sb=Hh[np.ix_(ys,ix)];z=(1-(np.abs(X_)/np.maximum(w,1))**2)*2.4+t*2.2;sb[M]=z[M];Hh[np.ix_(ys,ix)]=sb
    al[o:o+H]=np.clip(F,0,1)[...,None];hh[o:o+H]=Hh;ro[o:o+H]=.72
    # 4. futro, 5. sukno, 6. włosy
    fu=fn(1024,1.25,511,2,(1.,.22));fl=fn(1024,1.7,512);o=1152;H=192;z=np.tile(fu,(1,2))[:H];al[o:o+H]=np.clip(.62+.17*z+.10*np.tile(fl,(1,2))[:H],.12,1)[...,None];hh[o:o+H]=z*1.5;ro[o:o+H]=.95
    o=1344;H=96;al[o:o+H]=(.86+.03*t2(f2,H)+.03*t2(f1,H))[...,None];hh[o:o+H]=t2(f2,H)*.22+t2(f1,H)*.5;ro[o:o+H]=.86
    hr=fn(1024,1.05,513,3,(.10,1.));o=1440;z=np.tile(hr,(1,2))[:H];al[o:o+H]=np.clip(.68+.18*z,.15,1)[...,None];hh[o:o+H]=z*1.1;ro[o:o+H]=.62
    # 7. frak przód 512x512
    S2=2;m=Image.new('RGB',(1024,1024),(218,218,218));d=ID.Draw(m);rm=Image.new('L',(1024,1024),200);e=ID.Draw(rm);c=512
    pl=lambda P,col,rr:(d.polygon(P,fill=col),e.polygon(P,fill=rr))
    pl([(c-175,1024),(c-150,700),(c+150,700),(c+175,1024)],(96,96,100),205);pl([(c-118,0),(c+118,0),(c+150,470),(c+128,730),(c+64,790),(c,752),(c-64,790),(c-128,730),(c-150,470)],(236,230,214),78);pl([(c-104,0),(c+104,0),(c+88,300),(c,500),(c-88,300)],(247,244,236),88);d.line([(c,0),(c,500)],fill=(205,200,190),width=3)
    for k in range(5): d.line([(c-70+k*8,30),(c-60+k*8,420-k*14)],fill=(222,218,208),width=2);d.line([(c+70-k*8,30),(c+60-k*8,420-k*14)],fill=(222,218,208),width=2)
    for y in(110,220,330,430): d.ellipse((c-9,y-9,c+9,y+9),fill=(214,150,60));e.ellipse((c-9,y-9,c+9,y+9),fill=20)
    for y in(540,610,680): d.ellipse((c-10,y-10,c+10,y+10),fill=(214,150,60));e.ellipse((c-10,y-10,c+10,y+10),fill=20)
    for s in(-1,1): pl([(c+s*104,0),(c+s*196,0),(c+s*262,150),(c+s*232,215),(c+s*268,250),(c+s*165,560),(c+s*150,470),(c+s*88,300)],(150,150,156),150);d.line([(c+s*165,560),(c+s*140,700),(c+s*205,790),(c+s*300,1024)],fill=(120,120,120),width=6);[ (d.ellipse((c+s*226-13,y-13,c+s*226+13,y+13),fill=(214,150,60)),e.ellipse((c+s*226-13,y-13,c+s*226+13,y+13),fill=20)) for y in(500,600,700)]
    m=m.resize((512,512),Image.LANCZOS);rm=rm.resize((512,512),Image.LANCZOS);al[1536:,:512]=np.asarray(m,float)/255;ro[1536:,:512]=np.asarray(rm,float)/255;hh[1536:,:512]=lum(np.asarray(m,float)/255)*3+f1[:512,:512]*.5
    m=Image.new('RGB',(512,512),(218,218,218));d=ID.Draw(m);rm=Image.new('L',(512,512),200);e=ID.Draw(rm);d.line([(256,0),(256,512)],fill=(120,120,120),width=3)
    for s in(-1,1): d.line([(256+s*170,40),(256+s*95,220),(256+s*62,370),(256+s*70,512)],fill=(130,130,130),width=3);d.ellipse((256+s*52-8,368,256+s*52+8,384),fill=(214,150,60));e.ellipse((256+s*52-8,368,256+s*52+8,384),fill=20)
    al[1536:,512:1024]=np.asarray(m,float)/255;ro[1536:,512:1024]=np.asarray(rm,float)/255;hh[1536:,512:1024]=lum(np.asarray(m,float)/255)*3+f1[:512,512:]*.5
    # 8. gorset przód/tył 256x512
    for i,x0 in enumerate((1024,1280)):
        m=Image.new('RGB',(512,1024),(184,184,184));d=ID.Draw(m);rm=Image.new('L',(512,1024),185);e=ID.Draw(rm);tl=Image.fromarray((np.tile(D[:256,:256],(4,2))*255).astype('u1'));m=Image.composite(Image.new('RGB',(512,1024),(232,232,232)),m,tl);d=ID.Draw(m)
        if i==0:
            d.polygon([(130,150),(382,150),(300,860),(256,960),(212,860)],fill=(240,236,226));e.polygon([(130,150),(382,150),(300,860),(256,960),(212,860)],fill=190)
            for k in range(9): y=190+k*80;w=112-k*9;[ (z.line([(256-w,y),(256,y+46),(256+w,y)],fill=cc,width=7)) for z,cc in((d,(220,156,66)),(e,20))]
            for s in(-1,1):
                for z,cc in((d,(220,156,66)),(e,20)): z.line([(256+s*128,150),(256+s*46,860),(256,964)],fill=cc,width=12)
            for y in(250,420,580): [ (z.polygon([(256,y),(256-46+y//40,y-26),(256-46+y//40,y+26)],fill=cc),z.polygon([(256,y),(256+46-y//40,y-26),(256+46-y//40,y+26)],fill=cc)) for z,cc in((d,(226,170,90)),(e,20))]
        else:
            for k in range(12): y=170+k*66;[ (z.line([(226,y),(286,y+50)],fill=cc,width=6),z.line([(286,y),(226,y+50)],fill=cc,width=6)) for z,cc in((d,(220,156,66)),(e,20))]
            d.line([(220,150),(220,1000)],fill=(120,120,120),width=5);d.line([(292,150),(292,1000)],fill=(120,120,120),width=5)
        for x in range(0,512,32): d.ellipse((x-6,96,x+38,176),fill=(242,238,226));e.ellipse((x-6,96,x+38,176),fill=84);d.ellipse((x+8,132,x+24,152),fill=(150,140,120))
        d.rectangle((0,0,512,120),fill=(242,238,226));e.rectangle((0,0,512,120),fill=84);m=m.resize((256,512),Image.LANCZOS);rm=rm.resize((256,512),Image.LANCZOS);al[1536:,x0:x0+256]=np.asarray(m,float)/255;ro[1536:,x0:x0+256]=np.asarray(rm,float)/255;hh[1536:,x0:x0+256]=lum(np.asarray(m,float)/255)*4
    # 9. kurtka Zosi 256x256 x2
    for i,x0 in enumerate((1536,1792)):
        y=np.arange(256)[:,None]*np.ones((1,256));u=np.arange(256)[None]*np.ones((256,1));k=(y%36)/36;pf=np.sin(k*PI)**.5;c_=.62+.34*pf+.05*f1[:256,:256];hh[1536:1792,x0:x0+256]=pf*7+f1[:256,:256]*.8;C_=np.repeat(c_[...,None],3,2);R_=np.full((256,256),.55)
        if i==0: z=np.abs(u-128)<5;C_[z]=[.55,.56,.60];R_[z]=.35;z=np.abs(u-128)<1.4;C_[z]=[.2,.2,.22]
        z=np.abs(y-150)<7;C_[z]=[.86,.88,.90];R_[z]=.34;al[1536:1792,x0:x0+256]=C_;ro[1536:1792,x0:x0+256]=R_
    # 10. gładkie, skóra, dżins, drewno
    al[1792:1920,1536:1792]=(.88+.04*f1[:128,:256])[...,None];ro[1792:1920,1536:1792]=.75;hh[1792:1920,1536:1792]=f1[:128,:256]*.35;al[1792:1920,1792:]=.92+.03*f1[128:256,:256,None]*np.array([.6,1,1.]);ro[1792:1920,1792:]=.72
    u,v=np.meshgrid(np.arange(256),np.arange(128));w=np.sin((u+v)*1.4)*.08;al[1920:,1536:1792]=(.70+w+.10*f1[:128,256:512])[...,None];hh[1920:,1536:1792]=w*4;ro[1920:,1536:1792]=.9;z=fn(1024,1.4,515,2,(.08,1.));al[1920:,1792:]=np.clip(.62+.16*z[:128,:256],.1,1)[...,None]*np.array([1,.9,.78]);hh[1920:,1792:]=z[:128,:256]*1.4;ro[1920:,1792:]=.7
    N=h2n(gf(hh,.8),.16);save('ppl',al,N,ro,2048,2048,200)
@job
def j_iron(): save('iron',rust('#24242a',390,.1),None,.42,256,64);a,N,r=phs('green_metal_rust');save('iron_n',mix(sat(a,.2)*.35,col('#4a2a16')*np.ones_like(a),dirt(391)*.8),N,.8,512,256)
@job
def j_fac():
    b=col('#c9a45c')*(1+.035*fn(S,1.6,400)[...,None]);save('fac',b,h2n(fn(S,1.,401,20)*.05),.8,512,256);a,N,R=aged(b,fn(S,1.,401,20)*.05,'mixed_brick_wall',.17,402,st=.60,dk=.62,sa=.5,btint=.75);save('fac_n',a,N,R)
@job
def j_scans():
    # (nazwa, skan, tint, normalna, chropowatość+, rozmiar)
    for n,p,t,ks,sz in(('brick','mixed_brick_wall',(.6,.56,.54),.6,1024),('stone','large_sandstone_blocks',(1.3,1.24,1.18),.6,1024),('cellar','castle_wall_slates',(.62,.62,.64),.6,1024),('roof','roof_slates_02',(.34,.38,.42),.4,1024),('gravel','gravel_ground_01',(1.05,1.0,.94),.6,1024),('leaves','leaves_forest_ground',(.52,.46,.42),.7,1024),('snow','snow_02',(1.05,1.08,1.14),.6,1024),('cobble','cobblestone_floor_04',(.62,.62,.64),.6,1024),('debris','concrete_debris',(.68,.64,.60),.8,1024),('mosaic','old_mosaic_floor',(.7,.68,.64),.8,1024),('mosaic2','marble_mosaic_tiles',(1.0,.9,.84),1.,1024),('tiles','interior_tiles',(.95,.9,.84),1.,1024),('plank','old_wood_floor',(.62,.56,.50),.7,1024),('plank2','wood_floor_worn',(.62,.46,.36),.9,1024),('ground','brown_mud_leaves_01',(.62,.58,.52),.7,1024),('plaster','rough_plaster_broken',(.62,.58,.54),.4,1024)):
        a,N,r=phs(p);save(n,sat(a,ks)*np.array(t),N,r,sz)
@job
def j_dial():
    n=2048;c=n/2;im=Image.new('RGB',(n,n),(236,226,200));d=ImageDraw.Draw(im);k=n/2048;ink=(34,24,20);g=(178,132,56);C=lambda R,w,f:d.ellipse([c-R*k,c-R*k,c+R*k,c+R*k],outline=f,width=int(w*k))
    d.ellipse([c-1024*k,c-1024*k,c+1024*k,c+1024*k],fill=(30,40,74));d.ellipse([c-985*k,c-985*k,c+985*k,c+985*k],fill=(238,228,204))
    for R,w,f in((985,14,g),(940,5,ink),(880,4,ink),(620,6,ink),(604,3,g),(330,8,g)): C(R,w,f)
    for i in range(60): a=i*math.pi/30;d.line([c+880*k*math.cos(a),c+880*k*math.sin(a),c+940*k*math.cos(a),c+940*k*math.sin(a)],fill=ink,width=int((16 if i%5==0 else 5)*k))
    f=F('/home/user/w/f/cinzel-700.ttf',int(190*k))
    for i,t in enumerate(['XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI']):
        q=Image.new('L',(int(420*k),int(260*k)),0);ImageDraw.Draw(q).text((210*k,130*k),t,font=f,fill=255,anchor='mm');q=q.resize((int(330*k),int(270*k)),Image.LANCZOS);Q2=Image.new('L',(int(430*k),)*2,0);Q2.paste(q,(int(50*k),int(80*k)));a=i*math.pi/6;Q2=Q2.rotate(-math.degrees(a),resample=Image.BICUBIC);x=c+750*k*math.sin(a);y=c-750*k*math.cos(a);im.paste(Image.new('RGB',Q2.size,ink),(int(x-215*k),int(y-215*k)),Q2)
    d.ellipse([c-600*k,c-600*k,c+600*k,c+600*k],fill=(28,44,88));r=np.random.default_rng(1)
    for i in range(260): a=r.random()*6.28;R=340+r.random()*250;q=(1.5+4*r.random()**5)*k;x,y=c+R*k*math.cos(a),c+R*k*math.sin(a);d.ellipse([x-q,y-q,x+q,y+q],fill=(255,232,180))
    for i in range(6): flower(d,c+470*k*math.cos(i*math.pi/3),c+470*k*math.sin(i*math.pi/3),78*k,g,6,i*math.pi/3,(236,226,200))
    d.ellipse([c-330*k,c-330*k,c+330*k,c+330*k],fill=(214,168,84));f2=F('/home/user/w/f/cinzel-700.ttf',int(46*k))
    T='DOPÓKI STOI · BAL TRWA · DOPÓKI STOI · BAL TRWA · ';f3=F('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',int(44*k))
    for i,ch in enumerate(T): a=i*2*math.pi/len(T);q=Image.new('L',(int(90*k),)*2,0);ImageDraw.Draw(q).text((45*k,45*k),ch,font=f3,fill=255,anchor='mm');q=q.rotate(-math.degrees(a),resample=Image.BICUBIC);im.paste(Image.new('RGB',q.size,(70,44,20)),(int(c+282*k*math.sin(a)-45*k),int(c-282*k*math.cos(a)-45*k)),q)
    flower(d,c,c,210*k,(244,236,214),6,math.pi/2,(190,130,40))
    b=np.asarray(im,float)/255;b=b*(1+.02*fn(1024,1.5,5).repeat(2,0).repeat(2,1)[...,None]);save('dial',b,None,.32,1024,64,220);s2=np.asarray(im.resize((S,S),Image.LANCZOS),float)/255;a,N,R=aged(s2,lum(s2)*.05,'worn_plaster_wall',.10,501,st=.62,dk=.62,sa=.7,streak=.5);save('dial_n',a,N*.6,R*.7,1024,256,190)
@job
def j_gwiaz():
    """sufit dziecinny: malowane niebo ze złotymi gwiazdami i księżycem"""
    n=1024;q=np.random.default_rng(66);cl=sst(-.3,1.5,fn(n,1.9,830));b=mix(col('#2b4a78')*np.ones((n,n,3)),col('#5f86b4')*np.ones((n,n,3)),cl*.75);im=Image.new('L',(2*n,2*n),0);d=ImageDraw.Draw(im);P=[]
    while len(P)<46:
        x,y=q.random(2)*2*n;r=(15+34*q.random()**2.2)*1.5
        if any((min(abs(x-a),2*n-abs(x-a))**2+min(abs(y-c),2*n-abs(y-c))**2)**.5<r+e+34 for a,c,e in P): continue
        P.append((x,y,r));k=5 if r<52 else 8;a0=q.random()*6
        for ox in(-2*n,0,2*n):
            for oy in(-2*n,0,2*n): d.polygon([(x+ox+(r if i%2==0 else r*.42)*math.cos(a0+i*math.pi/k),y+oy+(r if i%2==0 else r*.42)*math.sin(a0+i*math.pi/k)) for i in range(2*k)],fill=255)
    for i in range(240): x,y=q.random(2)*2*n;r=2.2+3*q.random();d.ellipse([x-r,y-r,x+r,y+r],fill=235)
    m=np.asarray(im.resize((n,n),Image.LANCZOS),float)/255;b=mix(b,col('#e3b04a')*np.ones_like(b)*(1+.10*fn(n,1.4,831)[...,None]),m*.95);b=b*(1+.03*fn(n,1.2,832)[...,None])
    save('gwiaz',b,h2n(G(m,1)*.6),.6-.25*m,1024,256);a,N,R=aged(b,G(m,1)*.3,'worn_plaster_wall',.24,833,st=.42,dk=.78,sa=.85,streak=.25);save('gwiaz_n',a,N,R)
@job
def j_coff():
    """strop kasetonowy: ośmioboki z rozetami, romby na styku, złocenia"""
    n=1024;y,x=np.mgrid[0:n,0:n];u=(x+.5)/n*2-1;v=(y+.5)/n*2-1;au,av=abs(u),abs(v);h=np.zeros((n,n));gd=np.zeros((n,n));bg=np.zeros((n,n))
    def panel(d,r,th,w,ros,petals,dep=.55):
        nonlocal h,gd,bg
        # d<0 wewnątrz pola; stopnie, wałek, jajownik
        st=lambda a,b:sst(a,b,-d);h_=1-.28*st(0,.012*w)-.10*st(.055*w,.062*w)-dep*st(.13*w,.150*w);cir=th*r/(.030*w);egg=.17*np.clip(np.cos(th*ros[2]),0,1)**.6*np.exp(-((-d-.092*w)/(.022*w))**2);bd=.12*np.exp(-((-d-.030*w)/(.009*w))**2)*(.55+.45*np.cos(th*ros[2]*2));h_=h_+egg+bd
        M=d<0;h=np.where(M,h_,h);gd=np.where(M,np.maximum(np.exp(-((-d-.030*w)/(.013*w))**4),.9*np.exp(-((-d-.137*w)/(.009*w))**4)),gd);bg=np.where(M,sst(.142*w,.152*w,-d),bg)
        R=ros[0];q=r/R
        lob=lambda k,ph:np.abs(np.cos(th*k/2+ph))**.55
        o1=np.clip(1-(q/(.62+.38*lob(petals,0)))**2,0,1)**.5*.42*(.72+.28*np.cos(th*petals*3))
        q2=r/(R*.60);o2=np.clip(1-(q2/(.60+.40*lob(petals,math.pi/2)))**2,0,1)**.5*.34+.0;q3=r/(R*.20);o3=np.clip(1-q3**2,0,1)**.5*.30
        ro=np.maximum(np.maximum(o1,np.where(o2>0,o2+.14,0)),np.where(o3>0,o3+.40,0));h=np.where(M,h+ro,h);gd=np.where(M,np.maximum(gd,sst(.01,.05,ro)*ros[1]),gd)
        # liście między rozetą a ramą
        for i in range(8):
            a=i*math.pi/4+(math.pi/8 if petals>8 else 0);t=(U*math.cos(a)+Vv*math.sin(a));s=(-U*math.sin(a)+Vv*math.cos(a));tt=np.clip((t-R*1.10)/(.36*w),0,1);wd=.060*w*np.sin(np.pi*np.clip(tt*.92+.06,0,1))**.7*(1-.25*np.abs(np.cos(tt*16)));lf=np.clip(1-(s/np.maximum(wd,1e-4))**2,0,1)**.5*((tt>0)&(tt<1))*.16*(1-.35*np.exp(-(s/(.006*w))**2));h=np.where(M,h+lf,h)
    U,Vv=u,v;r=np.hypot(u,v);th=np.arctan2(v,u);A=.80;h[:]=1.;panel(np.maximum(np.maximum(au,av),(au+av)*.70711)-A,r,th,1.,(.27,.92,40),12)
    U=np.where(u>0,u-1,u+1);Vv=np.where(v>0,v-1,v+1);r=np.hypot(U,Vv);th=np.arctan2(Vv,U);dd=(np.abs(U)+np.abs(Vv))*.70711-.225;H0,G0,B0=h.copy(),gd.copy(),bg.copy();panel(dd,r,th,.62,(.115,.92,24),8,.45);m=dd<0;h=np.where(m,h,H0);gd=np.where(m,gd,G0);bg=np.where(m,bg,B0)
    # listwa na ramach
    hh=h+.012*fn(n,1.,811,20);ao=np.clip(1-1.15*np.clip(G(hh,16)-hh,0,1)-.55*np.clip(G(hh,5)-hh,0,1),.28,1.08);b=col('#e4dccb')*np.ones((n,n,3));b=mix(b,col('#b9c3bb')*np.ones_like(b),bg*.75);b=b*(1+.02*fn(n,1.5,812)[...,None]);b=mix(b,col('#d9a545')*np.ones_like(b),np.clip(gd,0,1)*.92);b=b*ao[...,None]
    N=h2n(G(hh,.8)*5.2);save('coff',b,N,.55-.2*gd,1024,512);a,N2,R=aged(b,G(hh,.8)*1.5,'damaged_plaster',.30,820,st=.55,dk=.60,sa=.55);save('coff_n',a,np.clip(N2*.6+N*.55*(1-0*gd[...,None]),-.95,.95),R)
def facez(x,y):
    """relief twarzy słońca na kole jednostkowym (ten sam co na bramie)"""
    g=lambda u:np.exp(-u*u);ax=np.abs(x);r2=x*x+y*y;h=.30*np.sqrt(np.clip(1.04-r2,0,None))
    yb=.27+.09*np.cos((ax-.32)*4.2);h=h+.060*g((y-yb)/.050)*g((ax-.32)/.24);h=h-.085*g((ax-.30)/.17)*g((y-.115)/.105);h=h+.070*g((ax-.31)/.125)*g((y-.095)/.062);yl=.050+.35*(ax-.31)**2;h=h-.050*g((y-yl)/.020)*g((ax-.31)/.15)
    n=np.clip((.30-y)/.42,0,1);h=h+g(x/(.050+.045*n))*.150*n*(y>-.16);h=h+.075*g(x/.080)*g((y+.115)/.060);h=h+.045*g((ax-.095)/.045)*g((y+.135)/.045);h=h-.040*g((y+.185)/.030)*g(x/.11)
    h=h+.060*g((ax-.44)/.17)*g((y+.17)/.16);y2=y+.375-.55*x*x;h=h+.055*g((y2-.045)/.034)*g(x/.20)+.060*g((y2+.045)/.038)*g(x/.16);h=h-.055*g(y2/.016)*g(x/.24);h=h-.035*g((ax-.285)/.045)*g((y2)/.050);return h+.055*g(x/.17)*g((y+.62)/.10)
def sq(im,n=1536):   # obraz prostokątny -> kwadrat o boku n (zniekształcony), żeby działał aged()
    return np.asarray(im.resize((n,n),Image.LANCZOS),float)/255
def savr(name,alb,N,R,w,h,nw,nh,q=190):
    """zapis prostokątny"""
    im=Image.fromarray((np.clip(np.nan_to_num(alb),0,1)*255+.5).astype('u1')).resize((w,h),Image.LANCZOS);b=etc.save(im,O+name+'.json',q);R=np.ones(alb.shape[:2])*R;nr=np.concatenate([N*.5+.5,np.clip(R,0,1)[...,None]],2);nr=Image.fromarray((np.clip(nr,0,1)*255+.5).astype('u1')).resize((nw,nh),Image.LANCZOS);nr.save(O+name+'.jpg',quality=84,subsampling=0,optimize=True);im.save(f'/home/user/w/tmp/pv_{name}.png');print(name,b//1000,os.path.getsize(O+name+'.jpg')//1000,flush=True)
@job
def j_fresk():
    import fresk
    n=1536;a=sq(fresk.rysuj(),n);yy,xx=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,n),indexing='ij');pb,pn,pr=phs('worn_plaster_wall',n);g=lum(pb);g=g/G(g,60)
    c=sat(a,.86)*(.90+.10*fn(n,1.5,701)[...,None]*.55)*(.55+.45*np.clip(g,.6,1.3))[...,None];cr_=np.exp(-np.abs(fn(n,1.15,702,6))*26)*sst(-.2,1.,fn(n,2.,703));c=c*(1-.30*cr_[...,None]);c=mix(c,np.ones_like(c)*np.array([.80,.72,.58]),sst(1.1,2.6,fn(n,1.4,704))*.35)
    savr('fresk',c,np.clip(pn*.45+h2n(-cr_*.5)*.5,-1,1),.86,1536,576,768,288)
    e=lambda cx,cy,sx,sy:np.exp(-((xx-cx)/sx)**2-((yy-cy)/sy)**2);bias=3.0*e(.52,.42,.085,.42)+1.6*e(.50,.90,.10,.10)+1.3*e(.02,.1,.05,.3)-1.5*e(.17,.5,.10,.40)-1.9*e(.83,.5,.12,.40)-1.2*e(.83,.93,.14,.08)-.8*e(.17,.93,.10,.08)
    z,N,R=aged(c,lum(c)*.08,'worn_plaster_wall',.25,710,st=.42,dk=.80,sa=.80,streak=.28,bias=bias);savr('fresk_n',z,N,R,1536,576,768,288)
@job
def j_kotara():
    # malowana na tynku zasłona (dolny pas ścian kaplicy): fałdy, frędzle, słońca
    n=1024;y,x=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,n,endpoint=False),indexing='ij');sg=.030*(.5+.5*np.cos(x*2*np.pi*4))**.7;top=.085+sg*1.6;u=(y-top)/(.90-top);f=np.cos(x*2*np.pi*4)*.62+np.cos(x*2*np.pi*12+1.2*np.sin(y*5))*.30+np.cos(x*2*np.pi*20+2.*np.sin(y*7+1))*.16;sh=.62+.34*np.clip(f,-1,1)*(.35+.65*np.clip(u*1.6,0,1))
    red=col('#8a2b22');b=np.ones((n,n,3))*col('#d9c9a6');cl=red*sh[...,None]*1.15;im=Image.new('L',(2*n,2*n),0);d=ImageDraw.Draw(im)
    for j in range(7):
        for i in range(8):
            cx=(i+.5*(j%2)+.5)*2*n/8;cy=(.155+.103*j)*2*n
            for ox in(0,-2*n,2*n):
                r0,r1=34,66
                for t in range(12): a=t*math.pi/6;d.polygon([(cx+ox+r0*math.cos(a-.16),cy+r0*math.sin(a-.16)),(cx+ox+r1*math.cos(a),cy+r1*math.sin(a)),(cx+ox+r0*math.cos(a+.16),cy+r0*math.sin(a+.16))],fill=255)
                d.ellipse([cx+ox-26,cy-26,cx+ox+26,cy+26],fill=255)
    m=np.asarray(im.resize((n,n),Image.LANCZOS),float)/255*(y>top+.035)*(y<.845);cl=mix(cl,col('#c99a45')*np.ones((n,n,3))*(.45+.6*sh[...,None]),m*.85);ins=sst(-.002,.002,y-top)*sst(.002,-.002,y-.93);fr=(y>.865)&(y<.93);cl=np.where(fr[...,None],col('#c99a45')*(.55+.5*np.abs(np.sin(x*np.pi*96)))[...,None],cl);b=mix(b,cl,ins);li=lambda c,w:np.exp(-((y-c)/w)**2)
    b=b*(1-.55*np.exp(-((y-top)/.0035)**2)[...,None])*(1-.5*li(.865,.003)[...,None]);b=mix(b,red*np.ones((n,n,3)),(li(.022,.012)>.5)*1.);b=mix(b,col('#3f5f4a')*np.ones((n,n,3)),(li(.965,.014)>.5)*1.)
    for k in range(4): dd=np.hypot(((x*4-k+.0+.5)%4-.5)/4*1.0,(y-.088-.048)*1.) if False else np.hypot((np.mod(x-k/4+.5,1)-.5),(y-.062));b=mix(b,col('#c99a45')*np.ones((n,n,3)),sst(.026,.023,dd));b=b*(1-.6*np.exp(-((dd-.025)/.0022)**2)[...,None])
    pb,pn,pr=phs('worn_plaster_wall',n);g=lum(pb);g=g/G(g,60);b=b*(.6+.4*np.clip(g,.6,1.3))[...,None]*(1+.05*fn(n,1.6,721)[...,None]);save('kotara',b,np.clip(pn*.4,-1,1),.86,1024,256);z,N,R=aged(b,lum(b)*.06,'worn_plaster_wall',.32,722,st=.48,dk=.74,sa=.72);save('kotara_n',z,N,R,1024,512)
def plytki(n,k,draw,fug='#6d6558',s=730,gap=.018,ss=2):
    """posadzka z kwadratowych płytek k x k; draw(d,x0,y0,b,i,j) rysuje jedną"""
    im=Image.new('RGB',(n*ss,n*ss),(0,0,0));d=ImageDraw.Draw(im);b=n*ss/k
    for j in range(k):
        for i in range(k): draw(d,i*b,j*b,b,i,j)
    a=np.asarray(im.resize((n,n),Image.LANCZOS),float)/255;y,x=np.meshgrid((np.arange(n)+.5)/n*k,(np.arange(n)+.5)/n*k,indexing='ij');e=np.minimum(np.minimum(x%1,1-x%1),np.minimum(y%1,1-y%1));g=sst(gap,gap*.35,e);q=np.random.default_rng(s);t=q.normal(0,1,(k,k));v=t[np.clip(y.astype(int),0,k-1),np.clip(x.astype(int),0,k-1)];a=a*(1+.055*v+.05*fn(n,1.3,s+1))[...,None];a=mix(a,col(fug)*np.ones((n,n,3))*(1+.1*fn(n,1.,s+2)[...,None]),g);h=(1-g)*1.+np.where(g<.5,v*.10,0)+.05*fn(n,1.4,s+3);return a,h,g
@job
def j_posk():
    # kuchnia: ośmiokąty z terakoty i kremowe kostki
    n=1024;q=np.random.default_rng(5)
    def dr(d,x,y,b,i,j):
        c=(178,92,58) if (i+j)%2==0 else (214,190,150);d.rectangle([x,y,x+b,y+b],fill=c);r=b*.17
        for cx,cy in((x,y),(x+b,y),(x,y+b),(x+b,y+b)): d.polygon([(cx-r,cy),(cx,cy-r),(cx+r,cy),(cx,cy+r)],fill=(58,48,42),outline=(120,110,95))
    a,h,g=plytki(n,6,dr,'#857a68',731,.014);save('posk',a,h2n(G(h,.7)*2.2),.42+.4*g,1024,512);z,N,R=aged(a,h*1.2,'damaged_plaster',.10,735,st=.62,dk=.62,sa=.55,edge=.6);N=np.clip(N*.6+h2n(G(h,.7)*2.6)*.7,-1,1);save('posk_n',z,N,np.clip(R-.10,0,1),1024,512)
@job
def j_poch():
    # kaplica: płytki enkaustyczne ze słońcem i gwiazdą, układane na przemian z ciemnymi
    n=1024;O_=(38,44,58);K_=(206,184,142);C_=(134,48,38);Zl=(196,146,62)
    def dr(d,x,y,b,i,j):
        cx,cy=x+b/2,y+b/2
        if (i+j)%2:
            d.rectangle([x,y,x+b,y+b],fill=O_);[d.polygon([(cx+b*.40*math.cos(a),cy+b*.40*math.sin(a)),(cx+b*.11*math.cos(a+.6),cy+b*.11*math.sin(a+.6)),(cx+b*.11*math.cos(a-.6),cy+b*.11*math.sin(a-.6))],fill=K_) for a in[k*math.pi/4 for k in range(8)]];d.ellipse([cx-b*.09,cy-b*.09,cx+b*.09,cy+b*.09],fill=C_)
            for sx in(0,1):
                for sy in(0,1): px,py=x+sx*b,y+sy*b;d.ellipse([px-b*.16,py-b*.16,px+b*.16,py+b*.16],fill=K_);d.ellipse([px-b*.10,py-b*.10,px+b*.10,py+b*.10],fill=O_)
        else:
            d.rectangle([x,y,x+b,y+b],fill=K_);d.ellipse([cx-b*.42,cy-b*.42,cx+b*.42,cy+b*.42],outline=C_,width=int(b*.045));[d.polygon([(cx+b*(.36 if k%2 else .30)*math.cos(a),cy+b*(.36 if k%2 else .30)*math.sin(a)),(cx+b*.17*math.cos(a+.19),cy+b*.17*math.sin(a+.19)),(cx+b*.17*math.cos(a-.19),cy+b*.17*math.sin(a-.19))],fill=C_) for k,a in enumerate([k*math.pi/8 for k in range(16)])];d.ellipse([cx-b*.15,cy-b*.15,cx+b*.15,cy+b*.15],fill=Zl)
            for sx in(0,1):
                for sy in(0,1): px,py=x+sx*b,y+sy*b;d.polygon([(px-b*.12,py),(px,py-b*.12),(px+b*.12,py),(px,py+b*.12)],fill=O_)
    a,h,g=plytki(n,6,dr,'#5f584c',741,.012);a=a*(1-.18*sst(.2,1.6,fn(n,1.8,744)))[...,None];save('poch',a,h2n(G(h,.7)*2.),.45+.35*g,1024,512);z,N,R=aged(a,h*1.2,'damaged_plaster',.13,745,st=.60,dk=.60,sa=.50,edge=.6);N=np.clip(N*.6+h2n(G(h,.7)*2.4)*.7,-1,1);save('poch_n',z,N,np.clip(R-.08,0,1),1024,512)
@job
def j_plyta():
    # płyta nad kryptą: herb ze słońcem i napis (2048x576 -> długość x szerokość)
    W_,H_=2048,576;im=Image.new('L',(W_,H_),0);d=ImageDraw.Draw(im);f=lambda s,n='cinzel-700.ttf':ImageFont.truetype('/home/user/w/f/'+n,s);d.rectangle([26,26,W_-27,H_-27],outline=255,width=10);d.rectangle([48,48,W_-49,H_-49],outline=170,width=4);cx,cy=300,H_//2
    for k in range(24): a=k*math.pi/12;r0,r1=118,(205 if k%2 else 176);d.polygon([(cx+r0*math.cos(a-.075),cy+r0*math.sin(a-.075)),(cx+r1*math.cos(a),cy+r1*math.sin(a)),(cx+r0*math.cos(a+.075),cy+r0*math.sin(a+.075))],fill=255)
    d.ellipse([cx-110,cy-110,cx+110,cy+110],outline=255,width=9);d.arc([cx-62,cy-46,cx-14,cy-10],200,340,fill=255,width=8);d.arc([cx+14,cy-46,cx+62,cy-10],200,340,fill=255,width=8);d.arc([cx-46,cy+2,cx+46,cy+62],25,155,fill=255,width=9);d.line([(cx,cy-20),(cx+10,cy+18),(cx-8,cy+22)],fill=255,width=7)
    d.text((1230,190),'ZAWILSCY',font=f(170),fill=255,anchor='mm');d.text((1230,372),'KTO ŚPI, TEN WSTANIE',font=f(92),fill=255,anchor='mm');m=np.asarray(im,float)/255;m=np.asarray(im.resize((1024,1024),Image.LANCZOS),float)/255;b,_=marble(col('#6e6a62'),col('#a39d90'),750,.8);h=-m*2.2+.10*fn(1024,1.4,751);A_=np.clip(1-1.1*np.clip(G(h,5)-h,0,1),.45,1.1);b=b*A_[...,None]*(1-.30*m[...,None]);savr('plyta',b,h2n(G(h,.8)*1.6),.55,1024,288,1024,288)
    z=sat(b,.6)*.72*(1-.5*dirt(752)[...,None]);cr_=np.exp(-np.abs(fn(1024,1.2,753,3))*30)*sst(.1,.9,fn(1024,2.,754));z=z*(1-.6*cr_[...,None]);savr('plyta_n',z,h2n(G(h-cr_*.9,.8)*1.6),.8,1024,288,1024,288)
@job
def j_chor():
    # dwie chorągwie obok siebie: słońce na czerwieni, księżyc na granacie
    n=1024;out=[]
    for kk,(bg,kind) in enumerate((('#8a2420','s'),('#24406a','k'))):
        h,w=n,n//2;y,x=np.meshgrid((np.arange(h)+.5)/h*2-1,((np.arange(w)+.5)/w*2-1)*.5,indexing='ij');b=np.ones((h,w,3))*col(bg);t_=np.sin(x*2*np.pi*3.)*np.sin(y*2*np.pi*3.);d1=sst(.25,.32,np.abs(np.sin(x*np.pi*6)*np.cos(y*np.pi*6)));b=b*(1+.16*d1[...,None]);gold=lambda v:mix(mix(col('#4a2c0c')*np.ones((h,w,3)),col('#d29a36')*np.ones((h,w,3)),np.clip(v*1.6,0,1)),col('#ffe9ae')*np.ones((h,w,3)),np.clip(v*1.6-.75,0,1))
        st_=.62+.30*np.sin((x*.8+y)*260)*.5+.12;cy=-.10;R=.20;u,v=x/R,(y-cy)/R;r=np.hypot(u,v);th=np.arctan2(v,u);e=np.maximum(np.abs(x)/.5,np.abs(y))
        if kind=='s':
            k=np.floor((th/np.pi*8)%2);f=(th/np.pi*8)%1-.5;f=np.where(k==0,f,f+np.sin((r-1)*9)*.09*np.clip(r-1,0,2));L=np.where(k==0,2.05,1.78);wd=np.clip((L-r)/(L-.95),0,1)*.42;m=sst(wd+.03,wd-.03,np.abs(f))*(r>.95)*(r<L);b=b*(1-.55*G(m,5)[...,None]);b=mix(b,gold(st_),m)
            H=facez(u,-v);gy,gx=np.gradient(H,2/h/R);nn=np.sqrt(1+gx**2+gy**2);l=np.clip((gx*.42+gy*.52+.80)/nn/1.06,0,1);b=mix(b,gold(np.clip(l*1.1-.2,0,1)),sst(1.02,.96,r))
        else:
            mm=sst(1.42,1.38,r)*sst(1.06,1.10,np.hypot(u-.52,v));H=np.sqrt(np.clip(2.0-r*r,0,None));gy,gx=np.gradient(H,2/h/R);l=np.clip((gx*.4+gy*.5+.85)/np.sqrt(1+gx**2+gy**2)/1.05,0,1);b=b*(1-.5*G(mm,5)[...,None]);b=mix(b,gold(np.clip(l*1.05-.14,0,1))*np.array([.96,1.,1.12]),mm)
            eye=np.exp(-((u+.86)/.15)**2-((v+.18+.5*(u+.86)**2)/.045)**2)+np.exp(-((v-.42)/.040)**2-((u+.80)/.16)**2);b=b*(1-.65*np.clip(eye,0,1)*mm)[...,None]
            for (sx,sy,sr) in((.62,-.30,.42),(1.35,.55,.26),(.45,.75,.24),(1.30,-1.05,.22)):
                uu,vv=u-sx,v-sy;rr=np.hypot(uu,vv);tt=np.arctan2(vv,uu)+np.pi/2;q=sr*(.42+.58*np.abs(((tt/(2*np.pi/5))%1)-.5)*2);sm=sst(.02,-.02,rr-q);b=mix(b,gold(st_*1.05),sm)
        for (sx,sy) in((-.36,-.80),(.36,-.80),(-.36,.62),(.36,.62),(0,.52)):
            uu,vv=(x-sx)/.062,(y-sy)/.062;rr=np.hypot(uu,vv);tt=np.arctan2(vv,uu);sm=sst(.03,-.03,rr-(.55+.45*np.cos(tt*5)));b=mix(b,gold(st_),sm);b=mix(b,np.ones((h,w,3))*col(bg)*.5,sst(.24,.16,rr))
        li=(np.exp(-((e-.915)/.012)**2)>.4)|(np.exp(-((e-.955)/.006)**2)>.4);b=mix(b,gold(st_),G(li*1.,.7));zz=(e>.965);b=np.where(zz[...,None],gold(.55+.25*np.sin((x+y)*200)),b)
        fr=y>.90;b=np.where(fr[...,None],gold(np.clip(.30+.55*np.abs(np.sin(x*np.pi*44))*(1.2-(y-.90)*6),0,1)),b);out.append(b)
    a=np.concatenate(out,1);wv=.5+.5*np.sin(np.arange(n)[None]*1.3)*np.sin(np.arange(n)[:,None]*1.3);a=a*(.95+.07*wv)[...,None]*(1+.05*fn(n,1.4,761)[...,None]);save('chor',a,h2n(G(lum(a),1.2)*.8),.72,1024,512)
    z=sat(a,.55)*.66*(1-.55*dirt(762)[...,None]);mo=sst(.9,1.9,fn(n,1.7,763));z=mix(z,z*.45+np.array([.10,.09,.07])*.6,mo);save('chor_n',z,h2n(G(lum(a),1.2)*.8+fn(n,1.6,764)*.25),.94,1024,512)
@job
def j_flag():
    # wydeptane płyty kamienne różnej wielkości (układ na torusie 8 x 8)
    n=1024;K=8;q=np.random.default_rng(17);g=-np.ones((K,K),int);L=[];k=0
    for yy in range(K):
        for xx in range(K):
            if g[yy,xx]>=0: continue
            for w,h in q.permutation([(3,2),(2,3),(2,2),(2,2),(3,2),(2,1),(1,2),(2,2)]).tolist()+[(1,2),(2,1),(1,1)]:
                I=[((yy+b)%K,(xx+a)%K) for b in range(h) for a in range(w)]
                if all(g[c]<0 for c in I):
                    for c in I: g[c]=k
                    L.append((w,h));k+=1;break
    y,x=np.meshgrid(np.arange(n),np.arange(n),indexing='ij');u=n//K;w1,w2=fn(n,1.7,801),fn(n,1.7,802);idx=g[((y+w1*3.2)//u).astype(int)%K,((x+w2*3.2)//u).astype(int)%K];e=np.zeros((n,n),bool)
    for a in(0,1): e|=idx!=np.roll(idx,1,a)
    P=np.pad(~e,64,mode='wrap');d=edt(P)[64:-64,64:-64];cz=fn(n,1.25,803,5);cg=np.hypot(np.roll(cz,-1,0)-np.roll(cz,1,0),np.roll(cz,-1,1)-np.roll(cz,1,1))+.012;cr_=np.exp(-(cz/cg/.9)**2)*sst(.6,1.6,fn(n,2.,804))*.8;tl=q.normal(0,1,(k,3));tone=tl[idx,0];ht=.55*tl[idx,1];slx=(x%n)/n;f1=fn(n,1.45,805);f2=fn(n,1.0,806,14);pit=sst(1.3,2.4,fn(n,.95,807,20));wr=fn(n,2.,808)
    j=sst(6.5+1.6*w1,2.4,d);edge=np.clip(d/26,0,1)**.55;h=edge*3.2+ht*.7+f1*.42+f2*.10-pit*.7-cr_*1.6-j*2.4;N=h2n(G(h,.8)*.95);c=mix(col('#7d776b')*np.ones((n,n,3)),col('#9a9384')*np.ones((n,n,3)),sst(-1.2,1.2,f1+tone*.7));c=mix(c,col('#6b6a68')*np.ones((n,n,3)),sst(.2,1.6,tl[idx,2])*.7);c=c*(1+.06*f2+.07*tone)[...,None]*(1-.30*pit-.5*cr_)[...,None]*(.80+.20*edge)[...,None];c=c*(1-.18*sst(.3,1.8,wr))[...,None];c=mix(c,col('#2b2823')*np.ones((n,n,3))*(1+.25*f2)[...,None],j*.92);c=mix(c,col('#4b4a33')*np.ones((n,n,3)),sst(9,2,d)*sst(.2,1.3,fn(n,1.7,809))*.55);save('flag',np.clip(c,0,1)*.92,N,np.clip(.60+.10*f1+.25*j-.10*sst(0,1.5,wr),.3,1),1024)
@job
def j_nuty():
    # dwie strony nut: walc i kołysanka
    W_,H_=1024,768;im=Image.new('RGB',(W_,H_),(236,224,196));d=ImageDraw.Draw(im);f=lambda s,n='cormi.ttf':ImageFont.truetype('/home/user/w/f/'+n,s);q=np.random.default_rng(21);ink=(38,30,26)
    for p,(t1,t2) in enumerate((('Walc na koniec zimy','(tempo di valse)'),('Kołysanka Helenki','(zawsze jeszcze raz)'))):
        x0=p*512+38;x1=p*512+474;d.text(((x0+x1)/2,44),t1,font=f(40),fill=ink,anchor='mm');d.text(((x0+x1)/2,82),t2,font=f(24),fill=(90,70,56),anchor='mm')
        for r in range(6):
            y=122+r*104
            for l in range(5): d.line([(x0,y+l*9),(x1,y+l*9)],fill=(86,72,60),width=1)
            d.text((x0+14,y+18),'§',font=f(58),fill=ink,anchor='mm');[d.line([(x0+42+(x1-x0-42)*b/4,y),(x0+42+(x1-x0-42)*b/4,y+36)],fill=ink,width=2 if b<4 else 4) for b in(1,2,3,4)];ph=q.random()*6
            for k in range(12):
                x=x0+58+k*32+q.random()*4;n=3.6+2.6*math.sin(k*.75+ph)+q.integers(-1,2);yy=y+36-n*4.5;d.ellipse([x-5.5,yy-4,x+5.5,yy+4],fill=ink if k%3 else None,outline=ink,width=2);up=n<4;d.line([(x+(5 if up else -5),yy),(x+(5 if up else -5),yy+(-30 if up else 30))],fill=ink,width=2)
                if k%3==1 and k<11: d.line([(x+(5 if up else -5),yy+(-30 if up else 30)),(x+37,yy+(-26 if up else 34))],fill=ink,width=4)
        if p==1: d.text((x0+300,736),'tu się kończy',font=f(26),fill=(140,44,34),anchor='mm')
    a=np.asarray(im.resize((1024,1024),Image.LANCZOS),float)/255;a=a*(1+.05*fn(1024,1.5,771)[...,None])*(1-.16*sst(.4,2.,fn(1024,1.9,772)))[...,None];x=np.linspace(0,1,1024)[None];a=a*(1-.35*np.exp(-((x-.5)/.012)**2))[...,None];savr('nuty',a,np.zeros((1024,1024,2)),.85,1024,512,64,32)
@job
def j_dzw():
    # emaliowane tabliczki pod dzwonkami dla służby
    W_,H_=2048,256;L=['SIEŃ','JADALNIA','BIBLIOTEKA','GABINET','HRABINA','KAPLICA','HELENKA','STRYCH'];im=Image.new('RGB',(W_,H_),(232,226,208));d=ImageDraw.Draw(im);w=W_/8
    for i,t in enumerate(L):
        x=i*w;d.rounded_rectangle([x+8,16,x+w-8,H_-16],26,fill=(238,233,217),outline=(34,40,58),width=9);s_=58
        while ImageFont.truetype('/home/user/w/f/cinzel-700.ttf',s_).getlength(t)>w-56: s_-=2
        d.text((x+w/2,H_/2-4),t,font=ImageFont.truetype('/home/user/w/f/cinzel-700.ttf',s_),fill=(26,28,40),anchor='mm');[d.ellipse([x+a-7,H_/2-7,x+a+7,H_/2+7],fill=(90,74,50)) for a in(24,w-24)]
    a=np.asarray(im,float)/255;n=fn(1024,1.5,911)[300:428];n=np.asarray(Image.fromarray(n.astype('f4')).resize((W_,H_),Image.BILINEAR));xx=np.abs((np.arange(W_)%w)/w-.5)*2;yy=np.abs(np.arange(H_)/H_-.5)*2;e=np.maximum(xx[None]**6,yy[:,None]**5);r=(sst(.9,1.7,n*.6+e*1.25))[...,None];a=a*(1-r)+np.array([.32,.18,.10])*r;a=a*(1-.20*sst(.2,1.6,n))[...,None];savr('dzw',a,np.zeros((H_,W_,2)),.42,1024,128,64,16)
@job
def j_dzk():
    # emaliowane tabliczki nad hakami na klucze
    W_,H_=1280,160;L=['BRAMA','PIWNICA','KAPLICA','PRACOWNIA','KRYPTA','ORANŻERIA','SPIŻARNIA','BIBLIOTEKA','STRYCH','POKÓJ HELENKI'];im=Image.new('RGB',(W_,H_),(232,226,208));d=ImageDraw.Draw(im);w,h=W_/5,H_/2
    for i,t in enumerate(L):
        x,y=(i%5)*w,(i//5)*h;d.rounded_rectangle([x+4,y+5,x+w-4,y+h-5],15,fill=(240,235,220),outline=(34,40,58),width=5);s_=40
        while ImageFont.truetype('/home/user/w/f/cinzel-700.ttf',s_).getlength(t)>w-50: s_-=1
        d.text((x+w/2,y+h/2-3),t,font=ImageFont.truetype('/home/user/w/f/cinzel-700.ttf',s_),fill=(26,28,40),anchor='mm');[d.ellipse([x+a-4,y+h/2-4,x+a+4,y+h/2+4],fill=(90,74,50)) for a in(14,w-14)]
    a=np.asarray(im,float)/255;n=fn(1024,1.5,913)[300:428];n=np.asarray(Image.fromarray(n.astype('f4')).resize((W_,H_),Image.BILINEAR));r=(sst(1.1,1.9,n))[...,None]*.8;a=a*(1-r)+np.array([.32,.18,.10])*r;a=a*(1-.16*sst(.2,1.6,n))[...,None];savr('dzk',a,np.zeros((H_,W_,2)),.42,1280,160,64,16)
@job
def j_wal():
    # papierowe przywieszki na walizkach: dwadzieścia lat, jedno pismo, papier coraz mniej wyblakły
    W_,H_=1280,672;im=Image.new('RGB',(W_,H_),(150,132,100));d=ImageDraw.Draw(im);w,h=W_//5,H_//4;r=np.random.default_rng(19);F='/home/user/w/f/caveat.ttf'
    for i in range(20):
        x,y=(i%5)*w,(i//5)*h;k=i/19;p=tuple(int(a+(b-a)*k) for a,b in zip((168,146,104),(222,208,172)));d.rectangle([x,y,x+w-1,y+h-1],fill=p);d.rectangle([x+7,y+7,x+w-8,y+h-8],outline=tuple(int(c*.62) for c in p),width=3)
        t=Image.new('L',(w,h),0);e=ImageDraw.Draw(t);e.text((w/2-6+r.uniform(-4,4),h*.57),str(1915+i),font=ImageFont.truetype(F,106),fill=255,anchor='mm',stroke_width=2);t=t.rotate(r.uniform(-4,5),Image.BICUBIC);ink=tuple(int(a+(b-a)*k) for a,b in zip((92,70,46),(24,26,54)));im.paste(Image.new('RGB',(w,h),ink),(x,y),t);d.ellipse([x+w/2-9,y+13,x+w/2+9,y+31],fill=(30,22,14))
    a=np.asarray(im,float)/255;n=fn(1280 if False else 2048,1.4,915)[:H_,:W_];g=np.linspace(1,.25,4).repeat(h)[:H_][:,None];v=(sst(.7,1.9,n)*g)[...,None]*.55;a=a*(1-v)+np.array([.26,.17,.09])*v;a=a*(1-.18*sst(.2,1.6,-n)*g)[...,None];savr('wal',a,np.zeros((H_,W_,2)),.85,1280,672,64,32)
@job
def j_lalt():
    # porcelanowa twarz lalki, rzut z przodu; druga wersja popękana, bez jednego oka
    Q=1024;rn=np.random.default_rng(31)
    def twarz(zla):
        im=Image.new('RGB',(Q,Q),(236,224,212));d=ImageDraw.Draw(im,'RGBA');cx=Q/2
        def plama(x,y,rx,ry,c,a,bl):
            nonlocal im
            m=Image.new('L',(Q,Q),0);ImageDraw.Draw(m).ellipse([x-rx,y-ry,x+rx,y+ry],fill=int(255*a));m=m.filter(ImageFilter.GaussianBlur(bl));im=Image.composite(Image.new('RGB',(Q,Q),c),im,m)
        for t in(-1,1): plama(cx+t*215,620,95,74,(214,112,104),.62 if not zla else .30,46);plama(cx+t*165,452,112,70,(120,86,92),.55 if not zla else .80,30)
        plama(cx,560,40,60,(190,150,138),.35,22);plama(cx,770,120,34,(170,120,112),.35,24)
        for t in(-1,1):
            x,y=cx+t*165,455
            m=Image.new('L',(Q,Q),0);mk=ImageDraw.Draw(m);P=[(x-92*math.cos(a),y-(62 if math.sin(a)>0 else 40)*math.sin(a)*(1+.10*t*math.cos(a))) for a in np.linspace(0,2*math.pi,60)];mk.polygon(P,fill=255);m=m.filter(ImageFilter.GaussianBlur(1.6))
            e=Image.new('RGB',(Q,Q),(224,220,212));k=ImageDraw.Draw(e)
            if zla and t<0:
                e=Image.new('RGB',(Q,Q),(5,3,4));k=ImageDraw.Draw(e);k.arc([x-86,y-50,x+86,y+44],20,160,fill=(70,44,40),width=5)
            else:
                k.ellipse([x-56,y-60,x+56,y+52],fill=(22,16,16));
                for r_,c_ in((50,(44,30,26)),(42,(74,48,34)),(30,(40,24,20)),(24,(4,3,4))): k.ellipse([x-r_,y-4-r_,x+r_,y-4+r_],fill=c_)
                for q_ in range(46): a=q_/46*2*math.pi;k.line([(x+26*math.cos(a),y-4+26*math.sin(a)),(x+(40+7*rn.random())*math.cos(a),y-4+(40+7*rn.random())*math.sin(a))],fill=(116,78,50) if q_%2 else (54,34,26),width=2)
                k.ellipse([x-24,y-28,x+24,y+20],fill=(3,2,3));k.ellipse([x-30,y-38,x-12,y-20],fill=(250,248,240));k.ellipse([x+14,y+8,x+22,y+16],fill=(170,160,150))
                sh=Image.new('L',(Q,Q),0);ImageDraw.Draw(sh).ellipse([x-110,y-118,x+110,y-30],fill=200);sh=sh.filter(ImageFilter.GaussianBlur(9));e=Image.composite(Image.new('RGB',(Q,Q),(20,12,12)),e,sh)
            im=Image.composite(e,im,m);d=ImageDraw.Draw(im,'RGBA')
            up=[(x-92*math.cos(a),y-62*math.sin(a)*(1+.10*t*math.cos(a))) for a in np.linspace(0,math.pi,30)];d.line(up,fill=(34,18,16,255),width=11,joint='curve');dn=[(x-92*math.cos(a),y+40*math.sin(a)*(1-.10*t*math.cos(a))) for a in np.linspace(.15,math.pi-.15,30)];d.line(dn,fill=(92,52,48,200),width=4)
            for q_ in range(13):   # malowane rzęsy
                a=.14*math.pi+q_/12*.72*math.pi;ax,ay=x-92*math.cos(a),y-62*math.sin(a)*(1+.10*t*math.cos(a));l=24+9*math.sin(a);d.line([(ax,ay),(ax-l*.7*math.cos(a),ay-l)],fill=(40,22,18,215),width=4)
            for q_ in range(11): a=.18*math.pi+q_/10*.64*math.pi;ax,ay=x-92*math.cos(a),y+40*math.sin(a);d.line([(ax,ay),(ax-12*math.cos(a),ay+17)],fill=(70,40,34,150),width=3)
            br=[(x+t*(-78+156*u),y-128-30*math.sin(math.pi*min(1,u*1.05))+8*u) for u in np.linspace(0,1,24)];[d.line(br[i:i+2],fill=(74,46,34,205),width=int(3+11*math.sin(math.pi*(.12+.80*i/23)))) for i in range(23)]
        d=ImageDraw.Draw(im,'RGBA')
        for t in(-1,1): d.ellipse([cx+t*20-7,596,cx+t*20+7,606],fill=(150,82,76,150))
        # usta: małe, uchylone, dwa ząbki
        up=[(cx-66,688),(cx-34,668),(cx-13,660),(cx,668),(cx+13,660),(cx+34,668),(cx+66,688),(cx+30,692),(cx,694),(cx-30,692)];dn=[(cx-62,692),(cx-34,706),(cx,712),(cx+34,706),(cx+62,692),(cx+38,734),(cx,748),(cx-38,734)];sr=[(cx-48,690),(cx,692),(cx+48,690),(cx+30,708),(cx,714),(cx-30,708)]
        L=Image.new('RGBA',(Q,Q),(0,0,0,0));k=ImageDraw.Draw(L);c1=(150,34,40,255) if not zla else (92,34,36,255);k.polygon(up,fill=c1);k.polygon(dn,fill=c1);k.polygon(sr,fill=(26,6,8,255));[k.rounded_rectangle([cx+a-11,690,cx+a+11,704],4,fill=(236,228,212,255)) for a in(-12,12)];L=L.filter(ImageFilter.GaussianBlur(1.5));im.paste(L,(0,0),L)
        return im
    from PIL import ImageFilter
    a=np.asarray(twarz(False).resize((S,S),Image.LANCZOS),float)/255;f=fn(S,1.5,3101)[...,None];a=a*(1+.012*f);n0=fn(S,1.3,3105)
    def rysy(sd,ile,srodki):
        im=Image.new('L',(S*2,S*2),0);d=ImageDraw.Draw(im);r=np.random.default_rng(sd)
        def rysa(x,y,an,l,w):
            for _ in range(int(l/16)):
                an+=(r.random()-.5)*.75;x2,y2=x+16*math.cos(an),y+16*math.sin(an);d.line([(x,y),(x2,y2)],fill=255,width=max(1,int(w)));x,y=x2,y2;w*=.985
                if r.random()<.10 and l>90: rysa(x,y,an+(1 if r.random()<.5 else -1)*(.5+.6*r.random()),l*.45,w*.7)
        for(x,y),n_ in srodki:
            for q in range(n_): rysa(x*2,y*2,q/n_*2*math.pi+r.random(),ile*(.5+r.random()),5)
        return np.asarray(im.resize((S,S),Image.LANCZOS),float)/255
    c=rysy(5,220,[((760,250),3)]);a=a*(1-.35*c[...,None]);save('lalt',a,None,.22,512,64)
    b=np.asarray(twarz(True).resize((S,S),Image.LANCZOS),float)/255;c=rysy(8,520,[((345,452),9),((790,300),6),((560,880),5)]);b=sat(b,.55)*np.array([.86,.84,.78]);b=b*(1-.90*np.clip(c*1.25,0,1)[...,None]);d_=sst(.2,1.7,n0)[...,None]*.55+sst(.6,1.9,fn(S,1.2,3111))[...,None]*.35;b=mix(b,b*np.array([.46,.40,.32]),np.clip(d_,0,1));save('lalt_n',b,None,.45,512,64)
@job
def j_okrycia():
    """atlas okryć do szatni: 4 kroje (kolumny po 256 px), przód (0-470), tył (470-870), sukno na rękawy (870-1024). Barwę nadaje materiał"""
    K=3;N=S*K;H=np.zeros((N,N),'f4');A=np.ones((N,N),'f4');CW=N//4;y,x=np.meshgrid(np.arange(N),np.arange(N),indexing='ij')
    def warstwa(rys,bl=0.):
        im=Image.new('L',(N,N),0);rys(ImageDraw.Draw(im));m=np.asarray(im,'f4')/255;return gf(m,bl) if bl else m
    P=lambda c,s,v,t: ((c+s)*CW,(v*(470 if t==0 else 400)+(0 if t==0 else 470))*K)     # c kolumna, s 0..1 w poprzek, v 0..1 w dół, t 0 przód 1 tył
    def wiel(L,h=.0,al=1.,bl=2.,brzeg=0.,ab=.55):
        """płat materiału: podniesiony o h, przyciemniony al, z cieniem i stębnówką na brzegu"""
        nonlocal H,A
        m=warstwa(lambda d:[d.polygon(q,fill=255) for q in L]);H+=gf(m,bl)*h;A*=1+(al-1)*m
        if brzeg: e=np.clip(gf(m,K*2.2)-m,0,1)*2;A*=1-ab*np.clip(e,0,1)
    def linia(L,w=1.2,al=.55,h=-.5):
        nonlocal H,A
        m=warstwa(lambda d:[d.line(q,fill=255,width=max(1,int(w*K))) for q in L],K*.45);H+=m*h;A*=1-(1-al)*np.clip(m*1.3,0,1)
    def guzik(c,s,v,r=5.2,al=.32,t=0,h=1.6):
        nonlocal H,A
        X,Y_=P(c,s,v,t);r_=r*K;q=np.hypot(x-X,y-Y_)/r_;m=(q<1).astype('f4');A*=np.where(q<1,al*(.8+.5*np.clip(1-np.abs(q-.8)*6,0,1)),1.);H+=np.where(q<1,h*np.sqrt(np.clip(1-q*q,0,1)),0);A*=1-.5*np.exp(-np.maximum(q-1,0)*4)*(q>=1)
        for a,b in((-.22,-.22),(.22,.22),(-.22,.22),(.22,-.22)): A*=np.where(np.hypot(x-X-a*r_,y-Y_-b*r_)<r_*.13,.25,1.)
    sc=lambda c,t,L: [P(c,a,b,t) for a,b in L];mir=lambda L:[(1-a,b) for a,b in L]
    # fałdy sukna: pionowe, coraz głębsze ku dołowi
    u=(x%CW)/CW;cc=x//CW;v=np.where(y<470*K,y/(470.*K),np.where(y<870*K,(y-470*K)/(400.*K),.5));n1=np.kron(fn(S//2,1.9,901),np.ones((2*K,2*K)));n1=gf(n1.astype('f4'),K*2)
    for c,(k,am) in enumerate(((4,.6),(3,.5),(11,1.5),(7,1.1))): f=np.sin(2*np.pi*(u*k+.10*n1+.13*c))+.4*np.sin(2*np.pi*(u*(k*2+1)+.17*n1));H+=np.where((cc==c)&(y<870*K),f*am*sst(.30,1.,v)*2.2,0);A*=np.where((cc==c)&(y<870*K),1-.10*am*sst(.3,1.,v)*(1-f)*.5,1)
    # 0: płaszcz męski dwurzędowy z aksamitnym kołnierzem
    for M_ in(lambda q:q,mir):
        wiel([sc(0,0,M_([(.46,.0),(.33,.035),(.24,.165),(.335,.185),(.35,.205),(.505,.40),(.52,.33),(.48,.12)]))],1.3,.97,3,1);wiel([sc(0,0,M_([(.47,.0),(.31,.0),(.30,.10),(.36,.145),(.45,.10),(.5,.06)]))],1.6,.38,2,1);wiel([sc(0,0,M_([(.10,.60),(.31,.585),(.31,.625),(.10,.64)]))],1.0,.95,2,1)
    linia([sc(0,0,[(.60,.36),(.605,.7),(.60,1.)])],1.4,.45,-1.2)
    for a in(.39,.585):
        for b in(.42,.53,.64): guzik(0,a,b,5.4,.30)
    # 1: robocza jesionka zegarmistrza: jeden rząd guzików, naszywane kieszenie, łata
    for M_ in(lambda q:q,mir): wiel([sc(1,0,M_([(.48,.0),(.32,.0),(.30,.055),(.37,.115),(.50,.055)]))],1.4,.93,2,1);wiel([sc(1,0,M_([(.09,.56),(.34,.56),(.34,.79),(.31,.805),(.12,.805),(.09,.79)]))],.9,.94,2,1);linia([sc(1,0,M_([(.105,.575),(.325,.575),(.325,.785),(.105,.785),(.105,.575)]))],.7,.75,-.3);wiel([sc(1,0,M_([(.08,.55),(.35,.55),(.35,.605),(.08,.605)]))],1.0,.90,2,1);guzik(1,.215 if M_ is not mir else .785,.592,3.8,.34)
    wiel([sc(1,0,[(.62,.25),(.80,.25),(.80,.40),(.71,.42),(.62,.40)])],.7,.95,2,1);linia([sc(1,0,[(.555,.06),(.56,.5),(.555,1.)])],1.4,.45,-1.2)
    for b in(.13,.26,.39,.52,.66): guzik(1,.505,b,5.0,.30)
    wiel([sc(1,0,[(.17,.86),(.33,.85),(.34,.955),(.18,.965)])],.5,.74,1,1);linia([sc(1,0,[(.185,.87+.0*i),(.32,.862),(.328,.945),(.192,.953),(.185,.87)]) for i in(0,)],.8,1.5,.3)
    # 2: peleryna z plisami, kokardą i taśmą u dołu
    wiel([sc(2,0,[(.0,.0),(1.,.0),(1.,.20),(.80,.26),(.62,.285),(.5,.29),(.38,.285),(.20,.26),(.0,.20)])],1.6,.90,3,1);linia([sc(2,0,[(0,.185),(.2,.243),(.38,.268),(.5,.273),(.62,.268),(.8,.243),(1,.185)])],2.4,.55,.8);wiel([sc(2,0,[(.36,.0),(.64,.0),(.66,.06),(.34,.06)])],1.3,.55,2,1)
    for M_ in(lambda q:q,mir): wiel([sc(2,0,M_([(.5,.075),(.34,.045),(.32,.12),(.42,.115)]))],1.6,.42,2,1);wiel([sc(2,0,M_([(.49,.09),(.455,.10),(.42,.25),(.455,.24),(.475,.255)]))],1.1,.42,2,1)
    for t in(0,1): linia([sc(2,t,[(0,.93),(1,.93)]),sc(2,t,[(0,.955),(1,.955)])],2.0,.5,.8)
    linia([sc(2,0,[(.5,.29),(.5,1.)])],1.2,.5,-1.)
    # 3: kurtka do konnej jazdy: stójka, pas z klamrą, rogowe guziki, skórzane lamówki
    wiel([sc(3,0,[(.30,.0),(.70,.0),(.69,.075),(.52,.085),(.31,.075)])],1.6,.55,2,1);linia([sc(3,0,[(.56,.08),(.565,.5),(.56,1.)])],2.2,.42,-1.)
    for b in(.14,.24,.34,.55,.66): guzik(3,.50,b,5.8,.55)
    for t in(0,1): wiel([sc(3,t,[(0,.425),(1,.425),(1,.47),(0,.47)])],1.8,.42,2,1);linia([sc(3,t,[(0,.432),(1,.432)]),sc(3,t,[(0,.463),(1,.463)])],.7,1.5,.2);linia([sc(3,t,[(0,.975),(1,.975)])],6,.5,.6)
    wiel([sc(3,0,[(.45,.415),(.55,.415),(.55,.48),(.45,.48)])],2.2,1.9,1,1);wiel([sc(3,0,[(.468,.428),(.532,.428),(.532,.467),(.468,.467)])],-1.4,.35,1)
    for M_ in(lambda q:q,mir): wiel([sc(3,0,M_([(.12,.56),(.34,.60),(.33,.645),(.11,.605)]))],1.1,.62,2,1);wiel([sc(3,0,M_([(.18,.20),(.36,.20),(.36,.245),(.27,.262),(.18,.245)]))],1.,.90,2,1)
    # tyły: szew środkowy, patka, rozcięcie
    for c in(0,1,3): linia([sc(c,1,[(.5,.02),(.5,1.)])],1.1,.6,-.7);wiel([sc(c,1,[(.5,.66),(.525,1.),(.475,1.)])],-.8,.45,3)
    for c in(0,1): wiel([sc(c,1,[(.34,.42),(.66,.42),(.66,.475),(.34,.475)])],1.2,.92,2,1);guzik(c,.38,.447,4.4,.32,1);guzik(c,.62,.447,4.4,.32,1);wiel([sc(c,1,[(.24,.0),(.76,.0),(.74,.06),(.5,.075),(.26,.06)])],1.4,.38 if c==0 else .92,2,1)
    # rękawy: pas sukna, na końcu (prawa strona) mankiet
    for c in range(4): X0=(c+.80)*CW;m=((x>X0)&(x<(c+1)*CW)&(y>870*K)).astype('f4');H+=gf(m,2)*1.0;A*=1-.18*m;A*=1-.5*np.exp(-np.abs(x-X0)/(K*1.6))*(y>870*K)
    # splot sukna, zagniecenia i kłaczki
    tw=.5+.5*np.sin((x+y)*2*np.pi/(K*2.6));H+=tw*.16+gf(np.random.default_rng(5).standard_normal((N,N)).astype('f4'),K*.7)*.9;nz=np.kron(fn(S,1.3,903),np.ones((K,K))).astype('f4');nz=gf(nz,K*.6);H+=nz*.7
    dz=lambda a:a.reshape(S,K,S,K).mean((1,3));ao=np.clip(gf(H,K*5)-H,0,3);A*=1-.16*np.clip(ao,0,2.2);a=dz(A)*(.80+.05*fn(S,1.5,905));Hs=dz(H)
    save('okrycia',np.repeat(a[...,None],3,2),h2n(Hs,.42),.92,1024,1024)
@job
def j_numerki():
    """atlas 8x8: krążki z numerami 1..24 (wiersze 0-2), papierowe karteczki z rocznikami 1915..1933 (wiersze 3-5), reszta pusta"""
    K=2;C=128*K;N=1024*K;im=Image.new('RGB',(N,N),(120,92,48));H=np.zeros((N,N),'f4');R=np.ones((N,N),'f4')*.34;y,x=np.meshgrid(np.arange(N),np.arange(N),indexing='ij');q=np.random.default_rng(77)
    base=np.ones((N,N,3))*col('#b98f45')*(1+.10*np.kron(fn(S,1.4,801),np.ones((2,2)))[...,None]);txt=Image.new('L',(N,N),0);d=ImageDraw.Draw(txt)
    for i in range(24):
        cx,cy=(i%8+.5)*C,(i//8+.5)*C;r=np.hypot(x-cx,y-cy)/(C*.5);H+=np.where(r<1,2.2*np.clip((1-r)*9,0,1)-1.1*np.exp(-((r-.80)/.035)**2),0);t=str(i+1);ft=ImageFont.truetype('/home/user/w/f/cinzel-700.ttf',int(C*(.56 if len(t)<2 else .46)));d.text((cx,cy+C*.045),t,font=ft,fill=255,anchor='mm');d.ellipse([cx-C*.035,cy-C*.43,cx+C*.035,cy-C*.36],fill=255)
    m=np.asarray(txt,'f4')/255;H-=gf(m,1.2)*2.6;b=base*(1-.80*gf(m,.8)[...,None]);b*=(1-.35*np.clip(gf(m,5)-m*.5,0,1))[...,None]
    pap=Image.new('RGB',(N,N),(0,0,0));d=ImageDraw.Draw(pap);pm=Image.new('L',(N,N),0);e=ImageDraw.Draw(pm)
    for i in range(19):
        k=24+i;X0,Y0=(k%8)*C,(k//8)*C;tt=Image.new('L',(C,C),0);g=ImageDraw.Draw(tt);g.text((C*.5+q.uniform(-4,4)*K,C*.56),str(1915+i),font=ImageFont.truetype('/home/user/w/f/caveat.ttf',int(C*.50)),fill=255,anchor='mm',stroke_width=1);tt=tt.rotate(q.uniform(-7,7),Image.BICUBIC);c0=tuple(int(v*(1-.012*i)) for v in(214,200,168));d.rectangle([X0,Y0,X0+C,Y0+C],fill=tuple(int(v*(.72+.015*i)) for v in(214,200,168)));pap.paste((34,28,34),(X0,Y0),tt);e.rectangle([X0,Y0,X0+C,Y0+C],fill=255);d.ellipse([X0+C*.46,Y0+C*.06,X0+C*.54,Y0+C*.14],fill=(28,22,18))
    pm=np.asarray(pm,'f4')/255;pap=np.asarray(pap,float)/255*(1+.05*np.kron(fn(S,1.2,811),np.ones((2,2)))[...,None]);b=mix(b,pap,pm);R=R*(1-pm)+.92*pm;H*=1-pm
    for lit,s_ in((None,1),):
        z=lambda a:a.reshape(S,2,S,2,*a.shape[2:]).mean((1,3));save('numerki',z(b),h2n(z(H),.8)*.9,z(R),1024,512)
if __name__=='__main__':
    from multiprocessing import Pool
    w=sys.argv[1:] or list(J)
    with Pool(4) as p:
        for r in [p.apply_async(J[k]) for k in w]: r.get()
