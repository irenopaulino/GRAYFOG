"""mapa 3D: pinheiros, chão, mato e objetos modelados, iluminados e renderizados por camada de profundidade"""
from casa import *
import numpy as np
def malha(nome,V,F,m,tom=None,loc=(0,0,0),liso=False):
    me=bpy.data.meshes.new(nome);V=np.asarray(V,np.float32);F=np.asarray(F,np.int32);n=F.shape[1]
    me.vertices.add(len(V));me.vertices.foreach_set('co',V.ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel());me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,n,dtype=np.int32));me.polygons.foreach_set('loop_total',np.full(len(F),n,np.int32))
    if tom is not None:a=me.attributes.new('tom','FLOAT','POINT');a.data.foreach_set('value',np.asarray(tom,np.float32))
    if liso:me.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
    me.update();me.validate();me.materials.append(m);o=bpy.data.objects.new(nome,me);o.location=loc;bpy.context.collection.objects.link(o);return o
def tomado(nome,cores,rug=.9,transl=0):
    """cor pelo atributo 'tom' da malha, com variação por objeto"""
    m=bpy.data.materials.new(nome);m.use_nodes=True;N=m.node_tree.nodes;l=m.node_tree.links;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=rug;b.inputs['Specular IOR Level'].default_value=.15
    a=N.new('ShaderNodeAttribute');a.attribute_name='tom';r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements
    while len(e)<len(cores):e.new(.5)
    for i,c in enumerate(cores):e[i].position=i/(len(cores)-1);e[i].color=(*c,1)
    l.new(a.outputs['Fac'],r.inputs[0]);l.new(r.outputs[0],b.inputs['Base Color']);return m
R=np.random.default_rng
def fitas(P,D,L,W,cai,tom,seg=2,rg=None):
    """lâminas/raminhos: ponto, direção, comprimento, largura, queda; cada uma é uma tira que afina e verga"""
    n=len(P);lado=np.cross(D,rg.normal(size=(n,3)));lado/=np.linalg.norm(lado,axis=1,keepdims=True)+1e-9;V=[];T=[]
    for k in range(seg+1):
        u=k/seg;c=P+D*(L*u)[:,None]+np.array([0,0,-1.])*(cai*L*u*u)[:,None];w=(W*(1-u*.92)*.5)[:,None];V+= [c-lado*w,c+lado*w];T+=[tom*(.55+.45*u)]*2
    V=np.stack(V,1).reshape(-1,3);T=np.stack(T,1).ravel();b=np.arange(n)[:,None]*(2*(seg+1));F=np.concatenate([b+np.array([[2*k,2*k+1,2*k+3,2*k+2]]) for k in range(seg)]);return V,F,T
