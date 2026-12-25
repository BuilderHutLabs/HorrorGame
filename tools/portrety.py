# Portrety: postacie z gry + malowane tła -> filtr pędzla, spękania, werniks -> atlasy paint1 / paint2 / paint3
import numpy as np,json,sys,math,os
sys.path.insert(0,'/home/user/ostatki/tools')
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter as G,map_coordinates as MC
from scipy.spatial import cKDTree
import etc
R='/home/user/w/pt/';O='/home/user/ostatki/assets/t/';SP=json.load(open('/home/user/w/pt.json'));SP={q['n']:q for q in SP}
hx=lambda h:(np.array([int(h[i:i+2],16) for i in(1,3,5)])/255)**2.2
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def fn(h,w,s,b=1.8,ax=(1,1)):
    q=np.random.default_rng(s);f=np.fft.rfft2(q.standard_normal((h,w)));fy=np.fft.fftfreq(h)[:,None]*h/ax[0];fx=np.fft.rfftfreq(w)[None]*h/ax[1];k=np.sqrt(fx*fx+fy*fy);k[0,0]=1;f*=k**(-b);f[0,0]=0;o=np.fft.irfft2(f,(h,w));return o/o.std()
def raw(n): q=SP[n];return np.fromfile(R+n+'.raw',np.uint8).reshape(q['h']*2,q['w']*2,4)[::-1].astype(np.float32)/255
def folds(u,v,s,k=7):
    q=np.random.default_rng(s);ph=q.random(4)*6.28;x=u+.035*np.sin(v*3+ph[0])+.02*np.sin(v*7+ph[1]);f=np.cos(x*k*6.28+ph[2])*.6+.4*np.cos(x*k*2.3*6.28+ph[3]+v*1.5);return f
def backdrop(h,w,kind,s,y0,halo):
    """y0: wysokość podłogi (ułamek od dołu); halo: (x,y) rozświetlenia"""
    y,x=np.mgrid[0:h,0:w].astype(np.float32);u=x/w;v=1-y/h;A=h/w;n1=fn(h,w,s);n2=fn(h,w,s+1,1.4);d=np.hypot((u-halo[0])/.62,(v-halo[1])*A/.95);b=(hx('#5e4c36')*np.ones((h,w,3)))*(np.exp(-d**2*1.5)*.95+.10)[...,None]*(1+.16*n1+.06*n2)[...,None];b=b*(1-.0*u[...,None])
    if kind in('zas','kol'):
        c=dict(zas='#7a1720',kol='#23402f')[kind];side=1 if s%2 else -1;uu=u if side>0 else 1-u;ed=.66+.10*np.sin(v*2.6+s)+.16*ss(.45,.05,v)-.10*ss(.5,1.,v);f=folds((uu-ed)*(1.2+.5*v),v,s,4.5);m=ss(-.006,.006,uu-ed);sh=(.32+.68*ss(-1.1,1.1,f))*(.45+.75*v)*(1-.35*ss(.0,.35,uu-ed));cu=hx(c)*np.ones_like(b)*sh[...,None]*1.25+(.05*np.clip(f,0,1)**6)[...,None]*hx('#d9a070');b=b*(1-.55*np.exp(-np.clip(ed-uu,0,1)/.06)*(uu<ed))[...,None];b=b*(1-m[...,None])+cu*m[...,None];fr=ss(.012,.006,abs(uu-ed-.012));b=b*(1-fr[...,None])+hx('#c08a38')*(.35+.65*sh+.3*np.sin(v*420)*.4)[...,None]*fr[...,None]
        if kind=='kol':
            cx=.13 if side>0 else .87;q=(u-cx)/.075;m=(abs(q)<1)&(v>y0+.05);cy=np.sqrt(np.clip(1-q*q,0,1));fl=.82+.18*np.cos(np.arcsin(np.clip(q,-1,1))*14);li=np.clip(cy*.55-q*.55*(-1),.05,1.3)*fl;b=np.where(m[...,None],hx('#9a9078')*(li*(.40+.4*v))[...,None],b);m2=(abs(u-cx)<.10)&(v<=y0+.05)&(v>y0-.01);b=np.where(m2[...,None],hx('#8a8068')*(.35+.3*(.5+(u-cx)*5*(-1)))[...,None]*1.,b)
    if kind in('noc','ogr'):
        x0,x1=(.0,1.) ;hz=y0+.20;sky=hx('#1d2c48')*np.ones_like(b)*(.35+1.0*np.exp(-((v-hz)/.22)**2))[...,None]+hx('#c0905a')*(.55*np.exp(-np.clip(v-hz,0,1)/.07))[...,None]*(v>hz)[...,None];cl=ss(.1,1.3,fn(h,w,s+3,1.9,(2.6,1))+.25*n2);sky=sky*(1-cl[...,None]*.6)+hx('#8a8478')*(cl*(.20+.35*np.exp(-d**2)))[...,None];b=sky*(1-.35*ss(.6,1.4,d)[...,None])
        tr=np.random.default_rng(s+9);H=np.zeros(w)+hz*h
        for i in range(40): cx,r,t=tr.random()*w,(.03+.07*tr.random())*w,(.03+.10*tr.random())*h;H=np.maximum(H,hz*h+t*np.clip(1-((np.arange(w)-cx)/r)**2,0,1)**.6)
        m=ss(3,-3,(h-y)-H[None]-G(fn(h,w,s+4,1.),1)*4);b=b*(1-m[...,None])+hx('#1a2118')*(.55+.35*np.exp(-d**2))[...,None]*m[...,None]
        if kind=='ogr':   # balustrada
            bt=y0+.17;m=(v>bt-.018)&(v<bt+.006);b=np.where(m[...,None],hx('#8f8672')*(.45+.5*ss(bt-.018,bt+.006,v))[...,None],b);q=((u*11)%1-.5)*2;pv=(v-y0)/(bt-.018-y0);wd=.42+.30*np.sin(np.clip(pv,0,1)*math.pi*1.6+.4);m=(abs(q)<wd)&(v>y0)&(v<bt-.018);b=np.where(m[...,None],hx('#8f8672')*(.18+.55*np.sqrt(np.clip(1-(q/np.maximum(wd,.01))**2,0,1))*(.6-.4*q))[...,None],b)
        if s%2: r=np.hypot((u-.80)*1.,(v-.86)*A);b=b+hx('#e8e0c8')*(ss(.050,.046,r)*.9+.16*np.exp(-r/.09))[...,None]
    # podłoga
    fl=v<y0;p=np.clip((y0-v)/max(y0,1e-3),0,1);kk=1/(p*.9+.25);X=((u-.5)*kk*3.2);Z=kk*3.4;t=(np.floor(X)+np.floor(Z))%2;f=np.where(t>.5,.60,.22)[...,None]*hx('#8a7452')*(.25+.75*np.exp(-((u-.5)/.45)**2))[...,None]*(.45+.8*p)[...,None];b=np.where(fl[...,None],f*(1+.10*n1)[...,None],b);b=b*(1-.5*np.exp(-np.abs(v-y0)/.008)*(v>=y0))[...,None] if y0>0 else b
    return np.clip(b,0,4)
