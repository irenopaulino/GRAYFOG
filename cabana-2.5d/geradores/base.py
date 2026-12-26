"""tudo liso: cor chapada por peça, luz de verdade, e depois a conversão em blocos. nenhuma textura de ruído"""
import sys,os;sys.path.insert(0,os.getcwd());from ren import *;import random,cv2
from mathutils import Matrix
rd=random.Random(4);MT={}
def cor(n,c,e=0,var=.0,rug=.95):
    k=(n,)
    if k in MT:return MT[k]
    m=bpy.data.materials.new(n);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=rug;b.inputs['Specular IOR Level'].default_value=.05
    if e:b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=e
    if var:
        h=N.new('ShaderNodeHueSaturation');h.inputs['Color'].default_value=(*c,1);a=N.new('ShaderNodeAttribute');a.attribute_type='OBJECT';a.attribute_name='tom';L.new(a.outputs['Fac'],h.inputs['Value']);L.new(h.outputs[0],b.inputs['Base Color'])
    else:b.inputs['Base Color'].default_value=(*c,1)
    m['var']=var;MT[k]=m;return m
def põe(me,m,loc=(0,0,0),rot=(0,0,0),pai=None):
    o=bpy.data.objects.new('o',me);o.location=loc;o.rotation_euler=[math.radians(v) for v in rot];me.materials.append(m);bpy.context.collection.objects.link(o);v=m.get('var',0);o['tom']=float(1+rd.choice((-1,-.45,0,0,.45,1))*v);o.parent=pai;return o
def cx(c,d,m,rot=(0,0,0),torto=0,pai=None):
    x,y,z=[v/2 for v in d];q=[(a*x+rd.uniform(-torto,torto),b*y,e*z+rd.uniform(-torto,torto)) for a in(-1,1) for b in(-1,1) for e in(-1,1)];me=bpy.data.meshes.new('c');me.from_pydata(q,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);me.update();return põe(me,m,c,rot,pai)
def pol(P,m,esp=.04,pai=None,y=0):
    """polígono no plano x,z com espessura"""
    n=len(P);V=[(a,y,b) for a,b in P]+[(a,y+esp,b) for a,b in P];F=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)];me=bpy.data.meshes.new('p');me.from_pydata(V,[],F);me.update();return põe(me,m,pai=pai)
def cil(c,r,h,m,rot=(0,0,0),r2=None,n=16,pai=None):
    bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r if r2 is None else r2,depth=h,vertices=n);o=bpy.context.object;me=o.data;bpy.data.objects.remove(o);return põe(me,m,c,rot,pai)
def bol(c,r,m,esc=(1,1,1),pai=None):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=18,ring_count=10);o=bpy.context.object;me=o.data;bpy.data.objects.remove(o);o=põe(me,m,c,(0,0,0),pai);o.scale=esc;return o
def area(loc,alvo,w,h,e,c):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=w;l.size_y=h;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);o.location=loc;d=Vector(alvo)-Vector(loc);o.rotation_euler=d.to_track_quat('-Z','Y').to_euler();bpy.context.collection.objects.link(o);return o
def ponto(loc,e,c,r=.06):
    l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=c;l.shadow_soft_size=r;o=bpy.data.objects.new('p',l);o.location=loc;bpy.context.collection.objects.link(o)
from mathutils import Vector
def fotografa(nome,w,h,res=3,spp=48,transp=False):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=spp;s.cycles.use_denoising=False;s.cycles.max_bounces=5;s.render.resolution_x=w*res;s.render.resolution_y=h*res;s.render.film_transparent=transp;s.view_settings.view_transform='Standard';s.render.image_settings.color_depth='8'
    rende(f'cab2/{nome}_luz.png')
    # segunda foto: cada peça com uma cor única, sem luz
    k=0
    for o in s.objects:
        if o.type=='LIGHT':o.hide_render=True
        if o.type!='MESH':continue
        k+=1;m=bpy.data.materials.new('id');m.use_nodes=True;N=m.node_tree.nodes;N.clear();e=N.new('ShaderNodeEmission');u=N.new('ShaderNodeOutputMaterial');v=[(k*7919>>q&15)*17/255 for q in(0,4,8)];lin=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v];e.inputs[0].default_value=(*lin,1);m.node_tree.links.new(e.outputs[0],u.inputs[0]);o.data.materials.clear();o.data.materials.append(m)
    if s.world:s.world.node_tree.nodes['Background'].inputs[1].default_value=0
    s.cycles.samples=1;s.cycles.pixel_filter_type='BOX';s.cycles.filter_width=.01;rende(f'cab2/{nome}_id.png')
