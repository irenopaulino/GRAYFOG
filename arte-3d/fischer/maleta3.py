"""maleta de armas em alta: tudo modelado, unidade dm"""
import sys;IT=sys.argv[1];sys.argv=['x']
import bpy,math,numpy as np,bmesh,mathutils
from ren import limpa,mundo,rende
from faca import _mat
limpa()
def no(m,t):return m.node_tree.nodes.new('ShaderNode'+t)
def veio(n,a,b,esc=(1,9,9),rug=.38,quad=None):
    m=_mat(n,a,0,rug);l=m.node_tree.links;P=m.node_tree.nodes['Principled BSDF'];tc=no(m,'TexCoord');mp=no(m,'Mapping');mp.inputs['Scale'].default_value=esc;x=no(m,'TexNoise');x.inputs['Scale'].default_value=9;x.inputs['Detail'].default_value=5;x.inputs['Distortion'].default_value=1.1;r=no(m,'ValToRGB');r.color_ramp.elements[0].position=.36;r.color_ramp.elements[1].position=.64;r.color_ramp.elements[0].color=(*a,1);r.color_ramp.elements[1].color=(*b,1);l.new(tc.outputs['Object'],mp.inputs[0]);l.new(mp.outputs[0],x.inputs[0]);l.new(x.outputs['Fac'],r.inputs[0]);l.new(r.outputs[0],P.inputs['Base Color'])
    if quad:xadrez(m,quad)
    return m
def xadrez(m,k):
    l=m.node_tree.links;P=m.node_tree.nodes['Principled BSDF'];tc=no(m,'TexCoord');s=[]
    for g in(.6,-.6):
        mp=no(m,'Mapping');mp.inputs['Rotation'].default_value=(0,0,g);w=no(m,'TexWave');w.inputs['Scale'].default_value=k;l.new(tc.outputs['Object'],mp.inputs[0]);l.new(mp.outputs[0],w.inputs[0]);s.append(w)
    a=no(m,'Math');a.operation='MULTIPLY';l.new(s[0].outputs['Fac'],a.inputs[0]);l.new(s[1].outputs['Fac'],a.inputs[1]);b=no(m,'Bump');b.inputs['Strength'].default_value=1;b.inputs['Distance'].default_value=.006;l.new(a.outputs[0],b.inputs['Height']);l.new(b.outputs[0],P.inputs['Normal'])
