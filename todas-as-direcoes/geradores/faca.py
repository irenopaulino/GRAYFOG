"""faca tática: lâmina com ponta caída, dorso grosso, fio claro, guarda e cabo de borracha com encaixe dos dedos. Medidas em dm, u=0 no meio do punho"""
import bpy,math,numpy as np
def _mat(n,cor,met,rug,ruido=0):
    k=bpy.data.materials.new(n);k.use_nodes=True;t=k.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*cor,1);b.inputs['Metallic'].default_value=met;b.inputs['Roughness'].default_value=rug
    if ruido:
        x=t.nodes.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=90;m=t.nodes.new('ShaderNodeBump');m.inputs['Strength'].default_value=ruido;m.inputs['Distance'].default_value=.002;t.links.new(x.outputs['Fac'],m.inputs['Height']);t.links.new(m.outputs['Normal'],b.inputs['Normal'])
    return k
def _malha(P,F,mt,idx=None,liso=True):
    me=bpy.data.meshes.new('faca');me.from_pydata(P.tolist(),[],F);ob=bpy.data.objects.new('faca',me);bpy.context.collection.objects.link(ob)
    for m in mt:me.materials.append(m)
    if idx is not None:me.polygons.foreach_set('material_index',idx)
    me.polygons.foreach_set('use_smooth',[liso]*len(F));return ob
def faca(T,g,e,up,s):
    """T leva do espaço da mão ao da cena; e=para a ponta, up=dorso, s=largura"""
    X=lambda u,v,w:g+e*u+up*v+s*w
    aco,fio,bor,met=_mat('aco',(.40,.42,.44),.25,.4),_mat('fio',(.85,.88,.9),.2,.3),_mat('borracha',(.022,.023,.022),0,.75,.5),_mat('guarda',(.05,.05,.052),.7,.45)
    # lâmina
    N=26;L0,L1=.74,2.52;P=[];F=[];I=[]
    for i in range(N+1):
        t=i/N;u=L0+(L1-L0)*t;dor=.17-(.23*max(0,(t-.56)/.44)**1.35);bar=-.20-.035*math.sin(math.pi*min(1,t/.8));c=max(0,(t-.62)/.38);bar=bar+( -.06-bar)*c**2.1 if c else bar;tk=.034*(1-.75*max(0,(t-.6)/.4)**1.5);md=bar+(dor-bar)*.42
        P+=[X(u,dor,tk),X(u,md,tk*1.05),X(u,bar,0),X(u,md,-tk*1.05),X(u,dor,-tk)]
        if i:
            a=5*(i-1);b=5*i
            for j,m in((0,0),(1,1),(2,1),(3,0),(4,0)):q=(j+1)%5;F.append((a+j,a+q,b+q,b+j));I.append(m)
    F.append(tuple(range(5)));I.append(0);F.append(tuple(range(5*N+4,5*N-1,-1)));I.append(0);_malha(T(np.array(P)),F,[aco,fio],I,False)
    def tubo(us,fa,fb,fc,mat,K=16):
        P=[];F=[]
        for i,u in enumerate(us):
            for k in range(K):
                h=2*math.pi*k/K;c_,s_=math.cos(h),math.sin(h);r=(abs(c_)**2.6+abs(s_)**2.6)**(-1/2.6);P.append(X(u,fc(u)+fa(u)*r*c_,fb(u)*r*s_))
            if i:F+=[((i-1)*K+k,(i-1)*K+(k+1)%K,i*K+(k+1)%K,i*K+k) for k in range(K)]
        F+=[tuple(range(K-1,-1,-1)),tuple(range((len(us)-1)*K,len(us)*K))];_malha(T(np.array(P)),F,[mat])
    # cabo: barriga embaixo com três ondas para os dedos, mais grosso no fim
    on=lambda u:.014*math.cos((u+.62)/.42*2*math.pi)
    tubo(np.linspace(-.72,.62,40),lambda u:.155+.02*(u<-.55)-on(u)*.5,lambda u:.105+.008*math.cos(u*3),lambda u:on(u)*.5-.01,bor)
    tubo([-.86,-.84,-.74,-.72],lambda u:.12 if u<-.85 else .165,lambda u:.08 if u<-.85 else .11,lambda u:-.01,met)
    tubo([.61,.63,.73,.75],lambda u:.29 if .62<u<.74 else .25,lambda u:.13 if .62<u<.74 else .1,lambda u:-.045,met)
