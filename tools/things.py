# drobiazgi, które robią dom: jedzenie, kosze, zioła, bukiety, zabawki
from rooms import *
M('copper',('brass_n','#a88470',1,1,.8),('brass','#ff9c74',1,1,1),.8,.14,.5);M('obrus',('velv0','#2c1c1c'),('velv0','#6a141c'),1.6,.06,.12,ds=1);M('ham',('velv0','#2e211c'),('velv0','#7d4a30'),.5,.08,.2);M('garl',('trim_n','#8a8270'),('trim','#f2e6d2'),.5,.2,.5);M('sack',('velv0','#6a6150'),('velv0','#b59c70'),.7,.2,.4);M('jarw',('trim_n','#9a978e'),('trim','#f4ecdc'),.6,.25,.6);M('jarr',('trim_n','#4a2c28',.6),('trim','#a83820',.4),.6,.1,.2);M('jarg',('trim_n','#3a4434',.6),('trim','#5c7a3c',.4),.6,.1,.2);M('jara',('trim_n','#5a4430',.6),('trim','#d08a30',.4),.6,.1,.3)
M('flo1',('leafs','#3a3228'),('velv0','#eeb6a8'),.3,.1,.4);M('flo2',('leafs','#3a3228'),('velv0','#fbf0dc'),.3,.1,.5);M('flo3',('leafs','#3a3228'),('velv0','#c42a3e'),.3,.08,.2);M('biez',('velv0','#8a8272'),('velv0','#e6dabc'),1.6,.2,.5);M('szk',('trim_n','#5a5f60'),('trim','#e8f0f0'),.5,.2,.4)
JR=('jarw','jarr','jarg','jara')
def pile(kind,x,y,z,n,r=.14,dh=.045,s=1.,era=2,seed=0,tT=W1):
    """kopczyk owoców: najpierw warstwa dolna, potem wyżej"""
    q=np.random.default_rng(seed);k=0;l=0
    while k<n:
        rr=r*(1-.36*l);m=max(1,int(2*PI*max(rr,.001)/(.085*s))) if rr>.05 else 1
        for i in range(m):
            if k>=n: break
            a=2*PI*i/m+l*.6+q.random()*.3;prop(kind,x+rr*math.cos(a)*.85,y+l*dh*1.55*s,z+rr*math.sin(a)*.85,q.random()*6.28,s*(.9+.2*q.random()),era,tT=tT,rx=(q.random()-.5)*.8,rz=(q.random()-.5)*.8);k+=1
        l+=1
        if l>4: break
def basket(x,y,z,ry=0,s=1.,fill=None,n=7,k=1,seed=0,era=3,**kw):
    prop('wicker_basket_0%d'%k,x,y,z,ry,s,era,'#8a7f70','#d8c4a4',ds=1)
    if fill: pile(fill,x,y+.055*s if k==1 else y+.10*s,z,n,.11*s,seed=seed,**kw)
def jar(x,y,z,c=0,s=1.,era=3): m=JR[c%4];lathe(m,x,y,z,[(0,0),(.05*s,0),(.056*s,.02*s),(.056*s,.13*s),(.038*s,.155*s),(.038*s,.17*s)],9,era);lathe('sack' if c%2 else 'wood',x,y+.168*s,z,[(.050*s,-.02*s),(.044*s,.006*s),(0,.014*s)],9,era)
def jars(x,y,z,L,ry=0,n=8,seed=0,era=3):
    q=np.random.default_rng(seed);c,s=math.cos(ry),math.sin(ry)
    for i in range(n):
        if q.random()<.14: continue
        t=(i+.5)/n*L-L/2;jar(x+t*c,y,z-t*s,int(q.integers(4)),.85+.35*q.random(),era if q.random()<.75 else 2)
