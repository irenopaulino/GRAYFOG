"""casa.py COMODO SPP base|ceu|lamp : os outros comodos, com os ajudantes e a casca da sala"""
import sys
_s=open('cena5.py').read();exec(_s[:_s.index('# ------------------------------------------------ sala')])
LUZ=sys.argv[3];Q=NOME;w=bpy.data.worlds.new('w');s.world=w
m1,m2,m3,m4=L_('6e452a'),L_('4e301f'),L_('5d3c28'),L_('33201a');FER=L_('2c2f33')
def fofo(x,d,z,w,dp,h,m,r=.09):
    o=B(x,d,z,w,dp,h,m);k=o.modifiers.new('b','BEVEL');k.width=min(r,w*.45,dp*.45,h*.45);k.segments=4
    for p in o.data.polygons:p.use_smooth=True
    return o
# vaos na parede do fundo: (x0,x1,z0,z1)
JX=dict(quarto=5.15,cozinha=2.75,escritorio=1.25).get(Q);VA=[]
if JX:VA.append((JX,JX+1.30,1.0,2.2))
PF=dict(corredor=[(2.0,2.95),(6.35,7.30)]).get(Q,[])
for a,b in PF:VA.append((a,b,0,2.12))
PE_,PD=dict(corredor=(1,1),quarto=(1,0),cozinha=(1,0),porao=(0,0),escritorio=(1,0))[Q]
g('parede');z=0
if Q=='porao':
    k=0
    while z<H:
        c=[0]+[.35*(k%2)+.72*i+rd.uniform(-.09,.09) for i in range(1,13)]+[W]
        for a,b in zip(c,c[1:]):B((a+b)/2,-.03,z,b-a-.012,.06,.288,L_(rd.choice(('6a7173','747a78','7d8486','5f6668'))))
        z+=.30;k+=1
else:
    while z<H:
        c=[0]+sorted(rd.uniform(.8,W-.8) for _ in range(2))+[W]
        for a,b in zip(c,c[1:]):
            sg=[(a,b)]
            for v in VA:
                if v[2]-.1<z+.15<v[3]+.05:sg=[q for p in sg for q in((p[0],min(p[1],v[0])),(max(p[0],v[1]),p[1])) if q[1]-q[0]>.04]
            for p,q in sg:B((p+q)/2,-.03+rd.uniform(-.008,.008),z,q-p-.008,.06,.288,L_('6b5443'))
        z+=.30
