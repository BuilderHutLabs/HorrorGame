# Obraz z błaznem nad podestem schodów: scena w Blenderze (Cycles) -> filtr malarski z portrety.py -> tekstury blaz_a/b/c
# użycie: python blazen.py [a|b|c ...] [szer] [próbki]; a = zamyślony, b = patrzy, c = pusty fotel
import sys,os,math,numpy as np
sys.path.insert(0,'/home/user/noce/tools')
import ppl;ppl.LOD=float(os.environ.get('LODB','5'))
from cast import *
import bpy
from mathutils import Matrix,Vector
TMP='/home/user/w/tmp/';AS='/tmp/claude-0/s/997879121388/scratchpad/as/m/'
if not os.path.exists(AS+'ArmChair_01'): AS='/home/user/w/m/'
args=sys.argv[1:];ST=[a for a in args if a in('a','b','c')] or ['a','b','c'];NUM=[int(a) for a in args if a.isdigit()];WPX=NUM[0] if NUM else 1024;SPP=NUM[1] if len(NUM)>1 else 96
lin=lambda h:tuple(((int(h[i:i+2],16)/255)**2.2) for i in(1,3,5))
b3=lambda P:np.stack([np.asarray(P)[:,0],-np.asarray(P)[:,2],np.asarray(P)[:,1]],1)   # y w górę -> z w górę
# ---------- materiały ----------

def mat(n,c='#808080',rough=.7,metal=0.,sheen=0.,vc=False,bump=0.,bs=60.,em=None,es=1.,sss=0.,var=.0,vs=6.,spec=.4,stretch=(1,1,1),gam=2.2):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];L=t.links;b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Specular IOR Level'].default_value=spec
    if sheen: b.inputs['Sheen Weight'].default_value=sheen;b.inputs['Sheen Roughness'].default_value=.4
    if sss: b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(.02,.008,.005);b.inputs['Subsurface Scale'].default_value=1.
    co=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=stretch;L.new(co.outputs['Object'],mp.inputs['Vector'])
    if vc: a=t.nodes.new('ShaderNodeVertexColor');a.layer_name='Col';g=t.nodes.new('ShaderNodeGamma');g.inputs[1].default_value=gam;L.new(a.outputs[0],g.inputs[0]);src=g.outputs[0]
    else: a=t.nodes.new('ShaderNodeRGB');a.outputs[0].default_value=(*lin(c),1);src=a.outputs[0]
    if var:
        nz_=t.nodes.new('ShaderNodeTexNoise');nz_.inputs['Scale'].default_value=vs;nz_.inputs['Detail'].default_value=5;L.new(mp.outputs[0],nz_.inputs['Vector']);r=t.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=.3;r.inputs[2].default_value=.7;r.inputs[3].default_value=1-var;r.inputs[4].default_value=1+var*.6;L.new(nz_.outputs[0],r.inputs[0]);mx=t.nodes.new('ShaderNodeVectorMath');mx.operation='SCALE';L.new(src,mx.inputs[0]);L.new(r.outputs[0],mx.inputs['Scale']);src=mx.outputs[0]
    L.new(src,b.inputs['Base Color'])
    if bump:
        n2=t.nodes.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=bs;n2.inputs['Detail'].default_value=3;L.new(mp.outputs[0],n2.inputs['Vector']);bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.02;L.new(n2.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    if em: b.inputs['Emission Color'].default_value=(*lin(em),1);b.inputs['Emission Strength'].default_value=es
    return m
def imat(n,path=None,img=None,es=1.,alpha=False):
    """obrazek świecący sam z siebie (tło za oknem, sala balowa, goście)"""
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;t.nodes.clear();L=t.links;o=t.nodes.new('ShaderNodeOutputMaterial');e=t.nodes.new('ShaderNodeEmission');i=t.nodes.new('ShaderNodeTexImage');i.image=img or bpy.data.images.load(path);e.inputs[1].default_value=es;L.new(i.outputs[0],e.inputs[0])
    if alpha: tr=t.nodes.new('ShaderNodeBsdfTransparent');mx=t.nodes.new('ShaderNodeMixShader');L.new(i.outputs[1],mx.inputs[0]);L.new(tr.outputs[0],mx.inputs[1]);L.new(e.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],o.inputs[0])
    else: L.new(e.outputs[0],o.inputs[0])
    return m
def image(n,A_):
    """tablica liniowa (h,w,3|4) -> obraz Blendera"""
    h,w=A_.shape[:2];I=bpy.data.images.new(n,w,h,alpha=True,float_buffer=True);B_=np.ones((h,w,4),np.float32);B_[...,:A_.shape[2]]=A_;I.pixels.foreach_set(B_[::-1].ravel());I.update();return I
def mesh(n,V,F,m,C=None,uv=None,smooth=True,col=None):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(v) for v in V],[],[tuple(int(i) for i in f) for f in F]);me.validate()
    if C is not None: a=me.color_attributes.new('Col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.concatenate([np.asarray(C)[:,:3],np.ones((len(C),1))],1).astype(np.float32).ravel())
    if uv is not None: u=me.uv_layers.new();u.data.foreach_set('uv',np.asarray(uv,np.float32).ravel())
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new(n,me);o.data.materials.append(m);(col or bpy.context.scene.collection).objects.link(o);return o
def part(n,p,m,col): return mesh(n,b3(p.P),p.T,m,C=p.C,col=col)
def box(n,c,s,m,bev=.0,rz=0.,col=None,rx=0.,ry=0.):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c,rotation=(rx,ry,rz));o=bpy.context.object;o.name=n;o.scale=s;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(m)
    if bev: q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3
    if col: [k.objects.unlink(o) for k in o.users_collection];col.objects.link(o)
    return o
def plane(n,c,w,h,m,rz=0.):
    """pionowa płaszczyzna zwrócona do widza (-y)"""
    x=np.array([math.cos(rz),math.sin(rz),0]);z=np.array([0,0,1.]);c=np.array(c,float);V=[c-x*w/2-z*h/2,c+x*w/2-z*h/2,c+x*w/2+z*h/2,c-x*w/2+z*h/2];return mesh(n,V,[(0,1,2,3)],m,uv=[(0,0),(1,0),(1,1),(0,1)],smooth=False)
def ball(n,c,r,m,col=None,sc=None,seg=24):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=c,segments=seg,ring_count=seg//2);o=bpy.context.object;o.name=n;o.data.materials.append(m);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
    if sc: o.scale=sc
    if col: [k.objects.unlink(o) for k in o.users_collection];col.objects.link(o)
    return o
