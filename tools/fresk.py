# Fresk w kaplicy: Turoń pada, Turoń wstaje, maski idą za nim do słońca. Rysowany z krzywych, potem starzony.
import math,sys,numpy as np
sys.path.insert(0,'/home/user/ostatki/tools')
from PIL import Image,ImageDraw,ImageFont
SS=2;W,H=2048*SS,768*SS;OUT=(58,34,22);F='/home/user/w/f/'
hx=lambda h:tuple(int(h[i:i+2],16) for i in(1,3,5))
def cr(P,closed=True,n=14):
    P=[np.array(p,float) for p in P];m=len(P);Q=[];g=(lambda i:P[i%m]) if closed else (lambda i:P[min(max(i,0),m-1)])
    for i in range(m if closed else m-1):
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for k in range(n): t=k/n;Q.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not closed: Q.append(P[-1])
    return Q
class Kad:
    """rysuje w układzie postaci: (0,0) u stóp, y w górę, 1 = wysokość postaci"""
    def __init__(s,d,x,y,h,f=1,a=0): s.d,s.x,s.y,s.h,s.f,s.a=d,x,y,h,f,a;s.lw=h*.0085
    def p(s,q): c,n=math.cos(s.a),math.sin(s.a);u,v=q[0]*s.f,q[1];return (s.x+(u*c-v*n)*s.h,s.y-(u*n+v*c)*s.h)
    def pl(s,P,fill,closed=True,sm=True,o=1.,out=OUT):
        Q=[s.p(q) for q in (cr(P,closed) if sm else P)]
        if fill is not None: s.d.polygon(Q,fill=fill)
        if o: s.ln(P,o,out,closed,sm)
    def ln(s,P,o=1.,c=OUT,closed=False,sm=True):
        Q=[s.p(q) for q in (cr(P,closed) if sm else P)];w=s.lw*o
        if closed: Q.append(Q[0])
        s.d.line(Q,fill=c,width=max(1,int(round(2*w))),joint='curve')
        for q in(Q[0],Q[-1]): s.d.ellipse([q[0]-w,q[1]-w,q[0]+w,q[1]+w],fill=c)
    def el(s,c,rx,ry,fill,o=1.,out=OUT,rot=0): s.pl([(c[0]+rx*math.cos(t)*math.cos(rot)-ry*math.sin(t)*math.sin(rot),c[1]+rx*math.cos(t)*math.sin(rot)+ry*math.sin(t)*math.cos(rot)) for t in np.linspace(0,2*math.pi,14)[:-1]],fill,o=o,out=out)
    def limb(s,P,w,fill):
        Q=[s.p(q) for q in cr(P,False,22)]
        for r,c in((w*s.h+s.lw*2,OUT),(w*s.h,fill)):
            for i in range(len(Q)-1):
                a,b=Q[i],Q[i+1];n=max(1,int(math.hypot(b[0]-a[0],b[1]-a[1])/2))
                for j in range(n+1): x,y=a[0]+(b[0]-a[0])*j/n,a[1]+(b[1]-a[1])*j/n;s.d.ellipse([x-r,y-r,x+r,y+r],fill=c)
