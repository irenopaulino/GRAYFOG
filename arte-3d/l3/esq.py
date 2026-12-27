# Lago Negro 3D. x = direita, y = fundo, z = cima. 63 pontos por metro em y=0. camera do jogo.
import bpy,sys,math as M,random,time,os
from mathutils import Vector,Matrix,noise
A=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
ESC=float(A[0]) if A else 1;SPP=int(A[1]) if len(A)>1 else 24;OUT=A[2] if len(A)>2 else 'c.exr'
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;R=random.Random(5)
W,H,Y0=705,548,115;F,HOR,DC=693.,92.,11.;EYE=(240-HOR)/63.
X=lambda px,y=0:(px-352.5)*(DC+y)/F
prof=lambda py:F*EYE/(py-HOR)-DC   # linha da tela -> profundidade
lin=lambda h:tuple(((int(h[i:i+2],16)/255)/12.92 if int(h[i:i+2],16)<11 else ((int(h[i:i+2],16)/255+.055)/1.055)**2.4) for i in(0,2,4))+(1,)
NV=lin('41504f')
def mat(n,c,ro=.7,me=0,em=0,nev=1.,bump=None,esp=.4):
    if n in bpy.data.materials:return bpy.data.materials[n]
    m=bpy.data.materials.new(n);m.use_nodes=True;N=m.node_tree;k=N.nodes;l=N.links.new;b=k['Principled BSDF'];o=k['Material Output'];b.inputs['Base Color'].default_value=lin(c);b.inputs['Roughness'].default_value=ro;b.inputs['Metallic'].default_value=me;b.inputs['Specular IOR Level'].default_value=esp
    if em:b.inputs['Emission Color'].default_value=lin(c);b.inputs['Emission Strength'].default_value=em
    if bump:
        t=k.new('ShaderNodeTexNoise');mp=k.new('ShaderNodeMapping');g=k.new('ShaderNodeNewGeometry');l(g.outputs['Position'],mp.inputs[0]);mp.inputs['Scale'].default_value=bump[0];l(mp.outputs[0],t.inputs[0]);t.inputs['Scale'].default_value=1;t.inputs['Detail'].default_value=1;u=k.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump[1];u.inputs['Distance'].default_value=bump[2];l(t.outputs[0],u.inputs['Height']);l(u.outputs[0],b.inputs['Normal'])
    # neblina dentro do material: assim o reflexo na agua tambem tem neblina
    g=k.new('ShaderNodeNewGeometry');s=k.new('ShaderNodeSeparateXYZ');l(g.outputs['Position'],s.inputs[0])
    def mt(op,a,b_):
        q=k.new('ShaderNodeMath');q.operation=op
        for i,v in enumerate((a,b_)):
            if isinstance(v,(int,float)):q.inputs[i].default_value=v
            else:l(v,q.inputs[i])
        return q.outputs[0]
    d=mt('MAXIMUM',mt('SUBTRACT',s.outputs[1],6.),0);al=mt('POWER',2.718,mt('MULTIPLY',mt('MAXIMUM',s.outputs[2],0),-.10));f=mt('SUBTRACT',1.,mt('POWER',2.718,mt('MULTIPLY',mt('MULTIPLY',d,al),-.028*nev)))
    e=k.new('ShaderNodeEmission');e.inputs[0].default_value=NV;e.inputs[1].default_value=1.;x=k.new('ShaderNodeMixShader');l(f,x.inputs[0]);l(b.outputs[0],x.inputs[1]);l(e.outputs[0],x.inputs[2]);l(x.outputs[0],o.inputs[0]);return m
def malha(n,V,Fc,m,liso=True):
    me=bpy.data.meshes.new(n);me.from_pydata(V,[],Fc);me.update();me.materials.append(m)
    if liso:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new(n,me);S.collection.objects.link(o);return o
def loft(C,m,n=14,nm='loft'):   # C: (centro, raio a, raio b)
    V=[];Q=[];k=len(C)
    for i,(p,a,b) in enumerate(C):
        p=Vector(p);t=(Vector(C[min(k-1,i+1)][0])-Vector(C[max(0,i-1)][0])).normalized();r=Vector((0,0,1)) if abs(t.z)<.9 else Vector((0,1,0));u=t.cross(r).normalized();w=u.cross(t)
        for j in range(n):q=2*M.pi*j/n;V.append(p+u*a*M.cos(q)+w*b*M.sin(q))
    for i in range(k-1):
        for j in range(n):h=(j+1)%n;Q.append((i*n+j,i*n+h,(i+1)*n+h,(i+1)*n+j))
    Q+=[tuple(range(n))[::-1],tuple(range((k-1)*n,k*n))];return malha(nm,V,Q,m)