def kuw(a,r):
    """uogólniony filtr Kuwahary: 8 wycinków, waga odwrotna do wariancji"""
    h,w,_=a.shape;n=int(r*1.6);y,x=np.mgrid[-n:n+1,-n:n+1].astype(float);g=np.exp(-(x*x+y*y)/(2*(r*.62)**2));an=np.arctan2(y,x);K=[]
    for i in range(8): da=np.angle(np.exp(1j*(an-i*math.pi/4)));k=g*np.exp(-(da/.42)**2);k[n,n]=g[n,n]*.25;K.append(k/k.sum())
    pad=n+2;p=np.pad(a,((pad,pad),(pad,pad),(0,0)),'reflect');s=(p.shape[0]+2*n,p.shape[1]+2*n);F=[np.fft.rfft2(p[...,c],s) for c in range(3)];F2=[np.fft.rfft2(p[...,c]**2,s) for c in range(3)];num=0;den=0
    for k in K:
        fk=np.fft.rfft2(k,s);cr=lambda f:np.fft.irfft2(f*fk,s)[n+pad:n+pad+h,n+pad:n+pad+w];m=np.stack([cr(f) for f in F],-1);va=sum(np.maximum(0,cr(F2[c])-m[...,c]**2) for c in range(3));wt=(1/(1+np.sqrt(va)*255*.55))**6;num=num+m*wt[...,None];den=den+wt
    return num/den[...,None]