SK=hx('#d9b48c')
def drk(c,k=.72): return tuple(int(v*k) for v in c)
def mask(k,m):
    """głowa w masce zwierzęcia, profil w prawo; środek głowy w (0,.875)"""
    w,b,r,g=hx('#ece2cc'),hx('#2c2420'),hx('#a8341f'),hx('#c9973a');E=lambda x,y,s=.011:k.el((x,y),s,s,b,0)
    if m=='bocian': k.pl([(.05,.905),(.27,.845),(.26,.835),(.045,.86)],r,sm=False);k.el((0,.885),.062,.058,w);E(.022,.897);k.ln([(-.05,.93),(-.085,.95)],.7)
    elif m=='koziol':
        for d in(-.03,.0): k.pl([(d+.0,.93),(d-.05,1.0),(d-.13,1.02),(d-.17,.97),(d-.12,.985),(d-.06,.97),(d-.03,.925)],hx('#8d7650'))
        k.pl([(-.06,.93),(.03,.945),(.12,.86),(.135,.825),(.09,.81),(.02,.83),(-.06,.83)],hx('#cdbfa2'));k.pl([(.08,.815),(.10,.745),(.055,.80)],w);E(.035,.90);k.pl([(-.05,.92),(-.12,.90),(-.05,.885)],hx('#a8977a'))
    elif m=='niedzwiedz': k.el((-.045,.945),.028,.028,hx('#5d3d24'));k.el((.03,.95),.028,.028,hx('#5d3d24'));k.el((0,.885),.080,.074,hx('#6f4a2b'));k.el((.068,.865),.045,.033,hx('#a07a50'));k.el((.105,.875),.014,.012,b,0);E(.03,.905)
    elif m=='wrona': k.pl([(.045,.905),(.19,.855),(.05,.85)],hx('#3b342d'),sm=False);k.el((0,.885),.064,.060,b);k.el((.022,.898),.013,.013,g,.4)
    elif m=='ksiezyc': k.pl([(.05,1.0),(-.06,.97),(-.10,.88),(-.055,.79),(.055,.765),(.0,.82),(-.015,.885),(.0,.95)],w);k.ln([(-.045,.90),(-.02,.90)],.8);k.ln([(-.03,.835),(-.005,.84)],.7)
    elif m=='kot': k.pl([(-.065,.92),(-.06,1.0),(-.02,.945),(.02,.945),(.055,1.0),(.065,.92),(.075,.87),(.03,.82),(-.03,.82),(-.07,.87)],hx('#7b6e63'),sm=False);E(-.02,.89);E(.035,.89);k.pl([(.0,.865),(.02,.865),(.01,.852)],r,sm=False,o=.4);[k.ln([(.03,.855),(.12,.855+d)],.35) for d in(-.02,.0,.02)]
    elif m=='lis': k.pl([(-.06,.93),(-.055,1.01),(-.01,.95),(.03,.94),(.10,.885),(.185,.852),(.10,.838),(.02,.82),(-.06,.835)],hx('#b85a26'),sm=False);k.pl([(.02,.82),(.10,.838),(.185,.852),(.07,.862)],w,sm=False,o=.5);k.el((.183,.853),.012,.011,b,0);E(.04,.898)
    elif m=='sowa': k.pl([(-.075,.96),(-.03,.945),(.03,.945),(.075,.96),(.08,.88),(.05,.81),(-.05,.81),(-.08,.88)],hx('#8a6a44'));[(k.el((x,.89),.032,.032,w,.7),E(x,.89,.013)) for x in(-.033,.033)];k.pl([(-.012,.87),(.012,.87),(0,.838)],g,sm=False,o=.5)
    elif m=='paw':
        for i in range(-2,3): k.ln([(0,.93),(i*.035,1.02)],.5);k.el((i*.035,1.03),.013,.013,hx('#3d7d6a'),.5)
        k.pl([(.045,.90),(.13,.868),(.05,.858)],hx('#5b5140'),sm=False);k.el((0,.885),.060,.058,hx('#2f5f8c'));k.el((.02,.898),.018,.012,w,.4);E(.024,.898,.007)
    elif m=='labedz': k.pl([(-.05,.80),(-.075,.90),(-.02,.985),(.05,.965),(.06,.92),(.02,.915),(-.005,.86),(.02,.80)],w);k.pl([(.05,.955),(.145,.915),(.055,.92)],hx('#c8702a'),sm=False);E(.03,.945,.009)
    elif m=='motyl':
        k.el((0,.885),.055,.062,SK);[(k.pl([(0,.90),(s*.09,.965),(s*.125,.92),(s*.05,.885)],r),k.pl([(0,.89),(s*.09,.87),(s*.08,.835),(s*.015,.865)],g)) for s in(-1,1)];k.ln([(-.03,.94),(-.05,1.0)],.4);k.ln([(.03,.94),(.05,1.0)],.4)
    elif m=='slonce':
        for i in range(14): a=i*2*math.pi/14;k.pl([(.075*math.cos(a-.17),.885+.075*math.sin(a-.17)),((.135 if i%2 else .115)*math.cos(a),.885+(.135 if i%2 else .115)*math.sin(a)),(.075*math.cos(a+.17),.885+.075*math.sin(a+.17))],g,sm=False,o=.6)
        k.el((0,.885),.080,.080,hx('#e0b04a'));k.ln([(-.045,.90),(-.02,.905)],.8);k.ln([(.02,.905),(.045,.90)],.8);k.ln([(0,.90),(.008,.87),(-.004,.868)],.6);k.ln([(-.03,.845),(0,.835),(.03,.845)],.7)
    elif m=='dziecko': k.pl([(-.07,.80),(-.085,.90),(-.05,.97),(.03,.975),(.07,.92),(.065,.86),(.075,.80)],hx('#7a4f2b'));k.el((.008,.885),.056,.066,hx('#e6cba8'));k.ln([(-.018,.892),(.002,.888)],.6);k.ln([(.026,.888),(.046,.892)],.6);k.ln([(.004,.848),(.026,.848)],.5)
