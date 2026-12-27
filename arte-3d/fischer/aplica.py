"""passa a pose feita pelo usuário no editor (mao_usuario.json) para mao_d.json e mao_e.json, sem alterar nada"""
import sys,json;sys.argv=['x']
from anim import *
from anim import _giro
from hum import rig,molde,mats,palma
E=json.load(open('mao_usuario.json'));V=molde(P_['heroi']['corpo']);o,b,j,W=rig();un=lambda v:v/np.linalg.norm(v)
xs=dict(R=np.load('mao_d.npz',allow_pickle=True)['x'],L=np.load('mao_e.npz')['x']);A0=np.load('mao_e.npz')['A0'];X,Y,Z_=np.eye(3)
def rv(v):v=np.array(v,float);a=np.linalg.norm(v);return _giro(v,a) if a>1e-6 else np.eye(3)
saida={}
for L in'RL':
    k,d,n=palma(V,L);J=lambda q,e='head':V[j[b[q+'.'+L][e]]].mean(0);x=xs[L];e=E[L];p={}
    for q,f in enumerate((2,3,4,5)):
        ax=un(np.cross(un(J(f'finger{f}-1','tail')-J(f'finger{f}-1')),n));A=e['f'][q]
        for s in range(3):p[f'finger{f}-{s+1}.{L}']=_giro(ax,A[s])
        p[f'finger{f}-1.{L}']=_giro(n,A[3])@p[f'finger{f}-1.{L}']
    u=un(J('finger1-2')-J('finger1-1'));a=un(np.cross(u,n));bb=un(np.cross(a,u));P=e['p'];t=[rv(x[16+3*s:19+3*s]) for s in range(3)]
    p[f'finger1-1.{L}']=t[0]@_giro(a,P[0])@_giro(bb,P[1])@_giro(u,P[2]);p[f'finger1-2.{L}']=t[1]@_giro(a,P[3]);p[f'finger1-3.{L}']=t[2]@_giro(a,P[4])
    m=e['m'];r=_giro(Z_,m[3])@_giro(Y,m[4])@_giro(X,m[5]);dt=np.array(m[:3])*.01
    if L=='R':
        z=np.load('mao_d.npz',allow_pickle=True);G,B=z['G'],z['B'];pv=B.T@(J('finger3-1')*.55+J('finger4-1')*.45-G);G=G+B@(pv-r.T@(pv+dt));B=B@r.T
        json.dump(dict(G=G.tolist(),B=B.tolist(),R={c:v.tolist() for c,v in p.items()}),open('mao_d.json','w'));lug=lambda P:(P-G)@B
    else:
        C0=J('finger3-1')*.5+J('finger4-1')*.5;A=r@rv(x[28:31])@A0;t_=np.array(x[25:28])*.01+dt
        json.dump(dict(A=A.tolist(),t=t_.tolist(),C0=C0.tolist(),R={c:v.tolist() for c,v in p.items()}),open('mao_e.json','w'));lug=lambda P:(P-C0)@A.T+t_
    M=mats(V,p);bs=[i for i,q in enumerate(o) if q.endswith('.'+L) and q.split('.')[0].startswith(('wrist','metacarpal','finger'))];hv=np.where(W[:,bs].sum(1)>.35)[0]
    T=np.einsum('vb,bij->vij',W[hv],M);saida[L]=lug(np.einsum('vij,vj->vi',T[:,:3],np.c_[V[hv],np.ones(len(hv))]))
import os
if os.path.exists('ed/pontos_ed.json'):
    q=json.load(open('ed/pontos_ed.json'))
    for L in'RL':
        e=np.linalg.norm(np.array(q[L])[:,[2,1,0]]-saida[L],axis=1);print(L,'diferença editor x boneco: média %.2f mm, 95%% %.2f, máxima %.2f mm'%(e.mean()*100,np.percentile(e,95)*100,e.max()*100))
