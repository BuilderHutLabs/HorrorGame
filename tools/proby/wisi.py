# szuka rzeczy, które wiszą w powietrzu: python wisi.py <strefa>
import sys,os,time,numpy as np
sys.path.insert(0,'/home/user/ostatki/tools');os.chdir('/home/user/ostatki/tools')
zn=sys.argv[1];C=float(sys.argv[2]) if len(sys.argv)>2 else .03;t0=time.time()
import importlib,kit
if zn in('mir','ora'): m=importlib.import_module('z_east');getattr(m,zn)()
elif zn in('por','cha','cry'): m=importlib.import_module('z_west');getattr(m,zn)()
else: m=importlib.import_module('z_'+zn);m.build()
Z=kit.cur()
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
def rotY(P,a): c,s=np.cos(a),np.sin(a);return np.stack([P[:,0]*c+P[:,2]*s,P[:,1],-P[:,0]*s+P[:,2]*c],1)
SKIP=('lisc','brick','plaster','leaves','web','snow','debris','crystal','glass','flame')
for e in(1,2):
    V=[];T=[];M=[];b=0;names=[]
    for p in Z.parts:
        if not p['era']&e or p['mode']=='H': continue
        P=p['pos']
        if p.get('obj'):
            x,y,z,ry=(list(Z.objs[p['obj']])+[0,0,0,0])[:4];P=rotY(P,ry or 0)+np.array([x,y,z])
        V.append(P);T.append(p['idx']+b);M.append(np.full(len(p['idx']),len(names)));names.append(p['mat']+('' if not p.get('obj') else '@'+p['obj']));b+=len(P)
    V=np.concatenate(V);T=np.concatenate(T);M=np.concatenate(M)
    q=np.round(V/.0015).astype(np.int64);_,w=np.unique(q,axis=0,return_inverse=True);w=w.ravel();n=w.max()+1;TT=w[T]
    g=coo_matrix((np.ones(len(T)*2),(np.r_[TT[:,0],TT[:,1]],np.r_[TT[:,1],TT[:,2]])),shape=(n,n));nc,lab=connected_components(g,directed=False);tc=lab[TT[:,0]]
    # ramka i rozmiar każdej wyspy
    lo=np.full((nc,3),1e9);hi=np.full((nc,3),-1e9);tv=V[T]
    for k in range(3): np.minimum.at(lo,tc,tv[:,k]);np.maximum.at(hi,tc,tv[:,k])
    small=(hi-lo).max(1)<3.;
    def cells(idx):
        """próbki powierzchni trójkątów idx co ~C*.7"""
        for a in range(0,len(idx),20000):
            I=idx[a:a+20000];A,B,D=tv[I,0],tv[I,1],tv[I,2];L=np.maximum(np.maximum(np.linalg.norm(B-A,axis=1),np.linalg.norm(D-A,axis=1)),np.linalg.norm(D-B,axis=1));N=np.clip(np.ceil(L/(C*.7)),1,4000).astype(int)
            for nn in np.unique(N):
                J=np.nonzero(N==nn)[0]
                i,j=np.meshgrid(np.arange(nn+1),np.arange(nn+1),indexing='ij');s=(i+j)<=nn;u=(i[s]/nn);v=(j[s]/nn)
                step=max(1,int(4e6//len(u)))
                for c in range(0,len(J),step):
                    JJ=J[c:c+step];P=A[JJ][:,None]+(B-A)[JJ][:,None]*u[None,:,None]+(D-A)[JJ][:,None]*v[None,:,None];k=np.floor(P/C).astype(np.int64)+20000
                    yield (k[...,0]*(1<<34)+k[...,1]*(1<<17)+k[...,2]).ravel(),np.repeat(tc[I[JJ]],len(u))
    OFF=[a*(1<<34)+b*(1<<17)+c for a in(-1,0,1) for b in(-1,0,1) for c in(-1,0,1)]
    sm=np.nonzero(small[tc])[0];K=[];L=[]
    for k,c in cells(sm):
        z=np.unique(np.stack([k,c]),axis=1);K.append(z[0]);L.append(z[1])
    z=np.unique(np.stack([np.concatenate(K),np.concatenate(L)]),axis=1);K,L=z
    dil=np.unique(np.concatenate([K+o for o in OFF]))
    K2=[];L2=[]
    for k,c in cells(np.nonzero(~small[tc])[0]):
        i=np.searchsorted(dil,k);i[i==len(dil)]=0;s=dil[i]==k
        if s.any(): z=np.unique(np.stack([k[s],c[s]]),axis=1);K2.append(z[0]);L2.append(z[1])
    if K2: K=np.r_[K,np.concatenate(K2)];L=np.r_[L,np.concatenate(L2)]
    o=np.argsort(K,kind='stable');K=K[o];L=L[o];ea=[];eb=[]
    # te same komórki: łańcuch kolejnych wysp; sąsiednie: pierwsza wyspa komórki
    s=K[1:]==K[:-1];ea.append(L[1:][s]);eb.append(L[:-1][s]);uk,ui=np.unique(K,return_index=True)
    for of in OFF[14:]:
        i=np.searchsorted(uk,uk+of);i[i==len(uk)]=0;s=uk[i]==uk+of;ea.append(L[ui][s]);eb.append(L[ui[i]][s])
    ea=np.concatenate(ea);eb=np.concatenate(eb);ng,gl=connected_components(coo_matrix((np.ones(len(ea)),(ea,eb)),shape=(nc,nc)),directed=False)
    ar=.5*np.linalg.norm(np.cross(tv[:,1]-tv[:,0],tv[:,2]-tv[:,0]),axis=1);ga=np.zeros(ng);np.add.at(ga,gl[tc],ar);root=ga.argmax()
    # wszystko, co duże, trzyma się domu
    ok=set([root])|set(gl[~small])
    mats=[set() for _ in range(ng)]
    for t_ in np.unique(np.stack([gl[tc],M]),axis=1).T: mats[t_[0]].add(names[t_[1]])
    glo=np.full((ng,3),1e9);ghi=np.full((ng,3),-1e9);np.minimum.at(glo,gl,lo);np.maximum.at(ghi,gl,hi);out=[]
    for i in range(ng):
        if i in ok or (ghi[i]-glo[i]).max()<.03: continue
        ms=sorted(mats[i])
        if all(any(m.startswith(s) for s in SKIP) for m in ms): continue
        # odległość w dół do czegokolwiek
        c=(glo[i]+ghi[i])/2;inside=(tv[:,:,0].min(1)<=ghi[i][0])&(tv[:,:,0].max(1)>=glo[i][0])&(tv[:,:,2].min(1)<=ghi[i][2])&(tv[:,:,2].max(1)>=glo[i][2])&(gl[tc]!=i)&((tv[:,:,1].min(1)<glo[i][1]+.02)|(tv[:,:,1].max(1)>ghi[i][1]-.02));J=np.nonzero(inside)[0];gap=99;gup=99
        for px,pz in((c[0],c[2]),(glo[i][0]*.8+ghi[i][0]*.2,c[2]),(glo[i][0]*.2+ghi[i][0]*.8,c[2]),(c[0],glo[i][2]*.8+ghi[i][2]*.2),(c[0],glo[i][2]*.2+ghi[i][2]*.8)):
            A,B,D=tv[J,0],tv[J,1],tv[J,2];d=(B[:,0]-A[:,0])*(D[:,2]-A[:,2])-(D[:,0]-A[:,0])*(B[:,2]-A[:,2]);d=np.where(np.abs(d)<1e-9,1e-9,d)
            u=((px-A[:,0])*(D[:,2]-A[:,2])-(D[:,0]-A[:,0])*(pz-A[:,2]))/d;v=((B[:,0]-A[:,0])*(pz-A[:,2])-(px-A[:,0])*(B[:,2]-A[:,2]))/d;s=(u>=-1e-6)&(v>=-1e-6)&(u+v<=1+1e-6);y=A[:,1]+u*(B[:,1]-A[:,1])+v*(D[:,1]-A[:,1]);yy=y[s&(y>ghi[i][1]-.03)];y=y[s&(y<glo[i][1]+.03)]
            if len(y): gap=min(gap,glo[i][1]-y.max())
            if len(yy): gup=min(gup,yy.min()-ghi[i][1])
        out.append((gap,c,ghi[i]-glo[i],ms,gup))
    out.sort(key=lambda r:-r[0]);print(f'== {zn} epoka {e}: wysp {nc}, wiszących grup {len(out)}  {time.time()-t0:.0f}s')
    out=[r for r in out if not(r[0]==99 and max(r[2])<.4)]
    for gap,c,s,ms,gup in out[:90]: print(f'  dół {gap:5.2f} góra {gup:5.2f}  środek {c[0]:7.2f} {c[1]:6.2f} {c[2]:7.2f}  rozmiar {s[0]:.2f} {s[1]:.2f} {s[2]:.2f}  {",".join(ms)[:110]}')