def tubo(n,P,r,m,col=None,k=12): p=tube(np.asarray(P,float),r,k);return mesh(n,p.P,p.T,m,col=col)   # punkty już w osiach Blendera
# ---------- scena ----------
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=SPP;sc.cycles.use_denoising=True;sc.cycles.seed=3;sc.cycles.max_bounces=6;sc.cycles.sample_clamp_indirect=3.;sc.render.threads_mode='FIXED';sc.render.threads=4
sc.view_settings.view_transform='Standard';sc.render.image_settings.file_format='OPEN_EXR';sc.render.image_settings.color_depth='32';sc.render.resolution_x=WPX;sc.render.resolution_y=WPX*3//4
W_=bpy.data.worlds.new('w');sc.world=W_;W_.use_nodes=True;W_.node_tree.nodes['Background'].inputs[0].default_value=(.020,.022,.030,1);W_.node_tree.nodes['Background'].inputs[1].default_value=1.
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));sc.collection.objects.link(cam);cam.location=(.12,-6.4,1.05);cam.rotation_euler=(math.radians(87.6),0,0);cam.data.lens=95;cam.data.sensor_width=36;sc.camera=cam
wood=mat('drewno','#2e1c12',.45,var=.45,vs=3.,stretch=(6,6,.8),bump=.15,bs=20);panel=mat('boazeria','#2b2419',.55,var=.4,vs=2.5,stretch=(5,5,.6));wall=mat('sciana','#26301f',.85,var=.35,vs=2.2,bump=.1);gold=mat('zloto','#d79a3a',.28,1.,var=.2,vs=30);brass=mat('mosiadz','#e2a94a',.22,1.);pap=mat('papier','#e6d6b0',.8,var=.18,vs=14)
floor_=mat('podloga','#33200f',.38,var=.5,vs=2.,stretch=(9,.7,1));cloth=mat('obrus','#3a2a18',.9,sheen=.4,var=.3,vs=8,bump=.3,bs=30);green=mat('kotara','#1c3326',.85,sheen=.5,var=.25,vs=5);black=mat('czern','#060505',.6);wax=mat('wosk','#e8dcc0',.5,sss=.3)
box('podl',(0,2.,-.05),(12,14,.1),floor_)
# dywan: tkany wzór policzony w numpy
def dywan(h=700,w=1000):
    y,x=np.mgrid[0:h,0:w].astype(np.float32);u=x/w*2-1;v=y/h*2-1;q=np.random.default_rng(5);r=np.maximum(np.abs(u)*w/h,np.abs(v)*1.);e=np.minimum((1-np.abs(u))*w/h,1-np.abs(v));C=np.zeros((h,w,3))+lin('#4a1512');s=lambda a,b,t:(lambda k:k*k*(3-2*k))(np.clip((t-a)/(b-a),0,1))
    f=np.cos(u*w/h*22)*np.cos(v*22)+.6*np.cos(u*w/h*44)*np.cos(v*44)+.35*np.cos(u*w/h*11)*np.cos(v*11);m=s(.2,.32,f);C=C*(1-m[...,None])+np.array(lin('#8a5a26'))*m[...,None];m=s(.75,.9,f);C=C*(1-m[...,None])+np.array(lin('#1c2c3a'))*m[...,None]
    bd=s(.30,.28,e);z=np.abs(((u*w/h*9+v*9)%1)-.5)*2;C=C*(1-bd[...,None])+(np.array(lin('#141c26'))*(1-s(.45,.55,z))[...,None]+np.array(lin('#96682e'))*s(.45,.55,z)[...,None])*bd[...,None];ln=np.exp(-((e-.29)/.012)**2)+np.exp(-((e-.05)/.012)**2);C=C*(1-ln[...,None].clip(0,1))+np.array(lin('#a87a3a'))*ln[...,None].clip(0,1);return C*(1+.12*q.standard_normal((h,w,1)))
