# Odgłosy: klipy CC0 (ESC-50, VCSL, VSCO) i synteza → assets/s/sfx.mp3
from snd import *
from music import PC,I,A_,mel
import multiprocessing as mp
es=lambda n:ld(ES+n+'.wav')
def ons(x,n=5,L=.38,gap=.24,th=.28,pre=.012,near=.6):
    """wytnij pojedyncze uderzenia (kroki, krople)"""
    e=np.abs(x).max(1);k=int(.008*SR);E=np.convolve(e,np.ones(k)/k,'same')[::64];m=E.max();d=np.maximum(0,np.diff(E,prepend=0));o=[];l=-9e9;q=int(gap*SR/64)
    for i in range(len(E)):
        if E[i]>m*th and i-l>q and E[i]>=E[max(0,i-q//3):i+1].max()*.999 and (i<6 or E[i-6]<E[i]*.8): o.append(max(0,i-10)*64);l=i
    S=[]
    for i in o:
        a=max(0,i-int(pre*SR));y=x[a:a+int(L*SR)]
        if len(y)>.6*L*SR: S.append(fade(y,.003,.12))
    if not S: return [fade(x[:int(L*SR)])]
    r=np.array([rms(s) for s in S]);md=np.median(r);S=[S[i] for i in np.argsort(np.abs(np.log(r/md+1e-9)))[:n]];return S
def lay(*L):
    """warstwy: (x, t, g)"""
    n=max(int(t*SR)+len(x) for x,t,g in L);B=np.zeros((n,2),'f4')
    for x,t,g in L: mix(B,x,t,g)
    return B
def sw(f0_,f1,t,a=.005,r=.3,p=1.):
    n=int(t*SR);k=np.linspace(0,1,n);f=f0_*(f1/f0_)**(k**p);y=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-k*t/r)*np.minimum(1,k*t/a);return np.stack([y,y],1).astype('f4')
def bell_(f,t,parts=((1,1),(2.0,.6),(2.76,.45),(5.4,.25),(8.9,.12)),seed=0):
    r=np.random.default_rng(seed);n=int(t*SR);k=np.arange(n)/SR;y=sum(g*np.sin(2*np.pi*f*p*(1+r.normal(0,.004))*k+r.random()*6)*np.exp(-k*(2.2+p*1.8)/t*1.6) for p,g in parts);return np.stack([y,y],1).astype('f4')*.4
def grain(t,lo,hi,n,seed,sh=.03):
    r=np.random.default_rng(seed);B=sil(t+.2)
    for i in range(n): L=sh*(.5+r.random());x=flt(noise(L,seed*100+i),lo,hi);w=np.hanning(len(x))[:,None];mix(B,x*w,r.random()*t,r.random()**2,r.random()*.8-.4)
    return B
F={}
def sfx(n,pkv=.8,br=64,r=None):
    def d(f): F[n]=(f,pkv,br);return f
    return d
def steps(n,src,k=5,L=.36,hp=60,lp=None,g=.6,pr=1.,**a):
    def f():
        S=[]
        for s in src: S+=ons(es(s),k,L,**a)
        r=np.array([rms(s) for s in S]);S=[S[i] for i in np.argsort(np.abs(np.log(r/np.median(r))))[:k]];return [nm(flt(pit(s,pr),hp,lp),1.)*(1 if 1 else 0) for s in S]
    F[n]=(f,g,64)
steps('st',['3-94343-A-25','5-244310-A-25'],6,.34,70);steps('wo',['4-198962-A-25','4-198962-B-25'],6,.36,60);steps('gr',['3-94342-A-25','4-117630-A-25'],6,.40,80);steps('zw',['3-94344-A-25'],6,.38,90);steps('sn',['5-263490-A-25'],6,.42,90);steps('lo',['5-263491-A-25'],5,.36,70);steps('ca',['5-234855-A-25'],5,.36,50);steps('wa',['1-50623-A-15','3-164595-A-15'],4,.5,120)
@sfx('ze',.6)
def _(): A=PC(VC,'Idiophones/Struck Idiophones/Brake Drum/*.wav');W_=ons(es('4-198962-A-25'),5,.3);return [lay((nm(W_[i%len(W_)]),0,.7),(fade(flt(pit(ld(A[i%len(A)]),.42+.05*(i%3)),120,2600)[:int(.9*SR)],.002,.6),.0,.25)) for i in range(5)]
@sfx('silk',.5)
def _(): return [flt(grain(.55+.1*i,1400,7500,70,31+i,.045),900)*np.hanning(int((.75+.1*i)*SR))[:,None].repeat(2,1)[:len(grain(.55+.1*i,1400,7500,1,1))] if 0 else flt(grain(.55+.1*i,1400,7500,80,31+i,.05),900) for i in range(4)]
@sfx('hoof',.75)
def _():
    w=PC(VC,'Idiophones/Struck Idiophones/Woodblock/*_mp*.wav')+PC(VC,'Idiophones/Struck Idiophones/Claves/*mf*.wav');S=ons(es('3-94343-A-25'),4,.3);o=[]
    for i in range(4): o.append(lay((flt(pit(ld(w[i%len(w)]),.36+.05*(i%3)),60,2400),0,.8),(nm(S[i%len(S)]),.012,.45),(sw(95,48,.28,.003,.09),0,.8)))
    return o
@sfx('bell',.5)
def _(): P=[p for p in PC(VS,'Miscellania Raw/Misc 2/sleighbell*_hit*.wav')];return [fade(flt(pit(ld(p),.72+.06*i),300,9000)[:int(.9*SR)],.002,.4) for i,p in enumerate(P[:5])]
@sfx('clack',.95)
def _():
    s=PC(VS,'VSCO 1 Percussion/varWood/slapstick*.wav')+PC(VC,'Idiophones/Struck Idiophones/Slapstick/*.wav');w=PC(VC,'Idiophones/Struck Idiophones/Woodblock/*_f*.wav');l=PC(VS,'VSCO 1 Percussion/varWood/log_drum/slitdrum0_ff_*.wav');o=[]
    for i in range(4): o.append(rev(lay((flt(pit(ld(s[i%len(s)]),.55+.05*i),150,5200)[:int(.5*SR)],0,.9),(pit(ld(w[i%len(w)]),.48+.05*i)[:int(.4*SR)],.003,.8),(pit(ld(l[i%len(l)]),.75)[:int(.5*SR)],.002,.45),(nm(pit(ld(w[(i+1)%len(w)]),.62)[:int(.25*SR)]),.075+.012*i,.28)),.5,.12))
    return o
@sfx('snort',.8)
def _(): x=es('5-261464-A-23');p=es('3-257858-A-2');return [fade(pit(cut(x,.2,2.),.72),.05,.4),lay((fade(pit(cut(x,2.2,3.8),.66),.05,.4),0,1.),(fade(flt(pit(cut(p,.3,1.4),.55),60,2500),.05,.3),.1,.6))]
@sfx('roar',1.)
def _():
    a=es('5-194899-A-3');b=es('1-202111-A-3');x=es('5-261464-A-23');y=lay((flt(pit(cut(a,.4,2.6),.52),40),0,1.),(flt(pit(cut(b,.2,2.6),.45),35),.05,.9),(flt(pit(cut(x,.3,2.),.5),60),.0,.5));y=np.tanh(nm(y)*3.2);return [fade(rev(flt(y,45,5200),1.6,.3),.06,.9)]
@sfx('oddech',.6)
def _(): x=es('5-261464-A-23');y=pit(x,.70);L=min(6.,len(y)/SR-1.);return [('L',L,flt(loopx(fade(y,.6,.9),L,.9),70,3800))]
@sfx('lampup',.8)
def _(): n=noise(1.3,8);t=np.linspace(0,1.3,len(n));e=np.minimum(1,t/.05)*np.exp(-t*3.2);a=flt(n,180,1500)*e[:,None];b=flt(n,1500,6500)*(np.minimum(1,t/.18)*np.exp(-t*6))[:,None];g=I('glass').note(mid('A5'),.5,.4,.9);return [lay((a,0,1.3),(b,0,.5),(sw(140,52,.5,.01,.16),0,.8),(fade(g,.15,.8),.02,.22),(bell_(2400,.35,seed=4),.0,.06))]
@sfx('lampdn',.6)
def _(): n=noise(.5,9);t=np.linspace(0,.5,len(n));return [lay((flt(n,250,1800)*(np.exp(-t*11))[:,None],0,1.),(bell_(1900,.25,seed=5),.02,.12),(sw(90,45,.3,.005,.08),0,.6))]
@sfx('blow',.8)
def _(): n=noise(1.1,10);t=np.linspace(0,1.1,len(n));return [lay((flt(n,500,3600)*(np.minimum(1,t/.06)*np.exp(-np.maximum(0,t-.16)*9))[:,None],0,1.),(flt(n,80,420)*(np.minimum(1,t/.1)*np.exp(-t*4))[:,None],0,1.4))]
@sfx('fizz',.45)
def _(): return [flt(grain(.35,2500,9000,60,77,.012),1800)]
@sfx('door',.85)
def _():
    S=[('4-132839-A-33',.0,2.6,.8),('3-94355-A-33',.0,2.6,.72),('4-107117-A-33',.0,2.4,.7)];T=ons(es('2-133889-A-30'),3,.5);o=[]
    for i,(n,a,b,p) in enumerate(S): x=es(n);o.append(rev(lay((flt(pit(cut(x,a,b),p),70),0.05,.9),(nm(pit(T[i%len(T)],.6)),0,.4)),1.1,.18))
    return [fade(x[:int(3.4*SR)],.004,.8) for x in o]
@sfx('trzask',1.)
def _(): T=ons(es('2-133889-A-30'),2,.6);x=es('2-118624-A-30');return [rev(lay((nm(pit(T[0],.45)),0,1.),(nm(pit(T[-1],.6)),.02,.7),(sw(75,34,.9,.004,.25),0,1.),(flt(noise(.25,3),200,2500)*np.exp(-np.linspace(0,.25,int(.25*SR))*22)[:,None],0,.8)),2.6,.42)]
@sfx('locked',.7)
def _(): x=es('5-250026-A-30');S=ons(x,4,.22,.12);return [lay(*[(nm(S[i%len(S)]),.0+.13*i,.8-.1*i) for i in range(4)],(bell_(900,.2,seed=7),.02,.12),(bell_(1100,.2,seed=8),.16,.10))]
@sfx('thud',.9)
def _(): T=ons(es('2-133889-A-30'),1,.4);return [lay((sw(110,40,.4,.003,.11),0,1.),(flt(nm(pit(T[0],.5)),40,900),0,.7),(grain(.25,500,4000,20,5,.02),.03,.15))]
@sfx('splash',.9)
def _(): return [lay((nm(pit(es('3-164593-A-15'),.75))[:int(2.6*SR)],0,1.),(nm(pit(es('3-164592-A-15'),.6))[:int(2.6*SR)],.05,.7),(sw(90,35,.6,.004,.2),0,.6))]
@sfx('fall',.9)
def _(): n=noise(1.1,12);t=np.linspace(0,1.1,len(n));T=ons(es('2-133889-A-30'),1,.5);return [rev(lay((flt(n,200,1200)*(t**2)[:,None]*.8,0,.8),(nm(pit(T[0],.42)),.95,1.),(sw(90,34,.7,.003,.18),.95,1.)),1.4,.25)]
@sfx('burn',.75)
def _(): x=es('3-145774-A-12');c=PC(VC,'Idiophones/Struck Idiophones/Suspended Cymbal 1/susCymb1_roll_*.wav');y=ld(c[0])[:int(1.8*SR)][::-1];t=np.linspace(0,1,int(2.2*SR));return [fade(lay((nm(cut(x,.3,2.5))*(np.sin(np.pi*t[:len(cut(x,.3,2.5))])**.6)[:,None],0,1.),(fade(nm(y),.4,.3),.0,.25),(flt(noise(2.2,14),900,5000)*(np.sin(np.pi*t)**2)[:,None],0,.35),(fade(I('glass').note(mid('D5'),1.4,.4,.8),.4,.8),.2,.25)),.05,.5)]
@sfx('serce',.9)
def _(): return [flt(lay((sw(72,38,.3,.006,.075),0,1.),(sw(58,34,.32,.008,.085),.24,.8)),25,240)]
@sfx('cue_near',.85)
def _():
    B=sil(2.8)
    for i,m in enumerate(('C#5','D5','G#5','A5')): x=I('vlnT').note(mid(m),1.2,.8,.7);t=np.minimum(1,np.arange(len(x))/SR/.9)**2;mix(B,x*t[:,None],0,.5,i*.3-.45)
    mix(B,sw(60,38,1.6,.6,.8),0,.8);mix(B,flt(noise(1.2,4),400,2600)*(np.linspace(0,1,int(1.2*SR))**3)[:,None],0,.25);return [fade(rev(B,1.8,.3),.01,.8)]
@sfx('cue_reveal',.75)
def _():
    B=sil(3.4);c=PC(VC,'Idiophones/Struck Idiophones/Suspended Cymbal 1/susCymb1_bow_*.wav');mix(B,fade(pit(ld(c[2]),.8)[:int(2.4*SR)],.02,1.2),0,.45)
    for m in('D2','D#2','A2'): mix(B,I('up').note(mid(m),2.4,.7,.8),0,.6)
    for i,m in enumerate(('F6','E6')): mix(B,fade(I('glass').note(mid(m),1.8,.5,1.),.2,1.),0.05,.25,i-.5)
    mix(B,sw(55,30,1.8,.01,.6),0,1.);return [fade(rev(B,2.4,.32),.002,1.)]
@sfx('cue_spot',1.)
def _():
    B=sil(3.2)
    for i,m in enumerate(('D3','D#3','A3','G#3')): mix(B,I('hnS').note(mid(m),.5,1.,.4),0,.8,i*.3-.5);mix(B,I('vlnT').note(mid(m)+24,1.6,.95,.9),0,.45,.5-i*.3)
    D=PC(VC,'Membranophones/Struck Membranophones/Bass Drum 1/BDrumNew_hit_v7*.wav');mix(B,ld(D[0])[:int(2.*SR)],0,1.);mix(B,ld(D[0])[:int(1.5*SR)],.34,.8);T=PC(VC,'Membranophones/Struck Membranophones/Timpani 1/Timpani2_Hit_v4*.wav');mix(B,ld(T[0])[:int(2.4*SR)],0,.6);return [fade(rev(B,1.6,.22),.001,.9)]
@sfx('cue_wake',.6)
def _(): B=sil(4.);x=es('3-112557-A-23');mix(B,fade(pit(cut(x,.2,1.7),.95),.05,.4),0,.9);[mix(B,I('gl').note(mid(m)+12,1.2,.4,.8),1.1+.55*i,.5) for i,m in enumerate(('A4','D5','F5'))];return [fade(rev(B,2.,.35),.01,1.)]
@sfx('cue_odkryc',.7)
def _(): B=sil(4.6);[mix(B,I('harp').note(mid(m),2.6,.5,.8),.10*i,.6,i*.15-.4) for i,m in enumerate(('D3','A3','D4','F4','A4','D5'))];[mix(B,fade(I('vla').note(mid(m),2.6,.4,1.2),.7,1.2),.1,.35) for m in('D4','F4','A4')];mix(B,I('gl').note(mid('A5'),1.5,.4,1.),.62,.5);return [fade(rev(B,2.6,.35),.002,1.2)]
@sfx('cue_zegar',.95)
def _(): B=sil(7.);T=I('tub');mix(B,pit(T.note(mid('D4'),5.,1.,1.5),.5),0,1.);mix(B,T.note(mid('D4'),4.,.9,1.5),0,.5);[mix(B,fade(I('vc').note(mid(m),3.5,.6,1.5),1.,1.5),.4,.4) for m in('D2','A2','D3')];mix(B,sw(50,28,3.,.01,1.),0,1.);return [fade(rev(B,3.2,.35),.002,2.)]
@sfx('scare_guest',1.)
def _():
    B=sil(3.4)
    for i in range(7): x=I('vlnS').note(74+i*2+i%3,.5,1.,.3);y=I('vlnT').note(80+i*1,1.6,1.,.5);k=np.arange(len(y));w=k*(1+.10*(k/len(k))**2);y=np.stack([np.interp(np.minimum(w,len(k)-1),k,y[:,c]) for c in(0,1)],1);mix(B,x,0,.5,i*.25-.8);mix(B,y.astype('f4'),0,.42,.8-i*.25)
    s=PC(VS,'VSCO 1 Percussion/varWood/slapstick*.wav');mix(B,ld(s[0])[:int(.6*SR)],0,.8);mix(B,sw(120,30,1.4,.002,.35),0,1.2);x=es('3-112557-B-23');mix(B,fade(pit(cut(x,.1,1.6),1.1),.01,.4),.15,.9);D=PC(VC,'Membranophones/Struck Membranophones/Bass Drum 1/BDrumNew_hit_v7*.wav');mix(B,ld(D[0])[:int(2.*SR)],0,1.);return [fade(rev(np.tanh(nm(B)*1.8),1.5,.22),.001,1.)]
@sfx('scare_turon',1.)
def _():
    B=sil(3.6);r=F['roar'][0]()[0];mix(B,nm(r),0,1.);c=F['clack'][0]();[mix(B,nm(c[i%4]),t,.9) for i,t in enumerate((0,.16,.30,.42,.55,.70))];D=PC(VC,'Membranophones/Struck Membranophones/Bass Drum 1/BDrumNew_hit_v7*.wav');mix(B,ld(D[0])[:int(2.*SR)],0,1.1)
    for i,m in enumerate(('A5','A#5','E6','F6')): mix(B,I('vlnT').note(mid(m),1.4,1.,.7),0,.4,i*.4-.6)
    return [fade(np.tanh(nm(B)*1.6),.001,1.1)]
@sfx('sanie',.5)
def _(): P=PC(VS,'Miscellania Raw/Misc 2/sleighbell*_hit*.wav');B=sil(5.5);r=np.random.default_rng(3);[mix(B,pit(ld(P[i%len(P)])[:int(.6*SR)],.9+.1*r.random()),i*.27+r.random()*.03,.6*np.sin(np.pi*min(1,(i*.27)/5))**1.2) for i in range(19)];return [fade(flt(B,250,7000),.3,.8)]
@sfx('smiech',.6)
def _(): return [fade(rev(flt(x,150,3800),1.6,.4),.05,.6) for x in(cut(es('3-118487-A-26'),0,2.4),cut(es('1-33658-A-26'),0,2.2),cut(es('3-119459-A-26'),0,2.2))]
@sfx('chichot',.75)
def _(): x=es('4-164243-A-26');return [fade(pit(cut(x,a,b),1.10),.03,.3) for a,b in((0,1.5),(1.7,3.2),(3.2,4.7))]
@sfx('kieliszki',.4)
def _(): return [lay(*[(bell_(2600+700*((i*3+k)%4),.7,((1,1),(2.31,.5),(3.9,.3)),seed=i*5+k),.0+.11*k,.8-.2*k) for k in range(2+i%2)]) for i in range(3)]
@sfx('sowa',.5)
def _():
    def h(f,t,v=0): n=int(t*SR);k=np.arange(n)/SR;y=np.sin(2*np.pi*np.cumsum(f*(1+.02*np.sin(2*np.pi*7*k)*v-.03*k/t))/SR)*np.sin(np.pi*k/t)**.5;return np.stack([y,y],1).astype('f4')
    return [flt(rev(lay((h(620,.75),0,1.),(h(600,.16),1.9,.5),(h(610,.16),2.15,.6),(h(640,1.3,1.),2.45,1.)),2.2,.45,2400),300,2600)]
@sfx('gust',.55)
def _(): return [fade(flt(cut(es(n),a,a+3.6),60,3500),1.2,1.6) for n,a in(('3-117504-A-16',.5),('5-117773-A-16',.4))]
@sfx('galaz',.6)
def _(): x=es('3-103401-A-33');return [flt(s,200) for s in ons(x,3,.3,.2)]
@sfx('kapie',.6)
def _(): return [rev(flt(s,300),1.8,.35)[:int(1.6*SR)] for s in ons(es('4-188293-A-15'),2,.4)+ons(es('3-156907-A-15'),2,.4)]
@sfx('kamyk',.4)
def _(): S=ons(es('3-94344-A-25'),3,.12);return [rev(lay(*[(flt(nm(pit(S[(i+k)%len(S)],1.5+.2*k)),900),.0+.11*k+.02*k*k,.8*.6**k) for k in range(4)]),1.4,.4)[:int(1.5*SR)] for i in range(2)]
@sfx('skrzyp',.6)
def _(): return [fade(flt(pit(cut(es(n),0,1.7),p),80),.03,.4) for n,p in(('1-51805-A-33',.7),('1-51805-C-33',.62),('1-51805-E-33',.75),('2-123712-A-33',.7),('4-107120-A-33',.65))]
@sfx('nafta',.5)
def _():
    # bulgot z blaszanej bańki: pęcherze o rosnącym tonie, blacha i strużka
    r=np.random.default_rng(5);n=int(2.2*SR);x=np.zeros((n,2),'f4');t0=.12
    while t0<1.7:
        d=.05+.05*r.random();k=np.arange(int(d*SR))/SR;f0=(260+260*r.random())*(1+.35*t0/1.7);y=np.sin(2*np.pi*(f0*k+f0*1.6*k*k/d*.5))*np.exp(-k/d*4.2)*np.minimum(1,k/.003);i=int(t0*SR);p_=.35+.3*r.random();x[i:i+len(y),0]+=y*(1-p_);x[i:i+len(y),1]+=y*p_;t0+=.055+.09*r.random()+(.10 if r.random()<.25 else 0)
    s_=r.normal(0,1,(n,2)).astype('f4');k=np.arange(n)/SR;s_*=(np.minimum(1,k/.15)*np.clip((1.9-k)/.3,0,1)*.05)[:,None]
    return [rev(lay((flt(x,140,2600),0,1.),(flt(s_,900,5200),0,1.)),.5,.16)[:int(2.3*SR)]]
@sfx('garnek',.5)
def _(): P=PC(VC,'Idiophones/Struck Idiophones/Brake Drum/*.wav');return [rev(lay((pit(ld(P[i]),.55+.1*i)[:int(1.2*SR)],0,.8),(pit(ld(P[i+1]),.7)[:int(.9*SR)],.13,.4)),1.2,.3)[:int(2.*SR)] for i in range(2)]
@sfx('kroki',.55)
def _(): return [fade(flt(pit(es(n),.9),50,1500),.2,.8)[:int(4.4*SR)] for n in('1-155858-A-25','1-155858-D-25')]
@sfx('kartka',.5)
def _(): return [lay((flt(grain(.28,900,8000,60,41+i,.03),700),0,1.),(flt(noise(.09,i),1500,7000)*np.exp(-np.linspace(0,.09,int(.09*SR))*40)[:,None],.22,.5)) for i in range(2)]
@sfx('tyka',.5)
def _(): x=es('4-198965-A-38');S=ons(x,2,.2,.3);a,b=nm(S[0]),nm(S[-1]);B=sil(2.);[mix(B,flt(pit(a if k%2==0 else b,.8 if k%2==0 else .72),90,6000),k*.5,.8) for k in range(4)];return [('L',2.,B)]
@sfx('tyka_w',.8)
def _(): x=es('1-35687-A-38');S=ons(x,2,.35,.4);l=PC(VS,'VSCO 1 Percussion/varWood/log_drum/slitdrum0_mp_*.wav');B=sil(3.);[mix(B,lay((nm(pit(S[k%len(S)],.5)),0,.7),(pit(ld(l[k]),.5+.06*(k%2))[:int(.6*SR)],0,.5),(sw(80,45,.3,.003,.08),0,.6)),k*1.5,.8) for k in range(2)];return [('L',3.,B)]
@sfx('bije',1.,80)
def _(): T=I('tub');x=pit(T.note(mid('D4'),6.,1.,2.),.5);y=ld(PC(VS,'Miscellania Raw/Misc 1/cymb_gong.wav')[0]);k=np.arange(int(7*SR))/SR;b=sum(g*np.sin(2*np.pi*73.4*p*k+i)*np.exp(-k*d) for i,(p,g,d) in enumerate(((1,1.,.35),(2.,.9,.5),(2.4,.5,.7),(3.,.45,.8),(4.02,.4,1.1),(5.3,.25,1.6),(6.7,.2,2.2),(8.1,.12,3.))));b=np.stack([b,b],1).astype('f4')*.3*np.minimum(1,k/.003)[:,None];return [fade(rev(lay((x,0,.7),(b,0,1.),(fade(pit(y,.7)[:int(4*SR)],.01,3.),0,.15)),3.,.25),.001,2.5)[:int(7.*SR)]]
@sfx('zebatki',.75)
def _(): x=es('3-139958-A-37');P=PC(VC,'Idiophones/Struck Idiophones/Ratchet/Ratchet1_Crank*.wav');return [lay((nm(pit(cut(x,.1,3.),.8)),0,.8),(pit(ld(P[0]),.6)[:int(2.5*SR)],.2,.5))]
@sfx('nakrec',.8)
def _(): P=PC(VC,'Idiophones/Struck Idiophones/Ratchet/Ratchet2_Crank*.wav');return [rev(lay((nm(pit(ld(P[i%len(P)]),.5))[:int(1.3*SR)],0,.9),(sw(70,45,.4,.01,.12),0,.5)),1.4,.25)[:int(1.8*SR)] for i in range(2)]
@sfx('garnki',.95)
def _():
    P=PC(VC,'Idiophones/Struck Idiophones/Brake Drum/*.wav')+PC(VC,'Idiophones/Struck Idiophones/Cowbells/*Normal*.wav')+PC(VC,'Idiophones/Struck Idiophones/Anvil/*.wav');o=[]
    for q in range(2): r=np.random.default_rng(q+1);o.append(rev(lay(*[(pit(ld(P[r.integers(len(P))]),.4+.5*r.random())[:int(1.1*SR)],r.random()**1.6*.9,.4+.6*r.random()) for _ in range(9)]),1.6,.3)[:int(2.6*SR)])
    return [fade(x,.001,.8) for x in o]
@sfx('szklo',.85)
def _(): return [fade(flt(cut(es(n),0,2.),200),.002,.6) for n in('2-141563-A-39','3-203374-A-39','3-203375-A-39')]
@sfx('chrup',.6)
def _(): return [flt(s,500) for s in ons(es('3-203371-A-39'),2,.35)+ons(es('4-204777-A-39'),2,.35)]
@sfx('lustro',.9)
def _(): a=ons(es('3-103401-B-33'),3,.5);g=[es('3-203377-A-39'),es('2-173559-A-39'),es('5-233605-A-39')];return [rev(lay((flt(nm(pit(a[i%len(a)],1.4)),500),0,1.),(flt(nm(g[i])[:int(1.1*SR)],1500),.03,.35),(bell_(3100+400*i,.9,seed=20+i),.01,.25)),1.7,.3)[:int(2.4*SR)] for i in range(3)]
@sfx('lod',.85)
def _():
    o=[]
    for i in range(3):
        n=int(.5*SR);k=np.arange(n)/SR;f=180+2600*np.exp(-k*(26+6*i));y=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-k*9);c=np.stack([y,y],1).astype('f4');a=ons(es('3-103401-C-33'),3,.4);o.append(rev(lay((c,0,.8),(nm(pit(a[i%len(a)],.8)),0,.8),(sw(85,36,.8,.003,.25),0,.8)),2.2,.35)[:int(2.8*SR)])
    return o
