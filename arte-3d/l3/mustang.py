# Mustang fastback 68 em 3D, pelas curvas do perfil aprovado. frente em x=0 e o carro vai para -x
import math as M,numpy as np,bpy
from mathutils import Vector
def curva(p):
    p=np.array(p,float);a,b=p[:,0],p[:,1];d=np.diff(b)/np.diff(a);m=np.r_[d[0],[2*u*v/(u+v) if u*v>0 else 0 for u,v in zip(d[1:],d[:-1])],d[-1]]
    def f(x):i=min(max(np.searchsorted(a,x)-1,0),len(a)-2);D=a[i+1]-a[i];q=min(max((x-a[i])/D,0),1);return float((2*q**3-3*q*q+1)*b[i]+(q**3-2*q*q+q)*D*m[i]+(3*q*q-2*q**3)*b[i+1]+(q**3-q*q)*D*m[i+1])
    return f
TOPO=curva([(0,.79),(.05,.815),(.25,.848),(.7,.888),(1.2,.921),(1.56,.945),(3.0,.985),(3.6,.995),(4.2,.955),(4.50,.93),(4.60,.94),(4.66,.90)])
OMB=curva([(0,.755),(.05,.778),(.3,.805),(.8,.838),(1.4,.862),(2.2,.878),(2.8,.892),(3.3,.930),(3.7,.94),(4.2,.91),(4.55,.885),(4.66,.865)])
TETO=curva([(1.50,.93),(1.60,.985),(1.85,1.125),(2.08,1.238),(2.25,1.287),(2.55,1.315),(2.85,1.312),(3.15,1.275),(3.5,1.195),(3.9,1.085),(4.25,.99),(4.50,.93)])
LARG=curva([(0,.80),(.12,.86),(.5,.885),(1.5,.89),(2.8,.89),(3.6,.915),(4.2,.90),(4.66,.84)]);FUN=curva([(0,.36),(.25,.28),(.6,.23),(4.0,.23),(4.66,.36)])
MB=lambda x:.80-max(0,x-3.6)*.10
lado=lambda x,z:MB(x)-(z-OMB(x))*.56
def faz(raiz,malha,loft,caixa,m):
    AZ,CR,VI,PN,AR,PT,FA,VR=m;ob=[]
    def P(o):o.parent=raiz;ob.append(o);return o
    xs=sorted(set([0,.03]+[round(.08+i*.0763,4) for i in range(61)]+[4.66]));V=[];Q=[];C=28
    for x in xs:
        w=LARG(x);b=FUN(x);o=OMB(x);t=TOPO(x);dv=max(0,1-abs(x-2.25)/1.2)
        h=[(w*.86,b),(w*.955,b+.05),(w*.975,b+.14),(w*(.985-.02*dv),.46),(w*(.972-.012*dv),.56),(w*.992,.662),(w,.690),(w*.995,.725),(w*.975,o-.055),(w*.945,o-.015),(w*.89,o+(t-o)*.35),(w*.70,o+(t-o)*.75),(w*.40,o+(t-o)*.96),(w*.12,t)]
        V+=[(-x,-a,z) for a,z in h]+[(-x,a,z) for a,z in h[::-1]]
    n=len(xs)
    for i in range(n-1):
        for j in range(C):k=(j+1)%C;Q.append((i*C+j,i*C+k,(i+1)*C+k,(i+1)*C+j))
    Q+=[tuple(range(C)),tuple(range((n-1)*C,n*C))[::-1]];c=P(malha('lata',V,Q,AZ));import bmesh as B_;b=B_.new();b.from_mesh(c.data);B_.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(c.data);b.free()
    for x in(.905,3.645):   # caixas de roda cortadas de verdade
        N=40;V=[(-x+.372*M.cos(2*M.pi*i/N),y,.335+.372*M.sin(2*M.pi*i/N)) for y in(-1.1,1.1) for i in range(N)];q=P(malha('corte',V,[tuple(range(N))[::-1],tuple(range(N,2*N))]+[(i,(i+1)%N,N+(i+1)%N,N+i) for i in range(N)],PT,False));q.hide_render=True;d=c.modifiers.new('b','BOOLEAN');d.object=q;d.solver='EXACT'
        P(loft([((-x+.384*M.cos(a),-LARG(x)*.972,.335+.384*M.sin(a)),.016,.016) for a in[M.pi*(-.06+1.12*i/20) for i in range(21)]],AZ,8))
    d=c.modifiers.new('e','EDGE_SPLIT');d.split_angle=M.radians(38);P(caixa((-2.3,0,.46),(3.9,1.55,.36),PT))
    # cabine
    xs=[1.50+i*.0625 for i in range(49)];V=[];Q=[];C=14
    for x in xs:
        z=OMB(x)-.02;t=max(TETO(x),z+.02);u=lambda q:lado(x,z+(t-z)*q);h=[(u(0),z),(u(.35),z+(t-z)*.35),(u(.7),z+(t-z)*.7),(u(.90)-.004,z+(t-z)*.90),(u(1)-.05,t-.012),(u(1)*.62,t+.008),(.12,t+.014)];V+=[(-x,-a,q) for a,q in h]+[(-x,a,q) for a,q in h[::-1]]
    for i in range(len(xs)-1):
        for j in range(C-1):Q.append((i*C+j,i*C+j+1,(i+1)*C+j+1,(i+1)*C+j))
    P(malha('cab',V,Q,AZ))
    def vid(G,mm,e=.008,s=-1):
        N=7;V=[];Q=[];n=len(G)
        o=P(malha('v',[(-x,s*(lado(x,z)+e),z) for x,z in G],[tuple(range(n))],mm,False));return o
    G=[(1.80,.955),(2.20,1.215),(2.34,1.248),(2.72,1.255),(2.86,1.243),(2.975,.965)]
    for s in(-1,1):
        vid(G,VI,.010,s);P(loft([((-x,s*(lado(x,z)+.012),z)) for x,z in G+[G[0]]] and [((-x,s*(lado(x,z)+.012),z),.010,.010) for x,z in G+[G[0]]],CR,6))
        for i in range(4):a=3.10+i*.085;vid([(a,1.005),(a-.035,1.165-i*.024),(a+.012,1.165-i*.024),(a+.047,1.005)],PT,.010,s)
        vid([(2.36,1.25),(2.375,1.25),(2.40,.96),(2.38,.96)],CR,.014,s)
    # para-brisa
    q=[]
    for x in(1.60,1.72,1.85,1.97,2.09):z=TETO(x);y=lado(x,z)-.075;q+=[(-x+.012,-y,z+.020),(-x+.02,0,z+.032),(-x+.012,y,z+.020)]
    P(malha('pb',q,[(i*3+j,i*3+j+1,i*3+4+j,i*3+3+j) for i in range(4) for j in(0,1)],VI));bd=[q[0],q[3],q[6],q[9],q[12],q[13],q[14],q[11],q[8],q[5],q[2]];P(loft([(p,.010,.010) for p in bd],CR,6))
    w=lambda x:LARG(x)
    for s in(-1,1):   # frestas, entrada de ar, frisos, macaneta
        for G in([(1.60,.86),(1.615,.70),(1.60,.45),(1.55,.28)],[(2.975,.89),(2.985,.72),(2.955,.45),(2.93,.28)]):P(loft([((-x,s*w(x)*(.990 if z>.6 else .978),z),.007,.007) for x,z in G],PT,5))
        P(malha('ent',[(-x,s*(w(x)*.985+.010),z) for x,z in((3.05,.735),(3.19,.70),(3.165,.60),(3.05,.52),(3.02,.60))],[(0,1,2,3,4)],PT,False));P(loft([((-x,s*(w(x)*.985+.016),z),.012,.012) for x,z in((3.04,.745),(3.20,.705),(3.175,.60),(3.06,.515))],AZ,6))
        P(caixa((-2.78,s*.895,.805),(.16,.03,.028),CR));P(caixa((-2.28,s*.862,.245),(1.94,.05,.034),CR));P(loft([((-1.90,s*.78,.95),.014,.014),((-1.90,s*.90,1.0),.014,.014)],CR,6));P(caixa((-1.88,s*.95,1.01),(.06,.15,.09),CR,(0,0,0),.02))
    # rodas
    for x in(.905,3.645):
        for s in(-1,1):
            Y=s*.80;an=lambda r,y:(r,y);pf=[(.20,-.10),(.27,-.105),(.312,-.09),(.325,-.05),(.325,.05),(.312,.09),(.27,.105),(.20,.10)];N=36;V=[(-x+r*M.cos(2*M.pi*i/N),Y+y,.325+r*M.sin(2*M.pi*i/N)) for r,y in pf for i in range(N)];P(malha('pn',V,[(k*N+i,k*N+(i+1)%N,(k+1)*N+(i+1)%N,(k+1)*N+i) for k in range(7) for i in range(N)],PN))
            def dis(r0,r1,y0,y1,mm):V=[(-x+r*M.cos(2*M.pi*i/N),Y+s*y,.325+r*M.sin(2*M.pi*i/N)) for r,y in((r0,y0),(r1,y1)) for i in range(N)];P(malha('d',V,[(i,(i+1)%N,N+(i+1)%N,N+i) for i in range(N)],mm))
            dis(.001,.20,.055,.055,PT);dis(.178,.212,.075,.112,CR);dis(.212,.222,.112,.100,CR);dis(.001,.045,.108,.095,CR)
            for i in range(5):g=M.pi/2+i*2*M.pi/5;o=P(caixa((-x+.112*M.cos(g),Y+s*.082,.325+.112*M.sin(g)),(.16,.03,.062),AR,(0,-g,0),.008))
    # frente: boca da grade, farois, para-choques
    P(malha('gr',[(.006,-.55,.745),(.006,.55,.745),(-.010+.02,.50,.545),(-.010+.02,-.50,.545)],[(0,1,2,3)],PT,False));P(loft([(p,.013,.013) for p in((.012,-.55,.748),(.012,.55,.748),(.014,.50,.543),(.014,-.50,.543),(.012,-.55,.748))],CR,6));P(caixa((.02,0,.645),(.015,.17,.06),CR))
    for s in(-1,1):P(loft([((-.03,s*.67,.655),.098,.098),((.030,s*.67,.655),.100,.100),((.032,s*.67,.655),.085,.085)],CR,20));P(loft([((.0,s*.67,.655),.082,.082),((.036,s*.67,.655),.080,.080),((.048,s*.67,.655),.045,.045)],FA,20))
    def choque(x0,sx,z,L):
        for s in(-1,1):P(loft([((x0,s*u*0+s*yy,z),.028,.052) if 0 else ((x0+dx*sx,s*yy,z),.030,.052) for yy,dx in((0,.0),(.45,-.005),(.76,-.02),(.87,-.06),(.905,-.14),(.915,-L))],CR,10))
    choque(.075,1,.475,.52);choque(-4.735,-1,.535,.55)
    for s in(-1,1):
        for i in range(3):P(caixa((-4.665,s*(.48+i*.105),.755),(.02,.07,.16),VR))
        P(loft([((-4.45,s*.5,.30),.035,.035),((-4.72,s*.5,.29),.037,.037)],CR,10))
    return ob