def dyw():
    m=bpy.data.materials.new('dywan');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];i=t.nodes.new('ShaderNodeTexImage');i.image=image('dyw',np.clip(dywan(),0,1));t.links.new(i.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.95;b.inputs['Sheen Weight'].default_value=.3;return m
mesh('dywan',[(-2.0,-2.4,.006),(1.75,-2.4,.006),(1.75,1.05,.006),(-2.0,1.05,.006)],[(0,1,2,3)],dyw(),uv=[(0,0),(1,0),(1,1),(0,1)],smooth=False)
# ściana z oknem po lewej i otwartymi drzwiami na bal po prawej
YW=1.75;WX=(-1.62,-.62);WZ=(.80,2.62);DX=(.74,1.84);DZ=2.42
for a,b_,z0,z1 in((-5,WX[0],0,4),(WX[0],WX[1],0,WZ[0]),(WX[0],WX[1],WZ[1],4),(WX[1],DX[0],0,4),(DX[0],DX[1],DZ,4),(DX[1],5,0,4)): box('mur',((a+b_)/2,YW+.12,(z0+z1)/2),(b_-a,.24,z1-z0),wall)
for a,b_ in((-3.2,WX[0]-.12),(WX[1]+.12,DX[0]-.14),(DX[1]+.14,3.4)):   # boazeria
    n=max(1,round((b_-a)/.55));w=(b_-a)/n;box('cok',((a+b_)/2,YW-.02,.09),(b_-a,.06,.18),panel,.01);box('list',((a+b_)/2,YW-.03,.98),(b_-a,.08,.05),panel,.012)
    for i in range(n): box('pan',(a+w*(i+.5),YW-.01,.55),(w-.05,.03,.72),panel,.012);box('pan2',(a+w*(i+.5),YW-.025,.55),(w-.20,.03,.54),panel,.014)
def rama(x0,x1,z0,z1,w,d,m,dol=True):
    for a,b_ in((x0-w/2,x0+w/2),(x1-w/2,x1+w/2)): box('fut',((a+b_)/2,YW-.02,(z0+z1)/2),(w,d,z1-z0+(w if dol else 0)),m,.014)
    box('nad',((x0+x1)/2,YW-.03,z1+w*.3),(x1-x0+w*1.5,d+.03,w),m,.014)
    if dol: box('par',((x0+x1)/2,YW-.07,z0-.02),(x1-x0+w*1.4,d+.12,.05),m,.012)
rama(*WX,*WZ,.10,.10,wood);rama(*DX,0,DZ,.13,.12,wood,False)
for x in(np.mean(WX),): box('szpr',(x,YW+.03,np.mean(WZ)),(.035,.04,WZ[1]-WZ[0]),wood)
for z in(1.42,2.03): box('szpr2',(np.mean(WX),YW+.03,z),(WX[1]-WX[0],.04,.028),wood)
# noc za oknem: kometa, wieża z zegarem, śnieg na dachach
def noc(h=900,w=900):
    y,x=np.mgrid[0:h,0:w].astype(np.float32);u=x/w;v=1-y/h;q=np.random.default_rng(12);C=np.array(lin('#1b2f52'))*(.35+1.15*np.exp(-v*2.2))[...,None];st=q.random((h,w))>.9996;st=np.asarray(Image_blur(st.astype(np.float32),1.1))*5;C=C+st[...,None]*np.array([.9,.95,1.])*.55
    cx,cy=.40,.66;dx,dy=u-cx,v-cy;a=math.radians(34);s=dx*math.cos(a)+dy*math.sin(a);t=-dx*math.sin(a)+dy*math.cos(a);tl=np.where(s>0,np.exp(-s/.20)*np.exp(-(t/(.008+.10*s.clip(0)))**2),0);hd=np.exp(-(np.hypot(dx,dy)/.012)**2)*3+.35*np.exp(-np.hypot(dx,dy)/.045);C=C+(tl*1.3+hd)[...,None]*np.array([1.,.93,.78])
    r=lambda x0,x1,h0:(u>x0)&(u<x1)&(v<h0);bud=np.array(lin('#0d131d'));sn=np.array(lin('#5b6f8e'))
    hor=.13+.03*np.sin(u*9)+.012*np.sin(u*31);m=v<hor;C[m]=(sn*.8)[None]*(.5+.5*np.exp(-(hor-v)[m]*14))[:,None]
    T0,T1,TH=.60,.78,.40;m=r(T0,T1,TH);C[m]=bud;ap=(np.abs(u-(T0+T1)/2)<(.54-v)*.62)&(v>=TH)&(v<.54);C[ap]=bud*.8;ed=ap&(np.abs(u-(T0+T1)/2)>(.54-v)*.62-.012);C[ed]=sn
    d=np.hypot(u-.69,(v-.33));C[d<.045]=np.array(lin('#e0c890'))*.9;C[(np.abs(u-.69)<.004)&(v>.33)&(v<.368)]=bud
    m=r(.0,.60,.20)|r(.78,1.,.18);C[m]=bud;m=(v>.20)&(v<.215)&(u<.60)|(v>.18)&(v<.195)&(u>.78);C[m]=sn
    for i in range(6): x0=.05+.09*i;m=(u>x0)&(u<x0+.03)&(v>.12)&(v<.17);C[m]=np.array(lin('#d89a44'))*(.25+.5*q.random())
    return C
from scipy.ndimage import gaussian_filter
Image_blur=lambda a,s:gaussian_filter(a,s)
o=plane('noc',(np.mean(WX)-.05,YW+.6,1.45),1.15,1.5,imat('noc',img=image('noc',noc()),es=1.05))
# bal: złota sala, żyrandole i goście z gry w maskach
def sala(h=900,w=700):
    y,x=np.mgrid[0:h,0:w].astype(np.float32);u=x/w;v=1-y/h;C=np.array(lin('#c07a30'))*(.30+.85*np.exp(-((v-.55)/.30)**2)*1.35)[...,None];pl=(np.abs(((u*4.2)%1)-.5)<.17)&(v>.24)&(v<.86);C=np.where(pl[...,None],np.array(lin('#e8c890'))*(.55+.5*v)[...,None],C);C=np.where((v<.24)[...,None],np.array(lin('#7a4618'))*(.35+2.2*v)[...,None],C);q=np.random.default_rng(3)
    for i in range(26):
        a=i/26*6.28;px=.5+.26*math.cos(a);py=.60+.03*math.sin(a);d=np.hypot(u-px,(v-py)*h/w);C=C+(np.exp(-(d/.010)**2)*5+.32*np.exp(-d/.05))[...,None]*np.array([1.,.72,.36])
    for px in(.07,.93):
        for k in range(3): d=np.hypot(u-px-.03*(k-1),(v-.44-.01*(k%2))*h/w);C=C+(np.exp(-(d/.009)**2)*4+.25*np.exp(-d/.05))[...,None]*np.array([1.,.72,.36])
    return gaussian_filter(C,(2.2,2.2,0))
plane('sala',(1.55,YW+7.,2.35),6.2,6.2,imat('sala',img=image('sala',sala()),es=1.25))
box('parkiet',(1.5,YW+4,-.045),(7,8.5,.1),mat('parkiet','#8a5a2a',.18,var=.3,vs=3))
def gosc(n,x,y,h,ty=0,fl=1,k=1.):
    r=np.fromfile('/home/user/w/pt/'+n+'.raw',np.uint8);w=1024;H_=len(r)//4//w;r=r.reshape(H_,w,4)[::-1].astype(np.float32)/255;a=np.clip(r[...,3:],0,1);c=r[...,:3]**2*4;ys=np.where(a[...,0].max(1)>.4)[0];c=c[:ys[-1]+1];a=a[:ys[-1]+1];hh=len(a);A4=np.concatenate([gaussian_filter(np.clip(c,0,3),(2.5,2.5,0))*np.array([1.05,.84,.56])*k*1.25+np.array([.050,.026,.009]),gaussian_filter(a,(2.,2.,0))],2);A4=A4[:,::fl];full=h*hh/(ys[-1]-ys[0]+1);plane('g_'+n,(x,y,full/2+ty),full*w/hh,full,imat('g_'+n,img=image('g_'+n,A4),es=1.,alpha=True))
# ---------- fotel ----------
FX,FY,FR=-.02,-.75,math.radians(-24)
bpy.ops.import_scene.gltf(filepath=AS+'ArmChair_01/ArmChair_01.gltf');ch=[o for o in bpy.context.selected_objects];rt=bpy.data.objects.new('fotel',None);sc.collection.objects.link(rt)
for o in ch:
    if o.parent is None: o.parent=rt
rt.location=(FX,FY,0);rt.rotation_euler=(0,0,FR);rt.scale=(1.16,1.16,1.13)
for o in ch:
    for s in getattr(o,'material_slots',[]):
        t=s.material.node_tree;b=[n for n in t.nodes if n.type=='BSDF_PRINCIPLED'][0];l=b.inputs['Base Color'].links
        if l: h_=t.nodes.new('ShaderNodeHueSaturation');h_.inputs['Saturation'].default_value=.75;h_.inputs['Value'].default_value=float(os.environ.get('CHV','.75'));h_.inputs['Hue'].default_value=.5;src=l[0].from_socket;t.links.new(src,h_.inputs['Color']);mu=t.nodes.new('ShaderNodeVectorMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=(.62,.46,.26);t.links.new(h_.outputs[0],mu.inputs[0]);t.links.new(mu.outputs[0],b.inputs['Base Color'])
# ---------- stolik: list ze złamaną pieczęcią, zgasła świeca ----------
TX,TY,TZ=-1.06,-.12,.74
box('blat',(TX,TY,TZ),(.86,.62,.03),wood,.01)
def obrus():
    n=160;m=22;a=np.linspace(0,2*PI,n,endpoint=False);hx,hy=.46,.34;P=[]
    sq=lambda a,p:(np.sign(np.cos(a))*np.abs(np.cos(a))**p,np.sign(np.sin(a))*np.abs(np.sin(a))**p)
    x,y=sq(a,.28);P.append(np.stack([x*0+TX,y*0+TY,np.full(n,TZ+.022)],1));P.append(np.stack([TX+x*hx,TY+y*hy,np.full(n,TZ+.022)],1))
    for i in range(m): t=(i+1)/m;f=.028*min(1,t*2.5)*(np.cos(a*13+.7)+.6*np.cos(a*22+2));P.append(np.stack([TX+x*(hx+.02+f+.05*t),TY+y*(hy+.02+f+.05*t),TZ+.018-(.50+.03*np.cos(4*a))*t+0*a],1))
    P=np.array(P);k=len(P);F=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(k-1) for j in range(n)];mesh('obrus',P.reshape(-1,3),F,cloth)
obrus()
def kartka(P,n): # siatka (k,l,3)
    k,l=P.shape[:2];mesh(n,P.reshape(-1,3),[(i*l+j,i*l+j+1,(i+1)*l+j+1,(i+1)*l+j) for i in range(k-1) for j in range(l-1)],pism)
def pismo(h=560,w=400):
    C=np.zeros((h,w,3))+lin('#ead9b2');q=np.random.default_rng(8)
    for r in range(13):
        y=60+r*32;x=46
        while x<w-60-(120 if r==12 else 0):
            l=int(18+q.random()*46)
            for i in range(l):
                yy=int(y+5*math.sin(i*.9+q.random()*.6)-(7 if q.random()<.06 else 0));C[yy:yy+3,x+i:x+i+2]=lin('#2a1a10')
            x+=l+10
    return C
pism=None
def letter():
    global pism;m=bpy.data.materials.new('pismo');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];i=t.nodes.new('ShaderNodeTexImage');i.image=image('pismo',pismo());t.links.new(i.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.85;pism=m
    # list zwisa z krawędzi stołu
    k,l=16,8;P=np.zeros((k,l,3))
    for i in range(k):
        s=i/(k-1)*.34;e=.13
        for j in range(l):
            u=(j/(l-1)-.5)*.25
            if s<e: y,z=TY-.34-.03+(e-s),TZ+.027+.01*math.sin(j)
            else: th=min(1.35,(s-e)/.06*1.35);y=TY-.37-.05*math.sin(th)*min(1,(s-e)/.06)-.012*(s-e)/.2;z=TZ+.027-(s-e)*.97
            P[i,j]=(TX+.10+u*math.cos(.18)-(0 if s<e else 0),y+u*math.sin(.18)*.4,z)
    o=mesh('list',P.reshape(-1,3),[(i*l+j,i*l+j+1,(i+1)*l+j+1,(i+1)*l+j) for i in range(k-1) for j in range(l-1)],m,uv=[c for i in range(k-1) for j in range(l-1) for c in((j/(l-1),1-i/(k-1)),((j+1)/(l-1),1-i/(k-1)),((j+1)/(l-1),1-(i+1)/(k-1)),(j/(l-1),1-(i+1)/(k-1)))])
    ball('piecz',(TX+.12,TY-.405,TZ-.13),.022,mat('lak','#8a1210',.35),sc=(1,.3,1))
letter()
def swieca(x,y,z,h,lit=0):
    pr=[(.060,0),(.062,.008),(.020,.020),(.012,.05),(.018,.075),(.011,.10),(.024,.135),(.026,.145),(.0,.146)];n=24;V=[(x+r*math.cos(a),y+r*math.sin(a),z+q) for r,q in pr for a in np.linspace(0,2*PI,n,endpoint=False)];mesh('lich',V,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(pr)-1) for j in range(n)],brass);tubo('sw',[(x,y,z+.14),(x,y,z+.14+h)],.013,wax);tubo('kn',[(x,y,z+.14+h),(x+.004,y,z+.155+h)],.002,black)
