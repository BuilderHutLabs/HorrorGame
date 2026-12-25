# zapis materiałów i tekstur rekwizytów
import json,os,sys,ast,numpy as np
sys.path.insert(0,'/home/user/ostatki/tools')
import etc
from PIL import Image
O='/home/user/ostatki/assets/t/'
SR=['/home/user/w/m/','/tmp/claude-0/s/997879121388/scratchpad/as/m/']
def proptex(n,i,sz=512):
    f=f'p_{n}_{i}'
    if os.path.exists(O+f+'.json'): return
    d=np.load(f'/home/user/w/p/{n}.npz',allow_pickle=True);ms=ast.literal_eval(str(d['mats']));im=ms[i][1];src=[s+n for s in SR if os.path.exists(s+n)][0]
    def find(*k):
        c=[os.path.join(src,'textures',x) for x in im if any(q in x.lower() for q in k)];c=[x for x in c if os.path.exists(x)];return c[0] if c else None
    D=find('_diff','_col','basecolor','diffuse');N=find('_nor');A=find('_arm','_rough')
    if not D: a=Image.new('RGB',(64,64),(150,150,150));al=None
    else: a=Image.open(D);al=a.getchannel('A') if a.mode=='RGBA' else None;a=a.convert('RGB')
    a=a.resize((sz,sz),Image.LANCZOS);rgb=np.asarray(a,float)/255
    if A and '_arm' in A: rgb=rgb*(.4+.6*(np.asarray(Image.open(A).convert('RGB').resize((sz,sz)),float)[...,:1]/255))
    b=etc.save(Image.fromarray((rgb*255).astype('u1')),O+f+'.json',150);ns=256;nr=np.zeros((ns,ns,3))+.5;nr[...,2]=.6
    if N: nr[...,:2]=np.asarray(Image.open(N).convert('RGB').resize((ns,ns),Image.BOX),float)[...,:2]/255
    if A: q=np.asarray(Image.open(A).convert('RGB').resize((ns,ns),Image.BOX),float)/255;nr[...,2]=q[...,1]
    Image.fromarray((nr*255).astype('u1')).save(O+f+'.jpg',quality=80,subsampling=0);print(f,b//1000,flush=True)
HERO={'gothic_statue','GothicBed_01','horse_statue_01','ArmChair_01','Sofa_01','GothicCabinet_01','vintage_grandfather_clock_01'}
def write(RT):
    fn='/home/user/ostatki/assets/mats.json';J=json.load(open(fn)) if os.path.exists(fn) else {}
    J.update(RT);json.dump(J,open(fn,'w'),separators=(',',':'))
    for k in RT:
        if k.startswith('p_'): b=RT[k]['n']['t'][2:];n,i=b.rsplit('_',1);proptex(n,int(i),1024 if n in HERO else 512)
