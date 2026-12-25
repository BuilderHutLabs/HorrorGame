# Obrazki rzeczy, które gracz bierze w ręce i obraca: przód i tył każdej z nich (assets/r)
import sys,math,os,numpy as np
sys.path.insert(0,'/home/user/ostatki/tools')
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.ndimage import gaussian_filter as gf,map_coordinates as mc
O='/home/user/ostatki/assets/r/';F='/home/user/w/f/';os.makedirs(O,exist_ok=True)
sst=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
hx=lambda h:np.array([int(h[i:i+2],16)/255 for i in(1,3,5)])
def szum(w,h,b=1.6,s=0,lo=0):
    r=np.random.default_rng(s);n=max(w,h);f=np.fft.fftfreq(n)*n;fy,fx=np.meshgrid(f,f,indexing='ij');q=np.hypot(fx,fy);q[0,0]=1;a=q**-b;a[q<lo]=0;a[0,0]=0
    z=np.fft.ifft2(np.fft.fft2(r.standard_normal((n,n)))*a).real;return (z/z.std())[:h,:w]
def zapisz(n,a,q=82):
    im=Image.fromarray((np.clip(a,0,1)*255+.5).astype('u1'));im.save(O+n+'.jpg',quality=q,subsampling=1,optimize=True,progressive=True);print(n,im.size,os.path.getsize(O+n+'.jpg')//1000,'kB')
def papier(w,h,kol='#d9c9a4',s=1,wiek=.5,zgiecia=(),plamy=3,brzeg=1.):
    """stary papier: włókna, zacieki, przybrudzone brzegi, zagięcia"""
    y,x=np.meshgrid(np.linspace(0,1,h),np.linspace(0,1,w),indexing='ij');a=hx(kol)*np.ones((h,w,3));k=1+.030*szum(w,h,1.9,s)+.020*szum(w,h,.7,s+1,30)+.018*np.random.default_rng(s).standard_normal((h,w));a*=k[...,None]
    r=np.random.default_rng(s+5);wl=Image.new('L',(w,h),0);d=ImageDraw.Draw(wl)
    for i in range(int(w*h/5200)): X,Y,t,l=r.random()*w,r.random()*h,r.random()*6.3,4+r.random()*13;d.line([(X,Y),(X+math.cos(t)*l,Y+math.sin(t)*l),(X+math.cos(t+.5)*l*1.6,Y+math.sin(t+.5)*l*1.6)],fill=int(40+r.random()*70),width=1)
    a*=(1-.16*np.asarray(wl.filter(ImageFilter.GaussianBlur(.6)),float)/255)[...,None]
    e=np.minimum(np.minimum(x,1-x)*w,np.minimum(y,1-y)*h)/min(w,h)+.018*szum(w,h,1.5,s+2);e=sst(.0,.16,e);bru=hx('#8a6334');a=a*(1-(1-e)[...,None]*wiek*brzeg*(1-bru)*1.1)
    z=sst(.4,2.4,szum(w,h,2.0,s+3));a*=1-z[...,None]*wiek*.42*(1-hx('#a07a44'))
    for i in range(plamy):
        cx,cy,R=r.random(),r.random(),.05+.09*r.random();q=np.hypot((x-cx)*w/h,(y-cy))+.010*szum(w,h,1.6,s+20+i);a*=1-(np.exp(-((q-R)/.006)**2)*.34+sst(R,R*.7,q)*.10)[...,None]*wiek*(1-hx('#7a5226'))*1.3
    for ax,p in zgiecia:
        u=(x if ax=='x' else y)-p+.0016*szum(w,h,1.7,s+40)/3;n=w if ax=='x' else h;a*=(1-.20*np.exp(-(u*n/2.2)**2)-.07*np.exp(-(u*n/11)**2))[...,None];a+=(.10*np.exp(-((u*n+3.)/2.4)**2))[...,None]
    return np.clip(a,0,1)
def warstwa(w,h,f,ss=2):
    """rysunek jednobarwny: zwraca krycie 0..1"""
    im=Image.new('L',(w*ss,h*ss),0);f(ImageDraw.Draw(im),ss);return np.asarray(im.resize((w,h),Image.LANCZOS),float)/255
def tusz(a,m,kol,s=0,rozlew=.35,k=.94):
    h,w=m.shape;m2=np.clip(m+gf(m,1.1)*rozlew*.5,0,1)*(1-.16*np.clip(szum(w,h,1.3,s),0,2));return a*(1-(m2*k)[...,None]*(1-hx(kol)))
def olowek(a,m,kol='#3b3a40',s=0,k=.82):
    h,w=m.shape;g=np.clip(.66+.30*szum(w,h,.45,s,40),0,1);return a*(1-(np.clip(m*1.05,0,1)*g*k)[...,None]*(1-hx(kol)))
def kredka(a,m,kol,s=0,k=.9):
    h,w=m.shape;g=sst(-.9,.9,szum(w,h,.55,s,26)+.35);return a*(1-(m*g*k)[...,None])+hx(kol)*(m*g*k)[...,None]
FT={}
def ft(n,s): return FT.setdefault((n,s),ImageFont.truetype(F+n,s))
CZ,KO,KI,CA='cinzel-700.ttf','cormorant-garamond-latin-ext-600-normal.ttf','cormorant-garamond-latin-ext-600-italic.ttf','caveat.ttf'
KO2,KI2='corm.ttf','cormi.ttf'
def napis(d,ss,x,y,t,f,s,an='la',fill=255,odst=0):
    q=ft(f,int(s*ss))
    if not odst: d.text((x*ss,y*ss),t,font=q,anchor=an,fill=fill);return d.textlength(t,font=q)/ss
    L=sum(d.textlength(c,font=q)+odst*ss for c in t)-odst*ss;X=x*ss-(L/2 if an[0]=='m' else L if an[0]=='r' else 0)
    for c in t: d.text((X,y*ss),c,font=q,anchor='l'+an[1],fill=fill);X+=d.textlength(c,font=q)+odst*ss
    return L/ss
# ---------- pismo dziecka: drukowane litery z kresek ----------
def _l():
    A=lambda *p:list(p);o=lambda cx,cy,rx,ry,a0,a1,n=12:[(cx+rx*math.cos(t),cy+ry*math.sin(t)) for t in np.linspace(a0,a1,n)];P=math.pi
    return {'A':[A((0,0),(.32,1),(.64,0)),A((.12,.36),(.52,.36))],'B':[A((0,0),(0,1)),A((0,1),*o(.16,.76,.28,.24,P/2,-P/2),(0,.52)),A((0,.52),*o(.18,.26,.34,.26,P/2,-P/2),(0,0))],'C':[o(.36,.5,.36,.5,P*.3,P*1.7)],'D':[A((0,0),(0,1)),A((0,1),*o(.1,.5,.48,.5,P/2,-P/2),(0,0))],
    'E':[A((.5,1),(0,1),(0,0),(.52,0)),A((0,.52),(.42,.52))],'Ę':[A((.5,1),(0,1),(0,0),(.52,0)),A((0,.52),(.42,.52)),A((.42,0),(.34,-.16),(.50,-.24))],'G':[A(*o(.36,.5,.36,.5,P*.3,P*1.75),(.70,.44),(.42,.44))],'H':[A((0,0),(0,1)),A((.56,0),(.56,1)),A((0,.5),(.56,.5))],'I':[A((0,0),(0,1))],'J':[A((.40,1),(.40,.2),*o(.2,.2,.2,.2,0,-P,7))],
    'K':[A((0,0),(0,1)),A((.52,1),(0,.44)),A((.14,.58),(.56,0))],'L':[A((0,1),(0,0),(.48,0))],'M':[A((0,0),(.06,1),(.36,.30),(.66,1),(.74,0))],'N':[A((0,0),(0,1),(.56,0),(.56,1))],'O':[o(.36,.5,.36,.5,P*.6,P*2.62,16)],'P':[A((0,0),(0,1)),A((0,1),*o(.16,.74,.32,.26,P/2,-P/2),(0,.48))],'R':[A((0,0),(0,1)),A((0,1),*o(.16,.74,.32,.26,P/2,-P/2),(0,.48)),A((.16,.48),(.54,0))],
    'S':[A(*o(.28,.75,.27,.25,P*.15,P*1.45,9),*o(.26,.25,.28,.25,P*.45,-P*.85,9))],'T':[A((0,1),(.62,1)),A((.31,1),(.31,0))],'U':[A((0,1),(0,.3),*o(.27,.28,.27,.28,P,2*P,8),(.54,1))],'W':[A((0,1),(.18,0),(.40,.66),(.60,0),(.80,1))],'Y':[A((0,1),(.28,.48)),A((.56,1),(.18,0))],'Z':[A((0,1),(.54,1),(0,0),(.58,0))],'Ż':[A((0,1),(.54,1),(0,0),(.58,0)),A((.27,1.18),(.30,1.22))],'Ó':[o(.36,.5,.36,.5,P*.6,P*2.62,16),A((.36,1.08),(.52,1.26))],'Ł':[A((0,1),(0,0),(.48,0)),A((-.12,.38),(.24,.62))],'Ą':[A((0,0),(.32,1),(.64,0)),A((.12,.36),(.52,.36)),A((.64,0),(.56,-.16),(.72,-.24))],
    '.':[A((0,.0),(.03,.03))],',':[A((.04,.04),(-.04,-.16))],'?':[A(*o(.24,.74,.24,.26,P*.95,-P*.42,10),(.24,.26)),A((.24,.02),(.26,.05))],'!':[A((0,1),(0,.28)),A((0,.02),(.02,.05))],':':[A((0,.1),(.02,.12)),A((0,.6),(.02,.62))],'-':[A((0,.45),(.3,.47))],'1':[A((0,.74),(.2,1),(.2,0))],'7':[A((0,1),(.5,1),(.16,0))],'8':[A(*o(.26,.75,.22,.23,P/2,P*2.5,12)),A(*o(.26,.26,.27,.26,P/2,P*2.5,12))]}
LIT=_l()
def pismo(d,ss,x,y,t,h,s=0,gr=5,krz=1.,odst=.24,fill=255):
    """pisze drukowanymi literami, krzywo; zwraca szerokość"""
    r=np.random.default_rng(s);X=x
    for c in t:
        if c==' ': X+=h*.46;continue
        k=h*(1+.13*krz*r.normal());a=.085*krz*r.normal();dy=h*.075*krz*r.normal();K=LIT[c];w=max(p[0] for q in K for p in q)
        for q in K:
            Q=[]
            for u,v in zip(q,q[1:]):
                n=max(1,int(math.hypot(u[0]-v[0],u[1]-v[1])*7))
                for i in range(n): Q.append((u[0]+(v[0]-u[0])*i/n,u[1]+(v[1]-u[1])*i/n))
            Q.append(q[-1]);b=r.normal(0,.011*krz,(len(Q),2));b=np.stack([np.convolve(np.pad(b[:,j],1,mode='edge'),[.3,.4,.3],'valid') for j in(0,1)],1)*1.5
            P_=[((X+((u+e)*math.cos(a)+(v+f)*math.sin(a))*k)*ss,(y+dy-((v+f)*math.cos(a)-(u+e)*math.sin(a))*k)*ss) for (u,v),(e,f) in zip(Q,b)]
            for i,(p,q_) in enumerate(zip(P_,P_[1:])):
                g=gr*ss*(.86+.22*math.sin(i*1.3+s))/2;n=max(1,int(math.hypot(p[0]-q_[0],p[1]-q_[1])/(g*.6)))
                for j in range(n+1): u,v=p[0]+(q_[0]-p[0])*j/n,p[1]+(q_[1]-p[1])*j/n;d.ellipse([u-g,v-g,u+g,v+g],fill=fill)
        X+=(w+odst)*k
    return X-x
def krzywa(d,ss,P,gr,fill=255,sm=True,r=None,drz=0.):
    import fresk;Q=fresk.cr(P,False,16) if sm else [np.array(p,float) for p in P]
    for i,(p,q) in enumerate(zip(Q,Q[1:])):
        g=gr*ss/2;n=max(1,int(math.hypot(*(np.array(q)-p))*ss/(g*.7)))
        for j in range(n+1):
            u,v=(p[0]+(q[0]-p[0])*j/n)*ss,(p[1]+(q[1]-p[1])*j/n)*ss
            if r is not None: u+=r.normal(0,drz*ss);v+=r.normal(0,drz*ss)
            d.ellipse([u-g,v-g,u+g,v+g],fill=fill)
# ---------- dekoracja z teatrzyku ----------
def dekoracja():
    import fresk;W,H=1040,860;im=fresk.rysuj().convert('RGB');w,h=im.size;a=np.asarray(im.crop((int(.0127*w),int(.034*h),int(.329*w),int(.841*h))).resize((W,H),Image.LANCZOS),float)/255
    a=a*(1+.05*szum(W,H,1.3,3)[...,None]);l=a@np.array([.3,.59,.11]);a=np.clip(l[...,None]+(a-l[...,None])*1.12,0,1)
    y,x=np.meshgrid(np.linspace(0,1,H),np.linspace(0,1,W),indexing='ij');z=sst(.75,1.9,szum(W,H,1.5,8)+1.5*sst(.10,.0,np.minimum(np.minimum(x,1-x),np.minimum(y,1-y)*H/W)))   # odpryski farby
    kar=papier(W,H,'#a58c66',11,.6,(),2);a=a*(1-z[...,None])+kar*z[...,None];a*=(1-.55*np.clip(gf(z,2)-z,0,1))[...,None];pk=np.abs(szum(W,H,1.7,12));a*=(1-.34*np.exp(-(pk/.012)**2)*sst(-.2,1.,szum(W,H,1.8,14)))[...,None]
    zapisz('dek_a',a)
    b=papier(W,H,'#a89272',21,.62,(),4);r=np.random.default_rng(3);b*=(1+.028*np.sin(x*W*2*math.pi/9))[...,None]*(1-.05*sst(.5,1.6,szum(W,H,1.2,23)))[...,None]     # szara tektura falista
    for X in(.17,.83):    # listewki przyklejone wzdłuż
        m=sst(.030,.027,np.abs(x-X))*sst(.0,.012,y-.03)*sst(.0,.012,.97-y);dr=hx('#7a5a3a')*(1+.10*szum(W,H,1.1,31)[...,None]*np.array([1,1,.9]))*(1+.10*np.sin(y*190+4*szum(W,H,2.,33)))[...,None];ci=sst(.052,.028,np.abs(x-X-.006))*(1-m)*.42;b=b*(1-ci[...,None]);b=b*(1-m[...,None])+dr*m[...,None]
    st=warstwa(W,H,lambda d,ss:(d.rounded_rectangle([600*ss,70*ss,812*ss,150*ss],8*ss,outline=150,width=3*ss),napis(d,ss,706,82,'FABRYKA ZABAWEK',KO2,20,'ma',150,1),napis(d,ss,706,110,'Lipsk 1909',KI2,24,'ma',150)));b=tusz(b,st*np.clip(.55+.5*szum(W,H,.9,41),0,1),'#5a2f5e',4,.2,.62)
    def f(d,ss):
        pismo(d,ss,228,366,'AKT DRUGI',84,5,8.);pismo(d,ss,300,508,'BĘDZIE',88,9,8.);pismo(d,ss,262,650,'JUTRO.',92,15,8.5)
    b=olowek(b,warstwa(W,H,f),'#26252c',6,.95)
    def g(d,ss):   # Turoń, który wstaje
        q=np.random.default_rng(6);K=lambda P,w=4,sm=True:krzywa(d,ss,[(x_*1.,y_*1.) for x_,y_ in P],w,255,sm,q,.35)
        ox,oy=676,650;p=lambda L:[(ox+a_*.92,oy+b_*.92) for a_,b_ in L]
        K(p([(-60,60),(-72,0),(-40,-52),(20,-60),(70,-34),(84,12),(80,62)]));K(p([(-60,60),(-62,104)]));K(p([(-30,62),(-32,106)]));K(p([(48,62),(48,106)]));K(p([(80,62),(82,104)]));K(p([(-60,62),(80,62)]))
        K(p([(70,-34),(96,-70),(130,-74),(150,-54),(142,-30),(108,-22),(84,-10)]));K(p([(100,-72),(88,-104),(104,-124)]));K(p([(128,-76),(136,-108),(122,-128)]));K(p([(128,-54),(130,-52)]),7,False);K(p([(112,-34),(142,-32)]),3)
        for i in range(7): K(p([(-58+i*18,-44-8*math.sin(i)),(-64+i*18,-62-8*math.sin(i*2))]),3,False)
    b=olowek(b,warstwa(W,H,g),'#2c2b32',7,.85);zapisz('dek_b',b)
# ---------- rysunek Zosi ----------
def rysunek():
    W,H=820,1060;a=papier(W,H,'#eae3d0',51,.34,(('y',.5),),1,.7);r=np.random.default_rng(8);K=lambda P,w=7,sm=True:(lambda d,ss:krzywa(d,ss,P,w,255,sm,r,.7))
    def bazgr(x0,y0,x1,y1,n,w=7):   # zamalowywanie kredką tam i z powrotem
        def f(d,ss):
            P=[];[P.append((x0+(x1-x0)*(i%2)+r.normal(0,5),y0+(y1-y0)*i/n+r.normal(0,3))) for i in range(n+1)];krzywa(d,ss,P,w,255,False,r,.8)
        return f
    def war(kol,*fs):
        nonlocal a
        def f(d,ss): [g(d,ss) for g in fs]
        a=kredka(a,warstwa(W,H,f),kol,int(r.integers(999)))
    O_=lambda x,y,p,q,w=7,n=20,k=6.6:K([(x+p*math.cos(t)+r.normal(0,2),y+q*math.sin(t)+r.normal(0,2)) for t in np.linspace(0,k,n)],w)
    war('#2f3f72',*[bazgr(20,24+i*78,800,96+i*78,13,9) for i in range(3)]);war('#e8c13a',O_(660,120,48,50,9),O_(660,120,26,28,9),*[K([(x,y),(x+3,y+4)],9,False) for x,y in((90,70),(200,150),(330,60),(480,190),(560,80),(130,240))])
    war('#4c7a3e',*[K([(20+i*26,930+r.normal(0,8)),(32+i*26,890+r.normal(0,14)),(40+i*26,934)],7,False) for i in range(30)]);war('#3a6a34',K([(14,936),(400,926),(806,940)],10))
    # ktoś z rogami, większy od wszystkich, stoi z tyłu
    war('#241f22',bazgr(476,420,704,880,46,12),bazgr(500,300,676,420,14,12));war('#120e10',O_(588,352,86,84,9),K([(520,296),(470,240),(478,168),(520,136)],13),K([(656,296),(706,240),(698,168),(656,136)],13),K([(478,470),(410,560),(372,640)],13),K([(372,640),(346,668)],7),K([(372,640),(366,682)],7),K([(372,640),(392,676)],7),K([(520,880),(516,934)],13),K([(660,880),(664,934)],13))
    war('#d23a22',O_(560,344,12,13,9),O_(620,344,12,13,9),K([(536,398),(556,386),(572,404),(590,388),(606,406),(626,388),(642,400)],7,False))
    # Ty z lampą
    war('#3a6fb0',bazgr(196,560,316,780,22,10));war('#26334a',bazgr(204,780,246,922,16,9),bazgr(268,780,310,922,16,9));war('#2a2226',O_(256,486,54,58,7),K([(204,470),(214,424),(258,412),(300,428),(310,474)],10),K([(236,480),(238,484)],10,False),K([(276,480),(278,484)],10,False));war('#c43a30',K([(232,512),(256,526),(282,510)],7))
    war('#2a2226',K([(312,592),(364,642),(398,640)],9),K([(200,592),(150,650),(140,700)],9));war('#e8a428',O_(412,700,34,40,8),*[K([(412+54*math.cos(t),700+58*math.sin(t)),(412+88*math.cos(t),700+94*math.sin(t))],7,False) for t in np.linspace(.2,6.0,11)]);war('#f2cf4a',bazgr(396,680,428,722,8,9));war('#2a2226',K([(398,640),(412,656),(414,662)],7))
    war('#5a2a22',lambda d,ss:pismo(d,ss,64,1030,'JA CIĘ WIDZĘ',56,3,7.5));zapisz('rys_a',a)
    b=papier(W,H,'#e6dfcb',61,.4,(('y',.5),),2,.8);gh=np.asarray(Image.open(O+'rys_a.jpg').convert('RGB'),float)/255;b*=1-.10*(1-gf(gh,(2.2,2.2,0))[:,::-1])      # przebijająca kredka
    b=kredka(b,warstwa(W,H,lambda d,ss:(pismo(d,ss,210,430,'ZOSIA',96,4,9),pismo(d,ss,264,560,'LAT 7',88,8,9))),'#b8362c',5,.92);b=kredka(b,warstwa(W,H,lambda d,ss:[O_(x,y,15,15,7,12)(d,ss) for x,y in((390,690),(430,690),(410,664),(396,716),(426,716))]),'#5470b8',6);b=kredka(b,warstwa(W,H,lambda d,ss:(O_(411,692,9,9,7,9)(d,ss))),'#e4b628',7);b=kredka(b,warstwa(W,H,K([(412,730),(418,790),(406,850)],7)),'#4c7a3e',8)
    zapisz('rys_b',b)
def lam(d,ss,x,y,w,t,f,s,lead=1.22,fill=235,just=True,wci=0,r=None):
    """łamie i justuje akapit; zwraca y pod ostatnim wierszem"""
    q=ft(f,int(s*ss));sp=d.textlength(' ',font=q);W=w*ss;L=[];c=[];n=wci*ss
    for u in t.split():
        l=d.textlength(u,font=q)
        if c and n+l>W: L.append((c,n-sp));c=[];n=0
        c.append((u,l));n+=l+sp
    L.append((c,n-sp))
    for i,(c,n) in enumerate(L):
        X=x*ss+(wci*ss if i==0 else 0);e=(W-n)/max(1,len(c)-1) if just and i<len(L)-1 else 0
        for u,l in c:
            dy=0 if r is None else r.normal(0,.022*s)*ss;d.text((X,y*ss+dy),u,font=q,fill=fill if r is None else int(np.clip(fill+r.normal(0,16),120,255)));X+=l+sp+e
        y+=s*lead
    return y
def gazeta():
    W,H=920,1240;pg=lambda s:papier(W,H,'#cbb88e',s,.60,(('y',.5),('x',.5)),2)
    a=pg(71);L1=['We wtorek o zmierzchu do pałacu Zawilskich zajechało sto dwanaście sań. Do środy rana nie wyjechały żadne.','W oknach paliły się świece. Na stołach stała zupa, jeszcze ciepła.']
    L2=['Na śniegu był tylko jeden trop, podobny do końskiego. Prowadził od schodów do stawu i z powrotem.','Zegar na wieży stanął o 23:57. Zegarmistrz z miasta odmówił wejścia na górę. Słyszał stamtąd walca.','Komisarz zakazał wstępu do pałacu. Świece dopaliły się w czwartek. Nikt się nie przyznał, że je zapalił.']
    def f(d,ss):
        r=lambda x0,y0,x1,y1:d.rectangle([x0*ss,y0*ss,x1*ss,y1*ss],fill=230)
        r(52,48,868,51);napis(d,ss,460,62,'KURIER',CZ,92,'ma',240,10);napis(d,ss,460,170,'z miasta i okolicy',KI2,34,'ma');r(52,218,868,221);napis(d,ss,58,226,'Czwartek, 26 lutego 1914',KO2,25);napis(d,ss,862,226,'Cena 4 halerze',KO2,25,'ra');r(52,262,868,264);r(52,268,868,269)
        napis(d,ss,460,288,'Z balu w Głuszy',KO2,86,'ma');napis(d,ss,460,372,'nie wrócił nikt',KO2,86,'ma');napis(d,ss,460,480,'Dwustu gości, orkiestra i służba. Ani jednego śladu.',KI2,33,'ma');r(300,536,620,538)
        for x,T in((58,L1),(478,L2)):
            y=868 if x<100 else 560
            for t in T: y=lam(d,ss,x,y,384,t,KO2,30.5,1.13,235,False,22)+7
        r(459,560,461,1190)
    a=tusz(a,warstwa(W,H,f),'#1d1815',5,.5,.86)
    # rycina: pałac nocą, kreskowany
    yy,xx=np.meshgrid(np.arange(290),np.arange(384),indexing='ij')
    def pal(d,ss):
        P=lambda L:d.polygon([(x*ss,y*ss) for x,y in L],fill=255);P([(22,214),(22,150),(120,150),(120,128),(158,128),(158,70),(150,70),(192,34),(234,70),(226,70),(226,128),(264,128),(264,150),(362,150),(362,214)]);P([(16,152),(28,134),(116,134),(124,152)]);P([(260,152),(268,134),(356,134),(368,152)])
        for x in list(range(36,118,17))+list(range(276,358,17)): d.rectangle([x*ss,162*ss,(x+7)*ss,182*ss],fill=0);d.rectangle([x*ss,190*ss,(x+7)*ss,206*ss],fill=0)
        for x in(134,150,170,190,210,228,244): d.rectangle([(x-3)*ss,150*ss,(x+5)*ss,178*ss],fill=0)
        d.ellipse([180*ss,78*ss,204*ss,102*ss],fill=0);d.rectangle([185*ss,188*ss,199*ss,214*ss],fill=0)
    m=warstwa(384,290,pal);t=np.where(m>.5,.90,.50-.30*np.exp(-(((xx-318)**2+(yy-44)**2)/700.)));t=np.where(yy>214,.12+.12*((yy-214)/76.),t);t=np.where((xx-318)**2+(yy-44)**2<360,0,t);k=.5+.5*np.sin((yy+.35*xx+2*szum(384,290,1.6,3))*2*math.pi/4.2);ry=np.clip((t*1.25-k)*3+.3,0,1);ry[:3]=ry[-3:]=1;ry[:,:3]=ry[:,-3:]=1
    M=np.zeros((H,W));M[560:850,58:442]=ry;a=tusz(a,M,'#1d1815',6,.3,.84);zapisz('gaz_a',a,80)
    b=pg(72);A=[(58,60,390,300,'ZEGARY WIEŻOWE','naprawia i nakręca warsztat pod Złotą Sprężyną. Także nocą. Zegarów zatrzymanych umyślnie nie przyjmuje.'),(472,60,390,214,'KROPLE OD KASZLU','dla dzieci. Pomagają do wiosny. Apteka na rynku.'),(472,300,390,238,'MASKI BALOWE','zwierzęta, księżyce, motyle. Uwaga: masek po północy nie wymieniamy.'),(58,386,390,250,'LEKCJE TAŃCA','walc w trzy wieczory. Kto raz się nauczy, ten nie przestanie.'),(58,664,390,190,'ŚWIECE WOSKOWE','dwieście sztuk na skład, prawie nieużywane.'),(472,564,390,290,'SANIE','sto dwanaście par do odebrania w Głuszy. Konie wróciły same.')]
    def g(d,ss):
        r=lambda x0,y0,x1,y1:d.rectangle([x0*ss,y0*ss,x1*ss,y1*ss],outline=225,width=2*ss)
        for x,y,w,h,t,o in A: r(x,y,x+w,y+h);r(x+6,y+6,x+w-6,y+h-6);napis(d,ss,x+w/2,y+22,t,KO2,34,'ma',240,2);lam(d,ss,x+26,y+76,w-52,o,KO2,28,1.16)
        r(58,886,862,1186);r(66,894,854,1178);d.rectangle([70*ss,898*ss,850*ss,1174*ss],outline=225,width=6*ss);napis(d,ss,460,914,'KTO WIDZIAŁ',KO2,66,'ma',255,6);y=996
        for t in('dziewczynkę, lat 7, w czerwonej kurtce z kapturem?','Wyszła na bal i miała dzwonić.','Rodzic czeka przy bramie. Co roku.'): napis(d,ss,460,y,t,KO2,33,'ma');y+=50
    b=tusz(b,warstwa(W,H,g),'#1d1815',7,.5,.86);b*=1-.05*(1-gf(a,(1.5,1.5,0))[:,::-1]);zapisz('gaz_b',b,80)
PW=dict(C=0,D=1,E=2,F=3,G=4,A=5,B=6)
def takty(t): return [[(lambda n,_,l:(n,float(l or 1)))(*q.partition(':')) for q in b.split()] for b in t.split('|')]
def grawer(d,ss,x0,x1,y0,T,s=11.,wiersz=4,dy=150,pusty=(),h2n='B-'):
    """nuty: klucz, jeden bemol, metrum, takty; zwraca y pod ostatnią linią"""
    li=lambda a,b,w=1.6,c=235:d.line([(a[0]*ss,a[1]*ss),(b[0]*ss,b[1]*ss)],fill=c,width=max(1,int(w*ss)))
    for r in range(0,len(T),wiersz):
        y=y0+dy*(r//wiersz);yb=y+4*s;Y=lambda p:yb-p*s/2
        for l in range(5): li((x0,y+l*s),(x1,y+l*s),1.2,170)
        # klucz wiolinowy z krzywej
        krzywa(d,ss,[(x0+15+a*s,yb-b*s) for a,b in((.05,-1.0),(-.45,-.95),(-.40,-1.45),(.15,-1.60),(.42,-1.1),(.10,2.2),(-.12,4.1),(.12,5.1),(.55,5.25),(.62,4.3),(-.1,3.1),(-1.0,1.9),(-1.0,.55),(.1,-.05),(1.05,.6),(.75,1.75),(-.05,1.75),(-.45,1.15),(-.1,.72))],2.6)
        X=x0+38;krzywa(d,ss,[(X,Y(4)-1.9*s),(X,Y(4)+.45*s),(X+.55*s,Y(4)-.1*s),(X+.35*s,Y(4)-.55*s),(X,Y(4)-.2*s)],1.8);X+=17
        if r==0: q=ft(KO2,int(s*2.9*ss));d.text((X*ss,(y+1.0*s)*ss),'3',font=q,fill=240,anchor='mm');d.text((X*ss,(y+3.0*s)*ss),'4',font=q,fill=240,anchor='mm')
        X=x0+74;w=(x1-X)/wiersz
        for i,b in enumerate(T[r:r+wiersz]):
            a=X+w*i;li((a+w,y),(a+w,yb),1.8);k=r+i;t=0
            if k==len(T)-1: li((a+w-5,y),(a+w-5,yb),1.4);li((a+w,y),(a+w,yb),4.5)
            if k in pusty: continue
            for n,l in b:
                x=a+15+(w-26)*t/3;t+=l;o=int(n[-1]);p=PW[n[0]]+7*(o-4)-2;kr='#' in n
                if n[:2]=='A#': p+=1;kr=False     # b zamiast ais
                yy=Y(p);z=1.18*s/2
                for q_ in range(-2,p-1 if False else -1,1) if p<0 else (): 
                    if q_%2==0 and q_>=p: li((x-s,Y(q_)),(x+s,Y(q_)),1.2,170)
                for q_ in range(10,p+1,2): li((x-s,Y(q_)),(x+s,Y(q_)),1.2,170)
                E=[(x+z*math.cos(g)*math.cos(.4)+.78*s/2*math.sin(g)*math.sin(.4),yy-z*math.cos(g)*math.sin(.4)+.78*s/2*math.sin(g)*math.cos(.4)) for g in np.linspace(0,6.283,18)];d.polygon([(u*ss,v*ss) for u,v in E],fill=245)
                if l>=2: d.ellipse([(x-.34*s)*ss,(yy-.20*s)*ss,(x+.34*s)*ss,(yy+.20*s)*ss],fill=0)
                if l in(3,1.5): d.ellipse([(x+s-1.6)*ss,(yy-2.4)*ss,(x+s+2.4)*ss,(yy+1.6)*ss],fill=245)
                u=1 if p<4 else -1;xs=x+u*z*.92;li((xs,yy),(xs,yy-u*3.3*s),1.6)
                if l<1: krzywa(d,ss,[(xs,yy-u*3.3*s),(xs+.7*s,yy-u*2.4*s),(xs+.55*s,yy-u*1.5*s)],2.4)
                if kr:
                    for e in(-.22,.22): li((x-1.45*s+e*s,yy-.9*s),(x-1.45*s+e*s,yy+.9*s),1.2);li((x-2.0*s,yy+e*s+.14*s),(x-.9*s,yy+e*s-.14*s),2.4)
    return y0+dy*((len(T)-1)//wiersz+1)
def nuty():
    import re;src=open('/home/user/ostatki/tools/music.py').read();A,B,C=[re.search(r'^%s_="(.*?)"'%k,src,re.M).group(1) for k in'ABC'];W,H=880,1160
    a=papier(W,H,'#dccba2',81,.55,(('x',.0),),2);T=takty(A)+takty(B)[:4]
    def f(d,ss): napis(d,ss,440,52,'Walc na koniec zimy',KI2,64,'ma');napis(d,ss,440,132,'Głusza, ostatki 1914',KO2,28,'ma');grawer(d,ss,60,820,232,T,12.,4,172);napis(d,ss,820,1096,'da capo',KI2,30,'ra')
    a=tusz(a,warstwa(W,H,f),'#231b18',3,.3,.92);zapisz('nut_a',a)
    b=papier(W,H,'#d8c69c',82,.6,(('x',1.),),3);K=takty(B)
    def g(d,ss): napis(d,ss,440,52,'Kołysanka Helenki',KI2,64,'ma');grawer(d,ss,60,820,262,K,12.,4,178,(15,))
    b=tusz(b,warstwa(W,H,g),'#231b18',4,.3,.92);b=olowek(b,warstwa(W,H,lambda d,ss:pismo(d,ss,226,204,'ZAWSZE JESZCZE RAZ',30,12,3.6)),'#33323a',5)
    r=np.random.default_rng(4);b=kredka(b,warstwa(W,H,lambda d,ss:(krzywa(d,ss,[(612,768),(604,900)],7,255,True,r,.4),krzywa(d,ss,[(586,850),(604,902),(626,852)],7,255,False,r,.4),napis(d,ss,604,928,'tu się kończy',KI2,58,'ma'),krzywa(d,ss,[(452,1000),(560,992),(660,1004),(764,990)],6,255,True,r,.4))),'#b02a22',6,.95);zapisz('nut_b',b)
def basn():
    W,H=1240,860;a=papier(W,H,'#dccdab',91,.45,(),2);y,x=np.meshgrid(np.linspace(0,1,H),np.linspace(0,1,W),indexing='ij');u=np.abs(x-.5);r=np.random.default_rng(9)
    # po prawej wyrwane kartki: strzępy przy grzbiecie, pod nimi ostatnia, pusta strona
    ed=.572+(.014*gf(szum(H,H,1.4,17)[:,0],7)+.0035*gf(szum(H,H,1.,19)[:,0],1.6))[:,None];m=sst(ed+.004,ed-.002,x)*(x>.5);cz=np.exp(-((x-ed)/.018)**2)*(x>ed);pus=hx('#b9a57c')*(1+.04*szum(W,H,1.4,18))[...,None];pr=(x>.5)&(m<.5);a=np.where(pr[...,None],pus,a);a*=(1-.50*cz)[...,None];br=np.exp(-((x-ed)/.0032)**2)*(x>.5);a=a+(1-a)*(.55*br)[...,None]
    a*=(1-.55*np.exp(-(u/.012)**2)-.26*np.exp(-(u/.05)**2))[...,None]
    def f(d,ss):
        napis(d,ss,330,74,'O zimie, która nie chciała wyjść',KI2,35,'ma');q=ft(CZ,118*ss);d.text((92*ss,128*ss),'Z',font=q,fill=200);yy=lam(d,ss,204,150,364,'amknęli więc drzwi i zasłonili okna, żeby nikt nie zobaczył, która jest pora roku.',KO2,33,1.2);yy=lam(d,ss,92,yy+8,476,'Dzieci tańczyły, starzy tańczyli, a śnieg leżał na schodach i czekał.',KO2,33,1.2,235,True,30)
        yy=lam(d,ss,92,yy+8,476,'Bo dopóki nikt nie otworzył okna, zima siedziała w domu i nikt się nie starzał.',KO2,33,1.2,255,True,30);yy=lam(d,ss,92,yy+8,476,'Aż najmniejsza z dziewczynek zapytała:',KO2,33,1.2,235,True,30);napis(d,ss,330,790,'46',KO2,26,'ma')
    a=tusz(a,warstwa(W,H,f),'#211a17',8,.4,.88);zapisz('bas_a',a)
    # okładka: płótno, złocenia, kreda
    q=.5+.25*np.sin(x*W*math.pi/2.2)*np.sin(y*H*math.pi/2.2);b=hx('#3a1418')*np.ones((H,W,3))*(1+.16*q+.12*szum(W,H,1.5,31))[...,None];z=sst(.2,2.2,szum(W,H,1.8,32)+1.7*sst(.05,.0,np.minimum(np.minimum(x,1-x),np.minimum(y,1-y)*H/W)))+.8*np.exp(-((u-.030)/.004)**2);z=np.clip(z,0,1);b=b*(1-.6*z[...,None])+hx('#8a6a4a')*(.42*z)[...,None];b*=(1-.45*np.exp(-((u-.030)/.0045)**2))[...,None]
    def g(d,ss):
        for e in(0,10): d.rounded_rectangle([(700+e)*ss,(70+e)*ss,(1176-e)*ss,(790-e)*ss],18*ss,outline=235,width=(4 if e==0 else 2)*ss)
        napis(d,ss,938,150,'BAŚNIE'.replace('Ś','S'),CZ,82,'ma',245,6);krzywa(d,ss,[(912,142),(926,126)],6);napis(d,ss,938,262,'na długą zimę',KI2,58,'ma');cx,cy=938,430
        for i in range(6):
            t=i*math.pi/3
            for s_ in(-1,0,1): krzywa(d,ss,[(cx+20*math.cos(t),cy+20*math.sin(t)),(cx+52*math.cos(t+s_*.34),cy+52*math.sin(t+s_*.34)),(cx+76*math.cos(t),cy+76*math.sin(t))],3.4)
        d.ellipse([(cx-9)*ss,(cy-9)*ss,(cx+9)*ss,(cy+9)*ss],fill=255)
    m=warstwa(W,H,g)*np.clip(.72+.34*szum(W,H,.9,33,10),0,1);b=b*(1-m[...,None])+hx('#d9a94e')*(m*(1+.2*szum(W,H,1.4,34)))[...,None]
    b=kredka(b,warstwa(W,H,lambda d,ss:pismo(d,ss,756,700,'A POTEM?',68,21,8.)),'#e9e2d4',9,.92);zapisz('bas_b',b)
def hrabina():
    W,H=780,1080;a=papier(W,H,'#dccba4',101,.55,(('y',.5),),2);r=np.random.default_rng(3)
    def f(d,ss):
        napis(d,ss,700,70,'19 lutego 1914',KI2,40,'ra');y=180
        for t in('Doktor mówi, że Helenka nie doczeka Wielkanocy.','Ambroży zaprosił na ostatki dwustu gości. Mówi, że śmierć nie wejdzie tam, gdzie jest tak głośno.','Zegarmistrz dostał list. Nie chciał mi pokazać, co w nim było.'): y=lam(d,ss,84,y,616,t,KI2,49,1.24,235,False,44,r)+26
    a=tusz(a,warstwa(W,H,f),'#2a2040',4,.5,.86);zapisz('hra_a',a)
    b=papier(W,H,'#d8c69e',102,.6,(('y',.5),),3);b*=1-.07*(1-gf(a,(1.6,1.6,0))[:,::-1]);y,x=np.meshgrid(np.arange(H),np.arange(W),indexing='ij');cx,cy=404,392
    cn=np.zeros((H,W));cn2=np.zeros((H,W,3));k=np.zeros((H,W))   # zasuszony zawilec
    def plat(cx,cy,t,L,w,kol,zyl=7):
        nonlocal cn2,k
        u=((x-cx)*math.cos(t)+(y-cy)*math.sin(t))/L;v=(-(x-cx)*math.sin(t)+(y-cy)*math.cos(t))/w+.10*np.sin(u*5+t);e=np.sin(np.clip(u,0,1)**.72*math.pi)**.8;m=sst(1.0,.90,np.abs(v)/np.maximum(e,1e-3))*(u>0)*(u<1);q=1-.26*np.exp(-(np.abs((v/np.maximum(e,.05)*zyl/2)%1-.5)/.10)**2)*(u<.93);z=sst(.72,1.06,np.maximum(u,np.abs(v)/np.maximum(e,1e-3)))
        c=hx(kol)*(1+.10*szum(W,H,1.4,int(t*50)%97))[...,None]*q[...,None];c=c*(1-.42*z[...,None])+hx('#6a4526')*(.42*z)[...,None];al=m*.90;cn2=cn2*(1-al[...,None])+c*al[...,None];k=1-(1-k)*(1-al)
    ln=warstwa(W,H,lambda d,ss:(krzywa(d,ss,[(cx,cy),(414,520),(396,680),(424,860)],9),krzywa(d,ss,[(405,600),(470,640)],6),krzywa(d,ss,[(405,600),(340,640)],6),krzywa(d,ss,[(405,600),(420,690)],6)));c=hx('#6d6a3a')*(1+.12*szum(W,H,1.3,44))[...,None];cn2=c*ln[...,None];k=ln*.95
    for X,Y,t in((470,640,.5),(470,640,1.1),(470,640,-.1),(340,640,2.6),(340,640,2.0),(340,640,3.2),(420,690,1.2),(420,690,1.9)): plat(X,Y,t,120,24,'#7c7a48',5)
    for i in range(6): plat(cx,cy,i*math.pi/3+.2+.08*math.sin(i*3),158,58,'#dccfae')
    r=np.random.default_rng(6);st=warstwa(W,H,lambda d,ss:[(krzywa(d,ss,[(cx,cy),(cx+R*math.cos(t),cy+R*math.sin(t))],2.4,200),d.ellipse([(cx+R*math.cos(t)-4)*ss,(cy+R*math.sin(t)-4)*ss,(cx+R*math.cos(t)+4)*ss,(cy+R*math.sin(t)+4)*ss],fill=255)) for t in np.linspace(0,6.2,26) for R in(16+18*r.random(),)]);cn2=cn2*(1-st[...,None])+hx('#9a6a24')*st[...,None]
    sh=gf(np.roll(np.roll(k,5,0),4,1),5)*.34;b*=(1-sh)[...,None];b*=1-gf(k,16)[...,None]*.16*(1-hx('#8a6a3a'));b=b*(1-k[...,None])+cn2*np.minimum(1,k[...,None])
    for X,Y,t in((398,560,.12),(408,790,-.15)):   # paski papieru, które go trzymają
        u=(x-X)*math.cos(t)+(y-Y)*math.sin(t);v=-(x-X)*math.sin(t)+(y-Y)*math.cos(t);m=sst(64,62,np.abs(u))*sst(13,11.5,np.abs(v));b=b*(1-.25*gf(m,4))[...,None];b=b*(1-m[...,None])+hx('#e6dabb')*(m*(1+.03*szum(W,H,1.,5)))[...,None]
    b=tusz(b,warstwa(W,H,lambda d,ss:(napis(d,ss,390,930,'Helenka zerwała go w kwietniu.',KI2,46,'ma'),napis(d,ss,390,986,'Chce jeszcze jeden.',KI2,46,'ma'))),'#2a2040',7,.5,.86);zapisz('hra_b',b)
def zegarmistrz():
    W,H=780,1080;a=papier(W,H,'#d6c8a6',111,.6,(('y',.5),),3);r=np.random.default_rng(5);y,x=np.meshgrid(np.linspace(0,1,H),np.linspace(0,1,W),indexing='ij');kr=(np.exp(-(((x*W)%31)/.9)**2)+np.exp(-(((y*H)%31)/.9)**2));a*=1-.10*np.clip(kr,0,1)[...,None]*(1-hx('#5a7a9a'))
    def f(d,ss):
        napis(d,ss,80,74,'24 lutego 1914, 23:57',KI2,42);yy=176
        for t in('Pan Hrabia kazał zatrzymać. Powiedziałem, że zegar to jeszcze nie czas.','Odpowiedział: przekonajmy się.','Przełożyłem klucz do altany, na staw. Tam nikt po niego nie pójdzie, dopóki trzyma lód.'): yy=lam(d,ss,84,yy,616,t,KI2,48,1.24,235,False,40,r)+26
    a=tusz(a,warstwa(W,H,f),'#1c2430',4,.4,.88);zapisz('zeg_a',a)
    b=papier(W,H,'#d2c4a0',112,.65,(('y',.5),),3);b*=1-.10*np.clip(kr,0,1)[...,None]*(1-hx('#5a7a9a'))
    def zeb(d,ss,cx,cy,R,n,w=2.6):
        P=[]
        for i in range(n):
            for q,k in((0,.0),(0,.45),(1,.55),(1,.95)): t=(i+k)*2*math.pi/n;e=R*(1.0 if q else .90);P.append((cx+e*math.cos(t),cy+e*math.sin(t)))
        krzywa(d,ss,P+[P[0]],w,255,False,r,.25);[krzywa(d,ss,[(cx+q*math.cos(t),cy+q*math.sin(t)) for t in np.linspace(0,6.4,40)],w,255,False,r,.25) for q in(R*.72,R*.16)]
        for i in range(5): t=i*2*math.pi/5+.3;krzywa(d,ss,[(cx+R*.16*math.cos(t),cy+R*.16*math.sin(t)),(cx+R*.72*math.cos(t),cy+R*.72*math.sin(t))],w,255,False,r,.25)
    def g(d,ss):
        zeb(d,ss,300,330,190,34);zeb(d,ss,556,452,96,17);zeb(d,ss,476,226,62,12);krzywa(d,ss,[(300,330),(296,700)],3,255,False,r,.3);krzywa(d,ss,[(296+40*math.cos(t),738+40*math.sin(t)) for t in np.linspace(0,6.3,30)],3,255,False,r,.3)
        krzywa(d,ss,[(640,250),(610,214),(540,206)],3,255,True,r,.3);krzywa(d,ss,[(556,194),(538,206),(554,220)],3,255,False,r,.3);napis(d,ss,650,254,'klucz',KI2,44,'ma')
        napis(d,ss,390,852,'Kto zatrzymał, ten nie ruszy.',KI2,50,'ma');napis(d,ss,390,914,'Musi przyjść ktoś, kto chce rana.',KI2,50,'ma')
    b=olowek(b,warstwa(W,H,g),'#26262e',6,.92);zapisz('zeg_b',b)
def ksiega():
    W,H=1240,860;a=papier(W,H,'#dccdab',131,.5,(),3);y,x=np.meshgrid(np.linspace(0,1,H),np.linspace(0,1,W),indexing='ij');u=np.abs(x-.5);a*=(1-.55*np.exp(-(u/.012)**2)-.26*np.exp(-(u/.05)**2))[...,None];r=np.random.default_rng(12)
    def li(d,ss):
        for X0,X1 in((78,566),(674,1166)):
            for i in range(14):
                yy=(236 if X0<100 else 92)+i*(43 if X0<100 else 36)
                if yy<(800 if X0<100 else 560): d.line([X0*ss,yy*ss,X1*ss,yy*ss],fill=120,width=ss)
        for X in(150,430): d.line([X*ss,196*ss,X*ss,790*ss],fill=110,width=ss)
        d.line([78*ss,196*ss,566*ss,196*ss],fill=200,width=2*ss)
    a=tusz(a,warstwa(W,H,li),'#7a4a3a',3,.2,.6)
    a=tusz(a,warstwa(W,H,lambda d,ss:(napis(d,ss,322,58,'Księga gości',KI2,72,'ma'),napis(d,ss,322,142,'Kto jest wpisany, ten zostaje na balu.',KI2,30,'ma'))),'#2a1a14',4,.3,.9)
    R=[('1914','Helena, lat 8','ojciec',KI2,40,'#1a1a2c'),('1916','Stanisław, ułan','żona',CA,41,'#24304e'),('1933','Klementyna','sama',KI2,40,'#22201e'),('1946','Wanda','sama',CA,43,'#1c2c5a'),('1958','Irena, śpiewaczka','publiczność',KI2,36,'#3a1c34'),('1971','Ania, lat 9','mama',CA,43,'#20407a'),('1978','Franciszek','dzieci',CA,42,'#2a2a30'),('1989','Józef','',KI2,38,'#4a4440')]
    for i,(l,n,k,f,s,c) in enumerate(R):
        yy=224+i*66
        def g(d,ss):
            for X,t,z in((88,l,s-4),(164,n,s),(438,k,s-7)):
                X_=X
                for ch in t: d.text((X_*ss,(yy+r.normal(0,1.))*ss),ch,font=ft(f,int(z*ss)),fill=int(225+r.integers(30)));X_+=d.textlength(ch,font=ft(f,int(z*ss)))/ss
        a=tusz(a,warstwa(W,H,g),c,20+i,.35,.92)
    # po prawej dziesiątki nazwisk, coraz drobniej, coraz ciaśniej
    def dr(d,ss):
        for i in range(13):
            for X0 in(684,930):
                X=X0+r.integers(0,14);yy=74+i*36
                for w in range(int(r.integers(2,4))):
                    P=[(X,yy)];l=int(r.integers(5,11))
                    for j in range(l*2): X+=4.4+r.random()*2.2;P.append((X,yy+(-1)**j*(3+r.random()*5)*(2.1 if r.random()<.18 else 1)))
                    krzywa(d,ss,P,2.0,220);X+=16
    a=tusz(a,warstwa(W,H,dr),'#2a2836',40,.3,.78);zapisz('ksi_a',a)
    q=.5+.5*szum(W,H,1.1,51,8);b=hx('#241812')*np.ones((H,W,3))*(1+.22*np.clip(q,-1,2))[...,None];z=np.clip(sst(.2,2.2,szum(W,H,1.8,52)+1.7*sst(.05,.0,np.minimum(np.minimum(x,1-x),np.minimum(y,1-y)*H/W)))+.8*np.exp(-((u-.030)/.004)**2),0,1);b=b*(1-.6*z[...,None])+hx('#6a4c30')*(.42*z)[...,None];b*=(1-.45*np.exp(-((u-.030)/.0045)**2))[...,None]
    def g(d,ss):
        for e,w in((0,5),(12,2),(20,2)): d.rounded_rectangle([(694+e)*ss,(62+e)*ss,(1182-e)*ss,(798-e)*ss],10*ss,outline=235,width=w*ss)
        napis(d,ss,938,300,'KSIĘGA',KO2,96,'ma',245,8);napis(d,ss,938,410,'GOŚCI',KO2,96,'ma',245,8)
        for sx in(-1,1):
            for sy in(-1,1): cx,cy=938+sx*190,430+sy*316;[krzywa(d,ss,[(cx,cy),(cx-sx*30*math.cos(t),cy-sy*30*math.sin(t)),(cx-sx*62*math.cos(t+.25),cy-sy*62*math.sin(t+.25))],3) for t in(.05,.5,1.0,1.45)]
        krzywa(d,ss,[(838,560),(900,548),(938,572),(976,548),(1038,560)],3.4)
    m=warstwa(W,H,g)*np.clip(.72+.34*szum(W,H,.9,53,10),0,1);b=b*(1-m[...,None])+hx('#c99a45')*(m*(1+.2*szum(W,H,1.4,54)))[...,None];zapisz('ksi_b',b)
def wspolne():
    zapisz('papier',papier(768,1024,'#e4d6b4',121,.42,(),1),80);zapisz('stary',papier(768,1024,'#cdb88c',122,.62,(('y',.5),),3),80)
if __name__=='__main__':
    for n in(sys.argv[1:] or ['dekoracja','rysunek','gazeta','nuty','basn','hrabina','zegarmistrz','ksiega','wspolne']): globals()[n]()
