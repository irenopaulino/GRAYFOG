"""todos os quadros do Fischer 3D para o jogo: cor ja iluminada (q/a_000.png) e relevo + partes (q/n_000.png)"""
import sys,os;AR=sys.argv[1:];sys.argv=['x']
from anim import *;import anim,pickle,json,ren,hum
from alta import pega,noite
MV_=json.load(open('../../gd/jogo/dados/corpos.json'))['MV'];RS=4;PE=62.72 # pontos do jogo por metro
QU=[]
for k in sorted(MV_,key=lambda k:MV_[k]['i']):
    for i in range(MV_[k]['n']):QU.append((k,i))
EX=[('emira',19),('etiro',19),('ebomba',19),('erec',4),('esaca',3)]
for k,n in EX:
    for i in range(n):QU.append((k,i))
BB=[.65]
def pose_(k,i):
    BB[0]=.65
    if k[0]=='e':
        from esc_pose import pose_esc
        if k=='emira':return pose_esc(46.8-5*i)
        if k=='etiro':return pose_esc(46.8-5*i+8,frente=2.5,sobe=-.5)
        if k=='ebomba':BB[0]=1.12;return pose_esc(46.8-5*i+3,frente=2.9,maoE=2.13)
        if k=='erec':return pose_esc(14,frente=2.6,sobe=-1.3,maoE=1.1,cinto=[0,.5,1,.5][i])
        if k=='esaca':return pose_esc([-40,-26,-9][i],frente=[2.4,2.6,2.85][i],sobe=[-1.45,-1.1,-.75][i])

    if k=='saca':return heroi('saca',i+1)
    if k=='dano':return heroi('hurt',i)
    if k=='morre':return heroi('die',i*16/21)
    if k=='andam': # so as pernas aparecem: passo guardado, tronco de quem mira
        p=dict(heroi('mira',12));w=pega('walk',round(i*56/24)%56)
        for z in w:
            if z.startswith(('upperleg','lowerleg','foot')) or z in('_chao','root'):p[z]=w[z]
        return p
    if k in('mira','tiro'):return heroi(k,i+3)
    if k=='atk':return estocada(float(np.interp(i,[0,2,3,5,6,7,9,17],[0,6,7.5,9.5,11,12,13.5,18])))
    if k=='rec':return heroi(k,i)
    return pega(k,i)
def lanterna(T,g,e,up,s): # lanterna de metal no lugar da faca: mesmo punho
    from faca import _mat
    m=_mat('lan',(.055,.058,.062),.6,.45);v=_mat('vidro',(.75,.74,.62),0,.3)
    def tubo(us,rs,mt,K=14):
        P=[g+e*u+(up*math.cos(2*math.pi*k/K)+s*math.sin(2*math.pi*k/K))*r for u,r in zip(us,rs) for k in range(K)];n=len(us);me=bpy.data.meshes.new('l');me.from_pydata(T(np.array(P)).tolist(),[],[(a*K+k,a*K+(k+1)%K,(a+1)*K+(k+1)%K,(a+1)*K+k) for a in range(n-1) for k in range(K)]+[tuple(range(K)),tuple(range((n-1)*K,n*K))]);ob=bpy.data.objects.new('l',me);bpy.context.collection.objects.link(ob);me.materials.append(mt)
    tubo((-.75,.62,.85,1.32),(.17,.17,.27,.27),m);tubo((1.32,1.36),(.24,.22),v)
    PT['lan']=T(np.array([g+e*1.36]))[0].tolist()
import faca;PT={};faca.faca=lanterna
import arma9;_p9=arma9.pistola9
def p9(T,g,f,u,s):
    if ESC[0]:
        import escopeta;PT['cano']=T(np.array([g+f*6.2+u*.8]))[0].tolist();PT['ferr']=T(np.array([g+f*.8+u*.75]))[0].tolist();escopeta.escopeta(T,g,f,u,s,BB[0]);return
    PT['cano']=T(np.array([g+f*1.6+u*.66]))[0].tolist();PT['ferr']=T(np.array([g+f*.6+u*.8]))[0].tolist();_p9(T,g,f,u,s)
