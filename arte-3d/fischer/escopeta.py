"""escopeta de bomba, medidas em dm. f=cano, u=cima, s=lado; origem na empunhadura"""
import bpy,math,numpy as np,bmesh
from faca import _mat
def escopeta(T,g,f,u,s,bomba=0.):
    X=lambda a,b,c:g+f*a+u*b+s*c
    aco,pre=_mat('aco2',(.075,.08,.09),.85,.32),_mat('preto2',(.02,.02,.022),.3,.5);mad=bpy.data.materials.new('mad');mad.use_nodes=True;n=mad.node_tree.nodes;l=mad.node_tree.links;w=n.new('ShaderNodeTexWave');w.inputs['Scale'].default_value=9;w.inputs['Distortion'].default_value=6;w.bands_direction='Z';r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(.16,.060,.022,1);r.color_ramp.elements[1].color=(.30,.125,.048,1);tc=n.new('ShaderNodeTexCoord');l.new(tc.outputs['Object'],w.inputs[0]);l.new(w.outputs[0],r.inputs[0]);b=n['Principled BSDF'];l.new(r.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.42
    def fim(V,F,m,bis=0):
        me=bpy.data.meshes.new('e');me.from_pydata(T(np.array(V)).tolist(),[],F);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();ob=bpy.data.objects.new('e',me);bpy.context.collection.objects.link(ob);me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
        if bis:q=ob.modifiers.new('b','BEVEL');q.width=bis*.1;q.segments=3;q.limit_method='ANGLE';q.angle_limit=math.radians(35)
        ob.modifiers.new('n','WEIGHTED_NORMAL')
    def tubo(a,r,b,m,K=20,ach=1.):
        n_=len(a);b=b if hasattr(b,'__len__') else [b]*n_;V=[X(p,c+q*math.cos(2*math.pi*k/K),q*ach*math.sin(2*math.pi*k/K)) for p,q,c in zip(a,r,b) for k in range(K)];fim(V,[(i*K+k,i*K+(k+1)%K,(i+1)*K+(k+1)%K,(i+1)*K+k) for i in range(n_-1) for k in range(K)]+[tuple(range(K)),tuple(range((n_-1)*K,n_*K))],m)
    def placa(P,w,m,bis=.03):
        n_=len(P);fim([X(a,b,-w) for a,b in P]+[X(a,b,w) for a,b in P],[tuple(range(n_-1,-1,-1)),tuple(range(n_,2*n_))]+[(i,(i+1)%n_,n_+(i+1)%n_,n_+i) for i in range(n_)],m,bis)
    placa([(-.55,.36),(1.75,.34),(1.85,.42),(1.85,.92),(1.7,.98),(-.25,.98),(-.6,.72)],.19,aco,.06)      # caixa
    placa([(.35,.60),(1.15,.60),(1.15,.84),(.35,.84)],.196,pre,.01)                                       # janela
    tubo([1.8,6.2],[.125,.125],.80,aco);tubo([6.19,6.21],[.085,.085],.80,pre)                             # cano
    tubo([1.8,5.1,5.12,5.3],[.13,.13,.15,.12],.50,aco)                                                    # tubo dos cartuchos
    p=3.0-bomba;tubo([p-.02,p+.06,*np.linspace(p+.14,p+1.4,12),p+1.5],[.17,.22,*[.225]*12,.16],.50,mad)
    placa([(5.95,.90),(6.12,.90),(6.10,1.0),(6.0,1.0)],.02,aco,.005)   # massa de mira
    placa([(-.55,.74),(-.62,.34),(-.60,.10),(-.40,.06),(-.15,.36),(.0,.40),(-.3,.62)],.13,mad,.05)          # punho
    placa([(-.5,.72),(-1.1,.60),(-3.2,.56),(-3.3,.50),(-3.42,-.72),(-3.30,-.78),(-1.5,-.02),(-.95,.06),(-.55,.10)],.165,mad,.09) # coronha
    placa([(-3.28,.56),(-3.42,.56),(-3.56,-.76),(-3.40,-.79)],.165,pre,.03)
    G=[(-.10,.36),(-.05,.06),(.12,-.04),(.45,-.04),(.62,.08),(.66,.36)];H=[(.59,.36),(.55,.11),(.42,.03),(.15,.03),(.02,.10),(-.03,.36)]
    for i in range(5):placa([G[i],G[i+1],H[4-i],H[5-i]],.05,pre,0)
    placa([(.24,.36),(.31,.36),(.27,.20),(.30,.10),(.24,.10),(.20,.22)],.03,aco,.005)
    return X(6.2,.8,0)