def strokes(lum,s,L=11):
    h,w=lum.shape;gx=G(np.gradient(lum,axis=1),2);gy=G(np.gradient(lum,axis=0),2);J=[G(gx*gx,7),G(gx*gy,7),G(gy*gy,7)];th=.5*np.arctan2(2*J[1],J[0]-J[2])+math.pi/2;co=np.sqrt((J[0]-J[2])**2+4*J[1]**2)/(J[0]+J[2]+1e-6);base=1.9+.8*fn(h,w,s,2.2);k=ss(.05,.5,co);c2=np.cos(2*th)*k+np.cos(2*base)*(1-k);s2=np.sin(2*th)*k+np.sin(2*base)*(1-k);th=.5*np.arctan2(s2,c2);dx,dy=np.cos(th),np.sin(th)
    nz=np.random.default_rng(s).standard_normal((h,w));nz=G(nz,.9)+.9*G(np.random.default_rng(s+1).standard_normal((h,w)),2.2)*2.2;y,x=np.mgrid[0:h,0:w].astype(np.float32);o=nz.copy()
    for sg in(1,-1):
        X,Y=x.copy(),y.copy()
        for i in range(L):
            iy=np.clip(Y,0,h-1).astype(int);ix=np.clip(X,0,w-1).astype(int);X=X+sg*dx[iy,ix]*1.6;Y=Y+sg*dy[iy,ix]*1.6;o+=MC(nz,[Y,X],order=1,mode='reflect')
    return (o-o.mean())/o.std()
def craq(h,w,s,cell=26):
    q=np.random.default_rng(s);n=int(h*w/cell**2);P=q.random((n,2))*[h,w];y,x=np.mgrid[0:h,0:w];wb=fn(h,w,s+5,1.5)*3;wc=fn(h,w,s+6,1.5)*3;d,_=cKDTree(P).query(np.stack([(y+wb).ravel(),(x+wc).ravel()],1),k=2);e=(d[:,1]-d[:,0]).reshape(h,w);return np.exp(-(e/.85)**2)*ss(-.6,1.2,fn(h,w,s+7,2.))
def finish(img,s,cr=.42):
    """img liniowy -> obraz olejny sRGB + relief"""
    c=1-np.exp(-img*1.25);c=np.clip(c,0,1)**(1/2.2);h,w,_=c.shape;lum=c@[.3,.59,.11];k=kuw(c.astype(float),6.5);k2=kuw(k,3.);st=strokes(G(lum,1.5),s);o=k2*(1+.055*st)[...,None]+.010*st[...,None];o=o*np.array([1.,.955,.85]);l=o@[.3,.59,.11];o=l[...,None]+(o-l[...,None])*1.06;y,x=np.mgrid[0:h,0:w];v=np.minimum(np.minimum(x,w-1-x),np.minimum(y,h-1-y))/w;o=o*(.60+.40*ss(0,.14,v))[...,None];C=craq(h,w,s+20);o=o*(1-cr*C)[...,None];H=st*.35+.5*G(lum,1)*2-C*1.3;o=np.clip(o,0,1);o=o*(2.02-1.02*o);return np.clip(o,0,1),H
def cell(n,kind,s,pre):
    q=SP[n];r=raw(n);W=720;H=int(W/q['asp']);im=lambda a:np.stack([np.asarray(Image.fromarray(a[...,i]).resize((W,H),Image.LANCZOS)) for i in range(a.shape[-1])],-1);al=np.clip(im(r[...,3:]),0,1);rgb=np.clip(im((r[...,:3]**2*4)*r[...,3:]),0,50)
    vis=2*math.tan(math.radians(q['fov']/2))*q['cam'][2];y0=(vis/2-q['at'][1])/vis if pre=='a' else 0.;ys=np.where(al[...,0].max(1)>.5)[0];top=1-ys[0]/H;xs=np.where(al[int(ys[0]+H*.05),:,0]>.5)[0];hxx=xs.mean()/W if len(xs) else .5
    bg=backdrop(H,W,kind,s,y0+.012 if pre=='a' else -1,(min(.8,max(.2,hxx-.10)),top-.12));sh=G(al[...,0],14);sh2=np.roll(sh,(int(H*.004),int(W*.05)),(0,1));bs=bg*(1-.50*sh2)[...,None]
    if pre=='a':
        yb=ys[-1];yy,xx=np.mgrid[0:H,0:W];cx=(np.where(al[int(yb-H*.03),:,0]>.5)[0].mean() if (al[int(yb-H*.03),:,0]>.5).any() else W/2);wd=max(60,(al[int(yb-H*.03),:,0]>.5).sum()*.62);e=np.exp(-(((xx-cx-W*.05)/wd)**2+((yy-yb+4)/(H*.014))**2));bs=bs*(1-.75*e)[...,None]
    if n=='b11':  # latarnia namalowana w dłoni i jej blask
        m=H/1.62;hx0,hy0=.765*W,.262*H;SS=3;d_=Image.new('RGBA',(W*SS,H*SS),(0,0,0,0));D=ImageDraw.Draw(d_);T_=lambda x,y:((hx0+x*m)*SS,(hy0+y*m)*SS);br=(122,88,36,255);pg=lambda P,c:D.polygon([T_(*p) for p in P],fill=c);a0,a1=T_(-.050,-.005),T_(.050,.12);D.arc([*a0,*a1],180,360,fill=br,width=int(.007*m*SS))
        pg([(-.012,.05),(.012,.05),(.022,.075),(.058,.105),(.062,.118),(-.062,.118),(-.058,.105),(-.022,.075)],br);pg([(-.050,.118),(.050,.118),(.060,.19),(.050,.262),(-.050,.262),(-.060,.19)],(255,206,120,255));pg([(-.010,.245),(.010,.245),(.013,.205),(0,.160),(-.013,.205)],(255,250,225,255));[D.line([T_(x,.118),T_(x*1.12,.19),T_(x,.262)],fill=br,width=int(.005*m*SS)) for x in(-.05,-.017,.017,.05)];pg([(-.062,.262),(.062,.262),(.066,.285),(.050,.300),(-.050,.300),(-.066,.285)],br)
        q_=np.asarray(d_.resize((W,H),Image.LANCZOS),float)/255;la=q_[...,3:];lc=q_[...,:3]**2.2*np.where(q_[...,2:3]>.35,3.2,.9);yy,xx=np.mgrid[0:H,0:W];lx,ly=hx0,hy0+.20*m;dd=np.hypot(xx-lx,(yy-ly))/m;gl=hx('#ffae5c')*(np.exp(-dd/.30)*1.15+np.exp(-(dd/.09)**2)*2.2)[...,None];bs=bs*.30+gl*.62*(1+.10*fn(H,W,3))[...,None];hand=(xx>.66*W)[...,None]*al
        rgb=rgb*(1.6+2.2*np.exp(-dd/.35)[...,None]);rgb=rgb*(1-la*(1-hand))+lc*la*(1-hand);al=al+la*(1-al)
    full=bs*(1-al)+rgb;a,h1=finish(full,s);b,h2=finish(bg,s);return a,h1,b,h2
