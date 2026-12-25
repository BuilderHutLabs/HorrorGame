# tekstura -> ETC1 (z ETC1S basisu) -> strumienie -> gzip. Na telefonie bloki idą wprost na GPU, na PC dekoder JS.
import subprocess,os,struct,sys,numpy as np,tempfile,shutil,zapis
from PIL import Image
BU='/home/user/w/src/basisu/bin/basisu'
def ktx(b):
    h=struct.unpack('<13I',b[12:64]);w,hh=h[6],h[7];lv=h[11];o=64+h[12];L=[]
    for i in range(lv):
        n=struct.unpack('<I',b[o:o+4])[0];o+=4;L.append(b[o:o+n]);o+=(n+3)&~3
    return w,hh,L
def enc(img,q=200,srgb=True,lvl=2):
    d=tempfile.mkdtemp(dir='/home/user/w/tmp');p=d+'/a.png';img.convert('RGB').save(p)
    a=[BU,'-ktx2','-q',str(q),'-comp_level',str(lvl),'-mipmap',*([] if srgb else ['-linear']),'-output_file',d+'/a.ktx2',p]
    r=subprocess.run(a,capture_output=True,text=True,cwd=d)
    if r.returncode: raise Exception(r.stdout[-500:]+r.stderr[-500:])
    r=subprocess.run([BU,'-unpack','-ktx_only','-etc1_only','a.ktx2'],capture_output=True,text=True,cwd=d)
    f=[x for x in os.listdir(d) if 'ETC1_RGB' in x and x.endswith('.ktx')];b=open(d+'/'+f[0],'rb').read();w,h,L=ktx(b);shutil.rmtree(d);return w,h,L
def packblocks(w,h,L):
    """strumienie: 4 bajty koloru (osobno, różnicowo) + 4 bajty selektorów; indeksy do słowników"""
    A=np.concatenate([np.frombuffer(x,'u1').reshape(-1,8) for x in L]);c=A[:,:4].copy().view('>u4').ravel();s=A[:,4:].copy().view('>u4').ravel()
    out=[]
    for v in(c,s):
        u,inv=np.unique(v,return_inverse=True)
        if v is c:
            # porządek słownika wg jasności, żeby sąsiednie indeksy były podobne
            r=(u>>27)&31;g=(u>>19)&31;b=(u>>11)&31;t=(u>>5)&7;k=np.lexsort((t,r*3+g*6+b))
        else:
            cnt=np.bincount(inv);k=np.argsort(-cnt)
        rk=np.empty(len(k),int);rk[k]=np.arange(len(k));out.append((u[k],rk[inv.ravel()]))
    (pc,ic),(ps,is_)=out
    ic=ic.astype('i8');d=np.diff(ic,prepend=0)&0xffff
    pb=lambda p:b''.join(((p>>sh)&255).astype('u1').tobytes() for sh in(24,16,8,0))
    sp=lambda a:(a&255).astype('u1').tobytes()+((a>>8)&255).astype('u1').tobytes()
    if len(ps)>65535: raise Exception('słownik')
    return struct.pack('<4sHHHHI',b'ETK1',w,h,len(L),len(pc),len(ps))+pb(pc)+pb(ps)+sp(d)+sp(is_)
def save(img,fn,q=200,srgb=True):
    w,h,L=enc(img,q,srgb);b=zapis.gz(packblocks(w,h,L));n=os.path.basename(fn)[:-5];zapis.put(fn,b,f'Ostatki, tekstura: {n}. Bloki ETC1 ze słownikiem (tools/etc.py), gzip, base64.');return len(b)
if __name__=='__main__':
    for n in sys.argv[1:]:
        im=Image.open(f'/home/user/w/t/{n}_d.jpg')
        for q in(120,200): print(n,q,save(im,'/home/user/w/tmp/x.json',q))