def caixa(p,t,m,rot=(0,0,0),b=.01):
    x,y,z=[a/2 for a in t];V=[(i*x,j*y,k*z) for i in(-1,1) for j in(-1,1) for k in(-1,1)];o=malha('cx',V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,False);o.location=p;o.rotation_euler=rot
    if b:k=o.modifiers.new('b','BEVEL');k.width=b;k.segments=2
    return o
nz=lambda x,y,e,s=0:noise.noise(Vector((x*e+s*7.3,y*e-s*3.1,s*1.7)))
# ================= LADO ESQUERDO E CHAO, em 3D. longe -> perto: mata na nevoa, troncos, barranco com capim, (carro), terra, capim da frente
IDS='ids' in A
def su(a,b,x):u=min(1,max(0,(x-a)/(b-a)));return u*u*(3-2*u)
PXL=lambda y:331+92*su(9,54,y)**1.25          # a margem faz a curva e vai ate a outra beira do lago
LIM=lambda y:X(PXL(y),y)+.30*nz(y,0,.35,3)          # ate onde vai a terra firme, a direita e lago
def alt(x,y):
    b=su(2.7,5.2,y)*(1.02+.10*nz(x,y,.35,2)+.05*nz(x,y,1.1,3))+.012*max(0,y-6)
    b*=1-.80*su(9,17,y)
    b*=su(0,-1.5,x-LIM(y)) if y>2 else 1
    h=b-(.35*su(-.1,.5,x-LIM(y))*su(3.2,4.6,y))
    h+=.030*nz(x,y,.9,1)+.022*nz(x*.7,y,2.6,5)+(.020*nz(x*.55,y,5.5,6)+.010*nz(x*.6,y,11,2) if -2.6<y<3 else 0)
    for r in(.42,2.02):                        # sulcos dos pneus, vem da esquerda e param no carro
        q=abs(y-r-.06*M.sin(x*.8))
        if q<.26:h+=(-.055*(1-(q/.17)**2) if q<.17 else .03*(1-((q-.215)/.045)**2))*su(1.2,-.6,x)
    h+=su(-1.9,-3.2,y)*(.10+.07*nz(x,y,.6,6))    # beirada da frente, onde o capim nasce
    return h
nx,ny=420,330;V=[]
for j in range(ny):
    y=-6.6+(j/(ny-1))**1.8*66
    for i in range(nx):x=(i/(nx-1)-.5)*(14.5+max(0,y+5)*1.05);V.append((x,y,alt(x,y)))
TE=mat('terra','4a3b2b',.92,esp=.10);k=TE.node_tree.nodes;l=TE.node_tree.links.new;ge=k.new('ShaderNodeNewGeometry');n=k.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.1;n.inputs['Detail'].default_value=1;l(ge.outputs['Position'],n.inputs[0]);r=k.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.42;r.color_ramp.elements[0].color=lin('3a2e22');r.color_ramp.elements[1].position=.60;r.color_ramp.elements[1].color=lin('5a4934');l(n.outputs[0],r.inputs[0]);l(r.outputs[0],k['Principled BSDF'].inputs['Base Color'])
MO=mat('musgo','232a22',.95,esp=.05);ch=malha('chao',V,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1) if not(V[j*nx+i][1]>4.4 and V[j*nx+i][0]>LIM(V[j*nx+i][1])+.05)],TE);ch.data.materials.append(MO)
ch.data.polygons.foreach_set('material_index',[1 if (V[p.vertices[0]][0]<LIM(V[p.vertices[0]][1])+.3 and V[p.vertices[0]][1]>2.75+.25*nz(V[p.vertices[0]][0],0,1.3,4) or V[p.vertices[0]][1]<-2.15+.22*nz(V[p.vertices[0]][0],0,1.1,7)) else 0 for p in ch.data.polygons])
# ---- capim: laminas de verdade, curvas, em touceiras
def capim(nm,pts,m):
    V=[];Q=[]
    for x,y,n,L,lar in pts:
        z=alt(x,y)
        for _ in range(n):
            a=R.random()*2*M.pi;l_=L*R.uniform(.5,1.15);ab=R.uniform(.12,.62);d=Vector((M.cos(a),M.sin(a)*.6,0));p=Vector((lar,0,0));o=Vector((x+R.gauss(0,.055),y+R.gauss(0,.05),z-.02));i0=len(V)
            for q in range(4):u=q/3;c=o+d*l_*ab*u**1.8+Vector((0,0,l_*(u-.28*ab*u*u)));s=1-u*.9;V+=[c-p*s,c+p*s]
            for q in range(3):Q.append((i0+2*q,i0+2*q+1,i0+2*q+3,i0+2*q+2))
    malha(nm,V,Q,m,False)