@sfx('puka',.8)
def _(): return [flt(cut(es('2-133889-A-30'),0,2.6),50),flt(cut(es('3-144510-A-30'),0,2.),50)]
@sfx('plyta',.9)
def _(): x=ld(PC(VS,'Miscellania Raw/Misc 1/brick_scrape.wav')[0]);y=pit(x,.55);n=flt(noise(len(y)/SR,6),30,140);return [fade(rev(lay((nm(y),0,.9),(n[:len(y)]*2,0,.7)),2.4,.3),.1,1.)[:int(5.5*SR)]]
@sfx('zapal',.5)
def _(): n=noise(.7,17);t=np.linspace(0,.7,len(n));return [lay((flt(n,1200,7000)*(np.minimum(1,t/.02)*np.exp(-t*9))[:,None],0,1.),(flt(n,200,900)*(np.minimum(1,t/.1)*np.exp(-t*6))[:,None],.05,.9))]
@sfx('sygnal',.35)
def _(): n=int(.55*SR);k=np.arange(n)/SR;y=np.sin(2*np.pi*1000*k)*np.minimum(1,k/.01)*np.minimum(1,(.55-k)/.01);return [np.stack([y,y],1).astype('f4')]
@sfx('wibruje',.6)
def _(): n=int(1.9*SR);k=np.arange(n)/SR;g=((k%1.)<.45)*1.;y=signal.square(2*np.pi*165*k)*.4+np.sin(2*np.pi*165*k)*.6;y=y*np.convolve(g,np.ones(400)/400,'same');return [flt(np.stack([y,y],1).astype('f4'),90,1400)]
@sfx('oklaski',.6)
def _(): return [fade(cut(es('3-130330-A-22'),0,4.6),.3,1.4)]
@sfx('kur',.6)
def _(): return [fade(rev(flt(es('3-163288-A-1')[:int(3.2*SR)],200,5000),2.4,.45),.02,.8)]
@sfx('ptaki',.45)
def _(): x=es('2-122616-A-14');y=lay((x,0,1.),(es('4-182795-A-14'),.5,.6));L=4.;return [('L',L,flt(loopx(y,L,.9),500))]
@sfx('lopot',.55)
def _(): return [lay(*[(flt(noise(.07,i*10+k),200,2600)*np.hanning(int(.07*SR))[:,None],k*(.075+.004*i),.9*.93**k) for k in range(10)]) for i in range(2)]
@sfx('szafa',.65)
def _(): x=es('1-51805-G-33');return [lay((fade(pit(cut(x,0,1.3),.6),.03,.3),0,.7),(nm(pit(ons(es('2-133889-A-30'),1,.3)[0],.75)),.9,.5))]
@sfx('wiatr',.5)
def _(): a,b=es('3-117504-A-16'),es('3-117504-B-16');B=sil(9.6);mix(B,fade(a,.1,.8),0);mix(B,fade(b,.8,.1),4.2);y=flt(B,40,2600);L=8.4;return [('L',L,loopx(y,L,.8))]
@sfx('dron',.55)
def _():
    L=24.;B=sil(L+4)
    for m,t,g in(('D1',0,.8),('A1',6,.5),('D1',12,.8),('D#1',18,.55)): x=I('cb').note(mid(m)+12*(m=='D1' or m=='D#1'),6.5,.3,2.);mix(B,fade(pit(x,.5)[:int(8.5*SR)],2.,2.5),t,g)
    p=PC(VC,'Idiophones/Struck Idiophones/Gong 1/gong_scrape_mf.wav')[0];mix(B,fade(pit(ld(p),.4)[:int(10*SR)],3.,4.),3,.25);mix(B,fade(pit(ld(p),.3)[:int(10*SR)],3.,4.),14,.22);mix(B,flt(noise(L+4,21),30,160),0,.20);
    for t,m in((4,'F5'),(15,'E5')): mix(B,fade(I('glass').note(mid(m),5.,.4,2.),2.,2.),t,.07)
    return [('L',L,loopx(rev(B,3.,.4)[:int((L+4)*SR)],L,4.))]
