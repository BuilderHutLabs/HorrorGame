# Biblioteka dźwięku: próbnik (VCSL, VSCO 2 CE: CC0), pogłos, miks, zapis
import numpy as np,soundfile as sf,re,os,glob,subprocess,sys,json,struct
from scipy import signal
SR=44100;W='/home/user/w/';VC=W+'src/vcsl/VCSL-master/';VS=W+'src/vsco/VSCO-2-CE-master/';ES=W+'src/esc/ESC-50-master/audio/'
R=np.random.default_rng(5)
def ld(p,tr=True):
    x,sr=sf.read(p,dtype='float32',always_2d=True)
    if x.shape[1]==1: x=np.repeat(x,2,1)
    x=x[:,:2]
    if sr!=SR: g=np.gcd(sr,SR);x=signal.resample_poly(x,SR//g,sr//g,axis=0).astype('f4')
    if tr:
        a=np.abs(x).max(1);m=a.max()
        if m>0: i=np.argmax(a>m*.012);x=x[max(0,i-int(.004*SR)):]
    return x
def pit(x,r):
    """zmiana wysokości przez przepróbkowanie: r>1 wyżej i krócej"""
    if abs(r-1)<1e-4: return x
    n=int(len(x)/r);t=np.arange(n)*r;return np.stack([np.interp(t,np.arange(len(x)),x[:,c]) for c in(0,1)],1).astype('f4')
def flt(x,lo=None,hi=None,o=2):
    if lo: x=signal.sosfilt(signal.butter(o,lo,'hp',fs=SR,output='sos'),x,axis=0)
    if hi: x=signal.sosfilt(signal.butter(o,min(hi,SR*.49),'lp',fs=SR,output='sos'),x,axis=0)
    return x.astype('f4')
def pk(x,f,g,q=1.):
    """filtr dzwonowy"""
    A=10**(g/40);w=2*np.pi*f/SR;al=np.sin(w)/(2*q);b=np.array([1+al*A,-2*np.cos(w),1-al*A]);a=np.array([1+al/A,-2*np.cos(w),1-al/A]);return signal.lfilter(b/a[0],a/a[0],x,axis=0).astype('f4')
def fade(x,a=.005,r=.05):
    x=x.copy();n=min(len(x),int(a*SR));m=min(len(x),int(r*SR))
    if n: x[:n]*=np.linspace(0,1,n)[:,None]**1.5
    if m: x[-m:]*=np.linspace(1,0,m)[:,None]**1.5
    return x
def nm(x,p=.9): m=np.abs(x).max();return x*(p/m) if m>0 else x
def rms(x): return float(np.sqrt((x**2).mean()))
def cut(x,a,b): return x[int(a*SR):int(b*SR)]
def sil(t): return np.zeros((int(t*SR),2),'f4')
def noise(t,seed=None): return (np.random.default_rng(seed) if seed is not None else R).normal(0,.3,(int(t*SR),2)).astype('f4')
_IR={}
def ir(T,fc=4500,pre=.012):
    k=(T,fc)
    if k in _IR: return _IR[k]
    r=np.random.default_rng(11);n=int(T*1.1*SR);t=np.arange(n)/SR;y=np.zeros((n,2))
    for lo,hi,m in((60,350,1.0),(350,1200,1.0),(1200,3200,.8),(3200,9000,.45)):
        b=signal.sosfilt(signal.butter(2,(lo,min(hi,fc*2.2)) if fc*2.2>lo*1.2 else (lo,lo*1.3),'bp',fs=SR,output='sos'),r.normal(0,1,(n,2)),axis=0);y+=b*np.exp(-6.9*t/(T*m))[:,None]*(1 if hi<=fc*1.2 else .5)
    y*=np.minimum(1,t*90)[:,None];y/=np.sqrt((y**2).sum(0));p=np.zeros((int(pre*SR),2));_IR[k]=np.concatenate([p,y]).astype('f4');return _IR[k]
def rev(x,T=2.,wet=.25,fc=4500,tail=True):
    h=ir(T,fc);y=np.stack([signal.fftconvolve(x[:,c],h[:,c]) for c in(0,1)],1).astype('f4');z=np.zeros_like(y);z[:len(x)]=x;y=z*(1-wet*.35)+y*wet*1.6;return y if tail else y[:len(x)]
def mix(B,x,t,g=1.,pan=0.):
    """dołóż x do bufora B w chwili t (s)"""
    i=int(t*SR)
    if i<0: x=x[-i:];i=0
    n=min(len(x),len(B)-i)
    if n<=0: return
    l=g*min(1,1-pan);r=g*min(1,1+pan);B[i:i+n,0]+=x[:n,0]*l;B[i:i+n,1]+=x[:n,1]*r
def loopx(x,L,xf=2.):
    """pętla bez szwu: ogon miksowany z początkiem"""
    n=int(L*SR);y=x[:n].copy();t=x[n:n+int(xf*SR)];k=len(t);
    if k: y[:k]+=t
    return y
def comp(x,th=.35,ra=3.,at=.01,re=.15):
    e=np.abs(x).max(1);a=np.exp(-1/(at*SR));b=np.exp(-1/(re*SR));k=16;E=e[:len(e)//k*k].reshape(-1,k).max(1);o=np.zeros_like(E);v=0.;ak=a**k;bk=b**k
    for i,q in enumerate(E): v=(ak if q>v else bk)*(v-q)+q;o[i]=v
    g=np.where(o>th,(th/np.maximum(o,1e-6))**(1-1/ra),1.);g=np.interp(np.arange(len(x)),np.arange(len(g))*k,g);return (x*g[:,None]).astype('f4')
def lim(x,c=.95): return np.tanh(x/c*1.05).astype('f4')*c/np.tanh(1.05) if np.abs(x).max()>c else x
def mp3(x,p,br=64,ch=1):
    x=x.mean(1,keepdims=True) if ch==1 else x;t=W+'snd/'+os.path.basename(p)+'.wav';sf.write(t,np.clip(x,-1,1),SR,subtype='PCM_16');subprocess.run(['ffmpeg','-y','-loglevel','error','-i',t,'-c:a','libmp3lame','-b:a',f'{br}k','-ac',str(ch),p],check=True);os.remove(t);return os.path.getsize(p)
# ---------- instrumenty ----------
NN={'C':0,'C#':1,'Db':1,'D':2,'D#':3,'Eb':3,'E':4,'F':5,'F#':6,'Gb':6,'G':7,'G#':8,'Ab':8,'A':9,'A#':10,'Bb':10,'B':11}
def mid(s): m=re.match(r'([A-G][#b]?)(-?\d)',s);return NN[m[1]]+12*(int(m[2])+1)
def okt(x,k):
    """o ile oktaw próbka brzmi wyżej niż nuta k z nazwy pliku: największa podstawa, której wielokrotności tłumaczą prawie całą energię"""
    m=x.mean(1);E=np.abs(m);p=int(np.argmax(E>E.max()*.3));n=int(.5*SR);q=m[p+int(.06*SR):][:n];q=np.pad(q,(0,n-len(q)));N=131072;s=np.abs(np.fft.rfft(q*np.hanning(n),N))**2;f=np.fft.rfftfreq(N,1/SR);s[(f<28)|(f>12000)]=0;F=440*2**((k-69)/12);o={}
    for d in(-2,-1,0,1,2):
        g=F*2**d
        if 28<=g<=9000:
            h=np.round(f/g);o[d]=s[(h>=1)&(h<=24)&(np.abs(f-g*h)<np.minimum(g*h*.018,max(9,g*.18)))].sum()
    if not o: return None
    b=max(o.values());return max(d for d in o if o[d]>.86*b)
def glos(x,hp=150):
    """głośność w dB słyszana na małym głośniku: bez basu, z podbiciem obecności, bramkowana"""
    y=x.mean(1);y=signal.sosfilt(signal.butter(2,hp,'hp',fs=SR,output='sos'),y);y=y+.58*signal.sosfilt(signal.butter(1,1700,'hp',fs=SR,output='sos'),y)
    k=int(.1*SR);n=len(y)//k;e=(y[:n*k].reshape(n,k)**2).mean(1);e=np.convolve(e,np.ones(4)/4,'valid') if n>4 else e;e=e+1e-12;m=e[e>1e-7].mean() if (e>1e-7).any() else 1e-12;return float(10*np.log10(e[e>m*.1].mean()))
class Inst:
    def __init__(s,pat,rx=r'([A-G]#?-?\d)',oct_=None,skip=None,g=1.,pan=0.,mx=4):
        s.L={};s.c={};s.g=g;s.pan=pan;s.rr={}
        for p in sorted(glob.glob(pat,recursive=True)):
            b=os.path.basename(p)
            if skip and re.search(skip,b): continue
            m=re.search(r'(?:^|_)([A-G]#?-?\d)(?=[_.])',b)
            if not m: continue
            v=re.search(r'_(v|vl)(\d)',b);d=int(v[2]) if v else (1 if re.search(r'_(p|pp|mp|quiet|soft)[_.\d]',b) else 2 if re.search(r'_(mf|medium)',b) else 3);s.L.setdefault(mid(m[1]),{}).setdefault(d,[]).append(p)
        assert s.L,pat
        if oct_ is None:
            K=sorted(s.L);o=[okt(ld(s.L[k][max(s.L[k])][0]),k) for k in K[::max(1,len(K)//6)][:7]];o=[v for v in o if v is not None];oct_=int(np.median(o)) if o else 1
        s.o=oct_*12
    def smp(s,m,v):
        k=min(s.L,key=lambda q:(abs(q+s.o-m)+(.3 if q+s.o<m else 0)));D=s.L[k];ds=sorted(D);d=ds[min(len(ds)-1,int(v*len(ds)*.999))];P=D[d];i=s.rr.get((k,d),0);s.rr[(k,d)]=i+1;p=P[i%len(P)]
        if p not in s.c: x=ld(p);s.c[p]=x
        return s.c[p],2**((m-k-s.o)/12)
    def note(s,m,dur,v=.7,rel=.18,off=0.,at=.004,vib=0):
        x,r=s.smp(m,v);n=int((dur+rel+.02)*r*SR)+8;a=int(off*SR);x=x[a:a+n];y=pit(x,r);
        if vib: t=np.arange(len(y));w=t+np.sin(t/SR*2*np.pi*vib[0])*vib[1]*SR;y=np.stack([np.interp(w,t,y[:,c]) for c in(0,1)],1).astype('f4')
        k=int(dur*SR);y=y[:k+int(rel*SR)]
        if len(y)>k: e=np.ones(len(y));e[k:]=np.linspace(1,0,len(y)-k)**1.6;y=y*e[:,None]
        return fade(y,at,.004).astype('f4')*(.35+.65*v)*s.g
def seq(B,ins,notes,bpm,t0=0.,lead=0.,rel=.18,off=0.,hum=.006,at=.004,g=1.,pan=None,leg=0.):
    """notes: (beat, dur, midi|nazwa, vel)"""
    for b,d,m,v in notes:
        m=mid(m) if isinstance(m,str) else m;t=t0+b*60/bpm+R.normal(0,hum)-lead;y=ins.note(m,d*60/bpm+leg,min(1,max(0,v+R.normal(0,.03))),rel,off,at);mix(B,y,t,g,ins.pan if pan is None else pan)
def mel(s,b0=0.,v=.7,tr=0):
    """'A4:2 D5 F5:.5 -:1 |' → nuty"""
    o=[];b=b0
    for w in s.replace('|',' ').split():
        n,_,d=w.partition(':');ac=n.endswith('!');n=n.rstrip('!');d=float(d) if d else 1.
        if n!='-': o.append((b,d,mid(n)+tr,min(1,v+(.18 if ac else 0))))
        b+=d
    return o,b