CA=mat('capim','8a9a78',.7,esp=.3);P=[]
for _ in range(1500):
    y=R.uniform(3.0,6.4);x=R.uniform(-8.5,LIM(y)+.1);q=nz(x,y,.8,8)
    if q>-.15:P.append((x,y,7,R.uniform(.13,.26)*(1+.7*max(0,q)),.012))
for _ in range(260):
    y=R.uniform(4.2,13);P.append((LIM(y)+R.uniform(-.35,.05),y,9,R.uniform(.2,.42),.016))   # moita na beirada do lago
import numpy as np
BEI=np.load('e3/beira.npy')
for i in range(420):   # o mesmo capim contorna a beira ate o deck
    px=R.uniform(338,560);yy=prof(float(BEI[int(px)])+2.)+R.uniform(-.04,.10)
    if nz(px*.02,0,1.7,6)>-.12:P.append((X(px,yy),yy,6,R.uniform(.10,.22),.009))
for i in range(160):px=R.uniform(655,712);yy=prof(214)+R.uniform(-.5,.5);P.append((X(px,yy),yy,7,R.uniform(.12,.26),.010))
capim('cap1',P,CA);P=[]
for _ in range(3000):
    y=R.uniform(-5.4,-2.15);x=R.uniform(-6,6);q=nz(x,y,.9,9)
    if q>-2:P.append((x,y,8,R.uniform(.12,.25)*(1+.8*max(0,q)),.009))
capim('cap2',P,CA)
# pedras: poucas, meio enterradas
PD=mat('pedra','6a6a62',.8,esp=.15)
def pedra(x,y,r_,se):
    V=[];n,m=16,10
    for i in range(m+1):
        for j in range(n):a,b=2*M.pi*j/n,M.pi*i/m;p=Vector((M.sin(b)*M.cos(a),M.sin(b)*M.sin(a),M.cos(b)));q=1+.42*noise.noise(p*1.2+Vector((se*3.7,se,0)));V.append((x+p.x*r_*q*1.4,y+p.y*r_*q,alt(x,y)+p.z*r_*q*.7))
    malha('pd',V,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(m) for j in range(n)],PD)
# (sem pedras: viravam buraco)
# ---- mata: troncos com casca, raiz, galho seco embaixo e copa la em cima. tres distancias
TR=mat('tronco','3d352d',.95,esp=.08);FO=mat('folha','26332b',.9,esp=.05)
def tronco(px,y,r_,se,det=1):
    q=random.Random(se);x=X(px,y);z0=alt(x,y)-.12;n=30;C=30 if det else 12;inc=q.uniform(-.022,.022);fa=[q.random()*6 for _ in range(4)];V=[];hh=.42 if det else .62
    ei=lambda z:Vector((x+inc*z+.05*M.sin(z*.45+fa[3]),y,z0+z))
    for k_ in range(n):
        z=k_*hh;b=(1-.022*z)+.65*M.exp(-z*3.0)
        for j in range(C):a=2*M.pi*j/C;s=1+(.05*M.sin(7*a+fa[0]+z*.25)+.04*M.sin(12*a+fa[1]-z*.4) if det else 0)+.25*M.exp(-z*3.2)*M.sin(4*a+fa[2]);c=ei(z);V.append((c.x+r_*b*s*M.cos(a),c.y+r_*b*s*M.sin(a),c.z))
    malha('t',V,[(k_*C+j,k_*C+(j+1)%C,(k_+1)*C+(j+1)%C,(k_+1)*C+j) for k_ in range(n-1) for j in range(C)],TR)
    for i in range(6 if det else 4):               # galho seco, quebrado
        z=q.uniform(1.5,5.);a=q.choice((0,M.pi))+q.uniform(-.6,.6);l_=q.uniform(.35,1.1);d=Vector((M.cos(a),M.sin(a)*.5,0));loft([(ei(z)+d*(r_*.8+l_*u)+Vector((0,0,l_*(.10*u-.42*u*u))),.030*(1-.8*u)*(1 if det else 1.4),.030*(1-.8*u)) for u in(0,.35,.7,1)],TR,5)
    V=[];Q=[]                                      # copa: galhos que pendem, com folhagem caida
    z=q.uniform(4.0,5.0)
    while z<n*hh-.5:
        for sd in(0,M.pi):
            a=sd+q.uniform(-.9,.9);l_=q.uniform(.9,2.1);d=Vector((M.cos(a),M.sin(a)*.7,0));pr=Vector((-d.y,d.x,0));f=lambda u:ei(z)+d*l_*u+Vector((0,0,l_*(.05*u-.50*u**1.6)))
            i0=len(V);V+=[f(0)+Vector((0,0,.04)),f(0)-Vector((0,0,.04)),f(1)];Q.append((i0,i0+1,i0+2))
            for k_ in range(24):
                u=.08+.92*k_/23;c=f(u);w=q.uniform(.10,.40)*(1.15-.65*u)
                for s in(-1,1):i0=len(V);V+=[c-d*.055,c+d*.055,c+pr*s*w*.5+d*q.uniform(.0,.16)-Vector((0,0,w*q.uniform(.5,1.15)))];Q.append((i0,i0+1,i0+2))
        z+=q.uniform(.28,.5)
    malha('r',V,Q,FO,False)