[swieca(TX+x,TY+.12,TZ+.02,h) for x,h in((-.20,.05),(.02,.11),(.25,.075))]
def plomien(col):
    p=(TX+.02,TY+.12,TZ+.02+.14+.11+.032);ball('plomien',p,.011,mat('ogien','#ffcf80',.5,em='#ffb050',es=22.),col,sc=(.85,.85,2.3));l=bpy.data.lights.new('pl','POINT');l.energy=7;l.color=(1,.62,.28);l.shadow_soft_size=.03;o=bpy.data.objects.new('pl',l);col.objects.link(o);o.location=(p[0],p[1]-.03,p[2]+.02)
# ---------- kotara przy oknie ----------
def kotara(x0,x1,z0,z1,y,k,m,seed=0,wiaz=None):
    n=90;r=40;q=np.random.default_rng(seed);ph=q.random(3)*6.28;V=[]
    for i in range(r):
        t=i/(r-1);z=z1+(z0-z1)*t
        for j in range(n):
            u=j/(n-1);w=1.
            if wiaz: d=(z-wiaz)/.45;w=1-.62*math.exp(-d*d)
            x=x0+(x1-x0)*u*w;V.append((x,y+.045*math.cos(u*k*6.28+ph[0]+.5*math.sin(t*3))+.02*math.cos(u*k*2.3*6.28+ph[1]),z))
    return mesh('kotara',V,[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(r-1) for j in range(n-1)],m)
kotara(-2.35,-1.45,.0,3.2,YW-.22,5,green,2,1.15);kotara(-.40,-.78,.0,3.2,YW-.22,3.2,green,4,1.15);tubo('karn',[(-2.4,YW-.22,3.0),(-.3,YW-.22,3.0)],.02,gold)
kotara(2.35,1.74,.0,3.4,YW-.25,4,green,7,1.2)
box('skrzydlo',(DX[0]-.02+.0,YW+.62,1.2),(.05,1.05,2.38),wood,.01)
# ---------- błazen ----------
def fk(B,P,E={}):
    """jak Body.fk, ale z dowolnymi obrotami kości (eulery) w E"""
    nm=dict(LA='LeftArm',LF='LeftForeArm',LH='LeftHand',RA='RightArm',RF='RightForeArm',RH='RightHand',LL='LeftUpLeg',LK='LeftLeg',RL='RightUpLeg',RK='RightLeg',LT='LeftFoot',RT='RightFoot',LS='LeftShoulder',RS='RightShoulder');R0=P['root'];Y0=P['yaw'];dr={nm[k]:Y0@np.asarray(v,float) for k,v in P.items() if k in nm};tw={nm[k]:v for k,v in P.get('tw',{}).items()};G=[None]*len(BN);T=[None]*len(BN)
    for i,k in enumerate(BN):
        p=PAR[i];Gp=R0 if p<0 else G[p];g=Gp@eul(*E[k]) if k in E else Gp
        if k=='Head' and 'HD' in P: d_,rl=P['HD'];z_=nz(A(*d_));x_=nz(np.cross(A(0,1,0),z_));g=np.stack([x_,np.cross(z_,x_),z_],1)@rot((0,0,1),rl)
        if k in dr: g=minrot(Gp@(B.t[i]-B.h[i]),dr[k])@Gp
        if k in tw: g=rot(g@(B.t[i]-B.h[i]),tw[k])@g
        G[i]=g;T[i]=(B.h[i]+P['t'] if p<0 else T[p]+G[p]@(B.h[i]-B.h[p]))
    return np.array(G),np.array([t-g@h for t,g,h in zip(T,G,B.h)])