@sfx('ogien',.4)
def _(): x=es('5-186924-A-12');L=4.;return [('L',L,loopx(x,L,.9))]
# ---------- duchy (src/duchy.js): rzeczy, które grają i ruszają się same ----------
def bend(x,P):
    """płynna zmiana wysokości: P = [(t, tempo)]"""
    t=np.arange(len(x))/SR;r=np.interp(t,[p[0] for p in P],[p[1] for p in P]);w=np.cumsum(r)-r[0];w=w[w<len(x)-1];return np.stack([np.interp(w,np.arange(len(x)),x[:,c]) for c in(0,1)],1).astype('f4')
@sfx('fort',.75,56)
def _():
    i=Inst(VC+'Chordophones/Zithers/Grand Piano, Steinway B/Sus/*.wav');o=[]
    for m in('G4','A#4','C#5','E5'): x=i.note(mid(m),2.6,.5,.6);o.append(fade(rev(flt(lay((x,0,.8),(pit(x,1.007),.004,.5),(ons(es('4-198962-A-25'),1,.12)[0],0,.10)),80,3400),1.3,.16),.002,1.)[:int(3.2*SR)])
    return o
@sfx('organy',.9,72)
def _():
    P=VC+'Aerophones/Edge-blown Aerophones/Pipe Organ/';q=Inst(P+'Quiet/*.wav');l=Inst(P+'Loud/*.wav');d=Inst(P+'Loud Pedal/*.wav');B=sil(8.);n=noise(6.6,31);t=np.linspace(0,1,len(n))
    for m,a,g in(('D3',0,.9),('A3',.45,.5),('D4',.55,.5),('F4',.62,.5),('A4',.70,.5),('C#5',.95,.6)): mix(B,l.note(mid(m),5.6-a,.8,.10,at=.05),a,g)
    mix(B,d.note(mid('D2'),5.8,.9,.12,at=.06),0,1.);[mix(B,q.note(mid(m),4.4,.7,.1,at=.08),1.1,.5) for m in('D5','G#5')];mix(B,flt(n,300,2400)*(np.minimum(1,t*30)*(.5+.5*t))[:,None],0,.12)
    y=bend(B,((0,1.),(3.9,1.),(5.7,.90),(8,.80)));k=np.arange(len(y))/SR;y=y*np.interp(k,(0,.05,4.4,5.9,6.6),(0,1,1,.28,0))[:,None];return [fade(rev(y[:int(6.6*SR)],3.2,.32),.01,1.5)[:int(8.2*SR)]]
