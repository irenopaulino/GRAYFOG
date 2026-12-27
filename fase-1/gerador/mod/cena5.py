import bpy,numpy as np,math,random,sys,json,os,glob
from mathutils import Vector,Matrix
NOME=sys.argv[1];SPP=int(sys.argv[2]);RES=3;rd=random.Random(3);W=9.4;DP=4.2;H=3.1
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;MT={};GR={};GI=[0]
def tex(n,esc=1.,cor=(1,1,1),sat=1.,rug=None,nor=1.,giro=0,val=1.):
    k=(n,esc,cor,sat,giro,val)
    if k in MT:return MT[k]
    p=glob.glob(f'ph-textures-*/{n}/1k/{n}_diff_1k.jpg') or glob.glob(f'ph-textures-*/{n}/1k/*diff*.jpg') or glob.glob(f'ph-textures-*/{n}/1k/*col*.jpg');q=glob.glob(f'ph-textures-*/{n}/1k/*nor_gl*');z=glob.glob(f'ph-textures-*/{n}/1k/*_rough_1k*')
    m=bpy.data.materials.new(n);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];uv=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/esc,1/esc,1);mp.inputs['Rotation'].default_value=(0,0,math.radians(giro));L.new(uv.outputs['UV'],mp.inputs[0])
    def im(f,nc):t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath(f));t.image.colorspace_settings.name='Non-Color' if nc else 'sRGB';L.new(mp.outputs[0],t.inputs[0]);return t
    t=im(p[0],0);h=N.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=sat;h.inputs['Value'].default_value=val;L.new(t.outputs[0],h.inputs['Color']);x=N.new('ShaderNodeVectorMath');x.operation='MULTIPLY';x.inputs[1].default_value=cor;L.new(h.outputs[0],x.inputs[0]);L.new(x.outputs[0],b.inputs['Base Color'])
    if q:u=im(q[0],1);v=N.new('ShaderNodeNormalMap');v.inputs[0].default_value=nor;L.new(u.outputs[0],v.inputs[1]);L.new(v.outputs[0],b.inputs['Normal'])
    if z and rug is None:L.new(im(z[0],1).outputs[0],b.inputs['Roughness'])
    else:b.inputs['Roughness'].default_value=rug or .8
    b.inputs['Specular IOR Level'].default_value=.3;MT[k]=m;return m
def liso(n,c,e=0,rug=.8,met=0):
    if n in MT:return MT[n]
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=rug;b.inputs['Metallic'].default_value=met
    if e:b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=e
    MT[n]=m;return m
GRUPO=['parede',0]
def g(n,cam=0):GRUPO[0]=n;GRUPO[1]=cam
def reg(o):
    GR.setdefault(GRUPO[0],len(GR)+1);o['g']=GR[GRUPO[0]];o['c']=GRUPO[1];return o
def malha(V,F,UV,m):
    me=bpy.data.meshes.new('m');me.from_pydata(V,[],F);l=me.uv_layers.new();i=0
    for p in me.polygons:
        for k in p.loop_indices:l.data[k].uv=UV[i];i+=1
    me.materials.append(m);me.update();o=bpy.data.objects.new('o',me);bpy.context.collection.objects.link(o);return reg(o)
def B(x,d,z,w,dp,h,m,rot=(0,0,0),uvo=None,t=0):
    """caixa: x centro, d centro, z pe; uv em metros por face, com deslocamento proprio"""
    a,b,c=w/2,dp/2,h/2;ox,oy=uvo or (rd.uniform(0,9),rd.uniform(0,9));C=[(i*a+rd.uniform(-t,t),j*b,k*c+rd.uniform(-t,t)) for i in(-1,1) for j in(-1,1) for k in(-1,1)];F=[(0,4,5,1),(2,3,7,6),(0,1,3,2),(4,6,7,5),(0,2,6,4),(1,5,7,3)];UV=[]
    dm=(w,dp,h)
    for f,ax in zip(F,((0,2),(0,2),(1,2),(1,2),(0,1),(0,1))):
        for v in f:p=C[v];u=(p[ax[0]],p[ax[1]]);u=(u[1],u[0]) if dm[ax[1]]>dm[ax[0]] else u;UV.append((u[0]+ox,u[1]+oy))
    M=Matrix.Translation((x,-d,z+c))@Matrix.Rotation(math.radians(rot[2]),4,'Z')@Matrix.Rotation(math.radians(rot[1]),4,'Y')@Matrix.Rotation(math.radians(rot[0]),4,'X');return malha([tuple(M@Vector(p)) for p in C],F,UV,m)