g('fora');B(W/2,-.45,0,W,.02,H,L_('0a0a0c'))
g('chao');d=0
while d<DP+.3:
    if Q=='porao':c=[-.1]+[1.55*i+.7*(round(d/.38)//2%2) for i in range(1,6)]+[W+.1]
    else:c=[-.1]+sorted(rd.uniform(.5,W-.5) for _ in range(5))+[W+.1]
    for a,b in zip(c,c[1:]):B((a+b)/2,d+.19,-.05,b-a-.006,.372,.05+rd.uniform(-.003,.003),L_('7a5a40'))
    d+=.38
g('lado')
for x,ab in((-.05,PE_),(W+.05,PD)):
    ds=[-.1,.65,1.42,2.10,2.78,3.5,DP+.3]
    for a,b in zip(ds,ds[1:]):z=2.12 if ab and 1.4<a<2.7 else 0;B(x,(a+b)/2,z,.08,b-a,5.4-z,L_('5c4a3c'))
def portal(x):
    g('porta');B(x,1.42,0,.16,.12,2.2,m1);B(x,2.78,0,.16,.12,2.2,m1);B(x,2.1,2.12,.16,1.5,.14,m1);g('fora');B(x+(.08 if x>1 else -.08),2.1,0,.02,1.3,2.15,L_('0a0a0c'))
if PE_:portal(-.02)
if PD:portal(W+.02)
for i,(a,b) in enumerate(PF):
    g('caixilho');B(a-.06,.05,0,.13,.14,2.2,m1);B(b+.06,.05,0,.13,.14,2.2,m1);B((a+b)/2,.05,2.12,b-a+.34,.16,.15,m1)
    if i==1:   # escritorio: porta fechada de quatro almofadas
        g('folha');B((a+b)/2,-.02,0,b-a-.02,.05,2.11,m3)
        for x in(a+.26,b-.26):B(x,.02,.16,.30,.03,.78,m2);B(x,.02,1.10,.30,.03,.84,m2)
    else:      # quarto: porta aberta para dentro
        g('folha');B(a+.05,-.25,0,.05,.46,2.11,m3)
if JX:
    a,b,c,e=JX,JX+1.3,1.0,2.2;mx=(a+b)/2;g('janela');malha([(a,.07,c),(b,.07,c),(b,.07,e),(a,.07,e)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],L_('8a9295'));g('caixilho')
    for x in(a-.05,b+.05):B(x,.02,c-.05,.11,.12,e-c+.12,m1)
    B(mx,.02,e,b-a+.3,.13,.12,m1);B(mx,.09,c-.1,b-a+.36,.24,.07,m1);B(mx,0,c,.05,.05,e-c,m1);B(mx,0,(c+e)/2+.1,b-a,.05,.045,m1)
    if Q!='cozinha':
        g('cortina')
        for s_ in(-1,1):
            x0=mx+s_*((b-a)/2+.13)
            for i in range(5):cil(x0+(i-2)*.092,.13+.02*(i%2),c-.42+.03*(i%2),.062,e-c+.60,L_(('5c7068','43554f')[i%2]),r2=.05,n=12)
            B(x0,.20,c+.16,.50,.05,.07,L_('8a6a3c'))
        g('varao');cil(mx-1.02,.13,e+.19,.018,2.04,FER,rot=(0,90,0))
def movel(x,w,h,dp,n='movel',tampo=.05):g(n);B(x,dp/2+.02,0,w,dp,h-tampo,m2);B(x,dp/2+.02,h-tampo,w+.08,dp+.06,tampo,m1)
def gavetas(x,w,z0,z1,n,dp,co=1,nm='movel'):
    g(nm)
    for j in range(co):
        for i in range(n):h=(z1-z0)/n;B(x-w/2+w*(j+.5)/co,dp+.03,z0+h*i+.015,w/co-.04,.03,h-.03,m3)
if Q=='corredor':
    movel(4.65,1.15,.80,.38,'movel');gavetas(4.65,1.05,.42,.72,1,.38,2);g('movel')
    g('tapete');B(4.65,2.15,0,6.6,.95,.02,L_('4a2028'))
    g('cabide');B(8.35,.03,1.62,.95,.05,.12,m1)
    for x in(8.05,8.35,8.65):cil(x,.05,1.66,.022,.11,L_('8a6a3c'),rot=(65,0,0))
    g('caixa');B(.75,.35,0,.62,.45,.42,L_('6d5436'));B(.80,.33,.42,.50,.38,.30,L_('7a6242'))
if Q=='quarto':
    X=2.15;g('cama')
    B(X-1.10,.55,0,.10,1.02,1.15,m2);B(X-1.10,.55,1.12,.14,1.06,.07,m1);B(X+1.08,.55,0,.09,1.02,.62,m2);B(X+1.08,.55,.60,.12,1.06,.06,m1);B(X,1.02,.18,2.1,.06,.16,m3)
    g('colcha');fofo(X,.55,.32,2.06,.98,.24,L_('b8b09a'),.07);fofo(X+.28,.57,.36,1.50,1.03,.24,L_('4a5a58'),.06);g('lencol');fofo(X-.74,.52,.52,.44,.78,.17,L_('d0c8b4'),.08);B(X-.36,.57,.58,.20,1.0,.035,L_('d0c8b4'))
    movel(3.85,.56,.62,.44);gavetas(3.85,.48,.10,.55,2,.44)
    g('roupeiro');B(7.75,.32,0,1.42,.60,1.98,m2);B(7.75,.33,1.98,1.56,.68,.09,m1);B(7.75,.33,0,1.50,.64,.12,m1)
    for q in(-1,1):B(7.75+q*.35,.63,.20,.62,.03,1.68,m3);B(7.75+q*.35,.65,.32,.40,.03,.62,m2);B(7.75+q*.35,.65,1.08,.40,.03,.66,m2)
    g('tapete');B(4.7,2.3,0,3.0,1.15,.02,L_('4a2028'))
if Q=='cozinha':
    g('movel');B(3.35,.32,0,3.3,.58,.80,m2);g('tampo');B(3.35,.33,.80,3.4,.66,.07,L_('8f9594'));g('movel')
    for i in range(6):B(1.98+i*.55,.63,.14,.48,.03,.60,m3)
    g('pia');B(3.40,.34,.872,.86,.46,.012,L_('5a6266'))
    g('fogao');B(5.55,.34,0,.86,.62,.84,L_('b9b8aa'));B(5.55,.66,.16,.64,.03,.44,L_('3a3f42'));B(5.55,.06,.84,.86,.06,.26,L_('b9b8aa'));g('ferro');B(5.55,.35,.84,.80,.52,.03,L_('24272b'))
    g('gelad');B(6.85,.36,0,.84,.68,1.12,L_('c2c0b0'));B(6.85,.36,1.14,.84,.68,.50,L_('c2c0b0'));g('ferro');B(6.52,.73,.70,.04,.04,.30,L_('5a6266'));B(6.52,.73,1.22,.04,.04,.24,L_('5a6266'))
    g('alto');
    for x0,x1 in((1.05,2.45),(4.55,6.15)):
        B((x0+x1)/2,.17,1.52,x1-x0,.32,.66,m2);B((x0+x1)/2,.18,2.18,x1-x0+.08,.38,.06,m1);n=2
        for i in range(n):w_=(x1-x0)/n;B(x0+w_*(i+.5),.345,1.57,w_-.06,.03,.56,m3)
    g('movel');B(8.35,.28,0,1.0,.50,1.36,m2);B(8.35,.29,1.36,1.10,.56,.06,m1)
    for i in range(2):B(8.35+(i-.5)*.48,.54,.10,.42,.03,.56,m3);B(8.35+(i-.5)*.48,.54,.76,.42,.03,.52,m3)
    g('alcapao')
    for i in range(5):B(4.1+(i-2)*.24,2.45,0,.225,.95,.022,m3)
    for q in(-1,1):B(4.1,2.45+q*.32,.022,1.16,.09,.015,m1)
if Q=='porao':
    g('escada')
    for q in(-1,1):B(1.35+q*.24,.55,0,.08,.10,3.3,m1)
    for i in range(10):B(1.35,.55,.20+i*.31,.44,.07,.06,m3)
    g('movel');B(3.75,.42,.80,2.1,.78,.09,m1);B(3.75,.42,.22,1.9,.62,.05,m2)
    for q in(-1,1):B(3.75+q*.96,.74,0,.12,.12,.80,m2);B(3.75+q*.96,.12,0,.12,.12,.80,m2)
    B(3.75,.05,1.15,2.0,.05,.75,m3)
    g('caixaluz');B(5.72,.07,1.12,.52,.16,.72,L_('5f6a5c'));g('ferro');B(5.60,.06,1.84,.06,.08,1.4,L_('2c2f33'))
    g('estante');EX=7.15
    for q in(-1,1):B(EX+q*.78,.25,0,.08,.44,1.95,m2)
    for z_ in(.10,.58,1.06,1.54):B(EX,.25,z_,1.56,.42,.06,m1)
    B(EX,.04,0,1.56,.03,1.95,L_('1a1410'))
    g('caixa');B(8.62,.45,0,.80,.66,.55,L_('6d5436'));B(8.58,.42,.55,.62,.52,.42,L_('7a6242'))
    g('caldeira');B(.42,.34,0,.50,.52,.92,L_('4a3a32'))
if Q=='escritorio':
    X=4.75;g('mesa');B(X,.55,.74,2.3,.96,.07,m1);B(X-.80,.55,0,.58,.84,.74,m2);B(X+.80,.55,0,.58,.84,.74,m2);B(X,.20,.10,1.1,.05,.60,m4)
    for q in(-1,1):
        for i in range(3):B(X+q*.80,.98,.05+i*.225,.50,.03,.20,m3)
    g('mural');B(X,.02,1.18,2.35,.06,1.02,m1);B(X,.055,1.24,2.23,.03,.90,L_('8f7048'))
    g('arquivo')
    B(6.95,.34,0,.62,.62,1.34,L_('5f6a5c'))
    for i in range(4):B(6.95,.66,.05+i*.32,.54,.03,.28,L_('6b776a'))
    g('estante');EX=8.25;ma,mb=m2,m3
    for q in(-1,1):B(EX+q*.60,.22,0,.08,.40,1.86,ma)
    B(EX,.05,0,1.2,.04,1.86,L_('211612'));B(EX,.22,1.84,1.34,.46,.08,mb);AT=[.06,.42,.78,1.14,1.49]
    for z_ in AT:B(EX,.22,z_-.06,1.14,.38,.065,mb)
    g('livros');CO_=['7a2f28','8a5a2c','3f5a55','37465c','a58a58','5a3b2c','6b2438'];ant=''
    for q,z_ in enumerate(AT):
        x=EX-.54;fim=EX+.54;furo=[(.1,.3),(.62,.86),(0,0),(.40,.62),(.75,1.)][q]
        while x<fim-.06:
            u=(x-(EX-.54))/1.08
            if furo[0]<=u<furo[1]:x+=.04;continue
            w_=rd.choice((.066,.066,.098));h_=rd.choice((.20,.235,.27));k=rd.choice([c for c in CO_ if c!=ant]);ant=k
            if x+w_>fim:break
            B(x+w_/2,.27,z_,w_-.002,.22,h_,L_(k));x+=w_
    g('tapete');B(4.6,2.3,0,3.7,1.25,.02,L_('4a2028'))
# ---------------------------------------------------------------- camera e luz (a mesma da sala)
INV={v:k for k,v in GR.items()};bpy.context.view_layer.update();K_=.043;dep=bpy.context.evaluated_depsgraph_get();obs=[o for o in s.objects if o.type=='MESH']
for o in obs:
    if o.modifiers:o.data=bpy.data.meshes.new_from_object(o.evaluated_get(dep));o.modifiers.clear()
    me=o.data;n=len(me.vertices);v=np.empty(n*3,np.float32);me.vertices.foreach_get('co',v);v=v.reshape(-1,3);M=np.array(o.matrix_world);v=v@M[:3,:3].T+M[:3,3];d=-v[:,1];v[:,0]=W/2+(v[:,0]-W/2)*(1+K_*(d-2.1));me.vertices.foreach_set('co',v.astype(np.float32).ravel());o.parent=None;o.matrix_world=Matrix();me.update()
W_,H_=470,212;x0,yt=235-42*W/2,246-133;c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=W_/42;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);s.camera=o
e_=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e_);n_=math.hypot(1,23/42);v_=Vector((0,-1/n_,23/42/n_));p_=Vector(((W_/2-x0)/42,0,(yt-H_/2)/42))+v_*30
o.parent=e_;o.location=(0,0,0);o.rotation_euler=(0,0,0);o.matrix_parent_inverse=Matrix(((1,0,v_.x,p_.x),(0,0,v_.y,p_.y),(0,1,v_.z,p_.z),(0,0,0,1)))
def esconde(o):o.visible_shadow=False;o.visible_diffuse=False;o.visible_glossy=False;o.visible_transmission=False
for o_ in obs:
    if INV[o_['g']] in('janela','fora'):esconde(o_)