@sfx('krzeslo',.8)
def _():
    x=ld(PC(VS,'Miscellania Raw/Misc 1/brick_scrape2.wav')[0]);y=nm(flt(pit(x,.95),160,3000))[:int(1.35*SR)];n=len(y);k=np.arange(n)/SR;r=np.random.default_rng(4);f=128+26*np.sin(k*5.1)+np.interp(k,np.linspace(0,1.4,40),r.normal(0,9,40));ph=np.cumsum(f)/SR;sq=((ph%1)**.35-.7);g=flt(np.stack([sq,sq],1).astype('f4'),240,2100);g=pk(g,620,9,3.);e=np.interp(k,(0,.06,.5,.62,.70,1.15,1.35),(0,1,.8,.25,.9,.7,0))[:,None];T=ons(es('2-133889-A-30'),1,.3)[0]
    return [rev(lay((y*e,0,.8),(nm(g)*e,.0,.42),(nm(pit(T,.8)),1.30,.55)),.9,.16)[:int(2.1*SR)]]
@sfx('dzwonek',.6)
def _():
    h=ld(PC(VC,'Idiophones/Struck Idiophones/Hand Bells, Nepalese/HB_3.wav')[0]);b=lay((fade(flt(h,500)[:int(1.5*SR)],.001,.8),0,.5),(bell_(1870,1.5,seed=61),0,.7),(bell_(2510,.8,seed=62),0,.25));B=sil(3.4)
    for i,(t,g) in enumerate(((0,1.),(.115,.7),(.235,.95),(.35,.6),(.475,.85),(.60,.5),(.735,.7),(.88,.4),(1.05,.5),(1.26,.3),(1.55,.22))): mix(B,pit(b,1+.004*(i%2)),t,g,.1*(-1)**i)
    return [fade(B,.001,1.2)]
