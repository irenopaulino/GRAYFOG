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
AG=-.10
def marg(x):return .9+3.2/(1+M.exp((x-.2)*1.6))+.22*nz(x,0,.8,1)
RUT=lambda x:(prof(228)+.0,prof(262)+0)
def alt(x,y):
    d=marg(x)-y;h=.045*nz(x,y,.45,2)
    h=h+(-.09-.22*(-d) if d<-.4 else 0) if d<-.4 else h*min(1,(d+.4)/.8)-.09*max(0,1-(d+.4)/.7)
    if d<-6:h=-1.5
    for cx,cy,rx,ry in((-2.7,-2.0,1.15,.36),(2.6,-3.7,1.3,.42)):
        q=((x-cx)/rx)**2+((y-cy)/ry)**2+.35*nz(x,y,1.1,4)
        if q<1.6:h-=.13*max(0,1.6-q)/1.6
    if x<-1.2:   # rastro dos pneus
        for r in(.42,2.02):
            q=abs(y-r-.05*M.sin(x*.9))
            if q<.17:h-=.045*(1-(q/.17)**2)*min(1,(-1.2-x)/.6)
    q=max(((x-1.7)/1.5)**2+((y+.2)/.9)**2,0);h=h*min(1,max(0,q-.7)*1.6)
    if -5.6<x<-.4 and .2<y<2.7:h=h*.35
    return h
nx,ny=330,250;V=[];
for j in range(ny):
    y=-6.8+(j/ny)**1.35*40
    for i in range(nx):x=(i/(nx-1)-.5)*(13+max(0,y+4)*1.25);V.append((x,y,alt(x,y)))
malha('chao',V,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],terra())
g=malha('agua',[(-90,-7,AG),(90,-7,AG),(90,95,AG),(-90,95,AG)],[(0,1,2,3)],mat('agua','0a1114',.05,nev=.35,bump=((.55,2.6,1),.22,.05),esp=.9))
# margem do outro lado
V=[];n=90
for i in range(n):x=-60+120*i/(n-1);V+=[(x,49+2*nz(x,0,.1,5),AG-.1),(x,51,.25+.2*nz(x,0,.2,6)),(x,70,.5)]
malha('la',V,[(i*3+j,i*3+3+j,i*3+4+j,i*3+1+j) for i in range(n-1) for j in(0,1)],mat('mato','2c3a30',.9))
V=[];
for i in range(n):x=-34+31*i/(n-1);f=1-(i/(n-1))**3;V+=[(x,19+.6*nz(x,0,.5,5),AG-.1),(x,20.5,.1+(.6+.25*nz(x,0,.6,6))*f),(x,27,.1+1.2*f)]
malha('ponta',V,[(i*3+j,i*3+3+j,i*3+4+j,i*3+1+j) for i in range(n-1) for j in(0,1)],mat('mato','2c3a30',.9))
# ---------- pinheiro 3D: tronco e galhos caidos, cada galho com ramos
FO=mat('folha','2b3f33',.75);TR=mat('tronco','4a4038',.85)
def pinho_malha(h,se,ral=1.):
    r=random.Random(se);V=[];Q=[];n=7
    for k in range(5):
        for j in range(n):a=2*M.pi*j/n;ra=h*.016*(1-k/4.2)+.01;V.append((ra*M.cos(a),ra*M.sin(a),h*k/4))
    for k in range(4):
        for j in range(n):Q.append((k*n+j,k*n+(j+1)%n,(k+1)*n+(j+1)%n,(k+1)*n+j))
    nt=len(Q);z=h*.12
    while z<h*.985:
        f=1-z/h;L=h*.215*f**.78*r.uniform(.8,1.12)+.05;nb=max(4,int(6*(.6+f*.6)))
        for b in range(nb):
            a=2*M.pi*(b+r.random()*.8)/nb;l=L*r.uniform(.65,1.15);d=Vector((M.cos(a),M.sin(a),0));p=Vector((-d.y,d.x,0));qd=r.uniform(.30,.55);nr=3;zz=z+r.uniform(-.1,.1)*h*.03
            ce=lambda u:d*l*u+Vector((0,0,zz-l*qd*u**1.25+l*.13*max(0,u-.65)))
            i0=len(V);V+=[ce(0)+p*.02*l,ce(0)-p*.02*l,ce(1)];Q.append((i0,i0+1,i0+2))
            for k in range(nr):   # ramos dos dois lados, caindo
                u=(k+.6)/nr;c=ce(u);w=l*.50*(1-u*.66)*r.uniform(.75,1.2)
                for s in(-1,1):
                    i0=len(V);t=c+p*s*w+d*w*.55-Vector((0,0,w*r.uniform(.25,.75)));V+=[ce(max(0,u-.75/nr)),ce(min(1,u+.6/nr)),t];Q.append((i0,i0+1,i0+2))
        z+=h*.050*(.7+f*.8)
    me=bpy.data.meshes.new('pinho');me.from_pydata(V,[],Q);me.materials.append(TR);me.materials.append(FO);me.polygons.foreach_set('material_index',[0]*nt+[1]*(len(Q)-nt));me.update();return me
