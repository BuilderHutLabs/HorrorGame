# przedmioty ruchome wspólne dla stref: skrzydła drzwi, latarnia, części zegara, kartki
from things import *
from plants import *
import z_nurs   # materiały zabawek i włosów lalek
M('paper1',('trim_n','#cdbf9c',1,1.),('trim','#efe2c2',1,1.),1.,.1,.2,ds=1);M('heartm',('iron_n','#8a8078',1,1,.4),('iron','#b8b0a4',1,.8,.7),1.,.1,.2)
M('volto',('trim','#b9b09c',1,.75),('trim','#f4eee0',1,.55),1.,.08,.12,ds=1)
M('pilb',('trim_n','#a89c86'),('trim','#f2e8d2'),1.,.1,.2);M('okl',('velv0','#3a2420'),('velv0','#7c1e20'),1.2,.06,.1)
# obraz z błaznem: w stanie 1 po ciemku patrzy, a w świetle lampy śpi (tekstury robi tools/blazen.py)
for k_,(n_,t_) in enumerate((('a','a'),('b','a'),('c','c'))): M('blaz%d'%k_,('blaz_'+n_,'#a59f93'),('blaz_'+t_,),1.,.10,.22)
M('kart',('trim_n','#a9a290',1,1.),('trim','#ffffff',1,1.),1.,.0,.0,ds=1)      # kartka: rysunek podkłada gra
M('srebro',('trim_n','#a7acb2',1,.42,.85),('trim','#fff8ec',1,.20,1),1.,.14,.6)
M('klm',('brass_n','#ffe9c0',.8,.75,.8),('brass','#fff0d0',.8,.8,1),.6,.10,.2)      # mosiądz kluczy: jaśniejszy od starych okuć
M('klas',('velv0','#2c2018',1,.6),('velv0','#1d130c',1,.35),1.,.05,.16);M('rekn',('velv0','#3b4250'),('velv0','#3f5a8c'),1.,.05,.10,ds=1);M('rekc',('velv0','#6a3430'),('velv0','#8e2228'),1.,.05,.10,ds=1);M('hakr',('iron_n','#ffffff',1,1,.3),('iron','#ffffff',1,1,.6),1.,.06,.08)
M('dzk',('dzk','#5a574e'),('dzk','#d8d2c2'),1.,.1,.3)
M('wst',('velv0','#6e2a26'),('velv0','#c02a30'),1.2,.05,.12,ds=1)
M('wal',('wal','#8c867a'),('wal',),1.,.05,.1,ds=1);M('podsz',('velv0','#5c5040'),('velv0','#a48c68'),1.6,.04,.1,ds=1);M('blk',('trim_n','#20242e',1,.8),('trim','#1a1e2a',1,.8),1.,.05,.1)
WZ=.003;WX=.4595;WS=.9      # gładka walizka z modelu vintage_suitcase: płaszczyzna podziału, środek, skala
def pol_walizki(g):
    """połowa walizki leżącej na plecach (g=0 dół, 1 wieko), przecięta równo; zawias w z=0, uchwyt w stronę +z; wieko ma zero w zawiasie"""
    d=np.load('/home/user/w/p/vintage_suitcase.npz',allow_pickle=True);T=d['I'][d['M']==0];P=[];N=[];U=[];I=[];s=1 if g else -1
    for t in T:
        V=[np.concatenate([d['P'][i],d['N'][i],d['U'][i]]).astype(float) for i in t];Q=[]
        for a,b in zip(V,V[1:]+V[:1]):
            ea,eb=s*(a[2]-WZ),s*(b[2]-WZ)
            if ea>=0: Q.append(a)
            if ea*eb<0: Q.append(a+(b-a)*ea/(ea-eb))
        if len(Q)<3: continue
        b=len(P);P+=[q[:3] for q in Q];N+=[q[3:6] for q in Q];U+=[q[6:8] for q in Q];I+=[(b,b+k,b+k+1) for k in range(1,len(Q)-1)]
    P=np.array(P);N=np.array(N);k='p_vintage_suitcase_0w'
    if k not in MATS: M(k,('p_vintage_suitcase_0','#8a7f70',1,1.3,0),('p_vintage_suitcase_0','#b8a890',1,1.,0),1.,.16,.3,pr=1)
    h=(WZ+.12405)*WS;L=lambda a:np.stack([-(a[:,0]),a[:,2],a[:,1]],1);Q=L(P-A3(WX,0,-.12405))*WS;Q[:,1]-=h*g;put(k,(Q,L(N),np.array(U),np.array(I)),uvm=1.,bias=.004)
    # wyściółka: dno i cztery ścianki, a wokół rant
    w,z0,z1=.292,.018,.492;y0,y1=(.016,h-.002) if g==0 else ((.10528-WZ)*WS-.014,.002);n=Y if g==0 else -Y
    rect('podsz',(-w,y0,z1),X,-Zz,2*w,z1-z0) if g==0 else rect('podsz',(-w,y0,z0),X,Zz,2*w,z1-z0)
    lo,hi=min(y0,y1),max(y0,y1)
    if g==0: pquad('wal',A3(-.225,.004,.470),A3(.997,.07,0)*.155,A3(-.07,.997,0)*.10,Zz,(3/5,3/4,4/5,1),1,2,3)
    rect('podsz',(-w,lo,z0),X,Y,2*w,hi-lo);rect('podsz',(w,lo,z1),-X,Y,2*w,hi-lo);rect('podsz',(-w,lo,z1),-Zz,Y,z1-z0,hi-lo);rect('podsz',(w,lo,z0),Zz,Y,z1-z0,hi-lo)