def ham(x,y,z,s=1.,era=2):
    """szynka w siatce ze sznurka, na haku"""
    p=[(0,-.25),(.035,-.248),(.07,-.232),(.10,-.19),(.114,-.12),(.110,-.05),(.088,.03),(.058,.10),(.034,.16),(.026,.21),(0,.215)];lathe('ham',x,y,z,[(a*s,b*s) for a,b in p],16,era);R=lambda h:float(np.interp(h,[c[1] for c in p],[c[0] for c in p]));lathe('sack',x,y+.2*s,z,[(.008,0),(.008,.22)],4,era)
    for sg in(-1,1):
        for k in range(5): put('sack',tube_mesh([(x+(R(h)+.004)*s*math.cos(k*1.2566+sg*(h+.25)*3.4),y+h*s,z+(R(h)+.004)*s*math.sin(k*1.2566+sg*(h+.25)*3.4)) for h in np.linspace(-.246,.20,11)],.0032*s,3),era=era)
def garlic(x,y,z,n=7,era=2):
    put('sack',tube_mesh([(x,y+.2,z),(x+.01,y-.05,z),(x,y-.09*n,z)],.012,4),era=era)
    for i in range(n*2): a=i*2.4;lathe('garl',x+.035*math.cos(a),y-.045*i-.03,z+.035*math.sin(a),[(0,-.026),(.024,-.014),(.028,.004),(.014,.022),(.004,.036)],6,era)
def herbs(x,y,z,s=1.,era=3,m='leafd',seed=0,n=15):
    q=np.random.default_rng(seed)
    for i in range(n):
        a=q.random()*6.28;t=.12+.30*q.random();d=nz(A3(math.cos(a)*t,-1,math.sin(a)*t));L=(.26+.18*q.random())*s;S=nz(np.cross(d,A3(math.sin(a*1.7),.2,math.cos(a*1.7))));w=(.030+.02*q.random())*s;P=A3(x,y,z);n_=nz(np.cross(S,d));add(m,[P,P+d*L*.55+S*w,P+d*L,P+d*L*.55-S*w],[n_]*4,np.array([(0,0),(w,L*.55),(0,L),(-w,L*.55)])/MATS[m][2],[(0,1,2),(0,2,3)],era)
    lathe('sack',x,y-.03,z,[(.012*s,-.03),(.022*s,0),(.012*s,.03),(.005,.05),(.005,.16)],6,era)
def logs(x,y,z,ry,rows=4,n=6,L=.5,r=.062,seed=0,era=3):
    """sąg drewna; oś kłody wzdłuż lokalnej osi z, czoła w stronę +z"""
    q=np.random.default_rng(seed);c,s=math.cos(ry),math.sin(ry)
    for j in range(rows):
        for i in range(n-(j%2)):
            a=(i-(n-1)/2+(j%2)*.5)*r*2.02;rr=r*(.86+.16*q.random());l=L*(.92+.12*q.random());X0=x+a*c;Z0=z-a*s;m=lathe_mesh([(rr,0),(rr*.97,l)],7);put('bark',move(m,0,0,0,rx=PI/2),X0-s*l/2,y+r+j*r*1.76,Z0-c*l/2,ry,era=era);put('plank',move(lathe_mesh([(rr*.97,0),(0,.004)],7),0,0,0,rx=PI/2),X0+s*l/2,y+r+j*r*1.76,Z0+c*l/2,ry,era=era)
