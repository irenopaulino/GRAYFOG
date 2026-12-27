# uisque: mesa, garrafa na mao, copo e mao que apara. formas grossas e retas, cor lisa: o desenho final sai do filtro
# python3 uisque3d.py alvo  -> r/alvo.npz (dono de cada ponto, luz, normal)
import bpy,sys,math as M,numpy as np,os
from mathutils import Vector as V,Matrix
A=sys.argv[1];W,H=270,160;S=4;bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;MT={};OB=[]
hexa=lambda h:[(lambda x:x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4)]
def mat(c):
    if c not in MT:m=bpy.data.materials.new(c);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.6,.6,.6,1);b.inputs['Roughness'].default_value=.55;b.inputs['Specular IOR Level'].default_value=.35;MT[c]=m
    return MT[c]
def reg(o,c,n,bv=0,sm=True):
    o.data.materials.append(mat(c))
    if bv:k=o.modifiers.new('b','BEVEL');k.width=bv;k.segments=3
    for p in o.data.polygons:p.use_smooth=sm
    OB.append((o,c,n));return o
def cx(x,y,z,w,d,h,c,n,bv=.08,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z+h/2),rotation=[M.radians(a) for a in rot]);o=bpy.context.object;o.scale=(w,d,h);bpy.ops.object.transform_apply(location=False,rotation=False);return reg(o,c,n,bv,False)
def tor(P,c,n,T=None,k=40):   # torno: perfil (raio, altura)
    v=[];f=[]
    for r,z in P:v+=[(r*M.cos(2*M.pi*i/k),r*M.sin(2*M.pi*i/k),z) for i in range(k)]
    for j in range(len(P)-1):
        for i in range(k):q=(i+1)%k;f.append((j*k+i,j*k+q,(j+1)*k+q,(j+1)*k+i))
    f+=[tuple(range(k))[::-1],tuple(range((len(P)-1)*k,len(P)*k))];me=bpy.data.meshes.new('t');me.from_pydata([tuple((T or Matrix())@V(q)) for q in v],[],f);o=bpy.data.objects.new('t',me);bpy.context.collection.objects.link(o);return reg(o,c,n)
def cap(a,b,r,R,c,n):   # dedo, braco: capsula de a ate b
    a,b=V(a),V(b);L=(b-a).length;P=[(r*M.cos(t),r*M.sin(t)) for t in np.linspace(-M.pi/2+.01,0,7)]+[(R*M.cos(t),L+R*M.sin(t)) for t in np.linspace(0,M.pi/2-.01,7)];return tor(P,c,n,Matrix.Translation(a)@(b-a).to_track_quat('Z','Y').to_matrix().to_4x4(),20)
PELE='b98262';ROUPAO='6b2230';PUNHO='8c3240'
def braco(p,q,n='manga'):   # manga do roupao entrando pela borda
    p,q=V(p),V(q);d=(q-p).normalized();cap(p-d*.1,p+d*1.7,.52,.60,PELE,'pulso');cap(p+d*1.3,p+d*1.9,1.02,1.05,PUNHO,'punho');cap(p+d*2.0,q,.98,1.35,ROUPAO,n)
# ---- pose da garrafa em cada angulo: a boca fica sempre em cima do copo
BOCA=6.75;ALT=7.1
def pose(g):
    k=min(1,g/45.);k=k*k*(3-2*k);t=M.radians(g);cx_=10.6+(6.55+M.sin(t)*3.6-10.6)*k;z=4.6+(8.35-M.cos(t)*2.6-4.6)*k;return cx_,z,t   # centro da garrafa
def garrafa(c,z,t,y=0):
    T=Matrix.Translation((c,y,z))@Matrix.Rotation(-t,4,'Y');q=ALT/2
    tor([(.98,-q),(1.06,-q+.15),(1.06,.75),(.98,1.1),(.62,1.62),(.40,1.95),(.38,2.85)],'vidro','vidro',T);tor([(.46,2.8),(.48,2.86),(.48,3.05),(.44,3.1)],'vidro','gargalo',T)
    if A.startswith('pe'):tor([(.45,3.1),(.47,3.15),(.47,3.6),(.42,3.65)],'1c1a1a','tampa',T)
    tor([(1.10,-2.55),(1.10,-.15)],'d9c79a','rotulo',T);tor([(1.12,-1.75),(1.12,-1.05)],'7a2323','faixa',T);tor([(1.12,-.42),(1.12,-.30)],'7a2323','faixa2',T)
    return T
if A[0]=='g' and A[1:].isdigit():
    g=int(A[1:]);c,z,t=pose(g);T=garrafa(c,z,t);P=lambda *a:T@V(a)
    for i in range(4):   # quatro dedos abracando a frente, polegar por tras
        h=.62-i*.52;cap(P(1.25,-.55,h),P(.55,-1.32,h+.02),.27,.27,PELE,f'dedo{i}');cap(P(.55,-1.32,h+.02),P(-.62,-1.24,h+.10),.27,.24,PELE,f'dedo{i}')
    cap(P(1.35,-.2,.55),P(1.35,-.2,-.95),.42,.42,PELE,'palma');braco(P(1.75,-.1,-.15),(30,-1.2,11.5 if g>30 else 8+3.5*g/30))
