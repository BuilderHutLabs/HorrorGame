# modele Poly Haven -> uproszczona siatka npz (blender) + tekstura; użycie: prop.py nazwa:trójkąty[:rozmiar_tekstury] ...
import bpy,sys,os,numpy as np,glob
SR=['/home/user/w/m/','/tmp/claude-0/s/997879121388/scratchpad/as/m/'];O='/home/user/w/p/';os.makedirs(O,exist_ok=True)
def run(n,tg):
    src=[s+n for s in SR if os.path.exists(s+n)];g=glob.glob(src[0]+'/*.gltf')[0];bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=g)
    ob=[o for o in bpy.context.scene.objects if o.type=='MESH'];bpy.ops.object.select_all(action='DESELECT')
    for o in ob: o.select_set(True)
    bpy.context.view_layer.objects.active=ob[0];bpy.ops.object.convert(target='MESH')
    if len(ob)>1: bpy.ops.object.join()
    o=bpy.context.view_layer.objects.active;bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    me=o.data;me.calc_loop_triangles();t0=len(me.loop_triangles)
    if t0>tg:
        w=o.modifiers.new('w','WELD');w.merge_threshold=.0004;m=o.modifiers.new('d','DECIMATE');m.ratio=tg/t0;m.use_collapse_triangulate=True;dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));me.calc_loop_triangles()
    nt=len(me.loop_triangles);li=np.empty(nt*3,int);me.loop_triangles.foreach_get('loops',li);vi=np.empty(len(me.loops),int);me.loops.foreach_get('vertex_index',vi);co=np.empty(len(me.vertices)*3);me.vertices.foreach_get('co',co);co=co.reshape(-1,3)
    nr=np.empty(len(me.loops)*3);me.corner_normals.foreach_get('vector',nr);nr=nr.reshape(-1,3);uv=np.zeros(len(me.loops)*2)
    if me.uv_layers: me.uv_layers[0].data.foreach_get('uv',uv)
    uv=uv.reshape(-1,2);mi=np.empty(nt,int);me.loop_triangles.foreach_get('material_index',mi)
    K=np.concatenate([co[vi[li]],nr[li],uv[li]],1);Q=np.round(K*np.array([4000]*3+[60]*3+[4000]*2)).astype(np.int64);_,fi,inv=np.unique(Q,axis=0,return_index=True,return_inverse=True);V=K[fi];I=inv.reshape(-1,3)
    P=V[:,:3][:,[0,2,1]]*[1,1,-1];N=V[:,3:6][:,[0,2,1]]*[1,1,-1];U=V[:,6:8]*[1,1]
    ms=[]
    for m in me.materials:
        im={}
        if m and m.node_tree:
            for x in m.node_tree.nodes:
                if x.type=='TEX_IMAGE' and x.image: im[os.path.basename(x.image.filepath)]=bpy.path.abspath(x.image.filepath)
        ms.append((m.name if m else '',im))
    np.savez(O+n+'.npz',P=P,N=N,U=U,I=I,M=mi,mats=np.array(repr(ms)));a=P.min(0);b=P.max(0);print('PROP',n,t0,nt,'v',len(P),'mat',len(ms),'box',np.round(a,2),np.round(b,2),flush=True)
for a in sys.argv[1:]:
    p=a.split(':')
    try: run(p[0],int(p[1]))
    except Exception as e: print('BŁĄD',a,e,flush=True)