for i,q in enumerate(((14,6.6,.33),(95,7.4,.40),(204,6.9,.29),(293,7.2,.25))):tronco(*q,i+3)
for i,q in enumerate(((50,11,.24),(132,12.5,.30),(166,10.5,.20),(243,12,.27),(266,14.5,.24),(318,13,.23),(-6,13,.3))):tronco(*q,i+20)
q_=random.Random(4)
for i in range(30):tronco(-8+i*11.4+q_.uniform(-4,4),q_.uniform(18,36),q_.uniform(.20,.34),i+50,0)
FO=mat('folha2','18211d',.9,esp=.03,nev=.34);TR=mat('tronco2','1c1a17',.95,esp=.03,nev=.34)
def pinho_malha(h,se,ral=1.):
    r=random.Random(se);V=[];Q=[];n=7
    for k in range(5):
        for j in range(n):a=2*M.pi*j/n;ra=h*.016*(1-k/4.2)+.01;V.append((ra*M.cos(a),ra*M.sin(a),h*k/4))
    for k in range(4):
        for j in range(n):Q.append((k*n+j,k*n+(j+1)%n,(k+1)*n+(j+1)%n,(k+1)*n+j))
    nt=len(Q);m_=9;zz_=h*.10
    while zz_<h*.97:      # miolo cheio da copa, em camadas tortas: da corpo ao recorte
        f=1-zz_/h;ra=(h*.17*f**.78)*r.uniform(.50,.72);al_=h*.10*(.6+f*.5);i0=len(V);V.append((0,0,zz_+al_));fs=r.random()*6
        for j in range(m_):a=fs+2*M.pi*j/m_;q=ra*r.uniform(.75,1.2);V.append((q*M.cos(a),q*M.sin(a),zz_-ra*r.uniform(.15,.5)))
        for j in range(m_):Q.append((i0,i0+1+j,i0+1+(j+1)%m_))
        zz_+=h*.045
    z=h*.12
    while z<h*.985:
        f=1-z/h;L=h*.17*f**.78*r.uniform(.8,1.12)+.05;nb=max(4,int(6*(.6+f*.6)))
        for b in range(nb):
            a=2*M.pi*(b+r.random()*.8)/nb;l=L*r.uniform(.65,1.15);d=Vector((M.cos(a),M.sin(a),0));p=Vector((-d.y,d.x,0));qd=r.uniform(.30,.55);nr=5;zz=z+r.uniform(-.1,.1)*h*.03
            ce=lambda u:d*l*u+Vector((0,0,zz-l*qd*u**1.25+l*.13*max(0,u-.65)))
            i0=len(V);V+=[ce(0)+p*.02*l,ce(0)-p*.02*l,ce(1)];Q.append((i0,i0+1,i0+2))
            for k in range(nr):   # ramos dos dois lados, caindo
                u=(k+.6)/nr;c=ce(u);w=l*.34*(1-u*.66)*r.uniform(.75,1.2)
                for s in(-1,1):
                    i0=len(V);t=c+p*s*w+d*w*.55-Vector((0,0,w*r.uniform(.25,.75)));V+=[ce(max(0,u-.75/nr)),ce(min(1,u+.6/nr)),t];Q.append((i0,i0+1,i0+2))
        z+=h*.050*(.7+f*.8)
    me=bpy.data.meshes.new('pinho');me.from_pydata(V,[],Q);me.materials.append(TR);me.materials.append(FO);me.polygons.foreach_set('material_index',[0]*nt+[1]*(len(Q)-nt));me.update();return me