PM=[pinho_malha(10,i) for i in range(5)]
def pinho(px,y,h):o=bpy.data.objects.new('p',PM[R.randrange(5)]);S.collection.objects.link(o);o.location=(X(px,y),y,-.1);s=h/10;o.scale=(s*R.uniform(.9,1.15),)*2+(s,);o.rotation_euler=(R.uniform(-.02,.02),R.uniform(-.03,.03),R.random()*6)
for px,h in((372,6),(392,8.4),(410,6.6),(428,9.4),(449,7),(478,4.6),(503,5.6),(530,4.4),(566,6.6),(586,9.6),(605,12),(626,9),(648,12.6),(671,10),(694,13),(716,9.5)):pinho(px,50+R.random()*6,h)
for px in range(-10,372,26):pinho(px,50+R.random()*6,R.uniform(8,11))
for px,h in((150,13),(200,11),(240,14.5),(276,11.5),(306,13),(334,9),(355,5.6)):pinho(px,21+R.random()*2,h)
# troncos grandes de perto
def troncao(px,y,r,se):
    x=X(px,y);C=36;V=[];n=26;q=random.Random(se);fa=[q.random()*6 for _ in range(4)];inc=q.uniform(-.012,.012)
    for k in range(n):
        z=-.2+k*.42;b=1+.75*M.exp(-max(0,z)*2.6)
        for j in range(C):a=2*M.pi*j/C;s=1+.05*M.sin(5*a+fa[0]+z*.12)+.035*M.sin(9*a+fa[1]-z*.2)+.22*M.exp(-max(0,z)*3)*M.sin(4*a+fa[2]);V.append((x+inc*z+r*b*s*M.cos(a),y+r*b*s*M.sin(a),z))
    malha('t',V,[(k*C+j,k*C+(j+1)%C,(k+1)*C+(j+1)%C,(k+1)*C+j) for k in range(n-1) for j in range(C)],TR)
    for i in range(5):   # galhos secos e verdes no alto
        z=q.uniform(3.6,9);a=q.uniform(-.5,.5)+(0 if i%2 else M.pi);L=q.uniform(1.2,2.6);d=Vector((M.cos(a),-abs(M.sin(a))*.6,0));loft([(Vector((x,y,z))+d*L*u-Vector((0,0,L*.32*u**1.4)),.035*(1-u*.8),.035*(1-u*.8)) for u in(0,.25,.5,.75,1)],TR,6)
        for k in range(9):
            u=.2+.8*k/9;c=Vector((x,y,z))+d*L*u-Vector((0,0,L*.32*u**1.4));w=.62*(1.15-u)*q.uniform(.7,1.2);sd=1 if k%2 else -1;p=Vector((-d.y,d.x,0));V=[c-d*.14,c+d*.15,c+p*sd*w+d*w*.4-Vector((0,0,w*.9)),c-Vector((0,0,w*.9))+d*.05];malha('r',V,[(0,1,2),(0,1,3)],FO,False)
