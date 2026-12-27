"""passa a pegada da faca feita no editor (faca_usuario.json) para mao_f.json"""
import sys,json;sys.argv=['x']
from anim import *
from anim import _giro
from hum import rig,molde,palma
E=json.load(open('faca_usuario.json'));V=molde(P_['heroi']['corpo']);o,b,j,W=rig();un=lambda v:v/np.linalg.norm(v);k,d,n=palma(V,'R');J=lambda q,e='head':V[j[b[q+'.R'][e]]].mean(0);X,Y,Z_=np.eye(3)
x=json.load(open('../dados-faca.json'))['R']['x'];e=E['R'];p={}
def rv(v):v=np.array(v,float);a=np.linalg.norm(v);return _giro(v,a) if a>1e-6 else np.eye(3)
for q,f in enumerate((2,3,4,5)):
    ax=un(np.cross(un(J(f'finger{f}-1','tail')-J(f'finger{f}-1')),n));A=e['f'][q]
    for s in range(3):p[f'finger{f}-{s+1}.R']=_giro(ax,A[s])
    p[f'finger{f}-1.R']=_giro(n,A[3])@p[f'finger{f}-1.R']
u=un(J('finger1-2')-J('finger1-1'));a=un(np.cross(u,n));bb=un(np.cross(a,u));P=e['p'];t=[rv(x[16+3*s:19+3*s]) for s in range(3)]
p['finger1-1.R']=t[0]@_giro(a,P[0])@_giro(bb,P[1])@_giro(u,P[2]);p['finger1-2.R']=t[1]@_giro(a,P[3]);p['finger1-3.R']=t[2]@_giro(a,P[4])
C0=J('finger3-1')*.55+J('finger4-1')*.45;G=J('finger3-1')*.6+J('finger4-1')*.4-d*.02+n*.29;T=math.radians(26);ei=k*math.cos(T)+d*math.sin(T);B=np.stack([ei,np.cross(ei,n),n],1)
m=e['m'];r=_giro(Z_,m[3])@_giro(Y,m[4])@_giro(X,m[5]);dt=np.array(m[:3])*.01;pv=B.T@(C0-G);G=G+B@(pv-r.T@(pv+dt));B=B@r.T
# a faca também andou: giro YXZ no referencial da cena (lado, cima, frente)
Q=E['A'];Rs=_giro(Y,Q[4])@_giro(X,Q[3])@_giro(Z_,Q[5]);S=np.eye(3)[::-1];Wg=S@Rs@S;G=G+B@(np.array(Q[:3])*.01);B=B@Wg
json.dump(dict(G=G.tolist(),B=B.tolist(),R={c:v.tolist() for c,v in p.items()}),open('mao_f.json','w'))