U_='expression/units/caucasian/'
MIM=dict(a={U_+'eyebrows-left-inner-up':.55,U_+'eyebrows-right-inner-up':.55,U_+'mouth-depression':.7,U_+'eye-left-closure':.78,U_+'eye-right-closure':.78,U_+'mouth-compression':.3},b={'eyes/l-eye-scale-incr':.9,'eyes/r-eye-scale-incr':.9,U_+'eyebrows-left-down':.30,U_+'eyebrows-right-down':.30,U_+'mouth-depression':.45,U_+'eye-left-opened-up':1.,U_+'eye-right-opened-up':1.,U_+'mouth-compression':.35})
CZ,ZL='#841410','#a5701e'
def blazen(st,col):
    ex=dict(MIM[st]);ex.update({'nose/nose-scale-vert-incr':.0,'cheek/l-cheek-bones-incr':.5,'cheek/r-cheek-bones-incr':.5,'cheek/l-cheek-volume-decr':.7,'cheek/r-cheek-volume-decr':.7});ex={k:v for k,v in ex.items() if v and os.path.exists(D+'targets/'+k+'.target.gz')}
    B=Body('male',{'young':.75,'old':.25},'min','min',H=1.80,ex=ex);L=levels(B);s=L['s'];E0=B.E;k=B.sc
    yaw=math.radians(24);Y0=rot((0,1,0),-yaw);siad=np.array([FX,.50,-FY]);hp=B.h[0]
    root=Y0@rot((1,0,0),-.30);P=dict(yaw=Y0,root=root,t=siad+Y0@A(0,0,.02)-hp,LL=(.20,.10,1.),LK=(.06,-.72,.62),RL=(-.13,.06,1.),RK=(-.04,-.90,.30),LT=(.22,-.10,1.),RT=(-.12,-.30,1.),LA=(.20,-.90,.30),LF=(-.56,-.22,.72),LH=(-.80,-.25,.45),RA=(-.22,-.92,.20),RF=(.58,-.28,.72),RH=(.80,-.35,.45),tw=dict(LF=.5,RF=-.5))
    E=dict(LowerBack=(.22,0,0),Spine=(.24,0,0),Spine1=(.22,0,.03),Neck=(.12,.06,.02),Head=(.10,.14,.08),LeftFingerBase=(.0,0,0),LeftHandFinger1=(.7,0,0),RightHandFinger1=(.7,0,0))
    P['HD']=((-.42,-.62,.80),.16) if st=='a' else ((.04,-.13,1.),-.12)
    if st=='b': E.update(Neck=(.10,.12,-.03),Spine1=(.18,.05,0))
    G,T=fk(B,P,E);ps=lambda p:skin(p.P,p.N,p.W,G,T)
    def add(p,m,n): q=Part(*ps(p)[:2],p.T,p.uv,p.C,p.W);return part(n,q,m,col)
    suk=mat('sukno_'+st,rough=.78,vc=True,sheen=.12,var=.30,vs=6,bump=.8,bs=9);sk=mat('skora_'+st,rough=.5,gam=1.,vc=True,sss=.22,var=.08,vs=20);LB=Cc
    # skóra: blada, zaczerwieniony nos i powieki, ciemne usta
    C=np.zeros((len(B.V),3))+lin('#d9b096');Vh=B.V-E0;f=lambda c,r,sx=1:np.exp(-(((np.abs(Vh[:,0])-c[0])/r[0])**2+((Vh[:,1]-c[1])/r[1])**2+((Vh[:,2]-c[2])/r[2])**2))
    mix=lambda C,h,w:C*(1-w[:,None])+np.array(lin(h))*w[:,None];ust=(B.V[:,2]>E0[2]);C=mix(C,'#a85c4a',.45*f((0,-.045*k,.03*k),(.018*k,.018*k,.03*k)));C=mix(C,'#6a3a38',.80*f((.031*k,-.012*k,.0),(.024*k,.012*k,.03*k)));C=mix(C,'#a8563e',.25*f((.05*k,-.045*k,.0),(.022*k,.02*k,.04*k)))
    mo=B.j.get('joint-mouth',E0+A(0,-.075*k,.02*k))-E0;C=mix(C,'#7c2c26',.75*np.clip(1.4*f((0,mo[1],mo[2]+.01),(.021*k,.0062*k,.03*k)),0,1)*ust)
    Q,N=skin(B.V,B.N,B.W,G,T);keep=np.isin(DOM,[BI[b] for b in BN if any(t in b for t in('Head','Neck','Hand','Finger','Thumb'))]);F=BF[keep[BF].any(1)];mesh('cialo',b3(Q),[tuple(dict.fromkeys(x)) for x in F],sk,C=C,col=col).modifiers.new('s','SUBSURF').render_levels=1
    # strój: czerwień i stare złoto, na pół
    pol=lambda a,b_:(lambda p,n:np.where((p[:,0]>0)[:,None],Cc(a,.7),Cc(b_,.7)))
    p=coat(B,CZ,n=1600,front=('plain','plain'),slv='plain',off=.017,low=.20,sm=14,shape=plask(B));p[0].C=pol(CZ,'#7a120f')(p[0].P,0);add(p[0],suk,'kaftan')
    p=shell(B,LEG+LW,.008,1400,tri_uv('plain',2.),Cc(CZ,.8),10,cond=lambda V:(V[:,1]<L['w']+.02)&(V[:,1]>.075*s),grow=1);p.C=pol('#7a120f',CZ)(p.P,0);add(p,suk,'nogawice')
    zl=mat('zl_'+st,'#c08a32',.45,.6,sheen=.2,var=.2,vs=20)
    for q in hem(B,TOR+ARM+['Hips'],.018,.008,Cc(ZL),cond=lambda V:(V[:,1]>L['w']-.20*s)&(V[:,1]<L['n']+.012*s)&(ramie(B,V)<-.012),grow=2,sm=14,n=120): add(q,zl,'lamowka')
    # pas
    u,TT=region(B,TOR+['Hips']);V_=B.V[u];rg=np.array([(lambda P:P+nz(A(P[0],0,P[2]-L['zc']))*.024)(max(V_[np.abs(V_[:,1]-L['w']+.02)<.02],key=lambda p:p[0]*math.sin(a)+(p[2]-L['zc'])*math.cos(a))*A(1,0,1)+A(0,L['w']-.02,0)) for a in np.linspace(0,2*PI,33)]);pt=tube(rg,.013,8);d,i=cKDTree(B.V).query(pt.P);pt.W=B.W[i];add(pt,zl,'pas')
    # kołnierz w zęby, każdy z dzwonkiem
    dzw=[]
    n=240;zeb=9;a=np.linspace(0,2*PI,n,endpoint=False);nk=B.h[BI['Neck']];rows=[];tr=np.abs(((a/(2*PI)*zeb+.5)%1)-.5)*2   # 1 = czubek zęba
    for t in np.linspace(0,1,14):
        r0=.066*s;R=.235*s*(.62+.38*tr);r=r0+(R-r0)*t;y=nk[1]+.045*s-.085*s*t**1.4-.075*s*t*t*(.3+.7*tr);rows.append(np.stack([r*np.sin(a)*1.10,np.full(n,0.)+y,nk[2]+.005+r*np.cos(a)*(.80+.12*(np.cos(a)>0))],1))
    kol=np.array(rows);dd,ii=cKDTree(B.V[keep|np.isin(DOM,[BI[b] for b in TOR+ARM])]).query(kol.reshape(-1,3));ksz=np.array([Cc(CZ,.7) if int(((x/(2*PI)*zeb+.5)))%2 else Cc(ZL,.7) for x in a]);p=sheet(kol,lambda v,u:uvc('plain',u,v),np.tile(ksz,(14,1)),True);w=np.zeros((len(p.P),len(BN)));hh=np.clip((np.abs(p.P[:,0])-.10*s)/(.12*s),0,1)*.35;w[:,BI['Spine1']]=1-hh;w[:,BI['LeftShoulder']]=np.where(p.P[:,0]>0,hh,0);w[:,BI['RightShoulder']]=np.where(p.P[:,0]<=0,hh,0);p.W=w;o=add(p,suk,'kolnierz');q=o.modifiers.new('g','SOLIDIFY');q.thickness=.006
    QP,_=ps(p);QP=QP.reshape(14,n,3)
    for j in range(zeb): i=int(round((j)/zeb*n+n/zeb*.0))%n;i=int(np.argmax(np.where(np.abs(((np.arange(n)-j*n/zeb+n/2)%n)-n/2)<n/zeb/2,tr,-1)));dzw.append((QP[-1,i]+A(0,-.012,0)+nz(QP[-1,i]-QP[-3,i])*.006,.0135))
    zs=10;nn_=240;a2=np.linspace(0,2*PI,nn_,endpoint=False);t2=np.abs(((a2/(2*PI)*zs+.5)%1)-.5)*2;ri=np.stack([np.interp(a2,np.linspace(0,2*PI,33),rg[:,i]) for i in range(3)],1);zc=L['zc'];Rw=[]
    for t in np.linspace(0,1,12): g_=nz((ri-[0,0,zc])*[1,0,1]);Rw.append(ri+g_*(.022+.085*t**.8+.012*np.sin(a2*5+1)[:,None]*t)+np.stack([0*a2,-.02*t-(.12+.13*t2)*t*s*1.05,0*a2],1))
    Rw=np.array(Rw);k2=np.array([Cc(CZ,.7) if int((x/(2*PI)*zs+.5))%2 else Cc(ZL,.7) for x in a2]);p=sheet(Rw,lambda v,u:uvc('plain',u,v),np.tile(k2,(12,1)),True);w=np.zeros((len(p.P),len(BN)));t_=np.repeat(np.linspace(0,1,12),nn_)**.6;x_=np.clip(.5+p.P[:,0]/.10,0,1);w[:,BI['Hips']]=1-t_;w[:,BI['LeftUpLeg']]=t_*x_;w[:,BI['RightUpLeg']]=t_*(1-x_);p.W=w;o=add(p,suk,'spodniczka');q=o.modifiers.new('g','SOLIDIFY');q.thickness=.006
    # kaptur i trzy rogi z dzwonkami; rogi opadają pod własnym ciężarem w pozie
    H=BI['Head'];hw=lambda p:G[H]@(np.asarray(p)*k+E0)+T[H]
    kp=S().ell((0,.030,-.055),(.096,.118,.122),CZ).ell((0,-.075,-.045),(.074,.10,.080),CZ,.03).ell((0,-.030,.075),(.060,.088,.095),CZ,.010,op=-1).ell((0,-.055,.060),(.058,.078,.075),CZ,.02,op=-1).mesh((-.15,-.20,-.22),(.15,.19,.09),.0045,9000,'plain',4.);kp.C=np.where((kp.P[:,0]>0)[:,None],Cc('#7a120f',.7),Cc(CZ,.7));kp.W=np.zeros((len(kp.P),len(BN)));kp.W[:,H]=1;xf(kp,None,E0,k);add(kp,suk,'kaptur')
    def rog(o,d1,d2,l,c,sag):
        P0=hw(o);R=G[H];v=nz(R@A(*d1));v2=nz(R@A(*d2));n=22;Pt=[P0];x=P0.copy();dr_=v
        for i in range(1,n): t=i/(n-1);dr_=nz(v*(1-t)+v2*t+A(0,-1,0)*sag*t*t*2.2);x=x+dr_*l/(n-1);Pt.append(x)
        Pt=np.array(Pt);r=.062*(1-np.linspace(0,1,n))**.85+.011;q=tube(Pt,r*k,18);q.C=np.tile(Cc(c,.7),(len(q.P),1));part('rog',q,suk,col);e=nz(Pt[-1]-Pt[-3]);dzw.append((Pt[-1]+e*.020,.020))
    rog((.066,.080,-.060),(.95,.55,-.15),(1.,-.1,-.05),.36,CZ,1.);rog((-.066,.080,-.060),(-.95,.55,-.15),(-1.,-.1,-.05),.36,ZL,1.);rog((0,.110,-.115),(0,.8,-.6),(0,-.1,-1.),.36,'#7a120f',1.1)
    # brwi i oczy
    hc=mat('brew_'+st,'#2a1810',.8);ew=mat('bialko_'+st,'#f4ecdf',.18,spec=.6,em='#f0e6d6' if st=='b' else None,es=.22);ir=mat('tecz_'+st,'#3a4a3c',.15,spec=.8);zr=mat('zren_'+st,'#020202',.08,spec=1.)
    fr=np.where((B.V[:,2]>E0[2]-.0)&np.isin(DOM,[H])&(np.abs(Vh[:,0])<.075*k))[0];kd=cKDTree(B.V[fr][:,:2])
    for g in(1,-1):
        e=B.j['joint-l-eye' if g>0 else 'joint-r-eye'];Pt=[]
        for t in np.linspace(0,1,9): x=g*(.011+.044*t)*k;y=E0[1]+(.0215+.0075*math.sin(t*2.6)-(.006 if st=='a' else .002)*0)*k;d,i=kd.query((x,y),k=6);i=i[np.argmax(B.V[fr[i],2])];Pt.append(hw((A(x,y,B.V[fr[i],2]+.0008)-E0)/k))
        q=tube(np.array(Pt),[.0016+.0024*math.sin(PI*min(1,t*1.15+.05))*1. for t in np.linspace(0,1,9)],8);part('brew',q,hc,col)
        c=G[H]@e+T[H];r=.0121*k;cam_=np.array([cam.location.x,cam.location.z,-cam.location.y]);wz=nz(cam_-c) if st=='b' else nz(G[H]@A(-.05*g,-.30,1.));ball('galka',tuple(b3([c])[0]),r,ew,col,seg=48)
        for m_,rr,dp in((ir,.0074,.0006),(zr,.0044,.0010)) if st=='b' else ((ir,.0062,.0006),(zr,.0029,.0010)):
            u1=nz(np.cross(wz,A(0,1,0)));u2=np.cross(u1,wz);aa=np.linspace(0,2*PI,28,endpoint=False);R_=rr*k;zz=math.sqrt(r*r-R_*R_)+dp*k;V=[c+wz*(r+dp*k)]+[c+wz*zz+(u1*math.cos(x)+u2*math.sin(x))*R_ for x in aa];mesh('oko',b3(np.array(V)),[(0,1+i,1+(i+1)%28) for i in range(28)],m_,col=col)
        if st=='b': ball('blik',tuple(b3([c+wz*(r+.0014*k)+A(-.0024,.0026,0)*k])[0]),.0011*k,mat('bl_'+st,'#ffffff',.2,em='#fff0d8',es=5.),col)
    # trzewiki z zawiniętym noskiem
    for g,nm in((1,'LeftFoot'),(-1,'RightFoot')):
        i=BI[nm];a0=B.h[i];tb=B.h[BI[nm[:-4]+'ToeBase']];d=nz((tb-a0)*[1,0,1]);y0=.0;Pt=[a0*[1,0,1]-d*.055+A(0,.035,0),a0*[1,0,1]+A(0,.05,0),a0*[1,0,1]+d*.09+A(0,.042,0),a0*[1,0,1]+d*.17+A(0,.030,0),a0*[1,0,1]+d*.245+A(0,.024,0),a0*[1,0,1]+d*.31+A(0,.034,0),a0*[1,0,1]+d*.35+A(0,.066,0),a0*[1,0,1]+d*.345+A(0,.10,0)];rr=[.036,.048,.046,.042,.031,.019,.012,.008]
        S_=S().cur([tuple(x) for x in Pt],rr,CZ,.02,sym=False).cap(tuple(a0*[1,0,1]+A(0,.05,0)),tuple(a0+A(0,.06,-.01)),.044,.046,CZ,.03,sym=False);lo=np.min(Pt,0)-.07;hi=np.max(Pt,0)+.07;hi[1]=a0[1]+.13;q=S_.mesh(lo,hi,.006,2600,'plain');q.C=np.tile(Cc(ZL if g>0 else CZ,.7),(len(q.P),1));q.W=np.zeros((len(q.P),len(BN)));q.W[:,i]=1;add(q,suk,'trzewik');tp=G[i]@Pt[-1]+T[i];dzw.append((tp+A(0,-.004,0),.013))
    # długa wskazówka zegara na kolanach
    LHp=G[BI['LeftHand']]@B.t[BI['LeftHand']]+T[BI['LeftHand']];RHp=G[BI['RightHand']]@B.t[BI['RightHand']]+T[BI['RightHand']];c=(LHp+RHp)/2+A(0,.0,.0);print(st,'dłonie',LHp.round(3),RHp.round(3),'głowa',hw((0,0,0)).round(3),'stopy',(G[BI['LeftFoot']]@B.h[BI['LeftFoot']]+T[BI['LeftFoot']]).round(3),(G[BI['RightFoot']]@B.h[BI['RightFoot']]+T[BI['RightFoot']]).round(3))
    ax=nz(A(*WSK[0]));ce=c+A(*WSK[1]);up=nz(np.cross(ax,A(.3,0,1)));sh=[(-.16,.012),(-.13,.026),(-.10,.012),(0,.010),(.24,.008),(.30,.030),(.335,.034),(.37,.012),(.46,.002)];V=[];n=len(sh);th=.004;nn=nz(np.cross(ax,up))
    for z in(-th,th):
        for g in(1,-1): V+=[ce+(ax*(x-.08)+up*g*w*.95+nn*z)*1.35 for x,w in sh]
    F=[]
    for i in range(n-1): F+=[(i,i+1,n+i+1,n+i),(2*n+i,3*n+i,3*n+i+1,2*n+i+1),(i,2*n+i,2*n+i+1,i+1),(n+i,n+i+1,3*n+i+1,3*n+i)]
    mesh('wskazowka',b3(np.array(V)),F,mat('wsk_'+st,'#e8b860',.42,.55,var=.15,vs=25),col=col,smooth=False)
    for i,(q,r) in enumerate(dzw): ball('dzwonek',tuple(b3([q])[0]),r,brass,col);tubo('szpara',[tuple(b3([q+A(-r*.9,-r*.45,r*.2)])[0]),tuple(b3([q+A(0,-r*.55,r*.92)])[0]),tuple(b3([q+A(r*.9,-r*.45,r*.2)])[0])],.0016,black,col,6)