@sfx('brzek',.5)
def _():
    # drobne dzwoneczki z czapki błazna: kulka obija się w środku, wysoko i cicho
    P=PC(VS,'Miscellania Raw/Misc 2/sleighbell*_hit*.wav');o=[]
    for v in range(4):
        r=np.random.default_rng(40+v);B=sil(1.5);n=4+v%3;t=0.
        for i in range(n):
            f=r.choice([3710,4180,4720,5330,5980]);mix(B,bell_(f*(1+r.normal(0,.006)),.55,((1,1),(1.47,.55),(2.09,.35),(2.9,.12)),seed=400+v*20+i),t,(.9-.12*i)*(.6+.4*r.random()),r.random()*.5-.25);t+=.028+.075*r.random()*(1+.5*i)
        mix(B,flt(pit(ld(P[v%len(P)]),1.75),2600,11000)[:int(.5*SR)],.0,.34);o.append(rev(fade(B[:int(1.0*SR)],.002,.5),1.2,.16)[:int(1.35*SR)])
    return o
@sfx('porcelana',.5)
def _(): W_=PC(VC,'Idiophones/Struck Idiophones/Claves/*v1*.wav');return [lay((bell_(3300+420*i,.16,((1,1),(1.62,.6),(2.7,.3)),seed=70+i),0,.7),(flt(pit(ld(W_[i%2]),1.9),1800)[:int(.1*SR)],0,.5),(flt(grain(.22,2600,8000,26,90+i,.014),2400),.03,.8)) for i in range(3)]
@sfx('pilka',.8)
def _(): return [lay((sw(190,72,.2,.002,.055),0,1.),(flt(noise(.03,71),700,3200)*np.exp(-np.linspace(0,1,int(.03*SR))*6)[:,None],0,.5),(sw(420,310,.12,.001,.03),0,.18))]
@sfx('ksiazka',.9)
def _(): T=ons(es('2-133889-A-30'),1,.4)[0];n=noise(.16,72);k=np.linspace(0,1,len(n));return [rev(lay((sw(130,46,.3,.002,.08),0,1.),(flt(nm(pit(T,.7)),60,1800),0,.7),(flt(n,500,5200)*np.exp(-k*7)[:,None],0,.7),(grain(.3,900,7000,24,73,.03),.05,.25)),.8,.14)[:int(1.1*SR)]]
@sfx('globus',.55)
def _():
    n=noise(4.6,74);k=np.arange(len(n))/SR;w=3.4*np.exp(-k*.42);ph=np.cumsum(w)/SR;a=(.45+.55*np.cos(2*np.pi*ph)**2)*np.minimum(1,k*14)*np.clip((4.5-k)/1.6,0,1)*(.35+.65*w/3.4);y=flt(n,140,900)*a[:,None];c=ons(es('1-51805-A-33'),3,.16);B=sil(5.);mix(B,y,0,1.3);last=-1
    for i in range(0,len(ph),220):
        if int(ph[i])!=last: last=int(ph[i]);mix(B,flt(nm(pit(c[last%len(c)],1.3)),300),i/SR,.35*np.clip((4.6-i/SR)/2,0,1))
    return [fade(B,.01,.4)[:int(4.8*SR)]]