for q in((22,6.4,.36,1),(92,5.2,.44,2),(168,7.6,.30,3),(238,6.0,.27,4),(-20,4.,.3,5)):troncao(*q)
# samambaia, capim, junco
SA=mat('samam','3a4f38',.7);CP=mat('capim','5b5a3e',.8)
def tufo(x,y,n,L,m,lar,cur,abre=1.):
    z=alt(x,y);V=[];Q=[]
    for i in range(n):
        a=R.random()*2*M.pi;l=L*R.uniform(.6,1.15);d=Vector((M.cos(a),M.sin(a),0))*abre;p=Vector((-M.sin(a),M.cos(a),0))*lar;o=Vector((x+R.uniform(-.1,.1),y+R.uniform(-.1,.1),z-.02));i0=len(V)
        for k in range(5):u=k/4;c=o+d*l*(.25*u+cur*u*u)+Vector((0,0,l*(u-cur*.75*u*u)));s=(1-u*.95) if lar<.03 else M.sin(M.pi*min(1,.12+u*.88))+.02;V+=[c+p*s,c-p*s]
        for k in range(4):Q.append((i0+2*k,i0+2*k+1,i0+2*k+3,i0+2*k+2))
    malha('tufo',V,Q,m)
for x,y,L in((-6.3,3.6,.9),(-5.2,4.2,1.),(-1.0,3.3,.8),(-.55,3.7,.7)):tufo(x,y,9,L,SA,.085,.75)
for x,y,L in((.75,1.75,.42),(2.0,1.15,.36),(3.05,1.0,.40)):tufo(x,y,8,L,CP,.028,.5)
# pedras
PD=mat('pedra','5a5f60',.7)
def pedra(x,y,r,se):
    V=[];n,m=14,9
    for i in range(m+1):
        for j in range(n):
            a,b=2*M.pi*j/n,M.pi*i/m;p=Vector((M.sin(b)*M.cos(a),M.sin(b)*M.sin(a),M.cos(b)));k=1+.38*noise.noise(p*1.1+Vector((se*3.7,se,0)));V.append((x+p.x*r*k*1.3,y+p.y*r*k,alt(x,y)+max(-.05,p.z*r*k*.75)))
    malha('pd',V,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(m) for j in range(n)],PD,True)
for i,(x,y,r) in enumerate(((-.2,2.3,.34),(.35,2.05,.17),(5.75,.75,.40),(5.2,.45,.17),(-3.6,-3.3,.20),(-3.15,-3.4,.11),(4.6,-2.3,.17),(5.0,-2.35,.10))):pedra(x,y,r,i+1)
# deck: tabuas de verdade sobre estacas, entrando no lago
MD=mat('madeira','6a6154',.8);MD2=mat('madeira2','564e44',.85)
D0=set(bpy.data.objects);DX=lambda y:4.30+(y-.7)*.20
caixa((DX(.42),.42,.13),(1.5,.34,.10),MD2)
for i in range(22):y=.75+i*.36;caixa((DX(y),y,.34),(1.5,.335,.06),MD if i%2 else MD2,(0,0,-.02),.012)
for i in range(4):y=8.62+i*.36;caixa((DX(y),y,.34),(2.9,.335,.06),MD if i%2 else MD2,(0,0,-.02),.012)
for y in(.85,3.6,6.4):
    for s in(-1,1):x=DX(y)+s*.80;loft([((x,y,-.8),.085,.085),((x,y,1.0),.08,.08),((x,y,1.03),.06,.06)],MD2,12)
for y in(8.6,9.75):
    for s in(-1,1):x=DX(y)+s*1.45;loft([((x,y,-.8),.09,.09),((x,y,1.25),.085,.085),((x,y,1.29),.06,.06)],MD2,12)