def klucz(k):
    """duży klucz: ucho w zerze, trzon w dół; ucho mówi, skąd jest: 0 koło zębate, 1 gwiazda, 2 księżyc, 3 liść"""
    put('klm',tube_mesh([(0,-.026,0),(0,-.160,0)],.0068,10));lathe('klm',0,-.034,0,[(.0068,-.008),(.0125,-.005),(.0125,.002),(.0085,.005),(.0068,.008)],14);lathe('klm',0,-.050,0,[(.0068,-.004),(.0105,-.002),(.0105,.002),(.0068,.004)],14);lathe('klm',0,-.160,0,[(0,-.006),(.0062,-.004),(.0068,0)],12)
    # pióro z wycięciami
    for a_,b_,c_,d_ in((.0,.010,-.156,-.112),(.010,.034,-.156,-.146),(.010,.040,-.140,-.128),(.010,.034,-.122,-.112),(.030,.038,-.154,-.150)): box('klm',(a_+b_)/2,c_,0,b_-a_,d_-c_,.0072,sub=.2)
    if k==0:
        af=__import__('shapely.affinity',fromlist=['scale']);P=[]
        for i in range(10):
            a_=i*2*PI/10+PI/10
            for e_,r_ in((-.235,.0300),(-.150,.0390),(.150,.0390),(.235,.0300)): P.append((r_*math.sin(a_+e_),r_*math.cos(a_+e_)+.004))
        Q=[(.0205*math.sin(t),.0205*math.cos(t)+.004) for t in np.linspace(0,2*PI,33)[:-1]];S_=Polygon(P).difference(Polygon(Q));poly('klm',(0,0,.0042),X,Y,S_);poly('klm',(0,0,-.0042),-X,Y,af.scale(S_,-1,1,origin=(0,0)));put('klm',tube_mesh([(a,b,0) for a,b in P+P[:1]],.0042,6));put('klm',tube_mesh([(a,b,0) for a,b in Q+Q[:1]],.0040,6))
        for i in range(3): a_=i*2*PI/3+PI/3;put('klm',tube_mesh([(0,.004,0),(.021*math.sin(a_),.021*math.cos(a_)+.004,0)],.0032,8))
        put('klm',lathe_mesh([(0,-.0050),(.0062,-.0045),(.0062,.0045),(0,.0050)],14),0,.004,0,rx=PI/2)
    elif k==3:
        # liść bluszczu: trzy ostre klapy, nerwy i łodyżka przechodząca w trzon
        o=[(0,-.026),(.012,-.022),(.030,-.026),(.044,-.010),(.034,.002),(.030,.010),(.032,.022),(.018,.026),(.010,.038),(0,.058)];o=o+[(-a,b_) for a,b_ in o[::-1][1:-1]];S_=Polygon(o).buffer(.0016).buffer(-.0016);Q_=[];ot=[]
        for sg in(-1,1): t_=Polygon([(sg*.0050,-.012),(sg*.026,-.013),(sg*.030,-.006),(sg*.0050,.002)]);u_=Polygon([(sg*.0050,.010),(sg*.0195,.013),(sg*.0125,.022),(sg*.0050,.034)]);Q_+=[t_,u_]
        for t_ in Q_: S_=S_.difference(t_)
        poly('klm',(0,0,.0034),X,Y,S_);poly('klm',(0,0,-.0034),-X,Y,__import__('shapely.affinity',fromlist=['scale']).scale(S_,-1,1,origin=(0,0)))
        put('klm',tube_mesh([(a,b_,0) for a,b_ in o+o[:1]],.0040,6))
        for t_ in Q_: c_=list(t_.exterior.coords);put('klm',tube_mesh([(a,b_,0) for a,b_ in c_],.0028,6))
        put('klm',tube_mesh([(0,-.030,0),(0,.052,0)],.0040,8,.0018))
    elif k==1:
        P=[((.041 if i%2==0 else .0175)*math.sin(i*PI/5),(.041 if i%2==0 else .0175)*math.cos(i*PI/5)+.006) for i in range(10)];Q=[(p[0]*.52,(p[1]-.006)*.52+.006) for p in P];S_=Polygon(P).difference(Polygon(Q))
        poly('klm',(0,0,.0036),X,Y,S_);poly('klm',(0,0,-.0036),-X,Y,__import__('shapely.affinity',fromlist=['scale']).scale(S_,-1,1,origin=(0,0)));put('klm',tube_mesh([(p[0],p[1],0) for p in P+P[:1]],.0042,6));put('klm',tube_mesh([(p[0],p[1],0) for p in Q+Q[:1]],.0032,6))
    else:
        o=[(.036*math.cos(t),.036*math.sin(t)+.008) for t in np.linspace(math.radians(-232),math.radians(52),30)];i_=[(.029*math.cos(t)+.0125,.029*math.sin(t)+.0165) for t in np.linspace(math.radians(40),math.radians(-222),28)];S_=Polygon(o+i_).buffer(0)
        poly('klm',(0,0,.0038),X,Y,S_);poly('klm',(0,0,-.0038),-X,Y,__import__('shapely.affinity',fromlist=['scale']).scale(S_,-1,1,origin=(0,0)));put('klm',tube_mesh([(a,b,0) for a,b in o+i_+o[:1]],.0040,6))
    # wstążka z mosiężną blaszką
    cv=[(.0,.018,.006),(-.012,-.004,.012),(-.020,-.034,.013),(-.022,-.062,.012)];put('wst',tube_mesh(cv,.0030,6));put('wst',tube_mesh([(.0,.018,-.006),(-.014,-.010,-.002),(-.021,-.040,.008),(-.022,-.062,.012)],.0030,6))
    put('klm',lathe_mesh([(0,-.0014),(.0185,-.0014),(.0195,0),(.0185,.0014),(0,.0014)],22),-.022,-.082,.012,rx=PI/2)
def szafaz():
    """szafa zegarowa: stoi pod ścianą (tył w z=0), w drzwiach tarcza zamiast zamka"""
    w,d,h=.68,.36,2.18;box('orzech',0,0,d/2,w+.08,.10,d+.05);box('orzech',0,.10,d/2,w+.03,.06,d+.02);box('gold',0,.16,d/2,w+.035,.012,d+.025)
    for t in(-1,1): box('orzech',t*(w/2-.035),.17,d/2,.07,h-.34,d);lathe('gold',t*(w/2-.035),.20,d+.004,[(.012,0),(.017,.01),(.012,.03),(.011,1.66),(.017,1.68),(.012,1.70)],10)
    box('orzech',0,.17,.012,w-.1,h-.34,.024);box('orzech',0,h-.17,d/2,w,.09,d);box('orzech',0,.17,d/2,w-.1,.025,d-.02)
    box('velvet',0,.195,.030,w-.14,h-.37,.012);[box('velvet',t*(w/2-.078),.195,d/2,.012,h-.37,d-.04) for t in(-1,1)];box('velvet',0,.195,d/2,w-.14,.012,d-.04)
    # zwieńczenie: łuk z półksiężycem i dwiema kulami
    box('orzech',0,h-.08,d/2,w+.09,.045,d+.06);box('gold',0,h-.035,d/2,w+.10,.012,d+.07);af=__import__('shapely.affinity',fromlist=['scale'])
    top=[(-w/2,0),(w/2,0),(w/2,.07)]+[(.30*math.cos(a),.07+.19*math.sin(a)) for a in np.linspace(.12,PI-.12,17)]+[(-w/2,.07)];poly('orzech',(0,h-.023,d-.02),X,Y,top);poly('orzech',(0,h-.023,.02),-X,Y,[(-a,b) for a,b in top[::-1]]);strip('orzech',[(a,h-.023+b,.02) for a,b in top],(0,0,d-.04));put('gold',tube_mesh([(a,h-.023+b,d-.015) for a,b in top[2:-1]],.011,7))
    [lathe('gold',t*(w/2-.01),h+.045,d/2+.10,[(0,0),(.022,.004),(.016,.02),(.040,.05),(.046,.075),(.036,.10),(.012,.115),(.006,.15),(0,.155)],16) for t in(-1,1)];sun((0,h+.115,d-.014),X,Y,Zz,.085)
    # hak na wskazówkę
    put('brass',tube_mesh([(0,h-.215,.03),(0,h-.215,.085),(0,h-.195,.10),(0,h-.175,.095)],.0065,7))