@sfx('zegary',.7)
def _():
    B=sil(6.);r=np.random.default_rng(8);x=es('4-198965-A-38');S=ons(x,2,.12,.2)
    for c in range(7):
        T=.21+.05*r.random()+.07*c%.3;t=.12*c;p=.8+.12*c;pa=r.random()*1.4-.7
        while t<3.9: mix(B,flt(pit(nm(S[int(t/T)%len(S)]),p),200),t,.34*min(1,.35+t/2.6),pa);t+=T
    for c,(f,T,t0) in enumerate(((980,.62,.7),(1310,.47,1.),(760,.8,.9),(1730,.39,1.4),(1130,.55,1.7),(590,.95,1.2))):
        t=t0
        while t<3.9: mix(B,bell_(f,1.1,seed=80+c),t,.38*min(1,.4+t/3.),(c-2.5)*.28);t+=T
    q=int(4.*SR);y=B[:q].copy();y[-int(.012*SR):]*=np.linspace(1,0,int(.012*SR))[:,None];return [rev(y,1.7,.24)[:int(5.6*SR)]]
@sfx('buja',.5)
def _(): return [fade(flt(pit(cut(es('1-51805-%s-33'%c),a,a+.62),p),160,4200),.05,.2) for c,a,p in(('B',.1,1.12),('D',.2,.98))]
@sfx('kolys',.55)
def _():
    S=ons(es('4-198962-B-25'),4,.3);o=[]
    for i,(c,a,p) in enumerate((('A',.1,.62),('E',.2,.58),('F',.1,.66))): o.append(lay((flt(nm(pit(S[i%len(S)],.72)),50,1400),0,.75),(fade(flt(pit(cut(es('1-51805-%s-33'%c),a,a+.34),p),90,1900),.04,.2),.05,.42)))
    return o
