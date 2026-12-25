# przedmioty ruchome wspólne dla stref: skrzydła drzwi, latarnia, części zegara, kartki
from things import *
from plants import *
M('paper1',('trim_n','#cdbf9c',1,1.),('trim','#efe2c2',1,1.),1.,.1,.2,ds=1);M('heartm',('iron_n','#8a8078',1,1,.4),('iron','#b8b0a4',1,.8,.7),1.,.1,.2)
M('volto',('trim','#b9b09c',1,.75),('trim','#f4eee0',1,.55),1.,.08,.12,ds=1)
M('pilb',('trim_n','#a89c86'),('trim','#f2e8d2'),1.,.1,.2);M('okl',('velv0','#3a2420'),('velv0','#7c1e20'),1.2,.06,.1)
def facemask():
    """biała maska: płat wysokości z wyciętymi oczami, złota obwódka"""
    nx,ny=34,44;xs=np.linspace(-.088,.088,nx+1);ys=np.linspace(-.128,.108,ny+1);T=[];I=[]
    def ell(x,y): return (x/.086)**2+((y+.008)/(.118 if y<-.008 else .110))**2*(1+.0*x)
    g=lambda x,c,w: math.exp(-((x-c)/w)**2)
    def h(x,y):
        e=min(1.,ell(x,y));z=.078*(1-e)**.5
        z+=.020*g(x,0,.0115)*(1 if y<.012 else g(y,.012,.02))*(1 if y>-.036 else g(y,-.036,.007))*(.45+.55*min(1,max(0,(.03-y)/.06)))
        z-=.010*(g(x,.034,.022)+g(x,-.034,.022))*g(y,.002,.014);z+=.006*(g(x,.033,.026)+g(x,-.033,.026))*g(y,.026,.009)
        z+=.006*(g(x,.046,.02)+g(x,-.046,.02))*g(y,-.034,.02);z+=.0055*g(x,0,.020)*(g(y,-.069,.0055)+.9*g(y,-.081,.0065))-.003*g(x,0,.024)*g(y,-.0748,.0022);z+=.007*g(x,0,.022)*g(y,-.108,.013)
        return z
    id_={}
    for j,y in enumerate(ys):
        for i,x in enumerate(xs):
            if ell(x,y)<=1.03: id_[i,j]=len(T);T.append((x,y,h(x,y)))
    eye=lambda x,y: ((abs(x)-.034)/.0200)**2+((y-.001-.10*(abs(x)-.034))/.0092)**2<1
    for j in range(ny):
        for i in range(nx):
            q=[(i,j),(i+1,j),(i+1,j+1),(i,j+1)]
            if all(k in id_ for k in q) and not eye((xs[i]+xs[i+1])/2,(ys[j]+ys[j+1])/2): a,b,c,d=[id_[k] for k in q];I+=[(a,b,c),(a,c,d)]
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
        pr=[(.115*math.sin(t),-.115*math.cos(t)) for t in np.linspace(0,PI,13)];pr[0]=(0,-.115);pr[-1]=(0,.115)
        for k in range(6): put('velvet' if k%2 else 'pilb',lathe_mesh(pr,4,70,k*PI/3,(k+1)*PI/3))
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
    # dziura w żywopłocie: ciemny otwór z połamanych gałązek i liści, można się w nim schować
    with obj('dziura',0,0,0):
        qd=np.random.default_rng(77);md=28;ad=np.arange(md)/md*2*PI;xd=.35*(1+.20*(qd.random(md)-.5));yd=.60*(1+.16*(qd.random(md)-.5));poly('black',(0,0,0),X,Y,[(float(xd[i]*math.cos(ad[i])),float(.96+yd[i]*math.sin(ad[i]))) for i in range(md)])
        for i in range(84):
            t=qd.random()*2*PI;c,s_=math.cos(t),math.sin(t);r0=1.12+.42*qd.random();r1=.50+.62*qd.random();w=(qd.random()-.5)*.9;c1,s1=math.cos(t+w*.5),math.sin(t+w*.5);put('bark',tube_mesh([(.36*c*r0,.96+.61*s_*r0,-.10),(.36*c1*(r0+r1)*.5,.96+.61*s1*(r0+r1)*.5,.055+.05*qd.random()),(.36*c1*r1,.96+.61*s1*r1,.015+.05*qd.random())],.0062,4,.0022))
        td=qd.random(260)*2*PI;rd=1.02+.42*qd.random(260);Pd=np.stack([.37*np.cos(td)*rd,.96+.62*np.sin(td)*rd,.0+.05*qd.random(260)],1);Nd=np.stack([np.cos(td)*.5,np.sin(td)*.5,np.ones(260)],1);fluff('hedge',Pd,Nd,330,(.05,.13),.55,3,78)
    probes(-1,1,-1,1,(1.,),2.);z.box=[-1,-1,-1,1,1,1];z.cam=[0,0,0];return z
if __name__=='__main__': build();finish(.3)
