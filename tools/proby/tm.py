# podgląd pola atlasu: python tm.py nazwa...
import os,sys;os.environ['MREG']='1';sys.path.insert(0,'/home/user/ostatki/tools')
from maski import *
import multiprocessing as mp
from PIL import Image
for k in 'abc': m_volto(k)
for k in 'bcts': m_domino(k)
for f in(m_stork,m_goat,m_bear,m_crow,m_moon,m_cat,m_fox,m_owl,m_swan,m_butterfly,m_death,m_sun,m_hare,m_star,m_turon): f()
for s,q in MREG.values(): q.setdefault('yc',0.)
def f(n):
    r=paint(n);np.savez('/home/user/w/mask/'+n+'.npz',a=r[1],h=r[2],r=r[3]);return n
if __name__=='__main__':
    with mp.get_context('fork').Pool(min(4,len(sys.argv)-1)) as p:
        for n in p.imap_unordered(f,sys.argv[1:],1): print(n,flush=True)
