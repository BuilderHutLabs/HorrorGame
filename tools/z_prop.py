# przedmioty ruchome wspólne dla stref: skrzydła drzwi, latarnia, części zegara, kartki
from rooms import *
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
    probes(-1,1,-1,1,(1.,),2.);z.box=[-1,-1,-1,1,1,1];z.cam=[0,0,0];return z
if __name__=='__main__': build();finish(.3)