def postac(d,x,y,h,m,c,f=1,ra=None,la=None,c2=None,sway=.0,dress=0,a=0):
    """postać w szacie: ra/la = położenie dłoni (układ postaci)"""
    k=Kad(d,x,y,h,f,a);c=hx(c);c2=hx(c2) if c2 else drk(c,.6);w=.23 if dress else .165;s=sway
    if la: k.limb([(-.055,.735),((la[0]-.055)/2-.02,(la[1]+.735)/2-.05),la],.026,drk(c,.85));k.el(la,.022,.022,SK,.7)
    if not dress:
        for q,t in((-.05,-.02),(.055,.05)): k.limb([(q,.18),(q+t*.6,.05)],.030,c2);k.pl([(q+t*.6-.035,.045),(q+t*.6+.08,.03),(q+t*.6+.085,.0),(q+t*.6-.035,.0)],hx('#33261c'),o=.7)
    b=.02 if dress else .13
    k.pl([(-.085,.755),(-.075,.60),(-w*.7+s*.3,.30),(-w+s,b+.01),(-w*.45+s,b-.012),(s,b+.006),(w*.5+s,b-.012),(w+s,b+.012),(w*.72+s*.3,.30),(.072,.60),(.085,.755),(.04,.79),(-.04,.79)],c)
    for q in(-.62,-.25,.15,.55): k.ln([(q*.10,.53),(q*w*.72+s*.4,.30),(q*w+s,b+.02)],.55,drk(c,.62))
    k.ln([(-.075,.565),(0,.548),(.075,.565)],2.1,c2);k.pl([(-.055,.785),(0,.735),(.055,.785),(.0,.80)],c2,o=.7)
    k.limb([(0,.80),(0,.84)],.022,SK);mask(k,m)
    if ra: k.limb([(.055,.735),((ra[0]+.055)/2+.02,(ra[1]+.735)/2-.05),ra],.026,c);k.el(ra,.022,.022,SK,.7)
    return k