elif A=='pe':garrafa(10.6,4.55-1.0,0,3.2)
elif A=='copo':tor([(1.18,0),(1.24,.10),(1.42,3.3),(1.30,3.3),(1.14,.55),(.02,.5)],'vidro','copo',Matrix.Translation((5.8,0,0)))
elif A in('mao0','mao1'):   # aberta, em concha, na beira da mesa; depois fechada no copo
    f=A=='mao1';X=23.9;Z=1.75
    if f:tor([(1.18,0),(1.24,.10),(1.42,3.3),(1.30,3.3)],'vidro','copo',Matrix.Translation((X-.4,0,.15)))
    for i in range(4):
        h=Z+.95-i*.56
        if f:cap((X+1.1,-.9,h),(X+.1,-1.62,h),.29,.29,PELE,f'dedo{i}');cap((X+.1,-1.62,h),(X-1.15,-1.45,h+.06),.29,.25,PELE,f'dedo{i}')
        else:cap((X+1.4,-.8,h),(X+.1,-1.5,h-.08),.36,.35,PELE,f'dedo{i}');cap((X+.1,-1.5,h-.08),(X-1.15+.18*abs(i-1),-1.7,h+.12),.35,.29,PELE,f'dedo{i}')
    if not f:cap((X+1.5,.3,Z+.8),(X+.75,.5,Z+1.75),.46,.42,PELE,'dedao');cap((X+.75,.5,Z+1.75),(X-.25,.6,Z+2.25),.42,.33,PELE,'dedao')
    cap((X+1.45,-.35,Z+.85),(X+1.45,-.35,Z-.75),.5,.5,PELE,'palma');cap((X+1.5,.4,Z+.6),(X+1.5,.4,Z-.6),.5,.5,PELE,'palma');braco((X+1.8,0,Z),(32,-1,Z+.6))
elif A=='mesa':
    for i,(a,b) in enumerate(((-3.2,-1.3),(-1.3,.7),(.7,2.7),(2.7,4.8),(4.8,7.0))):cx(10.4,(a+b)/2,-.55,23.8,b-a-.04,.55,('7a4a2a','6f4226','80502e')[i%3],f'tabua{i}',.05)
    cx(10.4,-2.9,-1.75,23.2,.3,1.2,'56321d','saia',.05);cx(20.9,-2.6,-4,1.1,1.1,2.4,'4a2a18','perna',.05)
    for x in range(-2,31,1):cx(x+.5,15.9,-9,.96,.2,11.4,('4a2c1b','432718','502f1c')[x%3],f'lambri{x%7}',.05)
    cx(13.5,15.6,2.3,32,.5,.45,'6d4326','friso',.08);cx(13.5,16.1,2.6,32,.1,18,'5d5a38','papel',0)
    # janela com a noite
    cx(17.4,15.7,4.2,6.6,.2,9,'16222c','noite',0)
    for x in(14.0,17.4,20.8):cx(x,15.5,4.0,.42,.5,9,'6d4326',f'caix{x}',.06)
    cx(17.4,15.3,3.7,7.6,.9,.5,'7d5030','peitoril',.08)
    # abajur
    tor([(.9,0),(.9,.2),(.3,.5),(.22,3.2)],'9a7430','pelampada',Matrix.Translation((2.2,12.5,2.3)));tor([(2.0,0),(1.25,2.7)],'f0c878','cupula',Matrix.Translation((2.2,12.5,5.4)));cx(2.2,12.5,-6,5,3,8.3,'5b3620','criado',.08)
    for x,c_,h in((14.9,'3f5a38',1.),(15.8,'7a4a1e',.86),(19.9,'3f5a38',.92)):T_=Matrix.Translation((x,15.1,4.2))@Matrix.Scale(h,4);tor([(.42,0),(.42,1.5),(.17,2.1),(.17,3.0)],c_,f'garf{x}',T_);tor([(.45,.4),(.45,1.2)],'cfc298',f'rotf{x}',T_)
    # telefone vermelho, mudo, no fundo da mesa
    cx(17.6,4.9,0,2.6,1.7,.75,'9c2620','fone',.18);tor([(.62,0),(.62,.16)],'d9d2bc','disco',Matrix.Translation((17.6,4.4,.75))@Matrix.Rotation(.45,4,'X'));cap((16.3,5.3,1.35),(18.9,5.3,1.35),.27,.27,'b52f27','gancho');cap((16.25,5.3,1.2),(16.25,5.3,1.0),.42,.42,'b52f27','gancho1');cap((18.95,5.3,1.2),(18.95,5.3,1.0),.42,.42,'b52f27','gancho2')
    # cinzeiro com bitucas
    tor([(1.0,0),(1.25,.42),(1.12,.42),(.95,.18),(.02,.16)],'70787c','cinzeiro',Matrix.Translation((14.2,4.2,0)))
    for a,b,q in((13.8,4.0,.5),(14.4,4.4,2.2)):cap((a,b,.35),(a+M.cos(q)*.8,b+M.sin(q)*.4,.5),.13,.13,'e6dcc2',f'bituca{a}')
    # carta de demissao embaixo da garrafa
    cx(8.1,4.1,0,2.9,2.0,.03,'d6cba8','carta',0,(0,0,12));[cx(7.9+.05*i,4.75-i*.38,.03,2.0-(i==3)*.9,.13,.012,'8b8068',f'linha{i}',0,(0,0,12)) for i in range(4)]