def sack(x,y,z,s=1.,k=0,era=3): lathe('sack',x,y,z,[(.19*s,0),(.245*s,.05*s),(.262*s,.14*s),(.25*s,.28*s),(.21*s,.38*s),(.14*s,.45*s),(.07*s,.50*s),(.09*s,.55*s),(.135*s,.60*s),(.10*s,.595*s),(.04*s,.51*s)],16,era)
def bouquet(x,y,z,s=1.,n=11,vase='brass_vase_01',vs=.6,seed=0,H=None):
    """wazon: WTEDY kwiaty, TERAZ suche badyle"""
    prop(vase,x,y,z,seed,vs*s,3,'#8a8272');h=(H or dict(brass_vase_01=.69,antique_ceramic_vase_01=.44,ceramic_vase_03=.41)[vase])*vs*s;q=np.random.default_rng(seed);P0=A3(x,y+h*.93,z)
    for i in range(n):
        a=i*2.399;t=.18+.50*math.sqrt((i+.5)/n);L=(.34+.10*q.random())*s;d=nz(A3(math.cos(a)*t,1-.35*t,math.sin(a)*t));e=P0+d*L;put('leafd',tube_mesh([P0,P0+d*L*.5+Y*.02,e],.005*s,3),era=2);r=(.030+.012*q.random())*s;m_='flo%d'%(1+int(q.integers(3)));[put(m_,lathe_mesh([(0,-.3*r),(.62*r*u_,-.15*r),(1.08*r*u_,.45*r+w_*r),(.80*r*u_,.62*r+w_*r),(0,.30*r+w_*r)],n_k,60),*e,k_,era=2,rx=.35*math.sin(a),rz=.35*math.cos(a)) for k_,(u_,w_,n_k) in enumerate(((1.,0.,6),(.66,.26,5)))]
        for k in range(2): b=a+1.+k*2.2;D=nz(A3(math.cos(b),.35,math.sin(b)));S=nz(np.cross(D,Y));c0=P0+d*L*(.45+.2*k);w=.030*s;l=.13*s;n_=nz(np.cross(S,D));add('leafd',[c0,c0+D*l*.5+S*w,c0+D*l-Y*.03*s,c0+D*l*.5-S*w],[n_ if n_[1]>0 else -n_]*4,np.array([(0,0),(w,l*.5),(0,l),(-w,l*.5)])/MATS['leafd'][2],[(0,1,2),(0,2,3)],2)
        if i%2==0: put('bark',tube_mesh([P0,P0+d*L*.5,P0+d*L*.75+A3(math.cos(a),-.6,math.sin(a))*.10*s],.004*s,3),era=1)
def rockhorse(x,y,z,ry=0,s=4.4):
    prop('horse_statue_01',x,y+.10-.05*s,z,ry,s,3,'#8a8175','#efe4d2',clip=.052,key='rh');c,s_=math.cos(ry),math.sin(ry)
    for t in(-.13,.13): put('mred',tube_mesh([(x+a*s_+t*c,y+.03+.30*(a/.62)**2*.55,z+a*c-t*s_) for a in np.linspace(-.62,.62,9)],.020,5),era=3)
    for a in(-.3,.3): b=(x+a*s_,z+a*c);put('mred',tube_mesh([(b[0]-.13*c,y+.07,b[1]+.13*s_),(b[0]+.13*c,y+.07,b[1]-.13*s_)],.014,4),era=3)
def bunting(a,b,sag=.45,n=22,h=.24,era=3,cols=('toy','trim','toy2','gold')):
    """papierowa girlanda z chorągiewek"""
    a=np.asarray(a,float);b=np.asarray(b,float);L=float(np.linalg.norm(b-a));pt=lambda t:a+(b-a)*t-Y*sag*4*t*(1-t);put('sack',tube_mesh([pt(t) for t in np.linspace(0,1,13)],.004,3),era=era);u=nz(b-a);N=nz(np.cross(u,Y))
    for i in range(n):
        p,q_=pt((i+.12)/n),pt((i+.88)/n);c=(p+q_)/2-Y*h
        for sg in(1,-1): add(cols[i%len(cols)],[p,q_,c],[N*sg]*3,[(0,0),(.3,0),(.15,.4)],[(0,1,2)] if np.dot(np.cross(q_-p,c-p),N*sg)>0 else [(0,2,1)],era if i%5!=3 else 2)
