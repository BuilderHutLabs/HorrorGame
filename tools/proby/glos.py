import sys;sys.path.insert(0,'/home/user/ostatki/tools')
from snd import *
from scipy.signal import butter,sosfilt
def glos(x,hp=150):
    """głośność słyszana na małym głośniku: bez basu, z podbiciem obecności, bramkowana"""
    y=sosfilt(butter(2,hp,'high',fs=SR,output='sos'),x.mean(1) if x.ndim>1 else x);h=sosfilt(butter(1,1700,'high',fs=SR,output='sos'),y);y=y+.58*h
    k=int(.4*SR);n=max(1,len(y)//(k//4)-3);E=np.array([np.mean(y[i*(k//4):i*(k//4)+k]**2) for i in range(n)])+1e-12;m=E[E>1e-7].mean() if (E>1e-7).any() else 1e-12;g=E[E>m*.1];return 10*np.log10(g.mean())
if __name__=='__main__':
    for p in sys.argv[1:]:
        x=ld(p,False);print('%-40s %6.1f s  rms %.3f  głośność %.1f dB  szczyt %.2f'%(p.split('/')[-1],len(x)/SR,rms(x),glos(x),np.abs(x).max()))