def pinheiro(H=11.5,larg=2.9,seed=1,dens=1.,nu=.05,passo=.3):
    """pinheiro de verdade: tronco, galhos em volta que caem e sobem na ponta, ramos cheios de agulha pendurados"""
    g=R(seed);z=H*nu;P=[];D=[];L=[];W=[];C=[];T=[];gal=[]
    incl=g.normal(0,.012,2)
    while z<H*.985:
        u=z/H;n=int(g.integers(6,9)) if u<.9 else 4;ang0=g.uniform(0,6.28)
        for i in range(n):
            if g.random()<.13:continue
            r=(larg*(1-u)**.82*g.uniform(.45,1.18)*(1+.16*math.sin(z*1.7+seed)*math.cos(ang0+i*6.283/n-seed))+.10)*(1 if u<.8 else .8)
            if u<.14:r*=.55+3*u
            a=ang0+i*6.283/n+g.normal(0,.2);d=np.array([math.cos(a),math.sin(a),0]);s=np.linspace(0,1,max(4,int(r/.11*dens)+2));q=-.34*r*np.sin(s*1.9)*(.65+.35*(1-u))+.16*r*s**3+(.75*r*s*max(0,(u-.62)/.38))
            Q=np.stack([d[0]*r*s+incl[0]*z,d[1]*r*s+incl[1]*z,z+q],1);gal.append((Q[0],Q[-1],Q,r));perp=np.array([-d[1],d[0],0])
            for k in range(1,len(s)):
                lt=(.40*r*(1-s[k])**.75+.12)*min(1,.35+s[k]*2.2)
                for sd in(-1,1):
                    for _ in range(2):
                        dd=d*g.uniform(.45,.95)+perp*sd*g.uniform(.35,1)+np.array([0,0,g.uniform(-.30,.12)]);dd/=np.linalg.norm(dd);P.append(Q[k]);D.append(dd);L.append(lt*g.uniform(.7,1.2));W.append(g.uniform(.05,.10));C.append(g.uniform(.12,.5));T.append(g.uniform(.25,1)*(.55+.45*s[k]))
                P.append(Q[k]);D.append(np.array([d[0]*.35,d[1]*.35,-.9]));L.append(g.uniform(.1,.3)*(1.2-u));W.append(.07);C.append(.1);T.append(g.uniform(0,.5))
        z+=passo*g.uniform(.7,1.25)*(1-.45*u)
    P,D=np.array(P),np.array(D);D/=np.linalg.norm(D,axis=1,keepdims=True);L,W,C,T=map(np.array,(L,W,C,T))
    # segunda ordem: raminhos ao longo de cada ramo, é o que dá o recorte de pinheiro
    m=L>.16;k=np.repeat(np.where(m)[0],4);t=g.uniform(.25,1,len(k));P2=P[k]+D[k]*(L[k]*t)[:,None]-np.array([0,0,1.])*(C[k]*L[k]*t*t)[:,None];D2=D[k]*.7+g.normal(0,.45,(len(k),3))+np.array([0,0,-.12]);D2/=np.linalg.norm(D2,axis=1,keepdims=True)
    P=np.concatenate([P,P2]);D=np.concatenate([D,D2]);L=np.concatenate([L,L[k]*.38*g.uniform(.6,1.2,len(k))+.04]);W=np.concatenate([W,g.uniform(.035,.07,len(k))]);C=np.concatenate([C,np.full(len(k),.3)]);T=np.concatenate([T,np.clip(T[k]+g.normal(.08,.2,len(k)),0,1)])
    f=fitas(P,D,L,W,C,T,2,g)
    # tronco e galhos
    V=[];F=[];K=9;hs=np.linspace(0,H,14)
    for h in hs:
        rr=.021*H*(1-h/H)**.9+.012+.10*math.exp(-h*2.5)
        for j in range(K):V.append([math.cos(j*6.283/K)*rr*(1+.1*math.sin(j*3+h)) +incl[0]*h,math.sin(j*6.283/K)*rr+incl[1]*h,h])
    for a in range(len(hs)-1):
        for j in range(K):F.append([a*K+j,a*K+(j+1)%K,(a+1)*K+(j+1)%K,(a+1)*K+j])
    for A,B,Q,r in gal:
        w=.012+.009*r;b=len(V)
        for q in Q[::max(1,len(Q)//4)]:
            for j in range(3):V.append([q[0]+math.cos(j*2.09)*w,q[1]+math.sin(j*2.09)*w,q[2]+(j==0)*w])
            w*=.75
        for a in range((len(V)-b)//3-1):
            for j in range(3):F.append([b+a*3+j,b+a*3+(j+1)%3,b+a*3+3+(j+1)%3,b+a*3+3+j])
    return f,(np.array(V),np.array(F))
AG=lambda:tomado('agulha',[(.010,.020,.018),(.022,.045,.036),(.05,.085,.06),(.10,.14,.095)])
CS=lambda:madeira('casca_p',(.022,.016,.013),(.11,.078,.055),esc=(5,5,1.2))
_mt={}
def arvore(dados,x,y=0,z=0,esc=1,giro=0):
    """instância barata: a mesma malha em outra posição"""
    f,t=dados[:2]
    if len(dados)<3:
        ag=_mt.setdefault('a',AG());cs=_mt.setdefault('c',CS());a=malha('f',f[0],f[1],ag,f[2]);b=malha('t',t[0],t[1],cs,liso=True);a.hide_render=b.hide_render=True;dados.append((a.data,b.data))
    for me in dados[2]:o=bpy.data.objects.new('i',me);bpy.context.collection.objects.link(o);o.location=(x,y,z);o.scale=(esc,)*3;o.rotation_euler[2]=giro
def ruido(X,Y,esc,seed,oit=4):
    """ruído suave em grade"""
    out=np.zeros(np.broadcast(X,Y).shape);amp=1;tot=0
    for o in range(oit):
        g=R(seed*31+o).random((256,256));x=X/esc*2**o;y=Y/esc*2**o;i=np.floor(x).astype(int);j=np.floor(y).astype(int);u=x-i;v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);A=lambda a,b:g[(i+a)%256,(j+b)%256]
        out=out+amp*((A(0,0)*(1-u)+A(1,0)*u)*(1-v)+(A(0,1)*(1-u)+A(1,1)*u)*v);tot+=amp;amp*=.5
    return out/tot
def luz_mapa(f=1.):
    mundo((.40,.55,.60),.75*f);luz('SUN',(48,0,-38),3.6*f,(1,.90,.76),.12)
def mato(x0,x1,y0,y1,n,alt,seed,cores=None,dentro=None,alto=None):
    """capim: lâminas em touceiras"""
    y0,y1=min(y0,y1),max(y0,y1);g=R(seed);X=g.uniform(x0,x1,n);Y=g.uniform(y0,y1,n);k=ruido(X,Y*1.0,.55,seed,3);m=k>.31
    if dentro is not None:m&=dentro(X,Y,g)
    X,Y,k=X[m],Y[m],k[m];n=len(X);d=np.stack([g.normal(0,.34,n),g.normal(0,.34,n),np.ones(n)],1);d/=np.linalg.norm(d,axis=1,keepdims=True);L=alt*(.35+1.5*(k-.35))*g.uniform(.5,1.3,n)*(1+(g.random(n)<.03)*.7)
    Z=alto(X,Y) if alto else np.zeros(n);T=np.clip(g.normal(.5,.2,n)+(k-.5)*.8,0,1);return fitas(np.stack([X,Y,Z],1),d,L,g.uniform(.012,.03,n),g.uniform(.05,.75,n),T,3,g)
CAP=[(.03,.045,.03),(.075,.10,.055),(.15,.18,.095),(.30,.30,.17)]

def samambaia(seed,n=16,L0=.7):
    """touceira de samambaia: folhas em arco, cada uma com folíolos dos dois lados"""
    g=R(seed);P=[];D=[];L=[];W=[];T=[]
    for i in range(n):
        a=i*6.283/n+g.normal(0,.25);d=np.array([math.cos(a),math.sin(a),0]);r=L0*g.uniform(.6,1.1);pr=np.array([-d[1],d[0],0]);h=r*g.uniform(.5,1.0);t0=g.uniform(.2,.8)
        for k in range(1,18):
            u=k/18;p=d*r*u+np.array([0,0,h*(1.9*u-1.75*u*u)]);l=.30*r*math.sin(min(1,u*1.25+.12)*math.pi)**.7+.02
            for sd in(-1,1):q=pr*sd+d*.45+np.array([0,0,g.normal(-.05,.15)]);P.append(p);D.append(q/np.linalg.norm(q));L.append(l*g.uniform(.8,1.1));W.append(.045*r/.7);T.append(np.clip(t0+g.normal(0,.12),0,1))
    P,D,L,W,T=map(np.array,(P,D,L,W,T));return fitas(P,D,L,W,np.full(len(L),.25),T,1,g)
def arbusto(seed,r=.8,h=.9,n=2600):
    """moita: galhinhos e folhas saindo de um miolo"""
    g=R(seed);d=g.normal(size=(n,3));d[:,2]=np.abs(d[:,2]);d/=np.linalg.norm(d,axis=1,keepdims=True);c=1+.28*np.sin(d[:,0]*5+seed)*np.cos(d[:,1]*4+seed*2);P=d*np.array([r,r,h])*(c*g.uniform(.45,1,n)**.6)[:,None];D=d+g.normal(0,.7,(n,3));D/=np.linalg.norm(D,axis=1,keepdims=True)
    return fitas(P,D,g.uniform(.07,.2,n)*max(r,.6),g.uniform(.03,.075,n)*max(r,.6),np.full(n,.3),np.clip(.25+.6*(P[:,2]/h)+g.normal(0,.18,n),0,1),1,g)
_fl={}
def folhagem(tipo,seed,x,y,z,e,giro,cores):
    k=(tipo.__name__,seed)
    if k not in _fl:
        f=tipo(seed);o=malha('q',*f[:2],_fl.setdefault(repr(cores),tomado('fg',cores)),f[2]);o.hide_render=True;_fl[k]=o.data
    o=bpy.data.objects.new('i',_fl[k]);bpy.context.collection.objects.link(o);o.location=(x,y,z);o.scale=(e,)*3;o.rotation_euler[2]=giro
SAM=[(.02,.035,.02),(.05,.085,.04),(.11,.15,.065),(.22,.24,.10)];ARB=[(.010,.018,.016),(.025,.045,.034),(.055,.085,.055),(.11,.14,.085)]