def turon(d,x,y,h,f=1,a=0,mode='idzie'):
    k=Kad(d,x,y,h,f,a);br,dk,ho=hx('#5a3a22'),hx('#3a2415'),hx('#d8c9a4')
    k.limb([(-.10,.20),(-.12,.02)],.035,dk);k.limb([(.06,.20),(.10,.02)],.035,dk);[k.pl([(q-.04,.03),(q+.05,.03),(q+.06,0),(q-.045,0)],hx('#241710'),sm=False,o=.6) for q in(-.12,.10)]
    B=[(-.13,.74),(-.20,.55),(-.24,.34),(-.23,.13)];n=9
    for i in range(n+1): t=i/n;B+=[(-.23+.46*t,.13-.02*(i%2)*2+.015)]
    B+=[(.24,.34),(.20,.55),(.14,.74),(0,.80)];k.pl(B,br,sm=False)
    q=np.random.default_rng(4)
    for i in range(70): u=q.uniform(-.19,.19);v=q.uniform(.18,.72);k.ln([(u,v),(u+q.uniform(-.012,.012),v-.055)],.42,dk if q.random()<.65 else hx('#85603a'))
    # łeb: rogi, pysk, kłapiąca szczęka
    for s,c in((-.05,drk(ho,.8)),(.03,ho)): k.pl([(s+.0,.955),(s-.035,1.03),(s-.02,1.12),(s+.055,1.17),(s+.012,1.10),(s+.015,1.03),(s+.045,.965)],c)
    o=.075 if mode!='lezy' else .02
    k.pl([(.05,.82),(.15,.80-o*.6),(.27,.80-o),(.285,.775-o),(.14,.755-o*.6),(.03,.78)],drk(br,1.25));k.pl([(.05,.835),(.16,.835-o*.3),(.25,.815-o*.7),(.15,.80-o*.6)],hx('#a8341f'),o=.4)
    k.pl([(-.09,.80),(-.10,.90),(-.05,.97),(.05,.975),(.15,.925),(.28,.875),(.29,.845),(.16,.835),(.05,.825)],hx('#6d472a'));[k.pl([(.10+i*.045,.842-(i>2)*.0),(.12+i*.045,.842),(.11+i*.045,.815)],hx('#efe6d0'),sm=False,o=.3) for i in range(4)]
    k.pl([(-.08,.925),(-.17,.95),(-.18,.915),(-.09,.885)],br);
    if mode=='lezy': k.ln([(.045,.915),(.085,.905)],1.1)
    else: k.el((.07,.915),.020,.018,hx('#f0d27a'),.7);k.el((.074,.915),.008,.010,(20,14,10),0)
    k.el((.265,.868),.012,.010,(28,18,12),0);[k.el((-.10+i*.05,.745-.022*math.sin(i*math.pi/4)),.018,.020,hx('#c9973a'),.6) for i in range(5)]
    return k
def niebo(d,x0,x1,y0,yg,g): 
    for i in range(int(yg-y0)): t=i/(yg-y0);d.line([(x0,y0+i),(x1,y0+i)],fill=tuple(int(a+(b-a)*t) for a,b in zip(g[0],g[1])))
