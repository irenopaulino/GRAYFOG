"""pistola 9 mm em tamanho real (2,0 dm). Eixos: f=para o cano, u=para cima, s=lado. Origem no meio do cabo, onde fecha a mão"""
import bpy,math,numpy as np
from faca import _mat
CANO=(1.60,.66)
def pistola9(T,g,f,u,s):
    X=lambda a,b,c:g+f*a+u*b+s*c
    aco,pol,esc,bri=_mat('ferrolho',(.085,.09,.10),.8,.36),_mat('armacao',(.028,.029,.031),.2,.6,.25),_mat('furo',(.004,.004,.004),0,.9),_mat('cano',(.30,.31,.33),.9,.3)
    def placa(P,w,mt,bis=.03):
        n=len(P);V=T(np.array([X(a,b,-w) for a,b in P]+[X(a,b,w) for a,b in P]));F=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
        me=bpy.data.meshes.new('p');me.from_pydata(V.tolist(),[],F);me.update();import bmesh;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();ob=bpy.data.objects.new('p',me);bpy.context.collection.objects.link(ob);me.materials.append(mt)
        if bis:m=ob.modifiers.new('b','BEVEL');m.width=bis*.1;m.segments=3;m.limit_method='ANGLE';m.angle_limit=math.radians(35);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));ob.modifiers.new('n','WEIGHTED_NORMAL')
    def tubo(a0,a1,b,r,mt,K=20):
        P=[X(a,b+r*math.cos(2*math.pi*k/K),r*math.sin(2*math.pi*k/K)) for a in(a0,a1) for k in range(K)];me=bpy.data.meshes.new('t');me.from_pydata(T(np.array(P)).tolist(),[],[(k,(k+1)%K,K+(k+1)%K,K+k) for k in range(K)]+[tuple(range(K-1,-1,-1)),tuple(range(K,2*K))]);ob=bpy.data.objects.new('t',me);bpy.context.collection.objects.link(ob);me.materials.append(mt)
    placa([(-.40,.53),(1.50,.53),(1.54,.58),(1.54,.74),(1.49,.82),(-.38,.82),(-.42,.76)],.135,aco,.04) # ferrolho
    for i in range(6):placa([(-.33+i*.055,.56),(-.305+i*.055,.56),(-.28+i*.055,.79),(-.305+i*.055,.79)],.1385,esc,0) # ranhuras
    placa([(.42,.70),(.78,.70),(.78,.825),(.42,.825)],.1375,bri,0) # janela
    placa([(-.46,.44),(-.36,.36),(.30,.33),(1.02,.35),(1.20,.40),(1.44,.42),(1.46,.53),(-.42,.53)],.12,pol,.03) # armação
    placa([(-.30,.40),(.24,.40),(.17,.16),(.10,.02),(.03,-.18),(-.05,-.38),(-.08,-.54),(-.51,-.50),(-.44,-.28),(-.37,.0),(-.35,.2)],.145,pol,.06) # cabo
    placa([(-.07,-.52),(-.06,-.59),(-.54,-.56),(-.52,-.48)],.155,aco,.02) # base do carregador
    G=[(.20,.36),(.20,.30),(.22,.10),(.30,.04),(.58,.03),(.68,.09),(.74,.36)];H=[(.68,.36),(.62,.13),(.55,.09),(.33,.10),(.28,.15),(.27,.36)];q=[(a,b) for a,b in G]+H
    for i in range(6):placa([G[i],G[i+1],H[5-i-1] if i<5 else H[0],H[5-i] if i<6 else H[0]],.045,pol,0) # guarda-mato
    placa([(.40,.36),(.47,.36),(.45,.24),(.47,.15),(.42,.15),(.38,.24)],.035,aco,.01) # gatilho
    placa([(-.42,.62),(-.50,.70),(-.53,.80),(-.47,.80),(-.40,.72)],.04,aco,.01) # cão
    placa([(-.36,.81),(-.24,.81),(-.26,.88),(-.35,.88)],.10,aco,.01);placa([(1.40,.81),(1.49,.81),(1.45,.875),(1.41,.875)],.025,aco,.005) # miras
    tubo(1.50,1.57,.66,.062,bri);tubo(1.565,1.575,.66,.042,esc)