def oillamp(x,y,z,s=.62,I=1.6,ry=0): prop('vintage_oil_lamp',x,y,z,ry,s,3,'#8a8272',ds=1);lit(x,y+.40*s,z,I,.8)
def lampion(x,y,z,s=1.,yt=None,I=2.4,m='paper',ruin=True):
    """papierowy lampion; y = środek, yt = wysokość zaczepu sznurka (sięga do tego, co jest nad nim)"""
    if yt: yt=sufit(x,z,yt-.12,2,3.) or yt
    R,H=.25*s,.21*s;k=7;pr=[]
    for i in range(2*k+1): t=i/(2*k);a=(t-.5)*PI*.80;pr.append((R*(math.cos(a)**.72)*(1. if i%2 else .955),H*math.sin(a)/math.sin(PI*.4)))
    lathe(m,x,y,z,pr,18,2,ang=70);r0=pr[0][0]
    for sg in(-1,1): lathe('gold',x,y+sg*H-(.022*s if sg<0 else 0),z,[(0,0),(r0*1.06,0),(r0*1.10,.011*s),(r0*1.06,.022*s),(0,.022*s)],12,2,occ=0)
    lathe('gold',x,y-H-.055*s,z,[(0,0),(.016*s,.012*s),(.012*s,.034*s)],7,2,occ=0);lathe('velvet',x,y-H-.20*s,z,[(0,0),(.019*s,.004),(.015*s,.10*s),(.011*s,.15*s),(0,.155*s)],7,2,occ=0);lit(x,y,z,I,.9)
    if yt: put('ink',tube_mesh([(x,y+H,z),(x,yt,z)],.004,3),era=2 if ruin else 3)
    if ruin and yt:
        q=np.random.default_rng(int(abs(x*31+z*17)));a=.25+.35*q.random();put('iron',tube_mesh([(x,y+H*.6,z),(x,yt,z)],.003,3),era=1)
        for j in(-.62,-.1,.45): rr=R*math.sqrt(1-j*j)*.98;put('iron',tube_mesh([(x+rr*math.cos(t),y+j*H+rr*math.sin(t)*a*.5,z+rr*math.sin(t)) for t in np.linspace(0,2*PI,11)],.0035,3),era=1)
        for t in(0.,2.1,4.2): put('iron',tube_mesh([(x+R*math.cos(b)*math.cos(t),y+H*math.sin(b)+R*math.cos(b)*math.sin(t)*a*.5,z+R*math.cos(b)*math.sin(t)) for b in np.linspace(-1.2,1.52,8)],.003,3),era=1)
        for t in(q.random()*6,): w=.9;P=[(x+R*math.cos(b)*math.cos(u),y+H*math.sin(b),z+R*math.cos(b)*math.sin(u)) for b in(-.5,0,.6) for u in(t,t+w*.5,t+w)];N=[nz(A3(math.cos(u),.2,math.sin(u))) for b in range(3) for u in(t,t+w*.5,t+w)];add('sack',P,N,[(i%3*.1,i//3*.1) for i in range(9)],[(a_,a_+1,a_+4) for a_ in(0,1,3,4)]+[(a_,a_+4,a_+3) for a_ in(0,1,3)],1)
M('nuty',('nuty','#8d8474'),('nuty',),1.,.4,.6);M('lak',('wood_n','#4a4440'),('trim','#0b0909',.10,.30,.0),1.2,.05,.04,sp=1);M('struny',('brass_n','#6a5f48',1),('gold','#c9a050',1),.6,.2,.4)
def crom(P,n=4):
    """gładka krzywa przez punkty P"""
    P=[A3(*p,0)[:2] for p in P];Q=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]];o=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for t in np.arange(n)/n: o.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return o+[tuple(P[-1])]
FC=crom([(.73,.20),(.715,-.02),(.62,-.20),(.47,-.38),(.36,-.60),(.27,-.86),(.11,-1.08),(-.13,-1.21),(-.40,-1.24),(-.62,-1.14),(-.73,-.90)],3)   # wygięty bok
FP=[(-.73,.62),(.73,.62)]+FC
KL=[-6,-4,-2,-1,1,3,5]   # klawisze (numer białego od środka), które potrafią zagrać same
def fortepian(x,y,z,ry,ku='kl'):
    """fortepian koncertowy z podniesioną klapą; b do przodu = strona pianisty"""
    c,s=math.cos(ry),math.sin(ry);U,N=A3(c,0,-s),A3(s,0,c);at=lambda a,h,b:A3(x+a*c+b*s,y+h,z-a*s+b*c);bx=lambda m,a,h0,b,w,h,d,**k:box(m,*at(a,h0,b),w,h,d,ry,**k)
    P=FP;n=len(P)
    # boki: od strony basu prosty, od wiolinu wygięty
    a0_=at(0,.80,-.35);cv=lambda k,h:[at(a*k,h,b*k if b<0 else b) for a,b in FC]
    for A,B in((at(-.73,.64,-.90),at(-.73,.64,.62)),(at(.73,.64,.62),at(.73,.64,.20))):
        d=B-A;L=float(np.linalg.norm(d));d=d/L;m=np.cross(d,Y)
        if np.dot(m,(A+B)/2-at(0,.64,0))<0: A,d,m=B,-d,-m
        rect('lak',A,d,Y,L,.32,lit='V');rect('lak',A-m*.03+d*L,-d,Y,L,.32,lit='V');rect('gold',A+Y*.30+m*.002,d,Y,L,.008,lit='V');rect('lak',A+Y*.32,d,-m,L,.03,lit='V')
    fr=cv(1,.64);strip('lak',fr,Y*.32,inward=2*fr[len(fr)//2]-a0_);strip('lak',cv(.965,.64),Y*.32,inward=a0_);gg=cv(1.003,.94);strip('gold',gg,Y*.008,inward=2*gg[len(gg)//2]-a0_)
    A_,B_=cv(1,.96),cv(.965,.96)
    for i in range(len(A_)-1): add('lak',[A_[i],A_[i+1],B_[i+1],B_[i]],[Y]*4,[(0,0),(.1,0),(.1,.03),(0,.03)],[(0,1,2),(0,2,3)] if np.cross(A_[i+1]-A_[i],B_[i+1]-A_[i])[1]>0 else [(0,2,1),(0,3,2)])
    sh=Polygon(P);V=-N;f=lambda g:Polygon([(p[0],-p[1]) for p in g]);O=at(0,.66,0);poly('lak',O-Y*.02,U,N,sh,lit='V');inr=[(-.70,.30),(.70,.30)]+[(a*.955,b*.965) for a,b in P[2:]];poly('struny',O+Y*.17,U,V,f(inr),lit='V',uvs=.6)
    for i in range(22): t=i/21;a0=-.62+1.24*t;b1=float(np.interp(a0,[-.7,-.4,-.1,.2,.35,.5,.66],[-.85,-1.08,-1.10,-.85,-.5,-.25,.0]));put('gold' if i%3 else 'brass',tube_mesh([at(a0,.855,.28),at(a0-.10*(1-t),.855,b1)],.0022,3))
    bx('lak',0,.84,.29,1.42,.10,.03);[bx('gold',a_,.845,b_,.03,.02,l_,sub=.6) for a_,b_,l_ in((-.45,-.1,.9),(0,-.23,.55),(.42,-.13,.28))]
    # klapa uniesiona na zawiasach po stronie basu
    th=.66;Ul=U*math.cos(th)+Y*math.sin(th);O=at(-.73,.985,0);g=[(0,.30),(1.46,.30)]+[(a+.73,b) for a,b in P[2:]];Nl=np.cross(Ul,V);poly('lak',O+Nl*.012,Ul,V,f(g),lit='V');poly('lak',O-Nl*.012,Ul,N,Polygon(g),lit='V')
    for i in range(len(g)): a,b=g[i],g[(i+1)%len(g)];A=O+Ul*a[0]+N*a[1];B=O+Ul*b[0]+N*b[1];d=B-A;L=float(np.linalg.norm(d));d/=L;m=np.cross(d,Nl);ce=O+Ul*.6-N*.2;sg=1 if np.dot(m,(A+B)/2-ce)>0 else -1;rect('lak',(A if sg>0 else B)-Nl*.012,d*sg,Nl,L,.024,lit='V')
    put('lak',tube_mesh([at(.66,.94,-.02),O+Ul*1.16+N*-.10],.012,6))
    # klawiatura
    bx('lak',0,.62,.53,1.50,.07,.36);[bx('lak',t*.69,.69,.53,.10,.10,.36) for t in(-1,1)];bx('lak',0,.69,.40,1.28,.17,.035);bx('velvet',0,.735,.420,1.27,.012,.012);w=.0364;K=[k for k in range(-17,18)]
    for k in K:
        if k in KL:
            with obj('%s%d'%(ku,KL.index(k)),*at(k*w,.722,.425),ry): box('trim',0,-.022,.075,w-.0025,.022,.150,sub=1)
        else: bx('trim',k*w,.700,.500,w-.0025,.022,.150,sub=1)
        if k%7 not in(2,6) and k<17: bx('lak',k*w+w/2,.718,.470,.019,.016,.092,sub=1)
    p=at(0,.97,.22);put('lak',box_mesh(.72,.26,.014,2),*p,ry=ry,rx=-.28);[pquad('nuty',at(t*.165-.155,.875,.262),U*.31,Y*.235-N*.066,nz(N+Y*.28),(0 if t<0 else .5,0,.5 if t<0 else 1,1),3,1,1) for t in(-1,1)]
    for a,b in((-.60,.40),(.60,.40),(-.32,-.92)): lathe('lak',*at(a,.05,b),[(.028,0),(.045,.04),(.040,.10),(.062,.42),(.075,.52),(.060,.55),(.085,.61)],12);lathe('brass',*at(a,0,b),[(.0,0),(.026,.01),(.030,.03),(.022,.055)],8)
    for t in(-1,1): put('lak',tube_mesh([at(t*.05,.64,.20),at(t*.085,.45,.20),at(t*.05,.16,.20)],.014,6));put('brass',tube_mesh([at(t*.045,.075,.20),at(t*.045,.055,.33)],.012,5))
    bx('lak',0,.06,.20,.22,.10,.09)
    q=at(.02,0,1.02);lathe('lak',*q,[(.17,0),(.17,.02),(.04,.07),(.034,.36),(.10,.40),(.172,.422)],14);lathe('velvet',*q,[(.17,.42),(.185,.45),(.17,.49),(0,.505)],16);csolid(q[0],q[2],.17,y,y+.5)
    for a0,b0,ha,hb in((0,.10,.74,.55),(-.22,-.70,.52,.50)): e=at(a0,0,b0);osolid(e[0],e[2],ha,hb,ry,y,y+1.05)
    mark(ku+'_kl',*at(0,.76,.53),ry)
def girlanda(a,b,sag=.45,n=16,era=2,r=.055):
    """świąteczna girlanda z liści i kwiatów"""
    a=np.asarray(a,float);b=np.asarray(b,float);pt=lambda t:a+(b-a)*t-Y*sag*4*t*(1-t);put('leafd',tube_mesh([pt(t) for t in np.linspace(0,1,13)],r*.75,6),era=era);q=np.random.default_rng(int(abs(a[0]*31+b[0]*17)*10)%9999);u=nz(b-a);S=nz(np.cross(u,Y))
    for i in range(n): t=(i+.5)/n;p=pt(t)+S*(.035 if i%2 else -.035)*(r/.055)+Y*(q.random()-.5)*.05;rr=(.034+.016*q.random())*r/.055;put('flo%d'%(1+int(q.integers(3))),lathe_mesh([(0,-.7*rr),(rr,-.1*rr),(.8*rr,.5*rr),(0,.75*rr)],7,70),*p,ry=q.random()*6,rx=(q.random()-.5)*1.2,era=era)
    for i in range(n*2):
        t=(i+.5)/(n*2);p=pt(t);a_=q.random()*6.28;d=nz(u*(.5-q.random())+S*math.cos(a_)+Y*math.sin(a_)*.8);w=nz(np.cross(d,u+Y*.2))*.022;L=.10+.05*q.random();m=nz(np.cross(w,d));add('leafd' if i%3 else 'leaf',[p,p+d*L*.5+w,p+d*L,p+d*L*.5-w],[m]*4,np.array([(0,0),(.03,.05),(0,.1),(-.03,.05)])/MATS['leafd'][2]*1.,[(0,1,2),(0,2,3)],era)

M('orzech',('wood_n','#6f5a4c'),('wood','#a8714e'),.9,.10,.16,sp=1);M('emal',('trim_n','#9a958a'),('trim','#f1e9d6'),.8,.4,.6)
def zegarek(x,y,z,ry=0,s=1.,era=3,m='orzech',g='gold',t=(11,57),k=1.,wsk=True):
    """zegar kominkowy: profilowana skrzynia o łukowym zwieńczeniu, cokół, mosiężna oprawa, tarcza i wskazówki; przód +z, szerokość .46*s"""
    zone_=cur();n0=len(zone_.parts);O=A3(0,0,0);nq=lambda n:max(6,int(n*k))
    # obrys skrzyni: łuk nad tarczą przechodzi wklęsłymi ramionami w cokół
    R,cy=.125,.187;a0=math.radians(-11.5);p3=(R*math.cos(a0),cy+R*math.sin(a0));sh=[(float(p[0]),float(p[1])) for p in flora((.205,.050,0),(.155,.054,0),(p3[0]+.012,.105,0),(p3[0],p3[1],0),nq(12))]
    arc=[(R*math.cos(a),cy+R*math.sin(a)) for a in np.linspace(a0,PI-a0,nq(30))][1:-1];top=sh+arc+[(-a,b) for a,b in sh[::-1]];ring=top+[(-.205,.050)][:0]
    D=.056;poly(m,(0,0,D),X,Y,ring,era=era,lit='V');strip(m,[(a,b,-D) for a,b in ring],(0,0,2*D),era);sweep(m,(0,0,D),X,Y,ring,[(0,0),(-.003,.005),(.001,.011),(.008,.012),(.013,.007),(.014,0)],False,era,9)
    # intarsja: cienka złota nitka równoległa do brzegu
    ins=[];P=np.array(ring)
    for i in range(len(P)):
        d=P[min(i+1,len(P)-1)]-P[max(i-1,0)];d=d/np.linalg.norm(d);ins.append(P[i]+np.array([-d[1],d[0]])*.021)
    ins=[(a,b) for a,b in ins if b>.066];sweep(g,(0,0,D),X,Y,ins,[(-.0012,0),(-.0012,.0010),(.0012,.0010),(.0012,0)],False,era,9)
    # cokół: trzy stopnie i mosiężna listwa, cztery nóżki
    for w,h,d,b,mm in((.470,.020,.158,.018,m),(.452,.007,.146,.038,g),(.440,.009,.138,.045,m)): box(mm,0,b,0,w,h,d,era=era,sub=.3)
    for a in(-.195,.195):
        for c in(-.055,.055): lathe(g,a,0,c,[(.010,0),(.018,.005),(.019,.011),(.013,.018),(0,.019)],nq(10),era)
    # oprawa, tarcza, wskazówki zatrzymane trzy minuty przed północą
    put(g,lathe_mesh([(.112,0),(.114,.006),(.109,.013),(.103,.015),(.099,.011),(.095,.012),(.0905,.009),(.0885,.002)],nq(36),30),0,cy,D,0,1.,PI/2,0,era)
    poly('dial',(0,cy,D+.003),X,Y,ellip(0,0,.090,.090,nq(36)),era=era,uvs=.180,uvo=(.5,.5),lit='V')
    hm=t[0]%12*30+t[1]*.5,t[1]*6.
    for an,pt,dz in () if not wsk else ((hm[0],[(-.0026,-.012),(.0026,-.012),(.0020,.026),(.0062,.033),(0,.050),(-.0062,.033),(-.0020,.026)],.0050),(hm[1],[(-.0022,-.016),(.0022,-.016),(.0015,.052),(.0042,.058),(0,.079),(-.0042,.058),(-.0015,.052)],.0066)):
        b=math.radians(an);u=A3(math.cos(b),-math.sin(b),0);v=A3(math.sin(b),math.cos(b),0);poly('ink',(0,cy,D+dz),u,v,pt,era=era,lit='V')
    put(g,lathe_mesh([(.0062,0),(.0062,.002),(.003,.0045),(0,.005)],nq(9)),0,cy,D+.0060,0,1.,PI/2,0,era)
    # ozdoby: ślimacznice na ramionach, plakietka, zwieńczenie w kształcie urny i gałki
    for sg in(-1,1):
        th=np.linspace(0,2.1*2*PI/1.35,nq(22));rr=.0205*(1-th/th[-1])+.0035;c0=(.156,.0895);S=[(sg*(c0[0]+rr_*math.cos(-t_-.6)),c0[1]+rr_*math.sin(-t_-.6)) for rr_,t_ in zip(rr,th)];tail=[(sg*a,b) for a,b in((.1225,.150),(.127,.128),(.138,.107),(.152,.0985))];put(g,tube_mesh([(a,b,D+.003) for a,b in tail+S],.0027,5,.0018),era=era)
        put(g,lathe_mesh([(.0062,0),(.0062,.004),(0,.007)],nq(9)),sg*c0[0],c0[1],D,0,1.,PI/2,0,era);lathe(g,sg*.197,.052,.0,[(.012,0),(.013,.004),(.006,.009),(.005,.015),(.012,.022),(.013,.029),(.007,.036),(.003,.039),(.004,.043),(0,.049)],nq(10),era)
    box(g,0,.058,D,.074,.011,.004,era=era,sub=1.);lathe(g,0,cy+R-.002,0,[(.026,0),(.028,.005),(.013,.011),(.010,.018),(.022,.030),(.0245,.040),(.015,.049),(.0065,.053),(.0085,.059),(.0040,.066),(0,.072)],nq(12),era)
    for p in zone_.parts[n0:]: p['pos']=rot(p['pos']*s,0,ry)+A3(x,y,z);p['nrm']=rot(p['nrm'],0,ry)
def zegar_slup(x,y,z,ry=0,s=1.,era=3,g='brass',m='mgreen'):
    """mały zegar na kolumience: model z kolekcji hrabiego"""
    zone_=cur();n0=len(zone_.parts);box(m,0,0,0,.13,.022,.13,era=era,sub=1.);lathe(g,0,.022,0,[(.050,0),(.052,.006),(.026,.014),(.018,.030),(.016,.080),(.024,.092),(.020,.100),(0,.102)],12,era)
    put(g,lathe_mesh([(0,-.020),(.058,-.018),(.064,-.008),(.064,.010),(.060,.016),(.054,.014),(.052,.008)],24,30),0,.158,0,0,1.,PI/2,0,era);poly('dial',(0,.158,.0085),X,Y,ellip(0,0,.053,.053,24),era=era,uvs=.106,uvo=(.5,.5),lit='V')
    for an,pt,dz in((358.5,[(-.0018,-.006),(.0018,-.006),(0,.028)],.0102),(342.,[(-.0014,-.008),(.0014,-.008),(0,.045)],.0112)): b=math.radians(an);poly('ink',(0,.158,dz),A3(math.cos(b),-math.sin(b),0),A3(math.sin(b),math.cos(b),0),pt,era=era,lit='V')
    lathe(g,0,.220,0,[(.010,0),(.012,.004),(.005,.010),(.008,.018),(0,.028)],8,era)
    for p in zone_.parts[n0:]: p['pos']=rot(p['pos']*s,0,ry)+A3(x,y,z);p['nrm']=rot(p['nrm'],0,ry)