def rysuj():
    im=Image.new('RGB',(W,H),hx('#d8c39a'));D0=ImageDraw.Draw(im);m=int(26*SS);band=int(96*SS);pw=(W-4*m)//3;y0=m;yb=H-band-m;S=pw/1000.;ph=yb-y0
    A=[m+(pw+m)*i for i in range(3)];cols=(('#273a52','#7d7a6c'),('#2f4a63','#b08d5c'),('#5d7f92','#f0d59a'));q=np.random.default_rng(9);yg=ph-int(70*S);X=lambda u:u*S;hh=640*S;K=[Image.new('RGB',(pw,ph)) for _ in A]
    def st(d,x,y,r,c=hx('#e8d29a')): d.polygon([(x+(r if j%2==0 else r*.42)*math.cos(j*math.pi/5-math.pi/2),y+(r if j%2==0 else r*.42)*math.sin(j*math.pi/5-math.pi/2)) for j in range(10)],fill=c)
    hill=lambda i,u:yg-(18*math.sin(u*.006+i)+14*math.sin(u*.017+i*2))*S
    for i,(c,e) in enumerate((('#c9cfcf','#8f9a9c'),('#b9bda0','#7f8a62'),('#7f9455','#4f6a34'))):
        d=ImageDraw.Draw(K[i]);niebo(d,0,pw,0,ph,(hx(cols[i][0]),hx(cols[i][1])))
        for _ in range((26,12,0)[i]): st(d,X(q.uniform(20,980)),q.uniform(20,360)*S,q.uniform(5,12)*S)
        if i==1:
            c0=(X(500),330*S)
            for j in range(26): a=j*2*math.pi/26;r0,r1=250*S,(430 if j%2 else 360)*S;d.polygon([(c0[0]+r0*math.cos(a-.05),c0[1]+r0*math.sin(a-.05)),(c0[0]+r1*math.cos(a),c0[1]+r1*math.sin(a)),(c0[0]+r0*math.cos(a+.05),c0[1]+r0*math.sin(a+.05))],fill=hx('#d9b465'))
            d.ellipse([c0[0]-240*S,c0[1]-240*S,c0[0]+240*S,c0[1]+240*S],fill=hx('#e9cf8c'),outline=hx('#b98a3c'),width=int(6*S))
        if i==2:
            c0=(X(815),yg-60*S)
            for j in range(26): a=-math.pi*(j+.5)/26;r0,r1=(250*S,(560 if j%2 else 420)*S);w=.045;d.polygon([(c0[0]+r0*math.cos(a-w),c0[1]+r0*math.sin(a-w)),(c0[0]+r1*math.cos(a),c0[1]+r1*math.sin(a)),(c0[0]+r0*math.cos(a+w),c0[1]+r0*math.sin(a+w))],fill=hx('#e0a63e'))
            d.ellipse([c0[0]-236*S,c0[1]-236*S,c0[0]+236*S,c0[1]+236*S],fill=hx('#eec25a'),outline=hx('#a8741f'),width=int(6*S))
        P=[(X(u),hill(i,u)) for u in range(0,1001,20)];d.polygon(P+[(pw,ph),(0,ph)],fill=hx(c));d.line(P,fill=OUT,width=int(5*S))
        for _ in range(60): u=q.uniform(10,990);v=q.uniform(8,62)*S;d.line([(X(u),yg+v),(X(u+q.uniform(8,20)),yg+v-q.uniform(0,6)*S)],fill=hx(e),width=max(1,int(3*S)))
    # I: Turoń padł, król w masce słońca stoi na nim i trzyma wskazówkę
    d=ImageDraw.Draw(K[0]);c=(X(500),225*S);R=150*S;d.ellipse([c[0]-R*1.13,c[1]-R*1.13,c[0]+R*1.13,c[1]+R*1.13],fill=hx('#c9973a'),outline=OUT,width=int(5*S));d.ellipse([c[0]-R,c[1]-R,c[0]+R,c[1]+R],fill=hx('#e9dfc6'),outline=OUT,width=int(4*S));f=ImageFont.truetype(F+'cinzel-700.ttf',int(34*S))
    for j,t in enumerate(('XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI')): a=j*math.pi/6-math.pi/2;d.text((c[0]+R*.80*math.cos(a),c[1]+R*.80*math.sin(a)),t,font=f,fill=OUT,anchor='mm')
    postac(d,X(105),yg+22*S,hh*.92,'bocian','#8c2f22',1,ra=(.20,.86),la=(-.13,.90));postac(d,X(285),yg+2*S,hh*.86,'kot','#4d6a4c',1,ra=(.17,.90),la=(-.20,.84),dress=1);postac(d,X(895),yg+22*S,hh*.92,'koziol','#5a5f86',-1,ra=(.20,.86),la=(-.12,.90));postac(d,X(715),yg+2*S,hh*.86,'labedz','#c7b48a',-1,ra=(.17,.90),la=(-.20,.84),dress=1,c2='#8c2f22')
    turon(d,X(235),yg-32*S,hh*.70,1,-math.pi/2*.985,'lezy');hp=(X(520),c[1]-88*S);d.line([c,(c[0]-8*S,c[1]-78*S)],fill=OUT,width=int(13*S));d.line([c,(hp[0]+2*S,hp[1]-34*S)],fill=OUT,width=int(8*S));d.ellipse([c[0]-9*S,c[1]-9*S,c[0]+9*S,c[1]+9*S],fill=OUT)
    fy=yg-128*S;k=.90*hh;xk=X(402);postac(d,xk,fy,k,'slonce','#2f2a2c',1,ra=((hp[0]-xk)/k,(fy-hp[1])/k),la=(-.16,.56),c2='#c9973a')
    # II: Turoń wstaje
    d=ImageDraw.Draw(K[1]);postac(d,X(105),yg+24*S,hh*.88,'niedzwiedz','#7a5230',1,ra=(.19,.80),la=(-.10,.60),c2='#c9973a');postac(d,X(262),yg+4*S,hh*.80,'sowa','#6b6d50',1,ra=(.16,.76),la=(-.18,.80),dress=1);postac(d,X(895),yg+24*S,hh*.88,'lis','#8c2f22',-1,ra=(.19,.80),la=(-.10,.60),c2='#e9dfc6')
    turon(d,X(490),yg+34*S,hh*1.02,1,.05,'wstaje');postac(d,X(715),yg+30*S,hh*.62,'dziecko','#e9e2d0',-1,ra=(.19,.86),la=(-.12,.42),c2='#a8341f',dress=1)
    # III: idą za nim
    d=ImageDraw.Draw(K[2]);L=[('ksiezyc','#3f5570',0),('motyl','#a8562a',1),('wrona','#3a3a3e',0),('paw','#3d6f62',1),('dziecko','#e9e2d0',1)];xs=(78,212,345,468,574)
    for j,((mm,cc,ds),x) in enumerate(zip(L,xs)): h=hh*(.84 if mm!='dziecko' else .58);yy=.47 if mm!='dziecko' else .69;postac(d,X(x),yg+(26-4*(j%2)*3)*S,h,mm,cc,1,ra=(.125 if mm!='paw' else .10,yy),la=(-.125 if mm!='dziecko' else -.13,yy),dress=ds,sway=-.02)
    turon(d,X(728),yg+34*S,hh*.98,1,-.05,'idzie')
    for _ in range(52):
        u,v=q.uniform(10,990),q.uniform(4,58)*S;x,y=X(u),yg+v;cc=hx(('#ece2cc','#c9973a','#a8341f')[q.integers(3)]);[d.ellipse([x+7*S*math.cos(a)-4*S,y+7*S*math.sin(a)-4*S,x+7*S*math.cos(a)+4*S,y+7*S*math.sin(a)+4*S],fill=cc) for a in np.linspace(0,6.28,6)[:-1]];d.ellipse([x-3*S,y-3*S,x+3*S,y+3*S],fill=hx('#6b4a20'))
    r=hx('#8c2f22')
    for i,(x,t) in enumerate(zip(A,('TUROŃ PADNIE','TUROŃ WSTANIE','PO ŚNIEGU WIOSNA NASTANIE'))):
        im.paste(K[i],(x,y0));D0.rectangle([x-10*SS,y0-10*SS,x+pw+10*SS,yb+10*SS],outline=r,width=9*SS);D0.rectangle([x-1,y0-1,x+pw+1,yb+1],outline=OUT,width=2*SS);fs=48*SS
        while ImageFont.truetype(F+'cinzel-700.ttf',int(fs)).getlength(t)>pw*.97: fs*=.96
        D0.text((x+pw/2,H-band/2-m*.30),t,font=ImageFont.truetype(F+'cinzel-700.ttf',int(fs)),fill=hx('#4a2416'),anchor='mm')
    return im.resize((2048,768),Image.LANCZOS)
if __name__=='__main__':
    im=rysuj();im.save('/home/user/w/tmp/fresk.png');print(im.size)