def norm(H,k=.8): gx=(np.roll(H,-1,1)-np.roll(H,1,1))*k*.35;gy=(np.roll(H,-1,0)-np.roll(H,1,0))*k*.35;l=1/np.sqrt(1+gx*gx+gy*gy);return np.stack([-gx*l,gy*l],2)
def atlas(name,cells,W,Hh,nw,nh,q):
    cw,ch=W//4,Hh//2;A=np.zeros((Hh,W,3));N=np.zeros((nh,nw,3));N[...,2]=.42
    for (i,j),(a,h) in cells.items():
        A[j*ch:(j+1)*ch,i*cw:(i+1)*cw]=np.asarray(Image.fromarray((a*255+.5).astype('u1')).resize((cw,ch),Image.LANCZOS),float)/255;n=norm(h);c2,h2=nw//4,nh//2
        for k in(0,1): N[j*h2:(j+1)*h2,i*c2:(i+1)*c2,k]=np.asarray(Image.fromarray(n[...,k].astype(np.float32)).resize((c2,h2),Image.BOX))
    im=Image.fromarray((A*255+.5).astype('u1'));b=etc.save(im,O+name+'.json',q);N[...,:2]=N[...,:2]*.5+.5;Image.fromarray((np.clip(N,0,1)*255).astype('u1')).save(O+name+'.jpg',quality=82,subsampling=0);im.save(f'/home/user/w/tmp/pv_{name}.png');print(name,b//1000,'kB',os.path.getsize(O+name+'.jpg')//1000,flush=True)
KA={'a00':'zas','a10':'kol','a20':'noc','a30':'ogr','a01':'kol','a11':'ogr','a21':'noc','a31':'zas'};KB={'b00':'x','b10':'x','b20':'x','b30':'x','b01':'x','b11':'x','b21':'x','b31':'x'}
def job(k): return k,cell(k,(KA|KB)[k],int(k[1])*7+int(k[2])*31+(100 if k[0]=='b' else 0),k[0])
if __name__=='__main__':
    from multiprocessing import Pool
    ks=sys.argv[1:] or list(KA)+list(KB)
    with Pool(4) as p: D=dict(p.map(job,ks,chunksize=1))
    if len(ks)<16:
        for k in ks: Image.fromarray((np.concatenate([D[k][0],D[k][2]],1)*255).astype('u1')).save(f'/home/user/w/tmp/pt_{k}.png')
    else:
        g=lambda p,i,j:{(int(k[1]),int(k[2])):(D[k][i],D[k][j]) for k in D if k[0]==p}
        atlas('paint1',g('a',0,1),2048,2048,1024,1024,230);atlas('paint2',g('a',2,3),1024,1024,512,512,200);atlas('paint3',g('b',0,1),2048,1024,1024,512,220)