for s in(-1,1):caixa((DX(4.7)+s*.68,4.7,.25),(.10,8.2,.13),MD2,(0,0,-M.atan(.20)))
DEC=set(bpy.data.objects)-D0
# ---------- carro
AZ=mat('lataria','2b4056',.26,.25,esp=.8);CR=mat('cromo','c9d0d2',.16,1);VI=mat('vidro','0d1417',.06,esp=1.);PN=mat('pneu','1a1b1c',.85);AR=mat('aco','9aa2a4',.3,1);PT=mat('preto','08090a',.7);FA=mat('farolm','ffe2a8',.3,em=14);VR=mat('lanterna','a31218',.3,em=.6);BG=mat('faixa','8e8d84',.8)
A0=set(bpy.data.objects);raiz=bpy.data.objects.new('car',None);S.collection.objects.link(raiz);sys.path.insert(0,'.');import mustang;mustang.faz(raiz,malha,loft,caixa,(AZ,CR,VI,PN,AR,PT,FA,VR));CX,CY=X(316,1.35),1.45;raiz.location=(CX,CY,.0)
# ---------- corpo coberto: o pano cai por fisica
CARR=set(bpy.data.objects)-A0;TX,TY=X(456,-.1),-.15;SC=mat('saco','15181b',.50,esp=.5);dz=alt(TX,TY)
def cv(P):
    def f(x):
        for (a,b),(c,d) in zip(P,P[1:]):
            if x<=c:u=max(0,(x-a)/(c-a));u=u*u*(3-2*u);return b+(d-b)*u
        return P[-1][1]
    return f
HA=cv([(-.86,.03),(-.80,.12),(-.68,.215),(-.56,.17),(-.42,.245),(-.22,.25),(.0,.20),(.14,.215),(.42,.165),(.62,.125),(.74,.20),(.82,.17),(.86,.03)]);LG=cv([(-.86,.09),(-.76,.17),(-.62,.19),(-.42,.29),(-.1,.27),(.12,.27),(.5,.20),(.76,.17),(.86,.08)])
def sac(x,q):   # q: 0 na frente, pi atras
    h,w=HA(x)*1.18,LG(x)*1.04;r=1+.03*M.sin(9*(x+.35*M.cos(q))+1.)*M.sin(q)**2*(.5+abs(x));c=M.cos(q);return Vector((TX+x,TY-w*(abs(c)**.8)*(1 if c>0 else -1),dz+max(.004,h*max(0,M.sin(q))**.72*r)))
nx_,nq=96,26;V=[sac(-.86+1.72*i/nx_,M.pi*j/nq) for i in range(nx_+1) for j in range(nq+1)];malha('sacoc',V,[(i*(nq+1)+j,i*(nq+1)+j+1,(i+1)*(nq+1)+j+1,(i+1)*(nq+1)+j) for i in range(nx_) for j in range(nq)]+[tuple(range(nq+1))[::-1],tuple(range(nx_*(nq+1),(nx_+1)*(nq+1)))],SC)
ZP=mat('ziper','b9c2c4',.5);loft([(sac(x,.80)+Vector((0,-.022,.018)),.013,.013) for x in[-.74+1.46*i/40 for i in range(41)]],ZP,6);p=sac(-.74,.80);caixa((p.x,p.y-.04,p.z+.01),(.06,.03,.05),mat('cromo','c9d0d2',.16,1))
AL=mat('alca','59646b',.7)
for x in(-.36,.34):loft([(sac(x+dx,q)+Vector((0,-.03,.0)),.020,.016) for dx,q in((-.12,.60),(-.11,.34),(-.06,.20),(.06,.20),(.11,.34),(.12,.60))],AL,8)
A2=set(bpy.data.objects);CLA=[o for o in bpy.data.objects if o not in A0]
# ---------- fita, estacas, marcadores, bolsa, sapato
FE=mat('ferro','70767a',.5,.6);FI=mat('fita','8f7a30',.7,esp=.2);FP=mat('fitap','141311',.5)
ES=[(X(376,1.05),1.05),(X(460,.85),.80),(X(546,.8),.62)]
for x,y in ES:z=alt(x,y);loft([((x,y,z-.1),.024,.024),((x+.01,y,z+1.0),.024,.024)],FE,8)
for (x,y),(u,v) in zip(ES,ES[1:]):
    n=48;gz=.88
    for k in range(n):
        q=lambda t:Vector((x+(u-x)*t,y+(v-y)*t,gz-.17*4*t*(1-t)));a,b=q(k/n),q((k+1)/n);tw=lambda t:.45*M.sin(t*M.pi*3+x);w=lambda t:Vector((0,M.sin(tw(t))*.045,M.cos(tw(t))*.045));malha('f',[a-w(k/n),b-w((k+1)/n),b+w((k+1)/n),a+w(k/n)],[(0,1,2,3)],FP if k%8<2 else FI)