PM=[pinho_malha(10,i) for i in range(5)]
def pinho(px,y,h):o=bpy.data.objects.new('p',PM[R.randrange(5)]);S.collection.objects.link(o);o.location=(X(px,y),y,-.1);s=h/10;o.scale=(s*R.uniform(.9,1.15),)*2+(s,);o.rotation_euler=(R.uniform(-.02,.02),R.uniform(-.03,.03),R.random()*6)

# beirada que se afasta: arvores mais novas na agua, cada vez menores ate encontrar a mata do outro lado
q_=random.Random(12)
for px,y,h in((337,15,9.4),(350,21,7.0),(357,25,8.8),(368,31,5.6),(379,37,7.4),(388,43,5.0),(397,48,6.0),(408,53,4.4)):pinho(px-7,y,h)
TUD=set(bpy.data.objects)
# ---- so para sombra: carro, saco, bolsa, estacas
if not IDS:
    raiz=bpy.data.objects.new('car',None);S.collection.objects.link(raiz);sys.path.insert(0,'.');import mustang;pt=mat('preto','08090a',.7);mustang.faz(raiz,malha,loft,caixa,(pt,)*8);CX,CY=X(316,1.35),1.45;raiz.location=(CX,CY,0)
    TX,TY=X(456,-.1),-.15;loft([((TX+x,TY,-.05),b*1.05,h*.95) for x,h,b in((-.86,.03,.12),(-.66,.22,.21),(-.1,.27,.30),(.36,.2,.25),(.74,.21,.2),(.86,.03,.1))],pt,16);caixa((X(541,-.45),-.45,.13),(.34,.15,.26),pt)
    for px,y in((376,1.05),(460,.80),(546,.62)):loft([((X(px,y),y,-.1),.024,.024),((X(px,y),y,1.),.024,.024)],pt,8)
    for o in set(bpy.data.objects)-TUD:o.visible_camera=False
def luz(t,p,al,c,e,**k_):
    d=bpy.data.lights.new('l',t);d.color=lin(c)[:3];d.energy=e
    for a_,b_ in k_.items():setattr(d,a_,b_)
    o=bpy.data.objects.new('l',d);S.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(al)-Vector(p)).to_track_quat('-Z','Y').to_euler();return o
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=lin('5f7a80');bg.inputs[1].default_value=.09
if not IDS:
    luz('SUN',(7,13,7.5),(0,0,0),'b9ccc8',3.2,angle=.05);luz('AREA',(3,9,5.5),(-2,-2,0),'a9c4c4',260,size=5)                       # lua: por tras, a direita. risca a beirada de tudo
    for s in(-1,1):luz('SPOT',(CX+.16,CY+s*.67,.655),(CX+3.4,CY+s*.67-1.35,-.10),'ffcf8e',900,spot_size=1.25,spot_blend=1.,shadow_soft_size=.09)
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);S.collection.objects.link(cam);S.camera=cam;cam.location=(0,-DC,EYE);cam.rotation_euler=(M.pi/2,0,0);cd.sensor_fit='HORIZONTAL';cd.sensor_width=36;cd.lens=36*F/W;cd.shift_y=-((H/2-(HOR+Y0))/W);cd.clip_end=400
S.render.engine='CYCLES';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.cycles.max_bounces=3;S.render.film_transparent=True;S.render.threads_mode='AUTO'
S.render.resolution_x=int(W*ESC);S.render.resolution_y=int(H*ESC);S.view_settings.view_transform='Standard';S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA';S.render.filepath=os.path.abspath(OUT)
if IDS:
    S.view_settings.view_transform='Raw'
    def em(v):
        m=bpy.data.materials.new('i%d'%v);m.use_nodes=True;k=m.node_tree;e=k.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(v/10,)*3+(1,);k.links.new(e.outputs[0],k.nodes['Material Output'].inputs[0]);return m
    NUM={'terra':1,'musgo':2,'capim':3,'pedra':4,'tronco':5,'folha':6,'tronco2':5,'folha2':6};I={n:em(v) for n,v in NUM.items()}
    for o in bpy.data.objects:
        if o.type=='MESH':
            for i,m in enumerate(o.data.materials):o.data.materials[i]=I.get(m.name,m)
    S.cycles.use_denoising=False;S.cycles.samples=1;S.cycles.max_bounces=0;S.cycles.pixel_filter_type='BOX';S.cycles.filter_width=.01
t0=time.time();bpy.ops.render.render(write_still=True);print('render',round(time.time()-t0,1))