# ---- luz: abajur quente na esquerda, noite fria da janela, rebote fraco
def luz(p,al,tam,e,cor):
    l=bpy.data.lights.new('l','AREA');l.size=tam;l.energy=e;l.color=cor;o=bpy.data.objects.new('l',l);o.location=p;o.rotation_euler=(V(al)-V(p)).to_track_quat('-Z','Y').to_euler();bpy.context.collection.objects.link(o)
luz((-3,-7,17),(9,0,2),3,5200,(1,0,0));luz((21,10,15),(14,0,0),5,1500,(0,0,1))
if A=='mesa':
    for p,e in(((2.2,11.6,9.0),420),((2.2,12.2,4.6),260)):l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=(1,0,0);l.shadow_soft_size=.6;o=bpy.data.objects.new('p',l);o.location=p;bpy.context.collection.objects.link(o)
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.10,0,.16,1)
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=27;o=bpy.data.objects.new('c',c);p=M.radians(20);ce=V((13.5,0,(128-80)/10/M.cos(p)));o.location=ce+V((0,-60*M.cos(p),60*M.sin(p)));o.rotation_euler=(M.pi/2-p,0,0);c.clip_end=200;bpy.context.collection.objects.link(o);s.camera=o
r=s.render;r.resolution_x,r.resolution_y=W*S,H*S;r.film_transparent=True;r.image_settings.file_format='OPEN_EXR';r.image_settings.color_depth='32';s.view_settings.view_transform='Raw'
import OpenEXR
def tira(n):
    r.filepath=os.path.abspath(f'r/{A}_{n}.exr');bpy.ops.render.render(write_still=True);f=OpenEXR.File(r.filepath).parts[0].channels;k=next(iter(f.values()));P=k.pixels;os.remove(r.filepath);return np.asarray(P,np.float32)
r.engine='CYCLES';y=s.cycles;y.device='CPU';y.samples=24;y.use_denoising=False;y.max_bounces=3;y.pixel_filter_type='BOX';y.filter_width=1;r.threads_mode='FIXED';r.threads=int(os.environ.get('TH','4'))
L=tira('luz')
# quem e quem, e para onde cada face olha: materiais que so emitem numero
y.samples=1;y.filter_width=.01;NM=[];w.node_tree.nodes['Background'].inputs[1].default_value=0
for i,(q,cor_,n) in enumerate(OB):
    if (cor_,n) not in NM:NM.append((cor_,n))
    k=NM.index((cor_,n))+1;m=bpy.data.materials.new('i');m.use_nodes=True;N=m.node_tree.nodes;N.clear();e=N.new('ShaderNodeEmission');u=N.new('ShaderNodeOutputMaterial');m.node_tree.links.new(e.outputs[0],u.inputs[0]);e.inputs[0].default_value=(k/255,0,0,1);q.data.materials.clear();q.data.materials.append(m)
I=tira('id')
m=bpy.data.materials.new('n');m.use_nodes=True;N=m.node_tree.nodes;N.clear();e=N.new('ShaderNodeEmission');u=N.new('ShaderNodeOutputMaterial');g_=N.new('ShaderNodeNewGeometry');x=N.new('ShaderNodeVectorMath');x.operation='MULTIPLY_ADD';x.inputs[1].default_value=(.5,.5,.5);x.inputs[2].default_value=(.5,.5,.5);m.node_tree.links.new(g_.outputs['Normal'],x.inputs[0]);m.node_tree.links.new(x.outputs[0],e.inputs[0]);m.node_tree.links.new(e.outputs[0],u.inputs[0])
for q,_,_ in OB:q.data.materials.clear();q.data.materials.append(m)
Nn=tira('n')
np.savez_compressed(f'r/{A}.npz',luz=L[...,:3].astype(np.float16),alfa=L[...,3].astype(np.float16),id=np.round(I[...,0]*255).astype(np.uint8),n=(Nn[...,:3]*2-1).astype(np.float16),nomes=np.array(NM));print(A,'ok',len(OB))