gx=lambda x,d:W/2+(x-W/2)*(1+K_*(d-2.1))
for nome,co,(a,b,c_) in(('teto',(.16,.12,.09),((-.3,W+.3),(-.2,4.7),(3.2,3.25))),('frente',(.14,.11,.09),((-.3,W+.3),(4.6,4.7),(-.1,3.25)))):
    V=[(x,-d,z) for x in a for d in b for z in c_];me=bpy.data.meshes.new(nome);me.from_pydata(V,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);me.materials.append(liso(nome,co));q=bpy.data.objects.new(nome,me);bpy.context.collection.objects.link(q);q.visible_camera=False
def ponto(x,d,z,e,c,r):luz_p((gx(x,d),-d,z),e,c,r)
def area(p,al,w,h,e,c=(.80,.93,1.)):luz_a((gx(p[0],p[1]),-p[1],p[2]),(gx(al[0],al[1]),-al[1],al[2]),w,h,e,c);bpy.data.objects[-1];[setattr(o,'visible_camera',False) for o in bpy.data.objects if o.type=='LIGHT']
if LUZ=='ceu':
    if JX:area((JX+.65,.10,1.6),(JX+.65,3,1.3),1.24,1.14,60)
    elif Q=='corredor':area((.06,2.1,1.1),(3.2,2.1,.4),1.2,2.0,46);area((W-.06,2.1,1.1),(7,2.1,.4),1.2,2.0,14)
    else:area((1.35,.95,3.15),(1.6,1.5,0),.75,.75,46)