aco=_mat('aco',(.14,.15,.17),.8,.48);aesc=_mat('aesc',(.075,.08,.09),.8,.36);cla=_mat('cla',(.50,.51,.53),.95,.22);pre=_mat('pre',(.022,.022,.025),0,.55);bur=_mat('bur',(.012,.012,.012),0,.9);lat=_mat('lat',(.66,.44,.14),.95,.24);cobre=_mat('cobre',(.62,.27,.13),.95,.28)
mad=veio('mad',(.115,.036,.012),(.36,.15,.052));madq=veio('madq',(.13,.045,.016),(.30,.12,.042),quad=15);punho=_mat('punho',(.030,.029,.028),0,.5);cabo=_mat('cabo',(.010,.010,.011),.1,.45)
couro=_mat('couro',(.10,.047,.024),0,.45,.35);vel=_mat('vel',(.13,.016,.020),0,.95,.35);fundo=_mat('fundo',(.075,.010,.013),0,.95,.35)
class K:
    def __init__(s,x,y,z,e):s.o=(x,y,z);s.e=e
    def T(s,P):P=np.asarray(P,float);return (P*s.e+s.o)*.1
    def fim(s,V,F,m,bis=0,liso=True):
        me=bpy.data.meshes.new('e');me.from_pydata(s.T(V).tolist(),[],F);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();ob=bpy.data.objects.new('e',me);bpy.context.collection.objects.link(ob)
        if m:me.materials.append(m)
        me.polygons.foreach_set('use_smooth',[liso]*len(me.polygons))
        if bis:q=ob.modifiers.new('b','BEVEL');q.width=bis*.1*s.e;q.segments=3;q.limit_method='ANGLE';q.angle_limit=math.radians(35)
        ob.modifiers.new('n','WEIGHTED_NORMAL');return ob
    def placa(s,P,z0,z1,m,bis=.03):
        n=len(P);return s.fim([(a,b,z0) for a,b in P]+[(a,b,z1) for a,b in P],[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m,bis)
    def tubo(s,a,r,b,m,z=0,N=28,vert=False,zr=1.):
        n=len(a);b=b if hasattr(b,'__len__') else [b]*n;V=[]
        for p,q,c in zip(a,r,b):
            for k in range(N):
                t=2*math.pi*k/N;V.append((c+q*math.cos(t),p,z+q*zr*math.sin(t)) if vert else (p,c+q*math.cos(t),z+q*zr*math.sin(t)))
        ob=s.fim(V,[(i*N+k,i*N+(k+1)%N,(i+1)*N+(k+1)%N,(i+1)*N+k) for i in range(n-1) for k in range(N)]+[tuple(range(N)),tuple(range((n-1)*N,n*N))],m);ob.modifiers.remove(ob.modifiers['n']);q=ob.modifiers.new('e','EDGE_SPLIT');q.split_angle=.6;return ob
    def disco(s,x,y,z,r,m,h=.03,fenda=0):
        V=[(x+r*math.cos(2*math.pi*k/18),y+r*math.sin(2*math.pi*k/18),w) for w in(z-.1,z+h) for k in range(18)];s.fim(V,[tuple(range(18)),tuple(range(18,36))]+[(k,(k+1)%18,18+(k+1)%18,18+k) for k in range(18)],m,.012)
        if fenda:c,d=math.cos(fenda)*r*.8,math.sin(fenda)*r*.8;e=.2;s.placa([(x-c-d*e,y-d+c*e),(x+c-d*e,y+d+c*e),(x+c+d*e,y+d-c*e),(x-c+d*e,y-d-c*e)],z,z+h+.004,bur,0)
    def loft(s,S,m,N=32,ex=2.6):
        V=[];n=len(S)
        for a,y0,y1,w in S:
            for k in range(N):t=2*math.pi*k/N;c,d=math.cos(t),math.sin(t);V.append((a,(y0+y1)/2+(y1-y0)/2*np.sign(c)*abs(c)**(2/ex),w*np.sign(d)*abs(d)**(2/ex)))
        return s.fim(V,[(i*N+k,i*N+(k+1)%N,(i+1)*N+(k+1)%N,(i+1)*N+k) for i in range(n-1) for k in range(N)]+[tuple(range(N)),tuple(range((n-1)*N,n*N))],m)
def escopeta(x,y,z,e):
    g=K(x,y,z,e);p,t=g.placa,g.tubo
    A=np.linspace(-3.30,-.95,26);cima=np.interp(A,[-3.3,-1.35,-1.05,-.95],[.50,.60,.66,.70]);bai=np.interp(A,[-3.3,-3.1,-2.2,-1.5,-1.15,-.95],[-.80,-.76,-.36,-.10,-.02,.0])
    g.loft([(a,b,c,.17+.05*math.sin(math.pi*min(1,(a+3.3)/1.6))) for a,b,c in zip(A,bai,cima)],mad)
    p([(-1.05,.02),(-.62,.02),(-.40,.02),(-.12,.34),(-.42,.72),(-1.05,.68)],-.17,.17,mad,.07);p([(-1.15,.08),(-.62,.07),(-.42,.09),(-.24,.34),(-.52,.58),(-1.05,.55)],-.1,.172,mad,.03)
    p([(-3.29,.50),(-3.34,.50),(-3.36,-.80),(-3.31,-.80)],-.19,.19,_mat('marf',(.55,.50,.38),0,.5),.01);p([(-3.345,.505),(-3.56,.50),(-3.62,-.2),(-3.56,-.84),(-3.37,-.81)],-.19,.19,bur,.05)
    for i in range(4):p([(-3.40-i*.045,.46),(-3.42-i*.045,.46),(-3.44-i*.045,-.78),(-3.42-i*.045,-.78)],.17,.198,pre,0)
    p([(-.55,.34),(1.72,.32),(1.84,.40),(1.84,.90),(1.70,.98),(-.20,.98),(-.46,.86),(-.58,.70)],-.20,.20,aco,.07)
    p([(.30,.58),(1.22,.58),(1.22,.86),(.30,.86)],.1,.207,bur,.01);p([(.36,.62),(.98,.62),(.98,.82),(.36,.82)],.1,.218,cla,.035);p([(1.0,.66),(1.18,.66),(1.18,.78),(1.0,.78)],.1,.214,lat,.02)
    for a,b,c,d in((-.42,.40,1.70,.42),):   # filete gravado
        for q in([(a,b),(c,b),(c,b+.012),(a,b+.012)],[(a+.1,.925),(c,.925),(c,.937),(a+.1,.937)],[(-.40,.42),(-.388,.42),(-.30,.92),(-.312,.92)]):p(q,.15,.204,pre,0)
    for q in((-.08,.60,.045,.7),(.12,.47,.035,2.),(1.50,.50,.04,.3)):g.disco(q[0],q[1],.19,q[2],cla,.025,q[3])
    t([1.78,1.95],[.17,.17],.80,aesc);t([1.95,6.2],[.128,.128],.80,aco);t([6.18,6.21],[.088,.088],.80,bur)
    p([(1.9,.95),(6.05,.95),(6.05,.995),(1.9,.995)],-.035,.035,aesc,.008)
    for i in range(20):p([(1.95+i*.205,.90),(2.0+i*.205,.90),(2.0+i*.205,.97),(1.95+i*.205,.97)],-.03,.03,aesc,0)
    p([(5.90,.93),(6.10,.93),(6.10,1.10),(5.97,1.10)],-.05,.06,lat,.005)
    t([1.8,5.05],[.135,.135],.49,aesc);t([5.05,5.09,5.24,5.30,5.36],[.16,.165,.165,.13,.07],.49,aco)
    for i in range(6):p([(5.08+i*.028,.34),(5.09+i*.028,.34),(5.09+i*.028,.64),(5.08+i*.028,.64)],.05,.166,bur,0)
    p([(4.78,.42),(4.98,.42),(4.98,.88),(4.78,.88)],-.15,.15,aco,.05);g.disco(4.88,.645,.14,.04,cla,.02,.9)
    a=[2.0,2.06,2.14,2.3,*np.linspace(2.36,3.42,30),3.5,3.62,3.68];r=[.16,.215,.24,.25]+[.248]*30+[.25,.23,.17];t(a,r,.48,mad,zr=1.0)
    G=[(-.10,.36),(-.08,.10),(.02,-.02),(.14,-.07),(.44,-.07),(.58,-.01),(.66,.12),(.70,.36)];H=[(.63,.36),(.595,.14),(.535,.05),(.42,.0),(.16,.0),(.06,.04),(-.01,.13),(-.03,.36)]
    for i in range(7):p([G[i],G[i+1],H[6-i],H[7-i]],-.055,.055,aesc,.008)
    p([(.22,.36),(.31,.36),(.265,.24),(.27,.15),(.32,.07),(.26,.07),(.20,.16),(.185,.26)],-.03,.03,cla,.012);t([.60,.69],[.045,.045],.31,lat)
def pistola(x,y,z,e):
    g=K(x,y,z,e);p,t=g.placa,g.tubo
    p([(-.40,.53),(1.50,.53),(1.545,.58),(1.545,.72),(1.49,.82),(-.36,.82),(-.42,.74)],-.135,.135,aco,.045);p([(-.40,.60),(1.53,.60),(1.53,.612),(-.40,.612)],.1,.138,bur,0)
    for i in range(9):p([(-.35+i*.046,.63),(-.33+i*.046,.63),(-.30+i*.046,.795),(-.32+i*.046,.795)],.1,.139,bur,0)
    for i in range(5):p([(1.12+i*.046,.63),(1.14+i*.046,.63),(1.17+i*.046,.795),(1.15+i*.046,.795)],.1,.139,bur,0)
    p([(.40,.69),(.80,.69),(.80,.83),(.40,.83)],.05,.1395,bur,0);p([(.42,.705),(.76,.705),(.76,.835),(.42,.835)],.05,.144,cla,.02);p([(.22,.70),(.39,.71),(.39,.75),(.22,.75)],.1,.148,aesc,.008)
    p([(-.46,.44),(-.36,.36),(.30,.33),(1.02,.35),(1.20,.40),(1.44,.42),(1.47,.53),(-.42,.53)],-.12,.125,aesc,.03);0
    for i in range(3):p([(1.08+i*.1,.425),(1.13+i*.1,.425),(1.13+i*.1,.455),(1.08+i*.1,.455)],.1,.129,bur,0)
    from scipy.interpolate import PchipInterpolator as PC
    def curva(P,n=40):   # curva lisa por pontos, por comprimento
        P=np.array(P,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];from scipy.interpolate import CubicSpline;u=np.linspace(0,d[-1],n);return list(zip(CubicSpline(d,P[:,0])(u).tolist(),CubicSpline(d,P[:,1])(u).tolist()))
    fr=curva([(.235,.36),(.155,.24),(.115,.10),(.078,-.05),(.032,-.20),(.006,-.31),(.035,-.40),(.105,-.475)])
    tr=curva([(-.535,-.475),(-.538,-.36),(-.522,-.22),(-.475,-.06),(-.410,.10),(-.362,.23),(-.385,.335),(-.47,.41),(-.575,.455)])
    p(fr[::-1]+[(.235,.45),(-.42,.53),(-.56,.51)][0:2]+[(-.555,.505)]+tr[::-1],-.14,.14,cabo,.035)
    pf=curva([(.135,.285),(.075,.17),(.040,.05),(.0,-.09),(-.045,-.23),(-.062,-.33),(-.035,-.40)],26);pt=curva([(-.475,-.40),(-.470,-.27),(-.440,-.13),(-.385,.02),(-.322,.15),(-.305,.26)],26)
    p(pf[::-1]+pt[::-1],.05,.168,punho,.03);g.disco(-.09,.215,.158,.030,cla,.02,.6);g.disco(-.36,-.33,.158,.030,cla,.02,2.1)
    p([(.10,-.468),(.128,-.492),(.125,-.525),(.09,-.545),(-.53,-.545),(-.553,-.52),(-.545,-.468)],-.145,.15,cabo,.02);g.disco(.185,.315,.11,.040,cla,.03)
    p([(.10,.44),(.44,.45),(.50,.50),(.44,.545),(.16,.52)],.1,.148,cla,.02);p([(.72,.41),(.90,.43),(.86,.50),(.74,.50)],.1,.14,cla,.02);p([(-.34,.46),(-.16,.48),(-.17,.53),(-.36,.52)],.1,.15,cla,.02)
    ge=curva([(.17,.37),(.185,.22),(.235,.11),(.34,.055),(.52,.05),(.64,.09),(.70,.19),(.725,.29),(.78,.37)],30);gi=curva([(.23,.37),(.24,.23),(.28,.145),(.36,.105),(.51,.10),(.60,.13),(.645,.21),(.67,.30),(.70,.37)],30)
    p(ge+gi[::-1],-.05,.05,aesc,.012)
    p([(.40,.36),(.48,.36),(.455,.25),(.46,.17),(.50,.12),(.44,.12),(.39,.18),(.375,.27)],-.03,.035,cla,.012)
    p([(-.40,.60),(-.47,.64),(-.55,.76),(-.57,.84),(-.51,.86),(-.46,.80),(-.38,.76)],-.04,.04,cla,.015)
    p([(-.36,.81),(-.22,.81),(-.24,.89),(-.35,.89)],-.10,.10,aesc,.01);p([(1.38,.81),(1.49,.81),(1.45,.885),(1.41,.885)],-.025,.025,cla,.005);t([1.48,1.58],[.066,.066],.665,cla);t([1.575,1.59],[.044,.044],.665,bur)
C=K(0,0,0,1)
def bloco(x0,x1,y0,y1,z0,z1,m,bis):return C.placa([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],z0,z1,m,bis)
def corta(ob,cub):cub.hide_render=True;q=ob.modifiers.new('r','BOOLEAN');q.object=cub;q.operation='DIFFERENCE'
P=28.;TAM={'caso':(304,164),'esc':(224,56),'pis':(84,56),'lan':(56,28),'bal':(56,28),'car':(56,28),'gbal':(200,136),'gcar':(200,136)};w,h=TAM[IT];L=bpy.data.materials
if IT=='caso':
    alu=_mat('alu',(.30,.31,.33),.55,.42);alu2=_mat('alu2',(.46,.47,.49),.7,.34)
    cs=bloco(-5.42,5.42,-2.92,2.92,-1.2,.16,alu,.22);corta(cs,bloco(-5.10,5.10,-2.60,2.60,-1.0,1,None,.05))
    b=bloco(-5.17,5.17,-2.67,2.67,-.2,.20,alu2,.03);corta(b,bloco(-5.08,5.08,-2.58,2.58,-1,1,None,0))
    bloco(-5.12,5.12,-2.62,2.62,-.9,-.5,_mat('forro',(.050,.053,.058),0,.95),0);linha=_mat('costura',(.125,.13,.14),0,.9)
    for i in range(11):bloco(-5+i-.02,-5+i+.02,-2.5,2.5,-.5,-.47,linha,0)
    for i in range(6):bloco(-5,5,-2.5+i-.02,-2.5+i+.02,-.5,-.47,linha,0)
    for x in(-3.4,3.4):bloco(x-.42,x+.42,-2.93,-2.72,0,.22,alu2,.04)
elif IT=='esc':e=212/P/9.83;escopeta(-1.32*e,-.12*e,0,e)
elif IT=='pis':e=79/P/2.19;pistola(-.50*e,-.172*e,0,e)
elif IT=='lan':
    g=K(0,0,0,.66);t=g.tubo;t([-1.36,-1.28,-1.22,.45,.72,.80,1.30,1.36],[.19,.27,.28,.28,.40,.42,.42,.38],0,pre);t([.84,.92],[.432,.432],0,cla);t([1.22,1.30],[.435,.435],0,cla)
    for i in range(15):t([-1.08+i*.085,-1.04+i*.085],[.281,.281],0,aesc)
    g.placa([(.16,-.08),(.40,-.08),(.40,.08),(.16,.08)],0,.34,_mat('bot',(.55,.05,.04),0,.4),.02)
else:
    G=IT[0]=='g';k='9' if IT.endswith('bal') else '12';W,H,D=(.95,.575,.75) if G else (.93,.42,.62);U=2.95 if G else 1.
    def face(arq,cantos):
        m=bpy.data.materials.new(arq);m.use_nodes=True;n=m.node_tree.nodes;t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath(f'an/r_{arq}_{k}.png'));b=n['Principled BSDF'];m.node_tree.links.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.62
        me=bpy.data.meshes.new('f');me.from_pydata([[v*.1*U for v in c] for c in cantos],[],[(0,1,2,3)]);uv=me.uv_layers.new();uv.data.foreach_set('uv',[0,0,1,0,1,1,0,1]);me.materials.append(m);o=bpy.data.objects.new('f',me);bpy.context.collection.objects.link(o)
    import os
    bx=K(0,0,0,U);bx.placa([(-W+.01,-H+.01),(W-.01,-H+.01),(W-.01,H-.01),(-W+.01,H-.01)],-D,-.004,_mat('pap',(.42,.33,.20),0,.8,.2),0)
    face('topo' if G else 'mini',[(-W,-H,0),(W,-H,0),(W,H,0),(-W,H,0)]);face('frente' if G else 'miniF',[(-W,-H,-D),(W,-H,-D),(W,-H,0),(-W,-H,0)])
    if G:
        face('lado',[(W,-H,-D),(W,H,-D),(W,H,0),(W,-H,0)])
        es=_mat('dobra',(.06,.05,.035),0,.9);bx.placa([(-W-.004,-H-.004),(W+.004,-H-.004),(W+.004,-H+.004),(-W-.004,-H+.004)],-.008,.004,es,0)
    R=mathutils.Matrix.Translation((-.004,.052,0) if G else (0,.016,0))@mathutils.Matrix.Rotation(math.radians(-36 if G else -33),4,'X')@mathutils.Matrix.Rotation(math.radians(-9 if G else 0),4,'Z')
    for o in list(bpy.data.objects):o.matrix_world=R@mathutils.Matrix.LocRotScale(o.location,o.rotation_euler,o.scale)