MA=mat('marca','c9a02c',.5)
for px,py in():
    y=prof(py);x=X(px,y);z=alt(x,y);malha('m',[(x-.075,y-.06,z),(x+.075,y-.06,z),(x+.075,y+.06,z),(x-.075,y+.06,z),(x-.05,y,z+.17),(x+.05,y,z+.17)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],MA,False)
A1=set(bpy.data.objects);CO_=mat('couro','8a2f1a',.45,esp=.5);LA=mat('latao','c8a45a',.25,1);B0=set(bpy.data.objects);bx,by=X(541,-.45),-.45;bz=alt(bx,by)
b=caixa((bx,by,bz+.125),(.34,.15,.24),CO_,(0,0,.25),.045);caixa((bx+.0,by-.055,bz+.17),(.30,.09,.13),CO_,(0,0,.25),.03);caixa((bx-.015,by-.112,bz+.13),(.035,.02,.04),LA,(0,0,.25),.004)
loft([((bx+.11*M.cos(q),by+.03*M.cos(q),bz+.23+.17*M.sin(q)),.011,.011) for q in[M.pi*i/12 for i in range(13)]],CO_,8)
B1=set(bpy.data.objects);VS=mat('verniz','b01624',.2,esp=.9);sx,sy=X(364,-.35),-.35;sz=alt(sx,sy)
loft([((sx-.13,sy,sz+.012),.012,.008),((sx-.10,sy,sz+.02),.036,.018),((sx-.03,sy,sz+.03),.040,.026),((sx+.04,sy,sz+.065),.030,.024),((sx+.10,sy,sz+.10),.030,.030),((sx+.125,sy,sz+.125),.022,.028)],VS,12);loft([((sx+.115,sy,sz+.09),.013,.013),((sx+.125,sy,sz),.006,.006)],VS,8)
B2=set(bpy.data.objects);CLA+=[o for o in bpy.data.objects if o not in A1]
# ---------- luz: ceu de neblina, lua por tras a direita, farois
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;k=w.node_tree.nodes;l=w.node_tree.links.new;bg=k['Background'];tc=k.new('ShaderNodeTexCoord');sp=k.new('ShaderNodeSeparateXYZ');l(tc.outputs['Generated'],sp.inputs[0]);rp=k.new('ShaderNodeValToRGB');l(sp.outputs[2],rp.inputs[0]);e=rp.color_ramp.elements;e[0].position=0;e[0].color=NV;e[1].position=.55;e[1].color=lin('26333d');q=e.new(.14);q.color=lin('5d7078')
# claridade da lua atras da neblina
LD=Vector((X(560,60),71,15)).normalized();vm=k.new('ShaderNodeVectorMath');vm.operation='DOT_PRODUCT';nr=k.new('ShaderNodeVectorMath');nr.operation='NORMALIZE';l(tc.outputs['Generated'],nr.inputs[0]);l(nr.outputs[0],vm.inputs[0]);vm.inputs[1].default_value=LD;pw=k.new('ShaderNodeMath');pw.operation='POWER';mx=k.new('ShaderNodeMath');mx.operation='MAXIMUM';mx.inputs[1].default_value=0;l(vm.outputs['Value'],mx.inputs[0]);l(mx.outputs[0],pw.inputs[0]);pw.inputs[1].default_value=26;mm=k.new('ShaderNodeMix');mm.data_type='RGBA';mm.blend_type='ADD';mm.inputs[0].default_value=1;l(rp.outputs[0],mm.inputs[6]);cm=k.new('ShaderNodeVectorMath');cm.operation='SCALE';cm.inputs[0].default_value=lin('8fa09c')[:3];l(pw.outputs[0],cm.inputs['Scale']);l(cm.outputs[0],mm.inputs[7]);l(mm.outputs[2],bg.inputs[0]);bg.inputs[1].default_value=.30
def luz(t,p,al,c,e,**k_):
    d=bpy.data.lights.new('l',t);d.color=lin(c)[:3];d.energy=e
    for a_,b_ in k_.items():setattr(d,a_,b_)
    o=bpy.data.objects.new('l',d);S.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(al)-Vector(p)).to_track_quat('-Z','Y').to_euler();return o