WSK=((.90,.40,.05),(0,.02,.03))
# berło błazna na podłodze (znika razem z nim)
def berlo(col):
    a=np.array([.52,-.98,.035]);d=nz(np.array([.86,.30,0]));tubo('kij',[a,a+d*.40],.011,wood,col);h=a+d*.46+[0,0,.03];ball('glowka',tuple(h),.045,wax,col,sc=(1,.92,1.12))
    for s_,c in((1,CZ),(-1,ZL),(0,CZ)):
        e=nz(np.array([-d[1],d[0],0])*s_+d*.5+np.array([0,0,.35]));P=[h+d*.01,h+e*.06+[0,0,.02],h+e*.11+[0,0,.0],h+e*.14-[0,0,.03]];o=tubo('ucho',P,[.034,.026,.016,.008],mat('ucho',c,.8,sheen=.4),col);ball('dz',tuple(P[-1]-np.array([0,0,.008])),.011,brass,col)
    for i in range(3): tubo('wst',[a+d*.36,a+d*(.28-.05*i)+np.array([.03*(i-1),-.05-.03*i,-.02]),a+d*(.16-.04*i)+np.array([.05*(i-1),-.11,-.026])],[.005,.007,.004],mat('wst','#7a120f' if i%2 else ZL,.7),col,6)