@sfx('kaszel',.7)
def _(): return [fade(flt(pit(cut(es(n),a,b),1.09),170,6500),.006,.12) for n,a,b in(('2-87794-A-24',0,.86),('2-87795-A-24',0,1.30),('2-87799-A-24',.36,2.16))]
@sfx('stuk',.55)
def _(): W_=[flt(pit(ld(p),1.25),500)[:int(.14*SR)] for p in PC(VC,'Idiophones/Struck Idiophones/Woodblock/wood_click_pp*.wav')+PC(VC,'Idiophones/Struck Idiophones/Woodblock/wood_click_mp.wav')];return [lay(*[(nm(W_[i%len(W_)]),t,g) for i,(t,g) in enumerate(((0,.6),(.075,.7),(.145,.8),(.21,1.),(.80,.6),(.872,.7),(.94,.8),(1.0,1.)))])]
@sfx('wydech',.6)
def _():
    o=[]
    for i in range(2): n=noise(1.25,76+i);k=np.linspace(0,1,len(n));y=pk(pk(pk(flt(n,260,5200),560+60*i,11,2.),1450,9,2.6),2700,7,3.);o.append(fade(y*(np.sin(np.pi*k**.62)**1.4)[:,None],.05,.2))
    return o
# ---------- nowy Turoń, drzwi, klucze ----------
@sfx('rzez',.85)
def _():
    # charkot: pojedyncze uderzenia krtani, coraz gęstsze, przez gardło
    o=[]
    for v in range(3):
        r=np.random.default_rng(610+v);T=1.8+.25*v;B=sil(T+.5);t=.05;f0=(22,28,25)[v]
        while t<T:
            k=t/T;e=np.sin(np.pi*min(1.,k*1.2)**.75) if k<.72 else max(0.,(1-k)/.28*.62)
            n=noise(.05,int(700+t*911)+v*31);mix(B,n*np.exp(-np.arange(len(n))/SR*105)[:,None],t,float(max(.05,e))*(.55+.7*r.random()));t+=1/max(9.,f0*(1+.6*k+.20*r.normal()))
        y=pk(pk(pk(flt(B,110,3800),600+70*v,16,3.5),1180,13,4.),2450,9,4.);g=flt(pit(es(('1-20545-A-28','1-27403-A-28','2-110417-A-28')[v])[:int(1.5*SR)],.6),60,1500)
        o.append(rev(fade(lay((nm(y),0,1.),(nm(g)[:int((T+.3)*SR)],0,.34)),.10,.5),1.3,.22)[:int((T+.8)*SR)])
    return o
@sfx('wech',.8)
def _():
    # mokre wciąganie powietrza, urywane jak u zwierzęcia
    o=[]
    for v,Q in enumerate((((0,.16,.6),(.21,.16,.75),(.44,.62,1.)),((0,.2,.7),(.30,.18,.6),(.55,.17,.6),(.80,.5,1.)),((0,.55,.9),(.72,.22,.7),(1.0,.5,1.)))):
        B=sil(2.2);r=np.random.default_rng(640+v)
        for t,d,g in Q:
            n=noise(d,int(650+v*10+t*40));k=np.linspace(0,1,len(n));e=np.minimum(1,k*9)*(1-k)**.55*(.60+.40*np.sin(2*np.pi*(26+5*v)*k*d+r.random()*6))
            mix(B,pk(pk(flt(n,260,5600),760+380*g,14,2.2),2300,10,2.6)*e[:,None],t+.02,g);mix(B,flt(grain(d*.8,700,3400,int(d*60)+4,660+v*7+int(t*10),.02),400),t+.04,.34*g)
        o.append(rev(fade(B,.003,.2),.8,.14)[:int(1.8*SR)])
    return o
@sfx('drap',.85)
def _():
    # cztery pazury po desce
    G=VC+'Idiophones/Struck Idiophones/Guiro/';o=[];T=ons(es('2-133889-A-30'),1,.4)[0];y0=es('1-51805-A-33')
    for v,(f,p) in enumerate((('Guiro_Slow_rr2_Mid',.70),('Guiro_Med_rr1_Mid',.44),('Guiro_Slow_rr2_Mid',.52))):
        x=ld(G+f+'.wav');d=1.0;B=sil(1.6)
        for k,(c,u) in enumerate(((1050,0.),(1720,.05),(2480,.02),(3350,.09))):
            w=pk(flt(pit(x,p*(1+.13*k))[:int((d-.10*k)*SR)],260,5600),c,15,5.);q=np.linspace(0,1,len(w));mix(B,fade(nm(w)*(np.minimum(1,q*14)*(1-q)**.5)[:,None],.002,.1),u,.62-.09*k,(k-1.5)*.16)
        z=flt(nm(pit(cut(y0,.1+.2*v,1.2+.2*v),1.6)),700,4200);mix(B,fade(z[:int(.6*SR)],.03,.25),.08,.22);mix(B,flt(pit(T,.55),45,700),.01,.4);o.append(rev(fade(B,.003,.25),.9,.15)[:int(1.3*SR)])
    return o
def szczek(p=1.,s=1):
    """zapadka zamka: żelazo, drewno i głuchy dół"""
    A_2=ld(sorted(PC(VC,'Idiophones/Struck Idiophones/Anvil/*v1*.wav'))[s%3]);T=ons(es('2-133889-A-30'),2,.3)
    return lay((fade(flt(nm(pit(A_2,.40*p))[:int(.26*SR)],170,5200),.001,.2),0,.34),(flt(nm(pit(T[s%len(T)],.95*p)),90,2600)[:int(.2*SR)],0,.9),(sw(150*p,70*p,.12,.002,.03),0,.6),(flt(noise(.02,s+3),1500,7000),0,.4))
@sfx('klucz',.8)
def _():
    C=ons(es('1-118206-A-31'),3,.12,.1);R1=ld(VC+'Idiophones/Struck Idiophones/Ratchet/Ratchet1_Slow_rr1_Mid.wav');B=sil(1.5);mix(B,flt(grain(.14,2600,9000,26,690,.012),1800),0,.5)
    for t,p,g in((.05,.62,.45),(.13,.55,.6),(.21,.7,.45)): mix(B,flt(nm(pit(C[0],p)),450),t,g)
    mix(B,fade(flt(nm(pit(R1,.8))[:int(.26*SR)],500,6000),.01,.06),.40,.34);mix(B,szczek(1.1,1),.60,1.);mix(B,flt(nm(pit(C[-1],.5)),300),.83,.3);return [rev(fade(B,.002,.3),.7,.12)[:int(1.3*SR)]]
@sfx('rygiel',.85)
def _():
    x=ld(PC(VS,'Miscellania Raw/Misc 1/brick_scrape2.wav')[0]);B=sil(1.4);d=.50;y=flt(nm(pit(x,1.7))[int(.1*SR):int((.1+d)*SR)],420,5200);k=np.linspace(0,1,len(y));mix(B,y*(np.minimum(1,k*8)*(.55+.45*np.sin(2*np.pi*(9+9*k)*k*d)**2))[:,None],.03,.75)
    n=noise(d,695);mix(B,pk(flt(n,900,5200),2100,10,3.)*(np.minimum(1,k[:len(n)]*6)*.5)[:len(n),None],.03,.32);mix(B,szczek(.86,2),.54,1.1);mix(B,szczek(1.2,0),.66,.35);return [rev(fade(B,.003,.3),.9,.16)[:int(1.3*SR)]]