arma9.pistola9=p9;ESC=[0]
_pes=ren.pessoa
def pes(o):
    r=_pes(o);PT['_m']=r
    if o.get('chao') is None:o['chao']=min(V_[np.unique(F_)][:,1].min() for t_,_,V_,F_,_ in r if t_ in('sapato','pele','roupa'))
    elif o.get('descalco'):o['chao']+=o['descalco']
    PT['_mn']=o['chao'];return r
ren.pessoa=pes
def tela(p): # metros -> ponto no quadro 186x156
    e=math.radians(4);return [round(93+p[0]*PE,1),round(147.8-(p[2]*math.cos(e)+p[1]*math.sin(e))*PE,1)]
def quadro(q,casa):
    k,i=QU[q];limpa();anim._quem[0]='heroi';o=dict(P_['heroi']);PT.clear();o['pose']=pose_(k,i);a=o['pose'].pop('_arma',None);c=o['pose'].pop('_chao',None);o.pop('arma',None);ESC[0]=k in('emira','etiro','ebomba','erec','esaca');aponta=ESC[0] or k in('mira','tiro','andam','saca','rec')
    if c is not None:o['chao']=c
    if aponta:
        if not casa:o['costas']=1;o['pistola']=0
    elif not casa and not(k=='morre' and i>3):o['arma']='punho'
    tr='male_casualsuit06' if casa else 'male_casualsuit05'
    if casa:o['pecas']=comum(10,'short04')+R1(tr);o['liso']=0;V=molde(o['corpo']);Z=peca(D+'clothes/shoes03/shoes03.mhclo',V)[0];b4=base()[2];o['descalco']=V[np.unique(b4)][:,1].min()-Z[:,1].min();o['chao']=c
    por(o,0,0,66)
    V=molde(o['corpo']);jy=lambda b_:V[rig()[2][rig()[1][b_]['head']]].mean(0)[1];quad,joe=jy('upperleg01.L'),jy('lowerleg01.L')
    P0,_,_,_,_,_=peca(D+'clothes/%s/%s.mhclo'%(tr,tr)+'',V)
    cp=pedacos(len(P0),PT['_m'][[t[0] for t in PT['_m']].index('roupa')][3]);cal=np.zeros(len(P0),bool)
    for z in np.unique(cp):
        w=cp==z
        if P0[w,1].min()<joe-.5:cal|=w
    objs={ob.name.split('.')[0]:ob for ob in bpy.context.scene.objects if ob.type=='MESH'};ro=[ob for n_,ob in objs.items() if 'casualsuit' in n_][0];sa=([ob for n_,ob in objs.items() if 'shoes' in n_]+[None])[0]
    at=ro.data.attributes.new('cal','FLOAT','POINT');at.data.foreach_set('value',cal.astype(np.float32));ab=ro.data.attributes.new('baixo','FLOAT','POINT');ab.data.foreach_set('value',np.clip((joe+.15-P0[:,1])/.06,0,1).astype(np.float32))
    if casa:
        # roupa de casa: camiseta branca, jeans, descalco
        mt=ro.data.materials[0];n=mt.node_tree.nodes;l=mt.node_tree.links;bs=n['Principled BSDF'].inputs['Base Color'];de=bs.links[0].from_socket
        A=n.new('ShaderNodeAttribute');A.attribute_name='cal';B=n.new('ShaderNodeRGBToBW');l.new(de,B.inputs[0])
        def faixa(v0,v1,k0,k1):
            C=n.new('ShaderNodeMapRange');C.inputs[1].default_value=v0;C.inputs[2].default_value=v1;C.inputs[3].default_value=k0;C.inputs[4].default_value=k1;l.new(B.outputs[0],C.inputs[0]);return C.outputs[0]
        def pinta(c,f):
            M=n.new('ShaderNodeVectorMath');M.operation='SCALE';M.inputs[0].default_value=c;l.new(f,M.inputs['Scale']);return M.outputs[0]
        x=n.new('ShaderNodeMix');x.data_type='RGBA';l.new(A.outputs['Fac'],x.inputs[0]);l.new(pinta((.56,.55,.51),faixa(.45,.9,.8,1.05)),x.inputs[6]);l.new(de,x.inputs[7]);l.new(x.outputs[2],bs) # camiseta lisa, sem o emblema; calca jeans original
    noite();cam(186,156,0,(147.8-78)/PE/math.cos(math.radians(4)),186/PE,RS,20,elev=4);s=bpy.context.scene;s.render.threads_mode='FIXED';s.render.threads=1;s.render.use_persistent_data=True;f='b' if casa else 'a'
    s.render.image_settings.compression=15;rende(f'q/{f}_{q:03d}.png')
    # relevo e partes: material que mostra a normal vista da camera
    s.cycles.samples=1;s.cycles.pixel_filter_type='BOX';s.view_settings.view_transform='Raw'
    for ob in list(s.objects):
        if ob.type!='MESH':continue
        m=bpy.data.materials.new('n');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;n.clear();G=n.new('ShaderNodeNewGeometry');T=n.new('ShaderNodeVectorTransform');T.vector_type='NORMAL';T.convert_from='WORLD';T.convert_to='CAMERA';l.new(G.outputs['Normal'],T.inputs[0]);S_=n.new('ShaderNodeSeparateXYZ');l.new(T.outputs[0],S_.inputs[0]);C=n.new('ShaderNodeCombineColor')
        for z in(0,1):
            h=n.new('ShaderNodeMath');h.operation='MULTIPLY_ADD';h.inputs[1].default_value=.47;h.inputs[2].default_value=.5;l.new(S_.outputs[z],h.inputs[0]);l.new(h.outputs[0],C.inputs[z])
        E=n.new('ShaderNodeEmission');O_=n.new('ShaderNodeOutputMaterial');l.new(C.outputs[0],E.inputs[0]);l.new(E.outputs[0],O_.inputs[0])
        if ob is ro:A=n.new('ShaderNodeAttribute');A.attribute_name='cal';l.new(A.outputs['Fac'],C.inputs[2])
        else:C.inputs[2].default_value=1. if ob is sa else 0.
        ob.data.materials.clear();ob.data.materials.append(m)
    for ob in [z for z in s.objects if z.type=='LIGHT']:ob.hide_render=True
    rende(f'q/{"m" if casa else "n"}_{q:03d}.png')
    _M=mats(V,o['pose']);_h=(_M[rig()[0].index('spine05')]@np.r_[V[rig()[2][rig()[1]['spine05']['head']]].mean(0),1])[:3];_mn=PT['_mn'];_e=(_M[rig()[0].index('eye.R')]@np.r_[V[rig()[2][rig()[1]['eye.R']['tail']]].mean(0),1])[:3];_a=math.radians(66);PT['olho']=[_e[0]*.1*math.cos(_a)+_e[2]*.1*math.sin(_a),0,(_e[1]-_mn)*.1];PT['quadril']=[0,0,(_h[1]-_mn)*.1]
    if not casa:json.dump({z:tela(v) for z,v in PT.items() if z[0]!='_'},open(f'q/p_{q:03d}.json','w'))
if __name__=='__main__':
    if AR[0]=='l':L=[(int(x),y=='b') for x,y in (z.split(':') for z in AR[1].split(','))]
    else:L=[(q,False) for q in range(418,482)];L=L[int(AR[0])::int(AR[1])]
    for q,c in L:
        if not os.path.exists(f'q/{"m" if c else "n"}_{q:03d}.png') or AR[0]=='l':quadro(q,c);print(q,flush=True)