def cil(x,d,z,r,h,m,r2=None,rot=(0,0,0),n=20):
    r2=r if r2 is None else r2;V=[];F=[];UV=[]
    for i in range(n):a=2*math.pi*i/n;V+=[(r*math.cos(a),r*math.sin(a),0),(r2*math.cos(a),r2*math.sin(a),h)]
    for i in range(n):j=(i+1)%n;F.append((2*i,2*j,2*j+1,2*i+1));UV+=[(i/n,0),((i+1)/n,0),((i+1)/n,h),(i/n,h)]
    F.append(tuple(2*i for i in range(n))[::-1]);F.append(tuple(2*i+1 for i in range(n)));UV+=[(.5+.1*math.cos(i),.5+.1*math.sin(i)) for i in range(n)]*2
    M=Matrix.Translation((x,-d,z))@Matrix.Rotation(math.radians(rot[2]),4,'Z')@Matrix.Rotation(math.radians(rot[1]),4,'Y')@Matrix.Rotation(math.radians(rot[0]),4,'X');o=malha([tuple(M@Vector(v)) for v in V],F,UV,m)
    for p in o.data.polygons:p.use_smooth=len(p.vertices)==4
    return o
def relevo(x0,x1,z0,z1,d,n,esc,forca,m,vao=None,eixo='x'):
    """pano de pedra com relevo de verdade tirado do mapa de altura"""
    im=bpy.data.images.load(os.path.abspath(glob.glob(f'ph-textures-*/{n}/1k/*disp*')[0]));w,h=im.size;A=np.array(im.pixels[:]).reshape(h,w,4)[...,0];st=.02;xs=np.arange(x0,x1+st/2,st);zs=np.arange(z0,z1+st/2,st);X,Z=np.meshgrid(xs,zs);u=X/esc;v=Z/esc;D=A[((v%1)*h).astype(int)%h,((u%1)*w).astype(int)%w];D=(D-np.median(A))*forca
    b=np.minimum.reduce([X-x0,x1-X,Z-z0+.5,z1-Z+.5]);D=np.where(b<.01,-.06,D);nx=len(xs);V=[(a,-(d+c),e) if eixo=='x' else (d+c,-a,e) for a,c,e in zip(X.ravel(),D.ravel(),Z.ravel())];F=[];UV=[]
    for j in range(len(zs)-1):
        for i in range(nx-1):
            if vao and vao(xs[i]+st/2,zs[j]+st/2):continue
            k=j*nx+i;F.append((k,k+1,k+1+nx,k+nx));UV+=[(xs[i]/1,zs[j]/1),(xs[i+1]/1,zs[j]/1),(xs[i+1]/1,zs[j+1]/1),(xs[i]/1,zs[j+1]/1)]
    o=malha(V,F,UV,m);[setattr(p,'use_smooth',True) for p in o.data.polygons];return o
def mod(n,x,d,z,e=1.,rz=0,cor=None,so=None,mat=None):
    """modelo pronto do poly haven"""
    f=glob.glob(f'ph-*/{n}/1k/*.gltf')[0];an=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=os.path.abspath(f));nv=[o for o in bpy.data.objects if o not in an];M=Matrix.Translation((x,-d,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Scale(e,4);R=[]
    bpy.context.view_layer.update()
    for o in nv:
        if o.type!='MESH' or(so and so not in o.name):bpy.data.objects.remove(o);continue
        c=M@o.matrix_world;o.parent=None;o.matrix_world=c;reg(o);R.append(o)
        for m in o.data.materials:
            if cor and m and m.use_nodes:
                N=m.node_tree.nodes;L=m.node_tree.links;b=next((q for q in N if q.type=='BSDF_PRINCIPLED'),None)
                if b and b.inputs['Base Color'].links and not m.get('tinta'):
                    y=b.inputs['Base Color'].links[0].from_socket;v=N.new('ShaderNodeVectorMath');v.operation='MULTIPLY';v.inputs[1].default_value=cor;L.new(y,v.inputs[0]);L.new(v.outputs[0],b.inputs['Base Color']);m['tinta']=1
    return R
def centra(R,x,d,z):
    bpy.context.view_layer.update();P=[o.matrix_world@Vector(c) for o in R for c in o.bound_box];mn=[min(p[i] for p in P) for i in range(3)];mxx=[max(p[i] for p in P) for i in range(3)];T=Matrix.Translation((x-(mn[0]+mxx[0])/2,-d-(mn[1]+mxx[1])/2,z-mn[2]))
    for o in R:o.matrix_world=T@o.matrix_world
    return R
def luz_a(loc,alvo,w,h,e,c):l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=w;l.size_y=h;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);o.location=loc;o.rotation_euler=(Vector(alvo)-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.collection.objects.link(o)
def luz_p(loc,e,c,r=.08):l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=c;l.shadow_soft_size=r;o=bpy.data.objects.new('p',l);o.location=loc;bpy.context.collection.objects.link(o)
def cor(h):return tuple((lambda x:x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4))
def L_(h):return liso('c'+h,cor(h))
# ------------------------------------------------ sala
