# szuka wąskich szpar w podłogach (gracz wpadałby w nie przy przechodzeniu)
import json,gzip,base64,struct,sys,glob,os
Z={}
for p in sorted(glob.glob('/home/user/ostatki/assets/z/*.json')):
    n_=os.path.basename(p)[:-5]
    if n_=='prop': continue
    r=gzip.decompress(base64.b64decode(json.load(open(p))['dane']));n=struct.unpack('<I',r[:4])[0];Z[n_]=json.loads(r[8:8+n].decode())
F=[(n,f) for n,J in Z.items() for f in J['floors']]
PORT=dict(din=('hall','dining',9.7,1.6,4,'x',1.9),lib=('lib','hall',-9.7,1.6,4,'x',1.9),nurs=('hall','nurs',9.7,7.6,4,'x',1.5),bed=('hall','nurs',9.7,7.6,-4.8,'x',1.3),tow=('tow','hall',-9.7,7.6,-4.8,'x',1.3),up=('lib','hall',-9.7,7.6,4,'x',1.5),ball=('ball','hall',0,1.6,-6.3,'z',2.2),mir=('dining','mir',22.05,1.6,5.72,'x',1.7),ora=('mir','ora',41.65,1.6,5.7,'x',1.7))
for k,(a,b,x,y,z,ax,w) in PORT.items():
    l=.45;h=w/2+.12;F.append(('prog '+k,[x-l if ax=='x' else x-h,x+l if ax=='x' else x+h,z-h if ax=='x' else z-l,z+h if ax=='x' else z+l,y,y,0,3,'wood']))
def hy(f,x,z):
    if not(f[0]<=x<=f[1] and f[2]<=z<=f[3]): return None
    if f[6]==1: return f[4]+(f[5]-f[4])*(x-f[0])/(f[1]-f[0])
    if f[6]==2: return f[4]+(f[5]-f[4])*(z-f[2])/(f[3]-f[2])
    return f[4]
def ground(x,z,y,ph):
    b=-99
    for n,f in F:
        if f[7]&ph:
            h=hy(f,x,z)
            if h is not None and h<=y+.5 and h>b: b=h
    return b
seen=set()
for ph in(1,2):
    L=[(n,f) for n,f in F if f[7]&ph]
    for na,a in L:
        for nb,b in L:
            if a is b: continue
            for ax in(0,1):
                i0,i1,j0,j1=(0,1,2,3) if ax==0 else(2,3,0,1);g=b[i0]-a[i1]
                if not(1e-6<g<.40): continue
                o0,o1=max(a[j0],b[j0]),min(a[j1],b[j1])
                if o1-o0<.5: continue
                m=(o0+o1)/2;e=(lambda f,u:hy(f,u,m)) if ax==0 else(lambda f,u:hy(f,m,u));ya,yb=e(a,a[i1]),e(b,b[i0])
                if ya is None or yb is None or abs(ya-yb)>.45: continue
                for mm in(m,o0+.25,o1-.25):
                    u=a[i1]+g/2;q=ground(u,mm,max(ya,yb),ph) if ax==0 else ground(mm,u,max(ya,yb),ph)
                    if q<max(ya,yb)-.34:
                        k=(na,nb,ph,round(u,2),round(mm,1),ax)
                        if k in seen: continue
                        seen.add(k);print('era',ph,na,'/',nb,'oś','xz'[ax],'szpara %.2f m'%g,'w %.2f'%u,'poprzek %.2f'%mm,'y %.2f'%ya,'dno %.2f'%q)