@sfx('brzdek',.6)
def _():
    # klucz: pada, odbija się i dzwoni
    o=[]
    for v in range(3):
        r=np.random.default_rng(720+v);B=sil(1.2);t=0.;g=1.
        for i in range(4+v%2):
            f=(3050,3520,2780)[v]*(1+r.normal(0,.05));mix(B,bell_(f,.30+.12*r.random(),((1,1),(1.53,.7),(2.32,.5),(3.4,.25)),seed=730+v*9+i),t,g*.8,r.random()*.4-.2);mix(B,flt(noise(.012,740+i+v*7),2200,9000),t,g*.5);t+=(.13,.085,.055,.04,.03)[i]*(1+.3*r.random());g*=.68
        o.append(rev(fade(B,.001,.4),.9,.16)[:int(1.1*SR)])
    return o
@sfx('kosc',.95)
def _():
    # pęka drewno albo kość
    S=ons(es('2-118624-A-30'),3,.18,.1);K=ons(es('1-17150-A-12') if os.path.exists(ES+'1-17150-A-12.wav') else es('5-186924-A-12'),5,.09,.05);o=[]
    for v in range(2):
        B=sil(1.2);r=np.random.default_rng(750+v);mix(B,sw(120,38,.34,.001,.09),0,.9);mix(B,flt(nm(pit(S[v%len(S)],.62)),80,5200),0,.8)
        for i in range(9): mix(B,pk(flt(nm(pit(K[i%len(K)],.45+.5*r.random())),500,8000),1500+700*r.random(),9,3.),r.random()**1.6*.20,.75*(1-.06*i),r.random()*.5-.25)
        n=noise(.03,760+v);mix(B,flt(n,900,7000)*np.exp(-np.linspace(0,1,len(n))*5)[:,None],0,.8);o.append(rev(fade(B,.0008,.35),1.0,.15)[:int(.9*SR)])
    return o
@sfx('klosz',.55)
def _():
    # srebrny klosz: szurnięcie po tacy i długi dźwięk
    P=((1,1),(2.74,.55),(5.23,.30),(8.1,.12));B=sil(2.8);mix(B,flt(grain(.16,2800,9000,30,770,.014),2200),0,.5);mix(B,bell_(1040,2.5,P,seed=771),.10,.9);mix(B,bell_(1052,2.1,P,seed=772),.11,.45);return [rev(fade(B,.002,1.1),1.6,.22)[:int(2.6*SR)]]
@sfx('zabek',.45)
def _():
    C=ons(es('1-118206-A-31'),3,.10,.1);return [fade(lay((flt(nm(pit(C[i%len(C)],.52+.05*i)),260),0,1.),(bell_(1900+240*i,.09,seed=780+i),0,.22)),.001,.05) for i in range(3)]
@sfx('zatrzask',.7)
def _():
    # zamek walizki: języczek odskakuje na sprężynie
    o=[]
    for i in range(3): B=sil(.6);mix(B,szczek(1.45+.12*i,i),0.,1.);mix(B,bell_(2350+310*i,.10,seed=790+i),.010,.30);mix(B,szczek(1.95,2-i),.055+.01*i,.35);o.append(fade(B,.001,.12))
    return o
def job(n):
    f,p,br=F[n];o=[];X=f()
    for i,x in enumerate(X):
        L=None
        if isinstance(x,tuple): _,L,x=x;x=np.concatenate([x[-int(.1*SR):],x,x[:int(.1*SR)]])
        x=nm(np.nan_to_num(x),p);k=n+(str(i+1) if len(X)>1 else '');q=W+f'snd/{k}.mp3';mp3(x,q,br);o.append((k,q,L,len(x)/SR,rms(x)))
    return o
def pack(out,L,extra=None):
    J={};b=b''
    for k,q,l,*_ in L: d=open(q,'rb').read();J[k]=[len(b),len(d)]+([round(l,5)] if l else []);b+=d
    J.update(extra or {});h=json.dumps(J,separators=(',',':'),ensure_ascii=False).encode();open(out,'wb').write(struct.pack('<I',len(h))+h+b);print(out,len(h)+len(b)>>10,'kB',len(L),'dźwięków')
# krakanie wrony: szorstka krtań (impulsy z drżeniem), dwa formanty dzioba, chrypa; ma być w nim coś z ludzkiego głosu
@sfx('kracze',.8)
def _():
    def kra(d,f,seed,h=.5):
        g=np.random.default_rng(seed);n=int(d*SR);t=np.arange(n)/SR;u=t/d
        f0=f*(1+.16*np.sin(np.pi*np.minimum(1,u*1.7))-.26*u**2)*(1+.030*np.sin(2*np.pi*31*t+2*g.random())+.035*np.interp(t,np.linspace(0,d,int(d*90)),g.normal(size=int(d*90))))
        ph=np.cumsum(f0)/SR;fr=ph%1;pul=np.where(fr<.32,np.sin(np.pi*fr/.32)**2,0.)-.12;sub=1-.55*((np.floor(ph)%2)==1)*np.interp(u,[0,.35,1],[0,1,.8])
        x=pul*sub+h*g.normal(size=n)*(.35+.65*(fr<.4))*.55
        e=np.interp(u,[0,.05,.18,.62,1],[0,.9,1,.8,0])
        y=np.zeros(n)
        for fc,q,a in((1150-240*0,5.,1.),(1720,6.,.95),(2650,7.,.5),(560,3.,.55),(3900,5.,.22)):
            b,a_=signal.iirpeak(min(fc,SR*.45),q,fs=SR);y+=a*signal.lfilter(b,a_,x)
        y=np.tanh(2.6*y/np.abs(y).max())*e;return np.stack([y,y],1).astype('f4')
    out=[]
    for k,L in enumerate(([(.46,330,1,0.)],[(.38,345,2,0.),(.52,318,3,.52)],[(.30,352,4,0.),(.30,340,5,.40),(.62,300,6,.80)])):
        x=lay(*[(kra(d,f,sd),at,1. if i==len(L)-1 else .8) for i,(d,f,sd,at) in enumerate(L)]);out.append(rev(flt(x,220,7000),1.6,.22))
    return out
# skrzydła w szatni: ciężkie, blisko
@sfx('skrzydla',.7)
def _():
    g=np.random.default_rng(40);n=int(.16*SR);w=np.sin(np.pi*np.linspace(0,1,n))**2;L=[]
    for i in range(6): q=g.normal(size=n)*w;L.append((nm(np.stack([q,q],1).astype('f4')),.18*i,1.-.10*i))
    return [fade(flt(rev(lay(*L),1.2,.25),60,1300),.01,.3)]
if __name__=='__main__':
    ns=sys.argv[1:] or list(F)
    with mp.Pool(4) as P: R_=P.map(job,ns,chunksize=1)
    for o in R_:
        for k,q,l,d,r in o: print(f'{k:12s} {d:5.2f} s rms {r:.3f}',('pętla %.2f'%l) if l else '')