def szafad():
    """drzwi szafy: zawias w x=0, skrzydło w stronę +x, lico w z=0"""
    w,h=.53,1.80;cx,cy=w/2,1.42;R=.198;S_=sbox(0,0,w,h);t=.034
    poly('orzech',(0,0,0),X,Y,S_);poly('orzech',(0,0,-t),-X,Y,sbox(-w,0,0,h));strip('orzech',[(0,0,-t),(w,0,-t),(w,h,-t),(0,h,-t),(0,0,-t)],(0,0,t)) if False else None
    for a,b,c,e in((0,0,.0,h),(w,0,w,h)): box('orzech',a+(.004 if a==0 else -.004),0,-t/2,.010,h,t)
    for yy in(.004,h-.014): box('orzech',w/2,yy,-t/2,w,.010,t)
    # dolna płycina z intarsją, tabliczka i oprawa tarczy
    frame('gold',(0,0,0),X,Y,.055,.07,w-.11,.80,[(q*.55,v*.7) for q,v in FR]);frame('orzech',(0,0,0),X,Y,.10,.115,w-.20,.71,[(q*.8,v*1.1) for q,v in FR]);sun((cx,.47,.004),X,Y,Zz,.10)
    box('klm',cx,.945,.004,.345,.115,.008,sub=.4)
    sweep('gold',(cx,cy,0),X,Y,ellip(0,0,R+.028,R+.028,44),[(-.034,.004),(-.030,.022),(-.012,.034),(.004,.028),(.016,.012),(.020,0)],True);poly('dial',(cx,cy,.006),X,Y,ellip(0,0,R,R,44),uvs=2*R,uvo=(.5,.5),lit='V')
    lathe('klm',w-.040,.70,.0,[(0,.0)],6) if False else put('klm',lathe_mesh([(0,.0),(.012,.002),(.010,.016),(.017,.026),(.014,.036),(0,.040)],14),w-.038,1.02,.0,rx=PI/2)
def lalcialo(cl,hair):
    lathe(cl,0,0,0,[(.125,0),(.13,.015),(.085,.10),(.050,.19),(.046,.215),(.030,.235),(0,.24)],22);lathe('trim',0,.205,0,[(.052,0),(.062,.008),(.040,.028),(.02,.034)],16);lathe('trim',0,.004,0,[(.126,0),(.136,.004),(.131,.016)],22)
    for t in(-1,1):
        put('trim',tube_mesh([(t*.040,.035,.07),(t*.048,.030,.18),(t*.050,.018,.235)],.017,9));put('ink',lathe_mesh([(.021,-.030),(.024,-.01),(.018,.012),(0,.014)],10),t*.050,.022,.262,s=(1,1.6,1),rx=PI/2);put(cl,tube_mesh([(t*.040,.195,.0),(t*.082,.15,.03),(t*.075,.095,.085)],.022,9,.016));put('trim',lathe_mesh([(0,-.014),(.014,0),(0,.014)],8),t*.070,.088,.098)
    h=.232;lathe('porc',0,h-.012,0,[(.022,0),(.019,.022)],12);z_nurs.glowka(hair,(0,h+.075,0));[put('wst',lathe_mesh([(0,-.022),(.018,-.012),(.018,.012),(0,.022)],10),t*.022,h+.162,-.004,rz=PI/2+t*.3,s=(1,1,.5)) for t in(-1,1)]
    # szarfa z imieniem przez pierś
    put('toy',tube_mesh([(-.050,.215,.030),(-.030,.170,.058),(.010,.120,.078),(.052,.080,.080)],.0075,6))
def tablica():
    """tablica na klucze: deska, dziesięć haków, emaliowane tabliczki; dwa jaśniejsze ślady po kluczach, których nie ma"""
    W_,H_=1.16,.74;box('orzech',0,-H_/2,.012,W_,H_,.024,sub=.4);frame('orzech',(-W_/2,-H_/2,.024),X,Y,0,0,W_,H_,[(q*1.1,v*1.2) for q,v in FR]);box('orzech',0,H_/2-.004,.030,W_+.06,.030,.085)
    for i in range(10):
        a,b=i%5,i//5;x=-W_/2+.13+a*.225;y=H_/2-.105-b*.335
        pquad('dzk',(x-.098,y-.031,.0275),X*.196,Y*.062,Zz,(a/5,b/2,(a+1)/5,(b+1)/2),3,2,1)
        put('brass',tube_mesh([(x,y-.060,.022),(x,y-.060,.050),(x,y-.052,.060),(x,y-.043,.057)],.0042,6));lathe('brass',x,y-.060,.026,[(0,0)],6) if False else put('brass',lathe_mesh([(0,.0),(.013,.001),(.011,.004),(0,.005)],12),x,y-.060,.0245,rx=PI/2)
def facemask():
    """biała maska: płat wysokości z wyciętymi oczami, złota obwódka"""
    def ell(x,y): return (x/.086)**2+((y+.008)/(.118 if y<-.008 else .110))**2*(1+.0*x)
    g=lambda x,c,w: math.exp(-((x-c)/w)**2)
    def h(x,y):
        e=min(1.,ell(x,y));z=.078*(1-e)**.5
        z+=.020*g(x,0,.0115)*(1 if y<.012 else g(y,.012,.02))*(1 if y>-.036 else g(y,-.036,.007))*(.45+.55*min(1,max(0,(.03-y)/.06)))
        z-=.010*(g(x,.034,.022)+g(x,-.034,.022))*g(y,.002,.014);z+=.006*(g(x,.033,.026)+g(x,-.033,.026))*g(y,.026,.009)
        z+=.006*(g(x,.046,.02)+g(x,-.046,.02))*g(y,-.034,.02);z+=.0055*g(x,0,.020)*(g(y,-.069,.0055)+.9*g(y,-.081,.0065))-.003*g(x,0,.024)*g(y,-.0748,.0022);z+=.007*g(x,0,.022)*g(y,-.108,.013)
        return z
    # siatka biegunowa (gładki brzeg), a otwory na oczy wycięte dokładnie po elipsie
    nr,ns=28,72;eye=lambda x,y: ((abs(x)-.034)/.0200)**2+((y-.001-.10*(abs(x)-.034))/.0092)**2-1;V=[(0.,-.008)];T=[];I=[];kk={}
    for i in range(1,nr+1):
        r_=math.sin(i/nr*PI/2)
        for j in range(ns): a_=2*PI*j/ns;V.append((.086*r_*math.cos(a_),-.008+(.118 if math.sin(a_)<0 else .110)*r_*math.sin(a_)))
    def vt(x,y):
        q=(round(x,6),round(y,6))
        if q not in kk: kk[q]=len(T);T.append((x,y,h(x,y)))
        return kk[q]
    def ciecie(p,q):
        a_,b_=0.,1.;s_=eye(*p)>0
        for _ in range(18):
            m=(a_+b_)/2
            if (eye(p[0]+(q[0]-p[0])*m,p[1]+(q[1]-p[1])*m)>0)==s_: a_=m
            else: b_=m
        return p[0]+(q[0]-p[0])*a_,p[1]+(q[1]-p[1])*a_
    F_=[(0,1+j,1+(j+1)%ns) for j in range(ns)]
    for i in range(nr-1):
        for j in range(ns): a_,b_,c_,d_=1+i*ns+j,1+(i+1)*ns+j,1+(i+1)*ns+(j+1)%ns,1+i*ns+(j+1)%ns;F_+=[(a_,b_,c_),(a_,c_,d_)]
    for f_ in F_:
        W3=[V[k] for k in f_];Q=[]
        for p,q in zip(W3,W3[1:]+W3[:1]):
            if eye(*p)>0: Q.append(p)
            if (eye(*p)>0)!=(eye(*q)>0): Q.append(ciecie(p,q))
        if len(Q)>2:
            K=[vt(*p) for p in Q];I+=[(K[0],K[k],K[k+1]) for k in range(1,len(K)-1) if len({K[0],K[k],K[k+1]})==3]
    T=np.array(T);I=np.array(I);N=np.zeros_like(T);f=np.cross(T[I[:,1]]-T[I[:,0]],T[I[:,2]]-T[I[:,0]])
    for k in range(3): np.add.at(N,I[:,k],f)
    add('volto',T,nz(N),T[:,:2]*4,I,3)
    put('gold',tube_mesh([(.0865*math.cos(a),-.008+(.119 if math.sin(a)<0 else .111)*math.sin(a),.004) for a in np.linspace(0,2*PI,33)],.0034,5))
    for s in(-1,1): put('gold',tube_mesh([(s*(.034+.0205*math.cos(a)),.001+.0097*math.sin(a)+.10*.0205*math.cos(a),h(.034+.0205*math.cos(a),.001+.0097*math.sin(a))+.001) for a in np.linspace(0,2*PI,17)],.0017,4))