luz('SUN',(6,14,9),(0,0,0),'b9ccd0',2.6,angle=.10)
luz('AREA',(-3,-9,8),(0,1,0),'8fa6b4',230,size=9)
# luz de recorte: so no carro, no corpo e nas pistas
cl=bpy.data.collections.new('cl')
for o in CLA:cl.objects.link(o)
for p,al,e in(((-5.5,-6,3.4),(-3,1,.6),120),((1.0,-5.,2.6),(1.7,-.2,.1),75)):o=luz('AREA',p,al,'a9c0cc',e,size=3.2);o.light_linking.receiver_collection=cl
for s in(-1,1):luz('SPOT',(CX+.12,CY+s*.67,.655),(CX+8,CY+s*.67-1.5,-.35),'ffc27a'  ,1500,spot_size=.85,spot_blend=.7,shadow_soft_size=.06)
# ---------- camera do jogo
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);S.collection.objects.link(cam);S.camera=cam;cam.location=(0,-DC,EYE);cam.rotation_euler=(M.pi/2,0,0);cd.sensor_fit='HORIZONTAL';cd.sensor_width=36;cd.lens=36*F/W;cd.shift_y=-((H/2-(HOR+Y0))/W);cd.clip_end=400
S.render.engine='CYCLES';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.cycles.max_bounces=5;S.cycles.device='CPU';S.render.threads_mode='AUTO'
S.render.resolution_x=int(W*ESC);S.render.resolution_y=int(H*ESC);S.view_settings.view_transform='Standard';S.render.image_settings.file_format='OPEN_EXR';S.render.image_settings.color_depth='32';S.render.filepath=os.path.abspath(OUT);S.view_layers[0].use_pass_z=True
if hasattr(S.render,'use_persistent_data'):S.render.use_persistent_data=False
if 'ids' in A:   # cada plano com um numero
    def em(v):
        m=bpy.data.materials.new('i%d'%v);m.use_nodes=True;k=m.node_tree;e=k.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(v/20,)*3+(1,);k.links.new(e.outputs[0],k.nodes['Material Output'].inputs[0]);return m
    I=[em(v) for v in range(12)]
    def qual(o):
        n=o.name.split('.')[0]
        if o in CARR:return 4
        if o in A2-A0-CARR:return 5
        if o in B1-B0:return 6
        if o in B2-B1:return 7
        if o in DEC:return 8
        if n=='chao':return 1
        if n=='agua':return 2
        if n in('t','r') or (n=='loft' and o.data.materials and o.data.materials[0].name=='tronco'):return 3
        if n=='f' or (n=='loft' and o.data.materials[0].name=='ferro'):return 9
        if n in('pd','tufo'):return 10
        return 0
    for o in list(bpy.data.objects):
        if o.type=='MESH' and not o.hide_render:
            v=qual(o);o.data=o.data.copy();n=max(1,len(o.data.materials));o.data.materials.clear();[o.data.materials.append(I[v]) for _ in range(n)]
    S.cycles.use_denoising=False;S.cycles.max_bounces=0;S.cycles.pixel_filter_type='BOX';S.cycles.filter_width=.01;bg.inputs[1].default_value=0
t0=time.time();bpy.ops.render.render(write_still=True);print('render',round(time.time()-t0,1))
