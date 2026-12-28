from things import *
def build():
    z=zone('dining',1024,24);x0,x1,z0,z1=10.,21.3,-.6,8.8;b=(x0,x1,z0,z1);H=5.4
    W=[win(p,1.7,3.7,.95,1,.7) for p in(13.0,18.2)];E_=[win(p,1.5,3.4,1.0,1,.6) for p in(1.6,)]+[op(5.7,1.7,3.2,d=.6)]
    R=room(*b,G,H,dict(s=W,e=E_,w=[op(4.,1.9,3.5,d=.3)],n=[op(19.6,1.2,2.6,d=.3)]),wall_='damg',low='panel',hd=1.05,fl='herr',ceil='coff',base='wood',wood='wood',topcut=None)
    poly('herr',(0,G,0),X,-Zz,sbox(21.88,-6.55,22.1,-4.85),q=.6)   # próg do sali luster
    for o in W: drapes('s',b,o,'velvet',G)
    drapes('e',b,E_[0],'velvet',G)
    # plafon: rama i żyrandole
    for a in(13.2,18.1): lathe('gold',a,G+H-.09,4.1,[(0,0),(.12,.01),(.3,.05),(.42,.09)],16)
    frame('trim',(0,G+H,0),X,Zz,11.4,1.0,8.5,6.4,[(p*2.4,v*2.2) for p,v in FR]);frame('gold',(0,G+H,0),X,Zz,11.7,1.3,7.9,5.8,[(p*1.,v*1.2) for p,v in FR])
    for a in(13.2,18.1): chandelier(a,G+2.75,4.1,.85,((1.,10),(.55,5)),2,1.15,1.35)
    prop('Chandelier_02',18.1,G+H-1.6,4.1,.3,1.6,1,'#6a6258',rz=.35);wieszak('iron',17.624,4.247,G+H-.25,G+H,1,.012);prop('Chandelier_02',13.2,G+.12,3.7,.3,1.6,1,'#6a6258',rz=1.3)
    # stół na 18 osób
    table(16.0,4.1,G,7.6,1.5,cloth='obrus');TY=G+.76;rect('biez',(12.25,TY+.004,4.34),X,-Zz,7.5,.48,era=2,lit='V',occ=0);q=np.random.default_rng(3)
    for i in range(8):
        a=12.62+i*.965
        for s in(-1,1):
            zc=4.1+s*1.12;e=3 if (i*3+(s>0))%4!=1 else 2;fall=e==3 and (i*5+(s>0)*2)%7==3
            prop('dining_chair_02',a,G,zc,PI if s>0 else 0,1.,2,'#7d766b')
            if i==0 and s>0:
                with obj('krz',a,G,zc,PI): prop('dining_chair_02',0,0,0,0,1.,1,'#7d766b')
            elif e==3: prop('dining_chair_02',a+(.3 if fall else 0),G+(.22 if fall else 0),zc+s*(.5 if fall else .12*((i%3)-1)),(PI if s>0 else 0)+(.6*((i%3)-1)),1.,1,'#7d766b',rx=1.5 if fall else 0)
            plate(a,TY,4.1+s*.52);plate(a,TY+.015,4.1+s*.52,'trim',2,.72);glassw(a+.17,TY,4.1+s*.34);glassw(a-.16,TY,4.1+s*.33,s=.8);lathe('jarw',a,TY+.03,4.1+s*.52,[(.045,0),(.03,.05),(.012,.10),(0,.12)],5,2)
            if (i+(s>0))%3==0: plate(a+.05,TY-.02,4.1+s*.45,'trim_' if False else 'trim',1,.9)
        osolid(a,2.98,.24,.22,0,G,G+.9,2);osolid(a,5.22,.24,.22,0,G,G+.9,2)
    for s,xx,zz in((-1,10.62,5.92),(1,20.15,4.1)): prop('ArmChair_01',xx,G,zz,s*-PI/2 if s>0 else PI/2,1.,3,'#402d24',sol=(.35,.35,1.))
    # zastawa: patery, świeczniki, pieczeń, owoce
    for i,a in enumerate((13.0,14.45,15.9,17.25,18.7)):
        if i%2==0:
            candelabra(a,TY,4.1,.52,5,.19,I=1.)
        else:
            lathe('brass',a,TY,4.1,[(.14,0),(.14,.02),(.03,.05),(.025,.18),(.05,.21),(.24,.25),(.26,.28),(.24,.27),(0,.24)],16,3)
            pile('food_apple_01' if i==1 else 'food_pomegranate_01',a,TY+.245,4.1,9,.15,seed=i);pile('food_pears_asian_01',a,TY+.29,4.1,4,.07,seed=i+9)
    bouquet(13.72,TY,4.1,1.,12,seed=3,vs=.55);bouquet(17.98,TY,4.1,1.,12,seed=5,vs=.55);prop('tea_set_01',12.45,TY,4.1,1.7,.72,2);prop('brass_goblets',19.45,TY,4.05,.4,.8,3,'#6d5d3c')
    for a in(15.15,16.6): lathe('brass',a,TY,3.95,[(.26,.0),(.26,.02),(.23,.03),(.0,.03)],16,2);put('roast',lathe_mesh([(0,-.07),(.06,-.066),(.10,-.045),(.128,-.012),(.13,.012),(.115,.040),(.08,.064),(.04,.074),(0,.078)],20),a,TY+.09,3.95,s=(1.4,1,.95),era=2)
    # kominek na północnej ścianie
    fireplace('n',b,14.6,G,2.0,1.45);mirror('n',b,14.6,G+1.62,1.5,2.5);zegarek(14.6,G+1.53,z0+.24,0,1.25,3,'mgreen');[candelabra(14.6+d,G+1.53,z0+.24,.42,3,.12) for d in(-.72,.72)]
    for p in(11.4,17.4): prop('GothicCabinet_01',p,G,z0+.42,0,1.05,3,'#7a7368',sol=(.86,.42,2.4))
    for p in(1.0+.2,7.2): prop('GothicCommode_01',x0+.36,G,p,PI/2,1.,3,'#7a7368',sol=(.6,.3,1.2));[candlestick(x0+.36,G+1.21,p+d,.34,2,1.) for d in(-.4,.4)]
    for s,p in(('w',2.),('w',6.4),('e',3.6),('e',7.8),('n',12.6),('n',16.5)): wscon(s,b,p,G+2.35,I=.9)
    prop('potted_plant_02',20.6,G,8.1,.5,1.6,2);prop('potted_plant_02',10.8,G,8.1,2.5,1.6,2)
    debrisroom(x0,x1,z0,z1,G,9,31);rubble(20.2,G,8.0,.9,20,h=.3,seed=77)
    for w in W: shaft(A3(w['p'],G+3.2,z1),A3(w['p'],G+3.2,z1)-MOON*4.6,1.5,2.6,.55)
    z.box=[x0,G,z0,x1,G+H,z1];z.cam=[15.6,G+1.9,4.1-.0];probes(x0,x1,z0,z1,(G+.8,G+1.8,G+3.4),1.7);mark('table',16.0,TY,4.1);mark('door_w',10.,G,4.);mark('door_n',19.6,G,z0);mark('door_e',x1,G,5.7)
    # ---- kredens (pokój służby) -----
    a0,a1,c0,c1=10.,21.3,-8.8,-1.2;bb=(a0,a1,c0,c1);K=3.4
    hole=sbox(11.0,2.2,16.6,3.9)   # otwór klatki schodowej (x, -z)
    room(*bb,G,K,dict(s=[op(19.6,1.2,2.6,d=.3)],e=[win(-5.2,1.3,1.9,1.0,.18,.5)],n=[win(p,1.3,1.9,1.0,.18,.5) for p in(13.4,18.)]),wall_='plaster',low='tiles',hd=1.5,fl='tiles',ceil='plaster',base=None,corn=None,panels=False,gold_='wood',kind='stone',fcut=hole,head=False,door_cas='wood',win_cas='wood')
    floor(a0,a1,c0,-3.9,G,3,'stone');floor(a0,a1,-2.2,c1,G,3,'stone');floor(a0,11.0,-3.9,-2.2,G,3,'stone');floor(16.6,a1,-3.9,-2.2,G,3,'stone')
    # schody w dół do kuchni: od x=16.6 (góra) do x=11.6 (y=-2.6 w kuchni)
    flight(11.2,16.6,-3.9,-2.2,B_,G,22,1,'flag',ri='flag') if False else flight(11.4,16.6,-3.9,-2.2,B_,G,20,1,'stone',ri='stone')
    for zz,Uu,O in((-2.2,-X,(16.6,B_,-2.2)),(-3.9,X,(11.0,B_,-3.9))): rect('plaster',O,Uu,Y,5.6,G-B_);solid(11.0,16.6,zz-.05,zz+.05,G,G+1.05)
    rect('plaster',(11.0,B_+2.4,-2.2),-Zz,Y,1.7,G-B_-2.4);
    balustrade((11.0,G,-2.2),(16.6,G,-2.2),'iron','wood',posts=False,step=.32,sol=False);balustrade((11.0,G,-3.9),(16.6,G,-3.9),'iron','wood',posts=False,step=.32,sol=False);balustrade((11.0,G,-2.2),(11.0,G,-3.9),'iron','wood',posts=False,step=.32)
    for p,w in((-6.6,2.2),(-3.0,0)):
        if w: bookcase(a0+.2,p,G,w,2.5,PI/2,.36,'wood',empty=1.,first=.8)
    for i in range(3): bookcase(12.2+i*2.6-.2+(.9 if i else 0),c0+.2,G,1.5,2.5,0,.34,'wood',empty=1.,first=.85) if i!=0 else bookcase(11.2,c0+.2,G,1.6,2.5,0,.34,'wood',empty=1.,first=.85)
    for i in range(26): xx=(10.55+q.random()*1.3) if i%2 else(a0+.2);zz=c0+.2 if i%2 else -7.5+q.random()*1.8;plate(xx,G+(.87 if i%2 else .82)+.42*int(q.integers(4)),zz,'trim',3 if i%3 else 2,.8)
    table(18.6,-5.6,G,2.6,1.1,.86,'plank');prop('brass_goblets',18.2,G+.86,-5.6,.4,.9,3,'#6d5d3c');prop('tea_set_01',19.1,G+.86,-5.5,1.2,.8,2);candlestick(18.8,G+.86,-5.9,.2,2,1.2);table(20.75,-8.35,G,.70,.46,.82,'plank');candlestick(20.62,G+.82,-8.3,.2,2,1.);prop('jug_01',20.90,G+.82,-8.36,.6,1.0,3,'#8a8478')
    lathe('iron',18.6,G+K-1.0,-5.6,[(.01,0),(.01,1.)],5);prop('lantern_chandelier_01',18.6,G+K-.05,-5.6,.3,1.2,3,'#6a6258');[lit(18.6+.22*math.cos(k*2.1),G+K-1.0+.1,-5.6+.22*math.sin(k*2.1),1.1) for k in range(3)]
    debrisroom(17,21,-8.4,-1.8,G,4,41);pr=cur().probes;probes(a0,a1,c0,c1,(G+.8,G+1.8,G+3.4),2.4)
    shell(11.0,16.6,-3.9,-2.2,B_,G,{},.3,top=False,bot=True) if False else None
    hidden((10.9,B_-.02,-2.1),X,-Zz,5.9,1.9);mark('pantry',18.6,G,-3.6)
    return z
if __name__=='__main__':
    import sys;build();finish(float(sys.argv[1]) if len(sys.argv)>1 else .5)
