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
NV=lin('6f8286')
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
    d=mt('MAXIMUM',mt('SUBTRACT',s.outputs[1],1.),0);al=mt('POWER',2.718,mt('MULTIPLY',mt('MAXIMUM',s.outputs[2],0),-.10));f=mt('SUBTRACT',1.,mt('POWER',2.718,mt('MULTIPLY',mt('MULTIPLY',d,al),-.030*nev)))
    e=k.new('ShaderNodeEmission');e.inputs[0].default_value=NV;e.inputs[1].default_value=.30;x=k.new('ShaderNodeMixShader');l(f,x.inputs[0]);l(b.outputs[0],x.inputs[1]);l(e.outputs[0],x.inputs[2]);l(x.outputs[0],o.inputs[0]);return m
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
def terra():
    m=mat('terra','2f2b26',.85,esp=.12);k=m.node_tree.nodes;l=m.node_tree.links.new;g=k.new('ShaderNodeNewGeometry');n=k.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.55;n.inputs['Detail'].default_value=0;l(g.outputs['Position'],n.inputs[0]);r=k.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.44;r.color_ramp.elements[0].color=lin('2a241d');r.color_ramp.elements[1].position=.56;r.color_ramp.elements[1].color=lin('1c2119');l(n.outputs[0],r.inputs[0]);l(r.outputs[0],k['Principled BSDF'].inputs['Base Color']);return m
# ---------- terreno: a margem corta na diagonal; sulcos e pocas sao buracos de verdade com agua dentro
# ---------- pecas soltas: 'deck' ou 'saco', fundo transparente, camera do jogo
Q_=A[3]
def luz(t,p,al,c,e,**k_):
    d=bpy.data.lights.new('l',t);d.color=lin(c)[:3];d.energy=e
    for a_,b_ in k_.items():setattr(d,a_,b_)
    o=bpy.data.objects.new('l',d);S.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(al)-Vector(p)).to_track_quat('-Z','Y').to_euler();return o
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=lin('6f8a94')
if Q_=='deck':
    bg.inputs[1].default_value=.42
    MA=mat('tabua','8a7a62',.9,esp=.1,nev=2.4);MB=mat('tabua2','7a6b55',.9,esp=.1,nev=2.4);MV=mat('viga','4a3a28',.9,esp=.1,nev=2.4);MP=mat('poste','6b5136',.9,esp=.1,nev=2.4)
    DX=lambda y:4.30*(11+y)/11.7;HW=.80;Z=.34
    linhas=[212.];  # tabuas pensadas na tela: 7 pontos perto, 4 longe
    alt_=[7,7,6,6,5,5,5,4,4,4]
    for a in alt_:linhas.append(linhas[-1]-a)
    yy_=[F*(EYE-Z)/(l-HOR)-DC for l in linhas]
    for i,(a,b) in enumerate(zip(yy_,yy_[1:])):
        g=.10*(b-a);y=(a+b)/2;V=[(DX(q)+s*HW,q,z) for z in(Z-.05,Z) for q,s in((a+g,-1),(a+g,1),(b-g*.2,1),(b-g*.2,-1))];malha('t',V,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],MA if i%2 else MB,False)
    ya,yb=yy_[0],yy_[-1]
    V=[(DX(q)+s*(HW-.03),q,z) for z in(.04,Z-.055) for q,s in((ya+.03,-1),(ya+.03,1),(yb-.03,1),(yb-.03,-1))];malha('v',V,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],MV,False)
    caixa((DX(ya),ya-.03,Z-.07),(2*HW,.05,.14),MA,b=0);caixa((DX(ya-.2),ya-.2,.10),(2*HW*.98,.30,.10),MB,b=0)
    for y,h in((ya+.02,.98),((ya*.62+yb*.38),.90),(yb-.12,.84)):
        for s in(-1,1):caixa((DX(y)+s*(HW+.09),y,h/2-.10),(.17,.17,h+.36),MP,b=.012);caixa((DX(y)+s*(HW+.09),y,h+.095),(.21,.21,.045),MA,b=0)
    luz('SUN',(5,12,11),(3,2,0),'c4dade',2.0,angle=.1);luz('SUN',(-9,-5,2.2),(3,1,.3),'ffc58a',1.3,angle=.1)
else:
    bg.inputs[1].default_value=.16
    SC=mat('sc','1c2125',.42,esp=.6,nev=0);TX,TY=X(456,-.1),-.15
    P_=[(-.86,.05,.17),(-.80,.13,.20),(-.66,.225,.215),(-.52,.20,.225),(-.36,.255,.29),(-.12,.27,.30),(.10,.235,.28),(.36,.205,.25),(.58,.185,.22),(.74,.215,.20),(.82,.14,.18),(.86,.05,.15)]
    def cv(j):
        import numpy as np;a=[p[0] for p in P_];b=[p[j] for p in P_]
        def f(x):
            i=min(max(int(np.searchsorted(a,x))-1,0),len(a)-2);m=lambda k:0 if k in(0,len(a)-1) else (b[k+1]-b[k-1])/(a[k+1]-a[k-1]);d=a[i+1]-a[i];q=(x-a[i])/d;return (2*q**3-3*q*q+1)*b[i]+(q**3-2*q*q+q)*d*m(i)+(3*q*q-2*q**3)*b[i+1]+(q**3-q*q)*d*m(i+1)
        return f
    HA,LG=cv(1),cv(2)
    def sac(x,q):
        c,s=M.cos(q),max(0,M.sin(q));d=1-.045*M.exp(-((x+.47-.05*c)/.045)**2)*s-.05*M.exp(-((x-.18-.10*c)/.05)**2)*s-.05*M.exp(-((x-.62+.05*c)/.045)**2)*s   # tres dobras largas
        return Vector((TX+x,TY-LG(x)*1.05*(abs(c)**.75)*(1 if c>0 else -1)*d,.004+HA(x)*1.2*s**.72*d))
    n,q_=130,30;malha('s',[sac(-.86+1.72*i/n,M.pi*j/q_) for i in range(n+1) for j in range(q_+1)],[(i*(q_+1)+j,i*(q_+1)+j+1,(i+1)*(q_+1)+j+1,(i+1)*(q_+1)+j) for i in range(n) for j in range(q_)]+[tuple(range(q_+1))[::-1],tuple(range(n*(q_+1),(n+1)*(q_+1)))],SC)
    luz('AREA',(TX+1.2,3.2,3.0),(TX,TY,.1),'bcd0d6',150,size=2.2);luz('AREA',(TX,-4,3.5),(TX,TY,.1),'8fa6b4',34,size=3)
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);S.collection.objects.link(cam);S.camera=cam;cam.location=(0,-DC,EYE);cam.rotation_euler=(M.pi/2,0,0);cd.sensor_fit='HORIZONTAL';cd.sensor_width=36;cd.lens=36*F/W;cd.shift_y=-((H/2-(HOR+Y0))/W);cd.clip_end=400
S.render.engine='CYCLES';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.cycles.max_bounces=3;S.render.film_transparent=True
S.render.resolution_x=int(W*ESC);S.render.resolution_y=int(H*ESC);S.view_settings.view_transform='Standard';S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA';S.render.filepath=os.path.abspath(OUT);r=S.render;r.use_border=True;r.use_crop_to_border=False
x0,x1,y0,y1=(530,705,130,240) if Q_=='deck' else (385,525,190,262);r.border_min_x=x0/W;r.border_max_x=x1/W;r.border_min_y=1-(y1+Y0)/H;r.border_max_y=1-(y0+Y0)/H
bpy.ops.render.render(write_still=True)