# ---------- światło ----------
def lampa(n,t,loc,at,e,c,size=.5,sp=None):
    l=bpy.data.lights.new(n,t);l.energy=e;l.color=c;o=bpy.data.objects.new(n,l);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    if t=='AREA': l.size=size
    if t=='SPOT': l.spot_size=sp;l.spot_blend=1.;l.shadow_soft_size=size
    return o
lampa('klucz','SPOT',(-2.1,-4.0,2.05),(-.05,-.8,.80),420,(1.,.80,.56),.28,math.radians(44));lampa('bal','AREA',(1.25,YW+.9,2.1),(.1,.1,.8),95,(1.,.62,.28),1.0);lampa('ksiezyc','AREA',(-1.6,YW+.7,2.7),(-.5,.2,.6),40,(.45,.62,1.),.8);lampa('wyp','AREA',(2.2,-3.8,1.6),(0,-.6,.8),6,(.8,.72,.6),2.0)
gosc('a21',1.02,YW+3.1,1.72,0,1,.95);gosc('a30',1.52,YW+2.6,1.90,0,-1,.8);gosc('a20',.72,YW+4.3,1.95,0,1,.8);gosc('a01',1.98,YW+4.0,1.80,0,1,.8);gosc('a00',1.32,YW+5.2,1.75,0,1,.7);gosc('a31',2.35,YW+3.0,1.75,0,-1,.75)
for st in ([] if '--farba' in args else ST):
    col=None
    if st!='c': col=bpy.data.collections.new('bl_'+st);sc.collection.children.link(col);blazen(st,col);berlo(col);plomien(col)
    sc.render.filepath=f'{TMP}blaz_{st}_{WPX}.exr';bpy.ops.render.render(write_still=True)
    im=bpy.data.images.load(sc.render.filepath,check_existing=False);a=np.empty(im.size[0]*im.size[1]*4,np.float32);im.pixels.foreach_get(a);a=a.reshape(im.size[1],im.size[0],4)[::-1,:,:3];np.save(f'{TMP}blaz_{st}_{WPX}.npy',a)
    from PIL import Image as PI_;c_=1-np.exp(-np.clip(a,0,None)*1.25);PI_.fromarray((np.clip(c_,0,1)**(1/2.2)*255).astype('u1')).save(f'{TMP}blaz_{st}.png')
    if col:
        for o in list(col.objects): bpy.data.objects.remove(o)
        sc.collection.children.unlink(col)