mundo((.62,.64,.68) if IT=='caso' else (.40,.52,.66),.6)
if IT=='caso':
    for pos,en,cor,t in(((-.42,.62,.75),15,(1,.96,.9) if IT=='caso' else (1,.84,.62),.3),((.75,-.1,.6),5,(.55,.75,1),.5)):
        l=bpy.data.lights.new('l','AREA');l.energy=en;l.color=cor;l.size=t;o=bpy.data.objects.new('l',l);o.location=pos;o.rotation_euler=(mathutils.Vector((.05,0,0))-o.location).to_track_quat('-Z','Y').to_euler();bpy.context.collection.objects.link(o)
else:
    for d,en,cor,a in(((0,.75,1),3.6,(1,.88,.70),.25),((-.5,-.5,.6),.8,(.55,.75,1),.4)):
        l=bpy.data.lights.new('l','SUN');l.energy=en;l.color=cor;l.angle=a;o=bpy.data.objects.new('l',l);o.rotation_euler=(-mathutils.Vector(d)).to_track_quat('-Z','Y').to_euler();bpy.context.collection.objects.link(o)
s=bpy.context.scene;c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=w/P*.1;o=bpy.data.objects.new('c',c);o.location=(0,0,3);bpy.context.collection.objects.link(o);s.camera=o;s.render.engine='CYCLES';s.cycles.samples=40;s.cycles.max_bounces=3;s.cycles.use_denoising=False;s.render.resolution_x=w*4;s.render.resolution_y=h*4;s.render.film_transparent=True;s.view_settings.view_transform='Standard';s.render.threads_mode='FIXED';s.render.threads=1
rende(f'an/m_{IT}.png')