if LUZ=='lamp':
    x,d,z={'corredor':(4.65,.5,1.3),'quarto':(3.85,.35,1.05),'cozinha':(4.4,1.4,2.55),'porao':(4.75,1.3,2.35),'escritorio':(5.55,.62,1.12)}[Q];ponto(x,d,z,40,(1,.58,.22),.035)
RX=6 if LUZ=='base' else 3;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=1 if LUZ=='base' else SPP;s.cycles.use_denoising=False;s.cycles.max_bounces=0 if LUZ=='base' else 6;s.cycles.diffuse_bounces=0 if LUZ=='base' else 4;s.cycles.sample_clamp_indirect=3;s.cycles.pixel_filter_type='BOX';s.render.film_transparent=True;s.render.resolution_x=W_*RX;s.render.resolution_y=H_*RX;vl=s.view_layers[0]
for p in('diffuse_direct','diffuse_indirect','diffuse_color','object_index'):setattr(vl,'use_pass_'+p,True)
ids=[]
for i,o in enumerate(obs):o.pass_index=i+1;ids.append(INV[o['g']])
if hasattr(s.render.image_settings,'media_type'):s.render.image_settings.media_type='MULTI_LAYER_IMAGE'
s.render.image_settings.file_format='OPEN_EXR_MULTILAYER';s.render.image_settings.color_depth='32';s.render.filepath=os.path.abspath(f'r/c_{Q}_{LUZ}.exr');bpy.ops.render.render(write_still=True);json.dump(ids,open(f'r/c_{Q}.json','w'))
