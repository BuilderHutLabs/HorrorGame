# Głosy: Piper (pl) + WORLD (wysokość, barwa, szept) → assets/s/voice.mp3 i voice.json; do sfx: szept, gwar, nuci
import sys;sys.path.insert(0,'/usr/local/lib/python3.13/site-packages') if 0 else None
from snd import *
import pyworld as pw,subprocess,wave,multiprocessing as mp
TT='/tmp/claude-0/s/997879121388/scratchpad/tts/vits-piper-pl_PL-%s-medium/pl_PL-%s-medium.onnx';RAW=W+'snd/raw/';os.makedirs(RAW,exist_ok=True)
# kto: (model, tempo, noise, noisew, f0×, zakres×, formanty×, szept, filtr dolny/górny)
P={'blazm':('gosia',1.22,.6,.8,.92,.80,.97,.30,(90,7000)),'blazt':('darkman',1.20,.6,.8,.98,.80,1.0,.26,(70,6800)),'leon':('darkman',1.22,.65,.8,.88,.95,.96,.10,(60,7000)),'aniela':('gosia',1.24,.6,.8,1.0,.90,1.0,.20,(110,7600)),
'zosia':('gosia',1.08,.75,.9,1.42,1.28,1.20,.03,(170,9000)),'hel':('gosia',1.24,.6,.8,1.34,.92,1.17,.22,(190,7000)),'hrabia':('darkman',1.20,.62,.8,.86,1.18,.93,.0,(60,8000)),'auto':('mc_speech',1.05,.4,.5,1.,.8,1.,0,(250,3400)),'tur':('gosia',1.34,.7,.9,.60,1.05,.74,.30,(55,6500)),
'stork':('mc_speech',1.15,.6,.8,.92,1.,.97,.05,(80,7000)),'goat':('darkman',1.02,.75,.9,.98,1.3,1.02,.05,(80,7000)),'bear':('darkman',1.15,.6,.8,.74,1.,.86,.02,(50,6000)),'crow':('mc_speech',1.2,.6,.8,.84,1.,.92,.18,(80,6500)),'moon':('mc_speech',1.2,.6,.8,1.02,.9,1.02,.08,(80,7000)),'cat':('gosia',1.12,.6,.8,.95,1.15,1.0,.30,(120,8000)),'fox':('darkman',1.12,.6,.8,1.08,1.,1.04,.06,(80,7000)),'owl':('gosia',1.12,.55,.8,.86,.95,.95,.06,(100,7500)),'peacock':('gosia',1.1,.7,.9,1.06,1.4,.98,.0,(110,9000)),'swan':('gosia',1.22,.6,.8,1.05,.9,1.02,.20,(130,8000)),'butterfly':('gosia',1.05,.75,.9,1.50,1.3,1.22,.03,(190,9000)),'death':('mc_speech',1.32,.5,.7,.72,.85,.88,.34,(50,6000))}
def raw(jobs):
    """jobs: [(plik, model, tempo, ns, nw, tekst)] przez API pipera w osobnym interpreterze"""
    jobs=[j for j in jobs if not os.path.exists(j[0])]
    if not jobs: return
    code='''
import sys,json,wave,warnings;warnings.filterwarnings("ignore")
from piper import PiperVoice,SynthesisConfig
V={}
for p,m,ls,ns,nw,t in json.load(open(sys.argv[1])):
    if m not in V: V[m]=PiperVoice.load("%s"%%(m,m))
    with wave.open(p,"wb") as f: V[m].synthesize_wav(t,f,syn_config=SynthesisConfig(length_scale=ls,noise_scale=ns,noise_w_scale=nw))
'''%TT.replace('%s','%%s')
    code=code.replace('%%s','%s');k=4;ps=[]
    for i in range(k):
        q=jobs[i::k]
        if not q: continue
        json.dump(q,open(f'{RAW}j{i}.json','w'));open(f'{RAW}p{i}.py','w').write(code);ps.append(subprocess.Popen(['/usr/local/bin/python3.13',f'{RAW}p{i}.py',f'{RAW}j{i}.json'],env=dict(os.environ,OMP_NUM_THREADS='1')))
    for p in ps: assert p.wait()==0
