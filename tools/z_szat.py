# szatnia pod sienią: niskie sklepienia, osiem rzędów wieszaków, lada, z końca sali rura do wołania o okrycie
from things import *
from z_nurs import tube
FS=-1.87;X0,X1,Z0,Z1=-9.2,9.2,-4.35,8.6;SP=FS+1.52;RI=1.38
RZ_=[-2.91,-1.47,-.03,1.41,2.84,4.28,5.72,7.16];XA,XB=-7.75,4.15   # rzędy i ich końce
HAK=FS+1.68                                                       # wysokość haków; nad nimi półka na kapelusze
def W_(n,a,b): M(n,('okrycia',a),('okrycia',b),1.,.05,.09,ds=1,ru=1)
W_('okr_c','#57524c','#303138');W_('okr_b','#5b4c3c','#6b4c32');W_('okr_g','#4c5046','#2a322a');W_('okr_r','#5a4442','#4c2a28');W_('okr_s','#6a655c','#77726a');W_('okr_m','#6a3430','#4a1216')
M('cegla',('brick','#7d7770'),('brick','#b98d74'),2.2,.13,.17);M('deb',('wood_n','#8d857c'),('wood','#6a4c3e'),1.6,.08,.10);M('debp',('panel_n','#8d857c'),('panel','#6f5042'),2.0,.08,.10)
M('num',('numerki','#8d8672',1,1.5,.35),('numerki','#ffffff',1,1.,.75),1.,.35,.45,ds=1,ru=1);M('numl',('numerki','#8d8672',1,1.5,.35),('numerki','#ffffff',1,1.,.75),1.,.35,.45,ds=1);M('numk',('numerki','#8d8672'),('numerki','#ffffff'),1.,.35,.45,ds=1,ru=1);M('hakr',('iron_n','#ffffff',1,1,.3),('iron','#ffffff',1,1,.6),1.,.06,.08,ru=1);M('futro',('okrycia','#6b6254'),('okrycia','#8f7c60'),1.,.12,.3,ds=1,ru=1);M('but',('velv0','#2a2622'),('trim','#17120f',1,.32),1.,.04,.05);M('filcz',('velv0','#35312c'),('velv0','#15151a'),1.,.04,.05,ds=1)
OKR=[]   # środki okryć: do kołysania w grze
SZ_=('okr_c','okr_b','okr_g','okr_r','okr_s')
def plaszcz(x,z,ry,m,typ,L=1.12,seed=0,era=2,rag=0.,w=1.,haki=True,y=None,i=None,nr=0):
    """okrycie na haku: dwie połówki (przód i tył z atlasu), rękawy, kołnierz. rag 0..1: ile zjadły mole i czas"""
    q=np.random.default_rng(seed*7+3);y=HAK if y is None else y;k=q.integers(0,99)
    T=np.array([0,.03,.075,.15,.28,.46,.68,.86,1.]);sag=1-.16*rag
    A=np.interp(T,[0,.03,.075,.15,.28,.46,.68,1.],np.array([.070,.150,.205,.222,.215,.205,.225,.262 if typ!=2 else .34]))*w*sag;B=np.interp(T,[0,.03,.075,.15,.28,.46,.68,1.],np.array([.062,.066,.072,.105,.118,.110,.125,.150 if typ!=2 else .205]))*w*(1-.35*rag)
    if typ==2: A=np.interp(T,[0,.03,.075,.15,.28,.46,.68,1.],np.array([.070,.140,.215,.250,.275,.285,.31,.36]))*w*sag
    ph=q.uniform(0,6.28,4);nf={0:5,1:4,2:9,3:7}[typ];am=.045+.05*(typ in(2,3))+.09*rag;bok=q.uniform(-.05,.05)+rag*q.uniform(-.09,.09)
    cel=lambda s,t_,b_: ((typ+.02+.96*s)/4,-((t_*470 if b_==0 else 470+t_*400)*.985+3)/1024)
    ms=[]
    for b_,n in((0,12),(1,9)):
        P=[];UV=[]
        cut=1-(rag*.62*np.abs(np.sin(np.linspace(0,1,n+1)*q.uniform(5,11)+ph[1]))*q.uniform(.5,1.,n+1)+rag*.12*q.random(n+1)) if rag else np.ones(n+1)
        for j,t in enumerate(T):
            for i_ in range(n+1):
                s=i_/n;a=PI*(1-s) if b_==0 else -PI*s;c_,s_=math.cos(a),math.sin(a);e=.86;tt=t if t<.35 else .35+(t-.35)*(cut[i_]-.35)/.65 if cut[i_]>.4 else min(t,.35+.05*(t-.35))
                f=1+am*sst_(.12,1.,tt)*(math.sin(a*nf+ph[0]+tt*1.2)+.45*math.sin(a*(nf*2+1)+ph[2]-tt*2))
                P.append((A[j]*np.sign(c_)*abs(c_)**e*f+bok*tt*tt,-L*tt-.02-.035*abs(c_)*(t>.02)*(.5+t*0)*1.6*min(1,t/.075),(B[j]*np.sign(s_)*abs(s_)**e)*f*(1+(.10 if b_==0 and .1<t<.6 else 0))));UV.append(cel(1-s if b_ else s,tt,b_))
        P=np.array(P);n1=n+1;R=P.reshape(len(T),n1,3);N=nz(np.cross(np.gradient(R,axis=0),np.gradient(R,axis=1))).reshape(-1,3)
        if np.sum(N*A3(1,0,1)*P*A3(1,0,1))<0: N=-N
        I=[]
        for j in range(len(T)-1):
            for i_ in range(n):
                if rag and T[j]>.10 and q.random()<rag*.20: continue
                a=j*n1+i_;I+=[[a,a+n1,a+n1+1],[a,a+n1+1,a+1]]
        I=np.array(I);g=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);bad=np.sum(g*N[I[:,0]],1)<0;I[bad]=I[bad][:,::-1];ms.append((P,N,np.array(UV),I))
    if typ!=2:
        for s in(-1,1):
            if rag>.55 and q.random()<.4: continue
            l=(.63 if rag<.3 else q.uniform(.25,.6))*w;f=q.uniform(-.02,.05);Pt=[(s*.150*w,-.096,0),(s*.205*w,-.125,.002),(s*.243*w,-.205,.006),(s*.266*w,-.16-.40*l,.020+f*.5),(s*.264*w,-.16-.78*l,.045+f),(s*.250*w,-.16-l,.068+f)];m_=tube_mesh(Pt,.072*w,8,.055*w);P,N,U_v,I=m_;P=P*A3(1,1,.86);C_=np.repeat(np.array(Pt)*A3(1,1,.86),9,0);kr=np.repeat([.42,.80,1.,1.,1.,1.],9)[:,None];P=C_+(P-C_)*kr   # rękaw wychodzi spod ramienia i dopiero niżej ma pełną grubość
            c=(P[:,1].max()-P[:,1])/max(1e-6,P[:,1].max()-P[:,1].min());ar=np.tile(np.arange(9)/8,len(Pt));ms.append((P,N,np.stack([(typ+.03+.94*c)/4,-(872+148*ar)/1024],1),I))
    # kołnierz: gruby wałek wokół haka, w środku ciemno
    kc=(typ+.12)/4;F=lathe_mesh([(.074,-.085),(.098,-.052),(.092,-.012),(.070,.008),(.052,-.010),(.050,-.06)],12);P,N,U_v,I=F;ms.append((P*A3(1.,1,.86),N,np.stack([np.full(len(P),kc)+.10*(np.arange(len(P))%7)/28,np.full(len(P),-.90)-.04*(np.arange(len(P))%5)/5],1),I)) if rag<.7 else None
    cur().tag=i;X_=merge(ms);c=(x,y-.055,z);put(m,X_,*c,ry=ry,s=w,era=era,uvm=1.,bias=.02)
    # hak wieszaka na drążku i ramiona, które widać w kołnierzu
    if haki: put('hakr',tube_mesh([(0,-.085,0),(0,-.02,0),(.012,.018,0),(.0,.040,0),(-.020,.028,0),(-.022,.012,0)],.0045,4),x,y,z,ry=ry,era=era)
    if nr:   # krążek z numerem (1..24) albo karteczka z rocznikiem (1915..): wisi na sznurku przed kołnierzem
        k=nr-1 if nr<100 else 24+nr-1915;u,v=(k%8)/8,(k//8)/8;r_=.041 if nr<100 else .036;a_=q.uniform(-.16,.16);Yd=-.215 if nr<100 else -.20;zf=.155 if typ!=2 else .165
        if nr<100: n_=16;P=[(0,0,.0)]+[(r_*math.sin(t*2*PI/n_),r_*math.cos(t*2*PI/n_),0) for t in range(n_)];I=[(0,(t+1)%n_+1,t+1) for t in range(n_)]
        else: P=[(-r_,-r_*1.25,0),(r_,-r_*1.25,0),(r_,r_*1.25,0),(-r_,r_*1.25,0)];I=[(0,1,2),(0,2,3)]
        P=np.array(P,float);UV=np.stack([u+(P[:,0]/r_*.485+.5)/8,-(v+(.5-P[:,1]/(r_ if nr<100 else r_*1.25)*.485)/8)],1);P=rot(P,-.10,0,a_)+A3(q.uniform(-.02,.02),Yd,zf);N=np.repeat(rot(np.array([[0,0,1.]]),-.10,0,a_),len(P),0)
        put('num' if nr<100 else 'numk',(P*w,N,UV,np.array(I)),x,y,z,ry=ry,era=era,uvm=1.,occ=0,bias=.03);put('hakr',tube_mesh([(P[:,0].mean()*w,(Yd+r_*.8)*w,zf*w-.002),(.012*w,-.10*w,.088*w),(0,-.045*w,.01)],.0016,3),x,y,z,ry=ry,era=era)
    cur().tag=None
def rekawiczka(x,y,z,ry,m,w,i,era):
    """mała rękawiczka na sznurku przewleczonym przez rękawy; z drugiego rękawa zwisa tylko urwany koniec"""
    X_=[];ex,ey,ez=.250,-.80,.085;at=lambda P:P*A3(1,1,1)
    for pr,o,r_,k in(([(0,0),(.026,.006),(.037,.032),(.040,.070),(.035,.098),(.029,.106),(.032,.128),(.027,.132)],(ex,ey-.215,ez),0,1.),([(0,0),(.012,.004),(.016,.022),(.013,.046),(0,.050)],(ex-.040,ey-.150,ez+.004),-.62,1.)):
        P,N,U_v,I=lathe_mesh(pr,12);q=P*A3(1,1,.50);q=rot(q,0,0,r_)+A3(*o);X_.append((q,nz(rot(N*A3(1,1,2.),0,0,r_)),np.stack([np.full(len(P),.04)+.02*(np.arange(len(P))%5),np.full(len(P),-.30)-.02*(np.arange(len(P))%7)],1),I))
    cur().tag=i;put(m,merge(X_),x,y-.055,z,ry=ry,s=w,era=era,uvm=1.,bias=.02,occ=0)
    put('hakr',tube_mesh([(ex-.01,-.70,.06),(ex+.004,-.79,.075),(ex,ey-.090,ez)],.0042,4),x,y-.055,z,ry=ry,s=w,era=era);put('hakr',tube_mesh([(-ex+.01,-.70,.06),(-ex-.004,-.79,.078),(-ex+.012,-.86,.088)],.0042,4),x,y-.055,z,ry=ry,s=w,era=era);cur().tag=None
def sst_(a,b,x): t=min(1.,max(0.,(x-a)/(b-a)));return t*t*(3-2*t)
def kapelusz(x,y,z,k,era=3,s=1.):
    """cylinder, melonik albo damski z szerokim rondem"""
    if k==0: lathe('filcz',x,y,z,[(0,.150),(.078,.150),(.083,.146),(.080,.07),(.084,.012),(.118,.006),(.140,.016),(.141,.010),(.116,-.002),(.08,-.002)],16,era,s=(s,s,s*1.12));lathe('soot',x,y,z,[(.0855,.012),(.0850,.040),(.082,.042)],16,era,s=(s,s,s*1.12))
    elif k==1: lathe('filcz',x,y,z,[(0,.118),(.035,.115),(.062,.098),(.079,.066),(.084,.03),(.084,.010),(.108,.004),(.126,.014),(.127,.008),(.106,-.003),(.08,-.003)],16,era,s=(s,s,s*1.14))
    else: lathe('okr_s' if False else 'filc',x,y,z,[(0,.088),(.05,.085),(.080,.068),(.088,.02),(.096,.008),(.160,.0),(.215,.012),(.216,.006),(.16,-.006),(.09,-.004)],18,era,s=(s,s,s));lathe('velvet',x,y,z,[(.0905,.012),(.0895,.036),(.086,.038)],18,era)
def buty(x,z,ry,seed,era=3):
    """para kaloszy pod okryciem"""
    q=np.random.default_rng(seed)
    for s in(-1,1):
        a=ry+s*q.uniform(.02,.16);dx=s*q.uniform(.062,.085);ms=[move(lathe_mesh([(0,0),(.044,.002),(.047,.018),(.043,.05),(.030,.066),(0,.074)],9),0,0,.045,s=(.92,1.,2.25))]
        ms.append(move(lathe_mesh([(.040,.03),(.043,.09),(.047,.155+q.uniform(-.01,.07)),(.040,.150),(.0,.07)],9),0,0,-.035,s=(.95,1,1.15)));m=merge(ms);c=math.cos(ry);t=math.sin(ry);put('but',m,x+dx*c,FS+.004,z-dx*t,ry=a,era=era)
def stojak(z,i):
    """rząd: słupki, belka z hakami po obu stronach, półka na kapelusze"""
    n=5;xs=np.linspace(XA,XB,n)
    for x in xs: box('deb',x,FS,z,.085,HAK-FS+.30,.085,sub=1.);box('deb',x,FS,z,.13,.06,.56,sub=1.);csolid(x,z,.075,FS,FS+2.)
    L=XB-XA;c=(XA+XB)/2;box('deb',c,HAK+.055,z,L,.075,.035,sub=1.1)
    for s in(-1,1):
        put('iron',tube_mesh([(XA-.05,HAK+.028,z+s*.085),(c,HAK+.024,z+s*.085),(XB+.05,HAK+.028,z+s*.085)],.011,6))
        for x in xs: box('iron',x,HAK+.03,z+s*.045,.018,.022,.10,sub=1.)
    for dz in(-.13,-.045,.045,.13): box('deb',c,HAK+.145,z+dz,L+.06,.018,.055,sub=1.6)
    for x in xs: box('deb',x,HAK+.10,z,.05,.045,.34,sub=1.)
    # pasek na numery pod belką jest mosiężny; same numery rysuje gra
def build():
    z=zone('szat',1536,24);z.keyN=.55;z.keyT=.60;z.capN=20;q=np.random.default_rng(12);B4=[X0+(X1-X0)*i/4 for i in range(5)];B3=[Z0+(Z1-Z0)*i/3 for i in range(4)]
    Wn=[win(c,1.25,.66,FS+2.02-FS,arch=.30,d=.55,nx=4,ny=1,broken=.35) for c in(-6.9,-2.3,2.3,6.9)]
    dr=dict(n=[op(8.7,1.1,2.12,d=.02,nocas=1)],s=Wn)
    # ściany: boazeria do metra dwudziestu, wyżej tynk
    room(X0,X1,Z0,Z1,FS,SP+RI-FS+.05,dr,'cegla',low='debp',hd=1.2,fl='flag',ceil='cegla',corn=None,cornice=False,base='deb',gold_='deb',kind='stone',ceil_=False,panels=False,gl=True,win_cas='stone',sh=False)
    shell(X0,X1,Z0,Z1,FS,SP+RI,dr,.62)
    for i in range(4):
        for j in range(3): groin('cegla',B4[i],B4[i+1],B3[j],B3[j+1],SP,RI,5,14,rib='stone',r=.055)
    # wsporniki pod żebrami przy ścianach i w narożnikach
    ws=lambda x,c,s=1.:[box('stone',x,SP-.06,c,.34*s,.12,.34*s,sub=1.),box('stone',x,SP-.17,c,.22*s,.12,.22*s,sub=1.),box('stone',x,SP-.26,c,.11*s,.10,.11*s,sub=1.)]
    for i in range(5):
        for j in range(4):
            if i in(0,4) or j in(0,3): ws(B4[i],B3[j])
    # filary
    for i in range(1,4):
        for j in range(1,3):
            x,c=B4[i],B3[j];box('stone',x,FS,c,.62,.22,.62,sub=.7);box('cegla',x,FS+.22,c,.50,SP-FS-.36,.50,sub=.6);box('stone',x,SP-.15,c,.64,.17,.64,sub=.7);solid(x-.27,x+.27,c-.27,c+.27,FS,SP+1.)
            for s in(-1,1): sconce((x,FS+1.52,c+s*.25),Zz*s,arms=1,I=.62,m='brass',s=.85)
    for c in(-6.9,-2.3,2.3): sconce((c,FS+1.62,Z0),Zz,arms=1,I=.55,m='brass',s=.85)
    for c in(-1.2,6.0): sconce((X0,FS+1.62,c),X,arms=1,I=.55,m='brass',s=.85);sconce((X1,FS+1.62,c),-X,arms=2,I=.6,m='brass',s=.9)
    # osobne miejsca: okrycia, w których coś jest. [x, rząd, strona, krój, materiał, długość]
    OS=[(-3.05,3,-1,3,'okr_g',1.06),(-6.35,6,1,2,'okr_c',1.16),(2.75,0,1,2,'okr_r',1.18),(-5.60,1,-1,0,'okr_s',1.18),(1.95,4,1,0,'okr_c',1.20),(-1.15,5,-1,1,'okr_s',1.10),(-6.60,2,1,3,'okr_b',1.04),(3.35,7,-1,1,'okr_b',1.14)]
    NR=(7,12,3,9,15,5,11,19);rok=lambda r,k:1915+int(np.clip((r*18+k)*19//118,0,18))
    def dod(x,zz,s): OKR.append((round(x,3),round(zz+s*.085,3)));return len(OKR)-1
    for i,(x,r,s,typ,m,L) in enumerate(OS):
        zz=RZ_[r];dod(x,zz,s);ry=0 if s>0 else PI
        for e,rg in((2,0.),(1,.16)): plaszcz(x,zz+s*.085,ry,m,typ,L,seed=300+i,era=e,rag=rg,w=1.0,i=len(OKR)-1,nr=NR[i])
        mark('ok%d'%i,x,HAK,zz+s*.085,ry)
    wolne=lambda x,r: all(o[1]!=r or abs(o[0]-x)>.60 for o in OS) and all(abs(x-u)>.30 for u in np.linspace(XA,XB,5)) and not(r in(2,5) and any(abs(x-u)<.62 for u in(B4[1],B4[2],B4[3])))
    for r,zz in enumerate(RZ_):
        stojak(zz,r)
        if r==7: continue
        x=XA+.34;k=0
        while x<XB-.2:
            if wolne(x,r) and not(1<=r<=6 and abs(x+2.35)<.52 and r!=5):
                s=1 if (k+r)%2 else -1;s=s if q.random()<.85 else -s;zc=zz+s*.085;sd=1000*r+k;j=dod(x,zc-s*.085,s);ry=(0 if s>0 else PI)+q.uniform(-.13,.13);typ=int(q.choice([0,0,1,2,2,3]));m={0:'okr_c',1:'okr_s',2:('okr_r','okr_c','okr_g')[k%3],3:'okr_g'}[typ]
                if q.random()<.09: m='futro';typ=2
                L=q.uniform(1.0,1.24)*(1. if typ!=3 else .9)
                kart=rok(r,k) if q.random()<.62 else 0;plaszcz(x,zc,ry,m,typ,L,seed=sd,era=2,i=j,nr=kart)
                if q.random()<.70: plaszcz(x,zc,ry,m,typ,L*q.uniform(.86,1.03),seed=sd+5,era=1,rag=float(np.clip(q.beta(2,2.2)*1.1,.12,.95)),i=j,nr=kart if q.random()<.6 else 0)
                if q.random()<.62: buty(x+q.uniform(-.05,.05),zz+s*q.uniform(.10,.20),ry,sd)
                if q.random()<.52: kapelusz(x+q.uniform(-.06,.06),HAK+.158,zz+s*.05,int(q.choice([0,0,1,2])),era=3 if q.random()<.6 else 2)
            x+=q.uniform(.40,.50);k+=1
    # ostatni rząd: osiemnaście razy ten sam płaszcz, od strzępu po prawie nowy
    r=7;zz=RZ_[7];xs=[3.35-.62*i for i in range(18)]
    for i,x in enumerate(xs[1:],1):
        j=dod(x,zz,-1);wiek=i/17.;plaszcz(x,zz-.085,PI+.03*math.sin(i*2.3),'okr_b',1,1.14,seed=700,era=2,i=j,nr=19);plaszcz(x,zz-.085,PI+.05*math.sin(i*1.7),'okr_b',1,1.14-.05*wiek,seed=720+i,era=1,rag=.10+.80*wiek,i=j,nr=19)
    for i,x in enumerate(xs): mark('dz%d'%i,x,HAK,zz-.085,PI)
    # dziecięcy płaszczyk na niskim haku przy zachodniej ścianie, w świetle księżyca
    j=dod(X0+.12,6.65,0);OKR[j]=(round(X0+.13,3),6.65)
    for e,rg in((2,0.),(1,.05)): plaszcz(X0+.13,6.65,PI/2,'okr_m',2,.86,seed=901,era=e,rag=rg,w=.60,y=FS+1.02,i=j)
    box('deb',X0+.02,FS+.98,6.65,.035,.11,.46);mark('maly',X0+.13,FS+1.02,6.65,PI/2)
    for e in(1,2): rekawiczka(X0+.13,FS+1.02,6.65,PI/2,'okr_m',.60,j,e)
    # lada z klapą, na niej kandelabry; za nią przejście między rzędami
    lx=5.95;za,zb=-2.35,5.6;box('debp',lx,FS,(za+zb)/2,.50,1.00,zb-za,sub=.9);box('deb',lx,FS+1.00,(za+zb)/2,.68,.055,zb-za+.12,sub=.9);box('brass',lx+.33,FS+.12,(za+zb)/2,.03,.035,zb-za-.2,sub=1.4);solid(lx-.27,lx+.30,za,zb,FS,FS+1.06)
    for c in(za+.02,zb-.02): box('deb',lx,FS,c,.56,1.0,.08)
    candelabra(lx,FS+1.055,4.7,.42,3,.12,I=.8);candelabra(lx,FS+1.055,-1.75,.42,3,.12,I=.8);mark('lada',lx,FS+1.055,1.1);mark('ksiega',lx,FS+1.055,.15,PI/2)
    # dzwonek szatniarza i misa z numerkami, których nikt nie odebrał
    lathe('brass',lx+.10,FS+1.055,1.95,[(0,0),(.052,0),(.052,.012),(.046,.016),(.050,.022),(.047,.045),(.030,.062),(.008,.068),(.008,.082),(.013,.088),(0,.094)],18);mark('dzwonek',lx+.10,FS+1.10,1.95)
    lathe('brass',lx-.06,FS+1.055,2.55,[(0,.006),(.10,.008),(.150,.030),(.165,.048),(.158,.050),(.140,.028),(.10,.016),(0,.014)],24)
    for i in range(15):
        a=q.uniform(0,6.28);r_=.11*math.sqrt(q.random());P=np.array([(0,0,0)]+[(.022*math.cos(t*PI/5),0,-.022*math.sin(t*PI/5)) for t in range(10)]);k=int(q.integers(0,24));u,v=(k%8)/8,(k//8)/8
        UV=np.stack([u+(P[:,0]/.022*.485+.5)/8,-(v+(.5+P[:,2]/.022*.485)/8)],1);put('numl',(P,np.repeat(Y[None],11,0),UV,np.array([(0,t+1,(t+1)%10+1) for t in range(10)])),lx-.06+r_*math.cos(a),FS+1.072+.004*i,2.55+r_*math.sin(a),ry=q.uniform(0,6),rx=q.uniform(-.2,.2),rz=q.uniform(-.2,.2),uvm=1.,occ=0,bias=.03)
    # strona dla gości: ława, stojak na laski, lustro
    box('deb',8.72,FS+.42,3.4,.44,.05,2.0,sub=.8);[box('deb',8.72,FS,c,.36,.42,.06) for c in(2.6,3.4,4.2)];solid(8.45,9.0,2.35,4.45,FS,FS+.6)
    lathe('brass',8.75,FS,5.35,[(.17,0),(.18,.02),(.165,.05),(.150,.30),(.165,.55),(.175,.58),(.160,.58),(.140,.30),(.150,.06),(0,.05)],16);csolid(8.75,5.35,.2,FS,FS+.8)
    for i in range(5):
        a=i*1.31;hx,hz=.09*math.cos(a),.09*math.sin(a);Pt=[(8.75+hx*.6,FS+.06,5.35+hz*.6),(8.75+hx*1.5,FS+.80,5.35+hz*1.5),(8.75+hx*1.55,FS+.90,5.35+hz*1.55),(8.75+hx*1.2,FS+.945,5.35+hz*1.2),(8.75+hx*.7,FS+.92,5.35+hz*.7)];put(('wood','soot','bark')[i%3],tube_mesh(Pt,.011,6))
    mirror('e',(X0,X1,Z0,Z1),.6,FS+.55,1.15,1.75,arch_=1)
    # rura do rozmów, taka sama jak w pracowni
    tube('w',(X0,X1,Z0,Z1),4.9,FS-.13,2.60,'rura')
    # ruina: płaszcze na ziemi, liście, gruz pod jednym oknem, kałuże robi materiał
    for i,(x,c,r_) in enumerate(((-4.0,-2.15,.5),(.9,.7,.45),(-6.6,3.6,.5),(3.0,5.0,.45),(-1.9,6.4,.4),(6.9,1.9,.45),(-8.5,-1.6,.5))):
        P,N,U_v,I=lathe_mesh([(r_,0),(r_*.93,.03),(r_*.62,.075),(r_*.30,.10),(0,.115)],20);a=np.arctan2(P[:,2],P[:,0]);P=P*(1+.26*np.sin(a*3+i)+.12*np.sin(a*7+i*2))[:,None]*A3(1,0,1)+P*A3(0,1,0)*(1+.5*np.sin(a*4+i)+.3*np.sin(P[:,0]*21+i))[:,None];put(('okr_c','okr_s','okr_b','okr_g')[i%4],(P,N,np.stack([.03+.18*((P[:,0]*1.4)%1),-(.86+.0*P[:,2]) -.10*((P[:,2]*1.6)%1)],1),I),x,FS+.004,c,ry=i*1.1,era=1,uvm=1.)
    rubble(6.9,FS,8.15,.6,16,h=.22,seed=31);leafpile(-2.3,FS,8.0,.7,.05,seed=32);leafpile(-6.8,FS,8.05,.8,.06,seed=33);litter(0,2.,6.5,90,seed=34,y=FS)
    for c in(-6.9,-2.3,2.3,6.9): shaft((c,FS+2.35,Z1-.1),(c+1.55,FS+.1,Z1-1.45),.9,1.1,.7)
    for i in range(3): herbs((-8.7,8.8,2.0)[i],SP+RI*.55 if i<2 else SP+RI-.02,(8.3,-3.9,2.2)[i],1.2,3,seed=50+i)
    noise(-3.05,.75,1.1) if False else None
    cur().extra.append(['okrycia',round(HAK,3),[list(o) for o in OKR],j])
    z.box=[X0,FS,Z0,X1,SP+RI*.8,Z1];z.cam=[5.1,FS+1.7,-1.4];probes(X0,X1,Z0,Z1,(FS+.7,FS+1.7,FS+2.5),1.5);print('okryć',len(OKR));return z
if __name__=='__main__':
    import sys;build();finish(float(sys.argv[1]) if len(sys.argv)>1 else .5)