def build():
    z=zone('prop',64,4);box('wood',0,-60,0,.2,.2,.2);lit(0,1.5,0,1.,1.)
    with obj('leafL',0,0,0): leafdoor((0,0,0),X,1.,3.,'wood',3,0,0)
    with obj('leafR',0,0,0): leafdoor((0,0,0),X,1.,3.,'wood',3,0,1)
    with obj('jamb',0,0,0):   # ościeżnica: domyka szparę między ścianami dwóch pokoi
        for sg in(1,-1):
            box('wood',-1.19,0,0,.38,3.03,.13);box('wood',1.19,0,0,.38,3.03,.13);box('wood',0,3.0,0,2.76,.36,.13);break
    # drzwi wejściowe: zawsze pod ręką, widać je i z sieni, i z podjazdu, także gdy druga strona nie jest rysowana
    for s_ in(-1,1):
        with obj('front%s'%('L' if s_<0 else 'R'),0,0,0):
            af=__import__('shapely.affinity',fromlist=['translate','scale']);leafdoor((0 if s_<0 else -1.2,0,0),X,1.2,3.05,'wood',3,0,0 if s_<0 else 1);sh=opshape(dict(u=0,w=2.4,h=4.3,y=0,arch=1)).intersection(sbox(-1.2,3.05,0,4.4) if s_<0 else sbox(0,3.05,1.2,4.4));sh=af.translate(sh,1.2 if s_<0 else -1.2,0);poly('wood',(0,0,.03),X,Y,sh);poly('wood',(0,0,-.03),-X,Y,af.scale(sh,-1,1,origin=(0,0)))
            for k_ in(.55,1.55,2.55): box('iron',(.42 if s_<0 else -.42),k_,.034,.80,.055,.012);box('iron',(.42 if s_<0 else -.42),k_,-.034,.80,.055,.012)
            for z_ in(.036,-.036): put('iron',tube_mesh([((1.06 if s_<0 else -1.06)+.055*math.sin(a),1.22-.055*math.cos(a),z_*1.35) for a in np.linspace(0,2*PI,15)],.009,6))
    with obj('leafc',0,0,0): leafdoor((0,0,0),X,1.,3.,'plank',3,0,0,gold='iron')
    with obj('lan',0,0,0): prop('Lantern_01',0,0,0,0,1.,3,'#b7a98c','#ffffff',only=(0,))
    with obj('note',0,0,0): grid('paper1',(-.105,-.14,0),X,Y,.21,.28,1,1)
    with obj('hand1',0,0,0):
        P=[(-.05,-.22),(.05,-.22),(.035,.0),(.06,.12),(.02,.30),(.05,.62),(.012,.80),(0,1.02),(-.012,.80),(-.05,.62),(-.02,.30),(-.06,.12),(-.035,.0)];poly('gold',(0,0,.012),X,Y,P);poly('gold',(0,0,-.012),-X,Y,[(-a,b) for a,b in P[::-1]]);lathe('gold',0,0,0,[(0,.03),(.07,.025),(.07,-.025),(0,-.03)],14)
    with obj('heart',0,0,0): put('heartm',tube_mesh([(0,.52,0),(0,.05,0)],.026,8));put('heartm',lathe_mesh([(0,-.12),(.07,-.10),(.115,0),(.10,.06),(.03,.13),(0,.14)],18));put('heartm',tube_mesh([(.05*math.cos(a),.56+.05*math.sin(a),0) for a in np.linspace(0,2*PI,14)],.014,6))
    with obj('key',0,0,0):
        put('brass',tube_mesh([(0,-.18,0),(0,.05,0)],.020,8));[put('brass',tube_mesh([(s*(.055+.05*math.cos(a)),.10+.055*math.sin(a),0) for a in np.linspace(0,2*PI,14)],.014,6)) for s in(-1,1)];put('brass',lathe_mesh([(.032,-.20),(.032,-.10),(.02,-.09)],10))
    with obj('pend0',0,0,0): put('brass',tube_mesh([(0,0,0),(0,-.5,0)],.01,5))
    with obj('maska',0,0,0): facemask()
    with obj('pilka',0,0,0):   # dziecięca piłka w pasy, środek w zerze
        pr=[(.115*math.sin(t),-.115*math.cos(t)) for t in np.linspace(0,PI,25)];pr[0]=(0,-.115);pr[-1]=(0,.115)
        for k in range(6): put('velvet' if k%2 else 'pilb',lathe_mesh(pr,9,70,k*PI/3,(k+1)*PI/3))
        for t in(-1,1): put('gold',lathe_mesh([(0,-.004),(.022,-.003),(.022,.003),(0,.004)],10),0,t*.1145,0)
    with obj('ksiazka',0,0,0):   # zamknięta książka leżąca na boku; grzbiet na -x
        for t in(-1,1): box('okl',0,t*.024-.003,0,.20,.006,.28)
        box('okl',-.1,-.027,0,.008,.054,.28);box('paper1',.002,-.021,0,.186,.042,.262)
        for t in(-.07,.07): box('gold',-.105,-.022,t,.003,.044,.012)
    # stolik z tykającym zegarem: przy nim nikt gracza nie dosięgnie; wskazówki osobno, pokazują prawdziwą godzinę
    with obj('zeg',0,0,0):
        lathe('orzech',0,0,0,[(0,.030),(.060,.034),(.050,.060),(.030,.085),(.024,.120),(.030,.150),(.046,.175),(.050,.200),(.040,.225),(.024,.245),(.020,.300),(.021,.420),(.026,.520),(.036,.560),(.038,.585),(.026,.610),(.024,.640),(.044,.672),(.080,.690),(.082,.697)],18)
        for k in range(3):
            a=2*PI*k/3+PI/6;c,q=math.cos(a),math.sin(a);put('orzech',tube_mesh([(c*r_,h_,q*r_) for r_,h_ in((.022,.118),(.060,.110),(.105,.082),(.140,.046),(.168,.020),(.192,.014))],.0165,8,.0105));lathe('gold',c*.196,0,q*.196,[(0,0),(.013,.001),(.0145,.008),(.012,.018),(0,.022)],10)
        lathe('orzech',0,0,0,[(0,.692),(.150,.694),(.186,.700),(.197,.707),(.200,.714),(.197,.721),(.189,.725),(0,.725)],34);lathe('gold',0,0,0,[(.1905,.7255),(.1885,.7275),(.1860,.7268),(.1850,.7255)],34)
        zegarek(-.030,.725,-.020,0,.70,3,'orzech','gold',wsk=False)
        candlestick(.140,.725,.060,.085,3,0.,'brass','candle',.72)
        # kluczyk do nakręcania zostawiony na blacie
        put('brass',tube_mesh([(-.085,.7295,.120),(-.045,.7295,.132)],.0028,6));put('brass',tube_mesh([(-.098+.012*math.cos(a),.7295,.116+.009*math.sin(a)) for a in np.linspace(0,2*PI,12)],.0022,5));put('brass',tube_mesh([(-.047,.7295,.128),(-.045,.7295,.136)],.0042,6))
    for nm_,pt in(('zegg',[(-.0030,-.012),(.0030,-.012),(.0024,.026),(.0070,.033),(0,.052),(-.0070,.033),(-.0024,.026)]),('zegm',[(-.0024,-.016),(.0024,-.016),(.0017,.052),(.0046,.058),(0,.081),(-.0046,.058),(-.0017,.052)])):
        with obj(nm_,0,0,0): poly('ink',(0,0,0),X,Y,pt)
    # kieliszek do rzucania i jego kawałki
    with obj('kiel',0,0,0): lathe('szklo',0,0,0,[(0,.0),(.032,.001),(.033,.003),(.012,.007),(.0045,.014),(.0038,.040),(.0052,.062),(.0045,.078),(.012,.086),(.028,.100),(.0355,.122),(.0365,.146),(.0335,.172),(.0322,.172),(.0350,.146),(.0340,.123),(.027,.103),(.008,.090),(0,.088)],18)
    with obj('odl',0,0,0): poly('szklo',(0,0,0),X,Y,[(-.016,-.010),(.013,-.014),(.020,.004),(.002,.017)]);poly('szklo',(0,0,-.0012),-X,Y,[(-.020,.004),(-.013,-.014),(.016,-.010),(-.002,.017)][::1])
    for k_ in range(4):
        with obj('klucz%d'%k_,0,0,0): klucz(k_)
    with obj('wald',0,0,0): pol_walizki(0)
    with obj('walg',0,0,0): pol_walizki(1)
    with obj('swiec',0,0,0): lathe('candle',0,0,0,[(0,0),(.0125,0),(.0122,.10),(.0108,.128),(.0070,.131),(0,.129)],12,era=3);put('ink',tube_mesh([(0,.128,0),(.001,.137,0),(.003,.142,0)],.0009,4),era=3)
    # figurka gracza do domku dla lalek: drewniany pionek w czapce z dzwonkami, w ręku świeca (płomień dokłada gra); wysokość 1.7
    with obj('figb',0,0,0):
        lathe('wst',0,0,0,[(0,0),(.36,.0),(.37,.05),(.30,.10),(.24,.45),(.17,.85),(.13,1.08),(.10,1.16),(0,1.18)],18);lathe('gold',0,.05,0,[(.372,0),(.380,.02),(.366,.04)],18)
        lathe('trim',0,1.08,0,[(.0,.02),(.12,.04),(.19,.13),(.205,.23),(.17,.36),(.0,.42)],16)
        for a_,m_ in((-.95,'velvg'),(.95,'wst'),(0,'velvet')):
            q_=[(.10*math.sin(a_)*(0 if a_==0 else 1),1.36,-.03),(.19*math.sin(a_),1.54,-.05-.05*(a_==0)),(.40*math.sin(a_),1.62,-.05-.20*(a_==0)),(.56*math.sin(a_),1.50,-.05-.36*(a_==0))];put(m_,tube_mesh(q_,.125,10,.03));put('gold',lathe_mesh([(0,-.05),(.05,0),(0,.05)],10),*q_[-1])
        put('wst',tube_mesh([(-.14,1.0,.02),(-.26,.86,.16),(-.22,.92,.30)],.055,8));put('candle',tube_mesh([(-.22,.86,.33),(-.22,1.16,.33)],.035,8),era=3)
    with obj('precik',0,0,0): put('brass',tube_mesh([(0,0,0),(0,1,0)],.0011,6))
    with obj('tabl',0,0,0): tablica()
    with obj('szz',0,0,0): szafaz()
    with obj('szd',0,0,0): szafad()
    for nm_,pt in(('szg',[(-.0065,-.030),(.0065,-.030),(.0055,.060),(.016,.082),(0,.122),(-.016,.082),(-.0055,.060)]),('szm',[(-.0052,-.040),(.0052,-.040),(.0040,.125),(.0105,.140),(0,.182),(-.0105,.140),(-.0040,.125)])):
        with obj(nm_,0,0,0): poly('ink',(0,0,.0),X,Y,pt);lathe('gold',0,0,0,[(0,0)],6) if False else put('gold',lathe_mesh([(0,.0),(.011,.0),(.010,.004),(0,.005)],12),0,0,0,rx=PI/2)
    with obj('arkusz',0,0,0): pquad('kart',(-.5,-.5,0),X,Y,Zz,(0,0,1,1),3,2,2)
    with obj('klosz',0,0,0):   # srebrna pokrywa na talerz
        pr=[(.150,.0),(.156,.004),(.156,.012),(.149,.016)]+[(.147*math.cos(t),.018+.118*math.sin(t)) for t in np.linspace(.06,1.45,16)]+[(.016,.137),(.012,.146),(.020,.156),(.024,.168),(.018,.180),(.006,.186),(0,.187)];lathe('srebro',0,0,0,pr,36);lathe('gold',0,.030,0,[(.1475,-.003),(.1500,0),(.1470,.003)],36)
    with obj('taca',0,0,0): lathe('srebro',0,0,0,[(0,.004),(.02,.003),(.10,.003),(.112,.006),(.165,.016),(.180,.020),(.184,.023),(.182,.026),(.165,.020),(.112,.010),(0,.0085)],36)
    with obj('lalz',0,0,0):    # lalka Zosia: czerwona sukienka, nóżki wyprostowane, siedzi
        lalcialo('wst','hair1')
    with obj('stolik',0,0,0):  # okrągły stolik z obrusem do pół nogi
        lathe('orzech',0,0,0,[(0,.030),(.075,.034),(.060,.060),(.036,.085),(.028,.130),(.036,.170),(.056,.200),(.060,.235),(.046,.260),(.028,.285),(.024,.360),(.025,.500),(.034,.580),(.044,.610),(.030,.640),(.030,.668),(.090,.690),(.100,.697)],20)
        for k in range(3):
            a=2*PI*k/3+PI/6;c,q=math.cos(a),math.sin(a);put('orzech',tube_mesh([(c*r_,h_,q*r_) for r_,h_ in((.026,.135),(.075,.125),(.130,.092),(.175,.050),(.210,.022),(.240,.015))],.019,8,.012));lathe('gold',c*.244,0,q*.244,[(0,0),(.016,.001),(.018,.009),(.014,.020),(0,.024)],10)
        lathe('orzech',0,0,0,[(0,.692),(.25,.694),(.285,.702),(.290,.712),(.284,.720),(0,.720)],36);n=72;P=[];N_=[];U_v=[];I=[]
        for j,(r_,y_) in enumerate(((0,.7235),(.20,.7235),(.284,.7235),(.294,.716),(.300,.690),(.305,.640),(.310,.585),(.316,.530),(.322,.480))):
            for i in range(n+1): t=i/n*2*PI;k=max(0,j-3)/5;rr=r_+k*(.020*math.sin(11*t)+.010*math.sin(17*t+1.));yy=y_-k*(.018*math.sin(4*t+.6)**2);P.append((rr*math.cos(t),yy,-rr*math.sin(t)));U_v.append((rr*math.cos(t)*1.2+(k*.35*math.cos(t)),rr*math.sin(t)*1.2+(k*.35*math.sin(t))))
        for j in range(8):
            for i in range(n): a=j*(n+1)+i;I+=[(a,a+1,a+n+2),(a,a+n+2,a+n+1)] if j else [(a,a+n+2,a+n+1)]
        P=np.array(P);I=np.array(I);g=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);c_=P[I].mean(1);bad=(g*(c_-np.array([0,.45,0]))).sum(1)<0;I[bad]=I[bad][:,::-1];g[bad]*=-1;N_=np.zeros_like(P)
        for k in range(3): np.add.at(N_,I[:,k],g)
        for j in range(9): N_[j*(n+1)]=N_[j*(n+1)+n]=N_[j*(n+1)]+N_[j*(n+1)+n]
        add('obrus',P,nz(N_),np.array(U_v),I)
    with obj('ksieg',0,0,0):   # wielka księga najmu, leży; grzbiet na -x
        for t in(-1,1): box('okl',0,.036+t*.034-.004,0,.30,.008,.42)
        box('okl',-.150,.0,0,.010,.076,.42);box('paper1',.003,.010,0,.284,.056,.396)
        for t in(-.15,-.05,.05,.15): box('gold',-.156,.0,t,.004,.076,.012)
        for a_ in(-.13,.13):
            for t in(-.19,.19): box('klm',a_,.0665,t,.045,.006,.045,sub=.2)
        box('klm',.150,.022,0,.012,.032,.060,sub=.2);frame('gold',(-.12,.0745,.18),X,-Zz,0,0,.24,.36,[(q*.35,v*.4) for q,v in FR])
    with obj('rygp',0,0,0):    # blacha rygla, przykręcona do drzwi; oś zasuwy na x
        box('iron',0,-.055,.004,.30,.11,.008,sub=.3);[put('iron',lathe_mesh([(0,.0),(.008,.001),(.007,.005),(0,.006)],8),a,b,.008,rx=PI/2) for a in(-.13,.13) for b in(-.04,.04)]
        for a in(-.09,.09): put('iron',tube_mesh([(a,-.026,.008),(a,-.026,.030),(a,-.014,.044),(a,.014,.044),(a,.026,.030),(a,.026,.008)],.0070,6))
    with obj('rygz',0,0,0):    # zasuwa z uchwytem
        put('iron',tube_mesh([(-.24,0,.024),(.17,0,.024)],.0135,10));put('iron',lathe_mesh([(0,0),(.0135,0),(.0135,.006),(0,.008)],10),.17,0,.024,rz=-PI/2);put('klm',tube_mesh([(0,0,.034),(0,-.012,.070),(0,-.030,.082)],.0075,8));put('klm',lathe_mesh([(0,-.018),(.014,-.012),(.018,0),(.014,.012),(0,.018)],14),0,-.040,.084)
    with obj('futeral',0,0,0): # długi, otwarty futerał po wskazówce: w aksamicie został jej kształt
        L_=1.42;box('okl',0,0,0,L_,.045,.26);box('gold',0,.045,0,L_+.004,.006,.264);box('velvb',0,.049,0,L_-.05,.006,.215);P=[(-.05,-.22),(.05,-.22),(.035,.0),(.06,.12),(.02,.30),(.05,.62),(.012,.80),(0,1.02),(-.012,.80),(-.05,.62),(-.02,.30),(-.06,.12),(-.035,.0)];poly('ink',(-.42,.0560,0),-Zz,X,P) if False else poly('ink',(-.42,.0562,0),Zz,X,[(-a,b) for a,b in P][::-1])
        box('okl',0,.045,-.155,L_,.26,.030);frame('gold',(-L_/2,.045,-.139),X,Y,.03,.03,L_-.06,.20,[(q*.4,v*.4) for q,v in FR])
    BW,BH=2.48,1.86
    for k_ in range(3):
        with obj('obraz%d'%k_,0,0,0): pquad('blaz%d'%k_,(-BW/2,-BH/2,.03),X*BW,Y*BH,Zz,(0,0,1,1),3,2,2)
    with obj('obrazr',0,0,0):
        sweep('gold',(0,0,0),X,Y,[(-BW/2,-BH/2),(BW/2,-BH/2),(BW/2,BH/2),(-BW/2,BH/2)],[(-.15,0),(-.15,.05),(-.115,.105),(-.06,.075),(-.03,.09),(0,.085),(.02,.03)],True,3,1.6);sweep('wood',(0,0,0),X,Y,[(-BW/2-.15,-BH/2-.15),(BW/2+.15,-BH/2-.15),(BW/2+.15,BH/2+.15),(-BW/2-.15,BH/2+.15)],[(-.03,0),(-.03,.035),(0,.05),(.01,.04)],True,3,1.6)
        for s_ in(-1,1):
            for t_ in(-1,1): put('gold',lathe_mesh([(0,.125),(.022,.122),(.040,.108),(.052,.085),(.060,.05)][::-1],14),s_*(BW/2+.075),t_*(BH/2+.075),0,rx=PI/2)
    with obj('banka',0,0,0):   # bańka z naftą: stożek z długim dzióbkiem, uchwyt i korek
        lathe('brass',0,0,0,[(0,0),(.072,.001),(.078,.006),(.078,.012),(.074,.016),(.074,.120),(.078,.124),(.078,.131),(.072,.136),(.036,.186),(.024,.200),(.021,.214),(.026,.218),(.026,.224),(.0,.224)],24)
        lathe('wood',0,.224,0,[(.016,0),(.018,.018),(.0,.022)],12);put('brass',tube_mesh([(.058,.135,0),(.098,.185,0),(.128,.232,0),(.150,.244,0)],.0125,8,.0065),0,0,0,0,bias=.006) if False else put('brass',tube_mesh([(.056,.150,0),(.096,.192,0),(.126,.232,0),(.150,.244,0)],.0095,8))
        put('brass',tube_mesh([(-.026,.205,0),(-.070,.212,0),(-.106,.180,0),(-.112,.120,0),(-.096,.060,0),(-.072,.040,0)],.0062,7))
        for y_ in(.045,.095): put('brass',lathe_mesh([(.0735,-.004),(.0775,0),(.0735,.004)],24),0,y_,0)
    with obj('ksznak',0,0,0):  # czysta książka wśród zakurzonych; grzbiet na +x, wystaje z półki
        box('okl',0,0,0,.210,.310,.058);[box('gold',.106,y_,0,.003,.007,.0585) for y_ in(.030,.092,.232,.282)]
        for sg in(-1,1): put('gold',tube_mesh([(.1075,.128,sg*.003),(.1075,.146,sg*.013),(.1075,.170,sg*.021),(.1075,.192,sg*.016),(.1075,.206,sg*.007)],.0032,6,.0010))
        put('gold',lathe_mesh([(0,-.0070),(.0055,-.004),(.0070,0),(.0055,.004),(0,.0070)],10),.1075,.124,0)
    with obj('czern',0,0,0): rect('black',(-.27,0,0),X,Y,.54,1.70,lit='V')   # wejście za zegar
    # dziura w żywopłocie: ciemny otwór z połamanych gałązek i liści, można się w nim schować
    with obj('dziura',0,0,0):
        qd=np.random.default_rng(77);md=28;ad=np.arange(md)/md*2*PI;xd=.35*(1+.20*(qd.random(md)-.5));yd=.60*(1+.16*(qd.random(md)-.5));poly('black',(0,0,0),X,Y,[(float(xd[i]*math.cos(ad[i])),float(.96+yd[i]*math.sin(ad[i]))) for i in range(md)])
        for i in range(84):
            t=qd.random()*2*PI;c,s_=math.cos(t),math.sin(t);r0=1.12+.42*qd.random();r1=.50+.62*qd.random();w=(qd.random()-.5)*.9;c1,s1=math.cos(t+w*.5),math.sin(t+w*.5);put('bark',tube_mesh([(.36*c*r0,.96+.61*s_*r0,-.10),(.36*c1*(r0+r1)*.5,.96+.61*s1*(r0+r1)*.5,.055+.05*qd.random()),(.36*c1*r1,.96+.61*s1*r1,.015+.05*qd.random())],.0062,4,.0022))
        td=qd.random(260)*2*PI;rd=1.02+.42*qd.random(260);Pd=np.stack([.37*np.cos(td)*rd,.96+.62*np.sin(td)*rd,.0+.05*qd.random(260)],1);Nd=np.stack([np.cos(td)*.5,np.sin(td)*.5,np.ones(260)],1);fluff('hedge',Pd,Nd,330,(.05,.13),.55,3,78)
    # czapka błazna: zero w środku głowy, trzy rogi z dzwonkami; w galerii luster nosi ją odbicie
    with obj('czapka',0,0,0):
        pr=[(.128,-.075),(.134,-.055),(.137,-.02),(.134,.03),(.118,.075),(.088,.108),(.045,.128),(0,.134)]
        for k in range(4): put('wst' if k%2 else 'velvg',lathe_mesh(pr,10,70,k*PI/2,(k+1)*PI/2))
        for a_,m_,l_ in((-1.45,'wst',1.),(1.45,'velvg',1.),(PI,'velvet',.92)):
            d_=A3(math.sin(a_),0,math.cos(a_));q_=[A3(0,.045,0)+d_*.055,A3(0,.150,0)+d_*.110*l_,A3(0,.200,0)+d_*.205*l_,A3(0,.165,0)+d_*.300*l_,A3(0,.070,0)+d_*.352*l_];t_=np.linspace(0,1,13);f_=np.array([sum(np.array(q_[i])*c_*u**i*(1-u)**(4-i) for i,c_ in enumerate((1,4,6,4,1))) for u in t_]);put(m_,tube_mesh(f_,.082,12,.018));e_=f_[-1]
            put('klm',lathe_mesh([(.0001,.026),(.015,.022),(.025,.010),(.027,0),(.025,-.010),(.015,-.022),(.0001,-.026)],14),*(e_-Y*.018))
        for i in range(12):   # ząbkowany kołnierz, na każdym zębie dzwoneczek
            a_=i*PI/6;c,q_=math.cos(a_),math.sin(a_);c1,q1=math.cos(a_+PI/12),math.sin(a_+PI/12);c0,q0=math.cos(a_-PI/12),math.sin(a_-PI/12);pquad if False else None
            T_=np.array([(.118*c0,-.205,.118*q0),(.118*c1,-.205,.118*q1),(.232*c,-.262,.232*q_)]);add('wst' if i%2 else 'velvg',T_,np.tile(nz(A3(c*.45,.9,q_*.45)),(3,1)),T_[:,[0,2]],np.array([(0,1,2)]));put('klm',lathe_mesh([(0,.012),(.0085,.008),(.012,0),(.0085,-.008),(0,-.012)],10),.236*c,-.272,.236*q_)
        lathe('velvg',0,0,0,[(.098,-.150),(.112,-.175),(.122,-.208)],24)
    # klapa do lodowni: kamienna rama w ziemi, a skrzydło osobno, zawias na -z
    with obj('klapa',0,0,0):
        for sg in(-1,1): box('stone',sg*.62,-.10,0,.24,.24,1.48,sub=.4);box('stone',0,-.10,sg*.62,1.0,.24,.24,sub=.4)
        rect('black',(-.5,-.02,.5),X,-Zz,1.,1.,lit='V')
        for sg in(-1,1): put('iron',tube_mesh([(sg*.30-.07,.142,-.53),(sg*.30+.07,.142,-.53)],.022,8))
    with obj('klapd',0,0,0):
        for i in range(5): box('plank',-.40+.2*i,0,.505,.192,.045,.99,sub=.5)
        for sg in(-1,1):
            box('iron',sg*.30,.045,.46,.065,.008,.90,sub=.4);put('iron',tube_mesh([(sg*.30-.05,.030,.0),(sg*.30+.05,.030,.0)],.019,8))
            for q_ in(.14,.42,.70): put('iron',lathe_mesh([(.013,0),(.010,.006),(0,.009)],8),sg*.30,.053,q_)
        box('iron',0,.045,.86,.13,.007,.07);put('iron',tube_mesh([(-.026,.052,.86),(-.026,.075,.86),(0,.084,.86),(.026,.075,.86),(.026,.052,.86)],.0075,7));put('iron',tube_mesh([(.062*math.cos(t),.064+.010*math.sin(t),.925+.062*math.sin(t)) for t in np.linspace(0,2*PI,22)],.0085,7))
    # papierowa latarnia na kiju, którą Hrabia niesie ponad żywopłotami
    with obj('latar',0,0,0):
        put('wood',tube_mesh([(0,0,0),(.004,1.3,0),(0,2.72,0)],.017,8,.013));put('iron',tube_mesh([(0,2.70,0),(0,2.86,.02),(0,2.92,.11),(0,2.88,.20),(0,2.82,.215)],.0075,7,.005));put('gold',lathe_mesh([(0,.024),(.020,.012),(.024,0),(.020,-.012),(0,-.024)],10),0,2.735,0)
        lathe('paper',0,2.40,.215,[(.055,0),(.130,.055),(.165,.150),(.165,.235),(.130,.330),(.055,.385)],16,2);lathe('ink',0,2.40,.215,[(.057,-.012),(.060,0),(.052,.012)],14);lathe('ink',0,2.785,.215,[(.057,-.012),(.060,0),(.030,.022),(0,.028)],14);put('ink',tube_mesh([(0,2.81,.215),(0,2.845,.215)],.004,5))
    # filcowe buty na mróz: para, jeden trochę wysunięty; nosek na +z
    with obj('buty',0,0,0):
        for sg,dz_,ry_ in((-1,.0,.07),(1,.035,-.13)):
            ms=[tube_mesh([(0,.055,-.045),(0,.16,-.042),(0,.27,-.052),(0,.335,-.056)],.054,16,.062)];P_,N_,U_,I_=lathe_mesh([(0,.0),(.050,.002),(.056,.018),(.055,.050),(.046,.082),(.026,.100),(0,.106)],22);P_=P_*A3(.92,1,2.35)+A3(0,0,.028);P_[:,1]*=np.where(P_[:,2]>.06,1-.42*np.clip((P_[:,2]-.06)/.10,0,1),1);ms.append((P_,nz(N_/A3(.92,1,2.35)),U_,I_));put('filc',merge(ms),sg*.078,.012,dz_,ry_)
            ps=[(.0545*math.cos(t),.0,.139*math.sin(t)) for t in np.linspace(0,2*PI,30)];put('okl',tube_mesh([(a,.010,c+.028) for a,_,c in ps],.0085,7),sg*.078,0,dz_,ry_);lathe_=lathe_mesh([(.0625,-.012),(.0665,-.004),(.0665,.004),(.0600,.012),(.0525,.008),(.0500,-.03)],18);put('filc',lathe_,sg*.078+math.sin(ry_)*-.056,.347,dz_-.056*math.cos(ry_),ry_)
            put('wst',tube_mesh([(sg*.078+.0600*math.cos(t)-.056*math.sin(ry_),.250+.004*math.sin(3*t),dz_-.049+.0600*math.sin(t)) for t in np.linspace(0,2*PI,26)],.0055,6))
    # ---------- poniedziałek ----------
    # klucz do nakręcania zegara z wieży: motylkowe ucho, długi trzon, na końcu kwadratowe gniazdo; ucho w zerze
    with obj('knak',0,0,0):
        put('klm',tube_mesh([(0,-.018,0),(0,-.215,0)],.0082,12));lathe('klm',0,-.026,0,[(.008,-.010),(.0155,-.006),(.0165,0),(.0155,.006),(.008,.010)],16);lathe('klm',0,-.060,0,[(.008,-.005),(.0125,-.002),(.0125,.002),(.008,.005)],14);lathe('klm',0,-.178,0,[(.008,-.005),(.0125,-.002),(.0125,.002),(.008,.005)],14)
        for sg in(-1,1):
            pe=[(sg*(.034+.031*math.cos(t)*(1.12 if sg*math.cos(t)*sg>0 else .92)),.006+.026*math.sin(t),0) for t in np.linspace(0,2*PI,34)];put('klm',tube_mesh(pe,.0062,9));put('klm',tube_mesh([(0,-.012,0),(sg*.012,-.002,0),(sg*.022,.004,0)],.0066,8))
        put('klm',lathe_mesh([(0,-.0075),(.0105,-.006),(.0125,0),(.0105,.006),(0,.0075)],16),0,.006,0,rx=PI/2)
        for i in range(4):   # tuleja z kwadratowym otworem
            a_=i*PI/2;box('klm',.0085*math.sin(a_),-.232,.0085*math.cos(a_),.0225,.040,.0055,ry=a_,sub=.2)
        put('black',box_mesh(.012,.002,.012,.2),0,-.2495,0)
    # laska koniuszego: w zerze miejsce, na którym wisi (wewnętrzna strona uchwytu)
    with obj('laska',0,0,0):
        q_=[(-.052+.052*math.cos(t),-.038+.052*math.sin(t),0) for t in np.linspace(PI*1.02,0,16)];q_=[(-.106,-.088,0),(-.105,-.062,0)]+q_+[(.0,-.10,0),(.0,-.40,0),(.0,-.88,0)];put('klas',tube_mesh([(a+.052,b,c) for a,b,c in q_],.0118,12,.0100))
        lathe('srebro',.052,-.205,0,[(.0116,-.030),(.0140,-.027),(.0136,0),(.0140,.027),(.0116,.030)],16);lathe('srebro',-.054,-.092,0,[(0,-.010),(.0110,-.008),(.0136,-.002),(.0134,.012),(.0116,.014)],14);lathe('iron',.052,-.900,0,[(0,-.012),(.0080,-.011),(.0112,-.004),(.0112,.026),(.0102,.028)],12)
    # rękawiczki: niebieska większa i mała czerwona z kawałkiem sznurka
    for nm_,L_ in(('rekp',((-.050,.004,.0,.16,'rekn',1.10,1),(.052,-.012,.006,-.22,'rekc',.80,-1))),('rekm',((0,0,0,0,'rekc',.80,-1),))):
        with obj(nm_,0,0,0):
            for x_,y_,z_,r_,m_,s_,sg in L_:
                pr=[(0,-.106),(.015,-.104),(.027,-.094),(.036,-.070),(.0405,-.040),(.0375,-.012),(.0315,.0),(.0345,.004),(.0345,.034),(.0315,.040),(.0285,.034)];th=[(0,-.052),(.008,-.050),(.0145,-.040),(.0155,-.022),(.013,.004),(.008,.012)];ms=[]
                for q_,o_,a_ in((pr,(0,0,0),0.),(th,(sg*-.044,-.018,.004),sg*-.62)):
                    P_,N_,U_,I_=lathe_mesh(q_,18);P_=rot(P_*A3(1,1,.46),0,0,a_)+A3(*o_);N_=nz(rot(N_*A3(1,1,2.2),0,0,a_));ms.append((P_*s_,N_,U_,I_))
                put(m_,merge(ms),x_,y_,z_,rz=r_)
                if m_=='rekc': put('hakr',tube_mesh([(x_-.006,y_+.024*s_,z_+.012),(x_-.016,y_+.075,z_+.018),(x_-.004,y_+.115,z_+.010),(x_+.016,y_+.142,z_+.004)],.0022,5))
    # fotel, w którym siedzi błazen
    with obj('fotel',0,0,0): prop('ArmChair_01',0,0,0,0,1.,3,'#8a8074','#ffffff')
    # haczyk i skobel przy zegarze w pracowni: oś haczyka w zerze, haczyk leży wzdłuż +x
    with obj('hacz',0,0,0): put('iron',tube_mesh([(0,0,.012),(.030,0,.014),(.120,0,.014),(.150,0,.012),(.158,0,.002),(.156,0,-.010)],.0058,8,.0042));put('iron',tube_mesh([(.0115*math.cos(t),.0115*math.sin(t),.012) for t in np.linspace(0,2*PI,14)],.0046,7));put('iron',lathe_mesh([(0,-.004),(.0085,-.002),(.0090,.018),(.0060,.022),(0,.023)],10),0,0,0,rx=PI/2)
    with obj('skob',0,0,0):
        poly('iron',(0,0,.004),X,Y,Polygon([(-.020,-.034),(.020,-.034),(.020,.034),(-.020,.034)]).buffer(.004));put('iron',tube_mesh([(-.011,0,.002),(-.011,0,.018),(-.006,0,.026),(.006,0,.026),(.011,0,.018),(.011,0,.002)],.0040,7));[put('iron',lathe_mesh([(0,.0),(.0050,.0),(.0042,.0030),(0,.0040)],8),0,y_,.004,rx=PI/2) for y_ in(-.026,.026)]
    probes(-1,1,-1,1,(1.,),2.);z.box=[-1,-1,-1,1,1,1];z.cam=[0,0,0];return z
if __name__=='__main__': build();finish(.3)