# ---------- filtr malarski ----------
if '--farba' in args:
    import portrety as PT
    from scipy.ndimage import zoom
    def farba(a,sd,q=1.6):
        """delikatniej niż na portretach: drobny pędzel na twarzy i dłoniach, szerszy w tle, cienkie spękania"""
        h0,w0=a.shape[:2];up=lambda x:np.asarray(PT.Image.fromarray(x.astype(np.float32)).resize((int(w0*q),int(h0*q)),PT.Image.LANCZOS));a=np.clip(np.stack([up(a[...,i]) for i in range(3)],-1),0,None);h,w=a.shape[:2]
        c=np.clip(1-np.exp(-a*1.35),0,1)**(1/2.2);l=c@[.3,.59,.11];d=PT.G(np.abs(l-PT.G(l,4)),7);m=PT.ss(.010,.040,d);y,x=np.mgrid[0:h,0:w];tw=PT.ss(1.,.6,np.hypot((x/w-TWARZ[0])/.13,(y/h-TWARZ[1])/.17));m=np.maximum(m,tw)
        kb=PT.kuw(c,5.);ks=PT.kuw(c,2.2);o=kb*(1-m)[...,None]+ks*m[...,None];o=o*(1-.45*tw)[...,None]+c*(.45*tw)[...,None];st=PT.strokes(PT.G(l,1.2),sd,9);wv=np.sin(x*2.1)*np.sin(y*2.1);C=PT.craq(h,w,sd+20,34);n1=PT.fn(h,w,sd,2.)
        o=o*(1+(.050-.022*m)*st+.010*wv+.025*n1)[...,None]+.007*st[...,None];o=o*np.array([1.03,.985,.88]);o=np.clip(o,0,1)*(1-.17*C)[...,None];H=st*.35+.8*PT.G(o@[.3,.59,.11],1)*2-C*.7;rs=lambda x:np.asarray(PT.Image.fromarray(x.astype(np.float32)).resize((w0,h0),PT.Image.LANCZOS));return np.clip(np.stack([rs(o[...,i]) for i in range(3)],-1),0,1),rs(H)
    o={}
    for st in ST:
        TWARZ=(.41,.325) if st=='b' else (.39,.36)
        a=np.load(f'{TMP}blaz_{st}_{WPX}.npy').astype(np.float64);h,w=a.shape[:2];y,x=np.mgrid[0:h,0:w];u=x/w;v=y/h;vg=1-.40*PT.ss(.45,1.05,np.hypot((u-.40)/.75,(v-.55)/.80));a=a*vg[...,None]*1.25+.004*np.array([1.,.8,.5]);o[st]=farba(a,7)
        if st=='b':   # po ciemku: pociemniały werniks, a z mroku widać bladą twarz i dłonie
            c,H=o[st];l=c@np.array([.3,.59,.11]);e=lambda x0,y0,rx,ry:np.exp(-(((u-x0)/rx)**2+((v-y0)/ry)**2)**1.5);m=e(.41,.325,.040,.085);d=e(.375,.655,.075,.060)*PT.ss(.30,.55,l);z=(l[...,None]+(c-l[...,None])*.80)*np.array([.86,.92,1.04]);sk=PT.ss(.34,.62,l)*PT.ss(1.9,1.35,c[...,0]/np.maximum(c[...,2],.02));tl=z*(.62+.30*e(.41,.45,.26,.50))[...,None];bl=np.clip(c*np.array([1.22,1.30,1.42])*1.12,0,1);w_=np.clip(m*(.35+.65*sk)+d*sk,0,1)[...,None];o[st]=(tl*(1-w_)+bl*w_,H)
    for st,(c,H) in o.items():
        import etc;im=PT.Image.fromarray((c*255+.5).astype('u1'));N=PT.norm(H);N=N*.5+.5;NN=np.concatenate([N,np.full(N.shape[:2]+(1,),.42)],2);im.save(f'{TMP}pv_blaz_{st}.png')
        if '--zapis' in args: b=etc.save(im,PT.O+'blaz_'+st+'.json',210);PT.Image.fromarray((np.clip(NN,0,1)*255).astype('u1')).resize((w//2,h//2),PT.Image.LANCZOS).save(PT.O+'blaz_'+st+'.jpg',quality=80,subsampling=0);print(st,b//1000,'kB')