def world(p,f0x=1.,rng=1.,fm=1.,br=0.,melody=None,sp_=1.):
    x,sr=sf.read(p,dtype='float64');x=x/max(1e-6,np.abs(x).max())*.8;f,t=pw.harvest(x,sr,f0_floor=60,f0_ceil=520);f=pw.stonemask(x,f,t,sr);s=pw.cheaptrick(x,f,t,sr);a=pw.d4c(x,f,t,sr);v=f>0
    if v.any(): m=np.exp(np.log(f[v]).mean());f=np.where(v,m*f0x*(np.maximum(f,1)/m)**rng,0)
    if melody is not None: f=np.where(v,melody(t),0)
    n=s.shape[1];k=np.arange(n)/fm;S=np.exp(np.stack([np.interp(k,np.arange(n),q) for q in np.log(s+1e-16)]));a=np.clip(a+br*(1-a),1e-3,1-1e-3) if br<1 else np.ones_like(a)
    if br>0 and br<1: hz=np.linspace(0,sr/2,n);a=np.clip(a+(br*1.6*np.clip(hz/4500,0,1))[None],1e-3,1-1e-3)
    if br>=1: f=np.zeros_like(f)
    y=pw.synthesize(f,S,a,sr);y=signal.resample_poly(y,SR//50,sr//50) if sr!=SR else y;return np.stack([y,y],1).astype('f4')
def trim(x,th=.012,pre=.04,post=.18):
    a=np.abs(x).max(1);m=a.max();i=np.where(a>m*th)[0];return x[max(0,i[0]-int(pre*SR)):i[-1]+int(post*SR)]
def one(j):
    k,w,t,p=j;m,ls,ns,nw,f0x,rng,fm,br,(lo,hi)=P[w];x=trim(world(p,f0x,rng,fm,br));x=flt(x,lo,hi)
    if w in('hrabia','tur'): x=pk(pk(x,140,3,.8),2600,2.5,1.)
    if w in('zosia','butterfly'): x=pk(x,3400,2.5,.9)
    x=comp(nm(x),.30,3.,.004,.12);x=x*(.13/max(1e-5,rms(x[np.abs(x).max(1)>.02])));x=lim(x,.93);q=W+f'snd/v_{k}.mp3';mp3(fade(x,.006,.05),q,56);return k,q,len(x)/SR
def lines():
    o=subprocess.run(['node','--input-type=module','-e',"import {T,PO_GRACZU} from '/home/user/noce/src/text.js';console.log(JSON.stringify([T,PO_GRACZU]))"],capture_output=True,text=True,check=True).stdout;T,PG=json.loads(o);L=[]
    for k,(w,t) in T.items():
        if '{' in t or w in PG:
            for i,s in enumerate('mt'): L.append((f'{k}_{s}',w+(s if w in PG else ''),re.sub(r'\{([^|}]*)\|([^}]*)\}',lambda m:m[1+i],t)))
        else: L.append((k,w,t))
    return L
FIX=[('23:57','dwudziesta trzecia pięćdziesiąt siedem'),('Turoń','Túroń')]
def voices():
    L=lines();J=[];import hashlib
    for k,w,t in L:
        m,ls,ns,nw=P[w][:4];h=hashlib.md5(f'{m}{ls}{ns}{nw}{t}'.encode()).hexdigest()[:12];J.append((k,w,t,RAW+h+'.wav'))
    raw([(p,P[w][0],P[w][1],P[w][2],P[w][3],t) for k,w,t,p in J])
    with mp.Pool(4) as pool: R_=pool.map(one,J,chunksize=4)
    H={};b=b''
    for k,q,d in R_: D=open(q,'rb').read();H[k]=[len(b),len(D),round(d,2)];b+=D
    o='/home/user/noce/assets/s/voice';open(o+'.mp3','wb').write(b);open(o+'.json','w').write(json.dumps(H,separators=(',',':'),ensure_ascii=False)+'\n');print('głosy',len(R_),'%.0f s'%sum(r[2] for r in R_),len(b)>>10,'kB')
GW=['Proszę państwa, jeszcze jeden walc.','Cóż za noc, doprawdy, cóż za noc.','Podobno na wsi spadł śnieg.','A pani mąż? Nie widziałem go od wieków.','Kieliszek wina? Bardzo proszę.','Która to godzina? Ach, wciąż ta sama.','Hrabia jest dziś w znakomitym humorze.','Ta mała tańczy najładniej ze wszystkich.','Nie, nie wybieramy się jeszcze do domu.','Słyszała pani tę historię o lekarzu?','Orkiestra przyjechała aż z Wiednia.','Proszę spojrzeć na zegar. Jak ładnie stoi.']
def extra():
    J=[(RAW+f'gw{i}_{v}.wav',v,1.1,.8,.9,t) for i,t in enumerate(GW) for v in('gosia','darkman','mc_speech')];S=['Idź do domu.','Śpij.','Nie patrz.','Zostań z nami.','Zgaś.'];J+=[(RAW+f'sz{i}_{v}.wav',v,1.35,.7,.9,t) for i,t in enumerate(S) for v in('gosia','mc_speech')];J+=[(RAW+'mm.wav','gosia',2.6,.4,.5,'Mmmm mmmm mmmm.'),(RAW+'aa.wav','gosia',2.8,.3,.3,'Naaa naaa naaa.')];raw(J);r=np.random.default_rng(4);o=[]
    # gwar sali: 26 rozmów na przestrzeni
    L=16.;B=sil(L+5)
    for i in range(34): v=('gosia','darkman','mc_speech')[i%3];x=world(RAW+f'gw{i%12}_{v}.wav',.85+.3*r.random(),1.,.94+.12*r.random());x=nm(trim(x));x=flt(x,220,1500+2200*r.random());mix(B,x,r.random()*L,.12+.25*r.random(),r.random()*1.6-.8)
    y=loopx(rev(B,1.8,.55)[:int((L+4)*SR)],L,3.);o.append(('gwar',('L',L,nm(y,.6))))
    for i in range(5):
        a=world(RAW+f'sz{i}_gosia.wav',br=1.,fm=1.05);b=world(RAW+f'sz{i}_mc_speech.wav',br=1.,fm=.9);y=sil(3.4);mix(y,nm(trim(a)),0.02,.8,-.7);mix(y,nm(trim(b)),.09,.7,.7);mix(y,nm(trim(a)),.42,.3,.5);o.append((f'szept{i+1}',nm(fade(rev(flt(y,300,9000),1.4,.4),.01,.6)[:int(3.4*SR)],.75)))
    # nucenie Helenki: samogłoska z Pipera rozciągnięta na melodię walca
    from music import A_,mel
    x,sr=sf.read(RAW+'aa.wav',dtype='float64');f,t=pw.harvest(x,sr,f0_floor=90,f0_ceil=450);f=pw.stonemask(x,f,t,sr);s=pw.cheaptrick(x,f,t,sr);a=pw.d4c(x,f,t,sr);v=np.where(f>0)[0];e=s[v].sum(1);c=v[np.argsort(-e)[:len(e)//3]];mid_=int(np.median(c));sp=np.exp(np.log(s[max(0,mid_-25):mid_+25]+1e-16).mean(0));ap=a[max(0,mid_-25):mid_+25].mean(0);n=len(sp);hz=np.linspace(0,sr/2,n);sp=sp/(1+(hz/900.)**2)**1.5;k=np.arange(n)/1.16;sp=np.exp(np.interp(k,np.arange(n),np.log(sp+1e-18)))
    N,b=mel(A_,0,.7);bpm=112;L=b*60/bpm;dt=.005;m=int((L+.6)/dt);F=np.zeros(m);G=np.zeros(m);tt=np.arange(m)*dt
    for q,d,p,vv in N:
        i0=int(q*60/bpm/dt);i1=min(m,int((q+d)*60/bpm/dt));h=440*2**((p-69)/12);F[i0:i1]=h;u=np.linspace(0,1,i1-i0);G[i0:i1]=np.minimum(1,u*(i1-i0)*dt/.09)*np.minimum(1,(1-u)*(i1-i0)*dt/.10)*.9+.1
    F=np.where(F>0,F,293.);ker=np.ones(13)/13;F=np.exp(np.convolve(np.log(F),ker,'same'));F=F*(1+.006*np.sin(2*np.pi*5.1*tt)*np.minimum(1,G))*(1+.004*np.cumsum(r.normal(0,.05,m))/np.sqrt(np.arange(m)+1)*3);G=np.convolve(G,np.ones(9)/9,'same')
    # oddech co 4 takty
    for z in range(0,int(b),12): i=int((z*60/bpm-.16)/dt); G[max(0,i):max(0,i)+44]*=.0
    S=np.repeat(sp[None],m,0)*(G**2)[:,None]+1e-16;A=np.clip(np.repeat(ap[None],m,0)+.10+.35*np.clip(hz/4000,0,1)[None],1e-3,.999);y=pw.synthesize(F,S,A,sr,frame_period=5.);y=signal.resample_poly(y,SR//50,sr//50);y=np.stack([y,y],1).astype('f4');o.append(('nuci',('L',L,nm(loopx(flt(y,160,5200),L,.5),.7))))
    # pozytywka (przestrzennie)
    from music import I
    a_,b=mel(A_,0,.5);bpm=104;L=b*60/bpm;B=sil(L+3);seq(B,I('gl'),[(q,d,p+12,.4) for q,d,p,v in a_],bpm,g=1.,hum=.012);seq(B,I('kal'),[(q,d,p+12,.4) for q,d,p,v in a_],bpm,g=.6,hum=.012);o.append(('pozytywka',('L',L,nm(loopx(rev(B,1.,.15),L,2.),.6))))
    R_=[]
    for k,x in o:
        L=None
        if isinstance(x,tuple): _,L,x=x;x=np.concatenate([x[-int(.1*SR):],x,x[:int(.1*SR)]])
        q=W+f'snd/{k}.mp3';mp3(x,q,64);R_.append((k,q,L));print(k,'%.1f s'%(len(x)/SR),'rms %.3f'%rms(x))
if __name__=='__main__':
    if 'v' in sys.argv[1]: voices()
    if 'x' in sys.argv[1]: extra()