def blocos(nome,w,h,n=34,passo=8.,min_=5,linha=.62,brilho=1.,sat=1.):
    """cada peça vira blocos de tom chapado, com linha escura na junta"""
    A=cv2.imread(f'cab2/{nome}_luz.png',-1);D=cv2.imread(f'cab2/{nome}_id.png',-1);r=A.shape[0]//h;al=A[:,:,3] if A.shape[2]==4 else np.full(A.shape[:2],255,np.uint8);I=(np.round(D[:,:,0]/17).astype(int)<<8)|(np.round(D[:,:,1]/17).astype(int)<<4)|np.round(D[:,:,2]/17).astype(int)
    B=I.reshape(h,r,w,r).transpose(0,2,1,3).reshape(h,w,-1);S=np.sort(B,2);best=S[:,:,(r*r)//2] # peça do meio
    cnt=(B==best[...,None]).sum(2);mo=np.apply_along_axis(lambda v:np.bincount(v).argmax(),2,B[cnt<r*r*.55]) if 0 else None
    ys,xs=np.where(cnt<r*r*.55)
    for y,x in zip(ys,xs):best[y,x]=np.bincount(B[y,x]).argmax()
    C=A[:,:,:3].reshape(h,r,w,r,3).transpose(0,2,1,3,4).reshape(h,w,-1,3).astype(np.float32);M=(B==best[...,None]).astype(np.float32);col=(C*M[...,None]).sum(2)/np.maximum(M.sum(2),1)[...,None]
    lab=cv2.cvtColor((col/255).astype(np.float32),cv2.COLOR_BGR2LAB)
    # alisa a luz só dentro da mesma peça
    for _ in range(3):
        s=np.zeros_like(lab);p=np.zeros((h,w,1),np.float32)
        for dy in(-1,0,1):
            for dx in(-2,-1,0,1,2):
                q=np.roll(lab,(dy,dx),(0,1));e=(np.roll(best,(dy,dx),(0,1))==best)[...,None].astype(np.float32);s+=q*e;p+=e
        lab=s/p
    lab[:,:,0]*=brilho;lab[:,:,1:]*=sat;t=np.floor(lab[:,:,0]/passo+.5)
    # tira ilha pequena de tom
    for _ in range(3):
        key=(best.astype(np.int64)*64+t.astype(np.int64));mud=0
        for v in np.unique(key):
            m=(key==v).astype(np.uint8);k,l,st,_=cv2.connectedComponentsWithStats(m,connectivity=4)
            for c in range(1,k):
                if st[c,4]<min_:
                    x,y,ww,hh=st[c,:4];z=l[max(0,y-1):y+hh+1,max(0,x-1):x+ww+1]==c;vz=(cv2.dilate(z.astype(np.uint8),np.ones((3,3),np.uint8))>0)&~z;bb=best[max(0,y-1):y+hh+1,max(0,x-1):x+ww+1];tt=t[max(0,y-1):y+hh+1,max(0,x-1):x+ww+1];me=vz&(bb==bb[z][0])
                    if me.any():tt[z]=np.bincount(tt[me].astype(int)).argmax();mud+=1
        if not mud:break
    lab[:,:,0]=t*passo
    # croma médio por peça e tom, para não ter degradê
    key=best.astype(np.int64)*64+t.astype(np.int64);u,inv=np.unique(key,return_inverse=True);inv=inv.reshape(h,w)
    for c in(1,2):lab[:,:,c]=(np.bincount(inv.ravel(),lab[:,:,c].ravel())/np.bincount(inv.ravel()))[inv]
    X=lab.reshape(-1,3).astype(np.float32);n=min(n,len(np.unique(X.round(1),axis=0)));cv2.setRNGSeed(3);_,lb,P=cv2.kmeans(X[::3]*[1,1.6,1.6],n,None,(3,60,.1),3,cv2.KMEANS_PP_CENTERS) if 0 else cv2.kmeans((np.unique(X.round(1),axis=0)*np.float32([1,1.6,1.6])).astype(np.float32),n,None,(3,60,.1),3,cv2.KMEANS_PP_CENTERS)
    q=((X[:,None]*np.float32([1,1.6,1.6])-P[None])**2).sum(2).argmin(1).reshape(h,w);lab=(P/np.float32([1,1.6,1.6]))[q]
    # linha: a peça de baixo/direita escurece na junta
    j=(best!=np.roll(best,1,0));j[0]=0;j2=(best!=np.roll(best,1,1));j2[:,0]=0;e=(j|j2)
    lab=lab.astype(np.float32);lab[e,0]*=linha;lab[e,1:]*=.8
    o=(cv2.cvtColor(lab,cv2.COLOR_LAB2BGR)*255).clip(0,255).astype(np.uint8);a=(cv2.resize(al,(w,h),interpolation=cv2.INTER_AREA)>127).astype(np.uint8)*255
    return np.dstack([o,a]),best
