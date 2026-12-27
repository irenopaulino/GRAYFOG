# filtro de pixel do uisque: cada ponto tem um dono, poucos tons por material, contorno escuro e quina clara. so mesa e parede levam micropixel
import numpy as np,sys
from PIL import Image
W,H,S=270,160,4;AZ=np.load('../../w/fase-1/nasc/azul.npy')[:H][:, :];AZ=np.tile(np.load('../../w/fase-1/nasc/azul.npy'),(4,5))[:H,:W]
hx=lambda h:np.array([int(h[i:i+2],16) for i in(0,2,4)],float)
def ramo(b,q):
    g=b.mean();o=[]
    for k,e in((.20,.42),(.36,.26),(.55,.13),(.76,.05),(1.,0),(1.24,0),(1.52,0)):
        v=b*k*(1-e)+np.array([24,22,34])*e;v=v*([1.12,.98,.80] if q else [.88,.97,1.08]);m=v.mean();o.append(m+(v-m)*(1.10 if q else .95))
    return np.clip(o,3,245)
def V(a,dy,dx):return np.roll(np.roll(a,-dy,0),-dx,1)
def le(A):
    Z=np.load(f'r/{A}.npz');I=Z['id'].astype(int);c=lambda a:a.reshape(H,S,W,S,-1).transpose(0,2,1,3,4).reshape(H,W,S*S,-1);b=c(I)[...,0];n=len(Z['nomes'])+1;k=np.stack([(b==i).sum(2) for i in range(n)],2);D=k.argmax(2);ig=(b==D[...,None])[...,None]
    L=(np.minimum(c(Z['luz'].astype(float)),20)*ig).sum(2)/ig.sum(2);N=(c(Z['n'].astype(float))*ig).sum(2)/ig.sum(2);return D,L,N,[('000000','')]+[tuple(x) for x in Z['nomes']]
def tons(A,gran=(),ganho=1.,mat=None,plano=.55):
    D,L,N,nm=le(A);nome=np.array([x[1] for x in nm])[D];E=(L[...,0]+L[...,2]*.8)/.6*ganho;T=np.log2(np.maximum(E,1e-3)/.5);T=np.where(T>.5,.5+(T-.5)*.6,T);q=np.clip(L[...,0]/(L.sum(2)+1e-6)*1.6-.45,0,1)
    gr=np.isin(np.char.rstrip(nome.astype('U20'),'0123456789.'),list(gran));up=N[...,2]>.62;FC=D*2+up
    for k in np.unique(FC[(D>0)&~gr]):m=FC==k;md=np.median(T[m]);T[m]=md+(T[m]-md)*plano
    P=np.zeros((H,W));mv=(D>0)&~gr;P[mv&(V(D,-1,0)!=D)]+=.8;P[mv&(V(D,1,0)!=D)]-=1.;P[mv&(V(D,0,-1)!=D)&(V(D,-1,0)==D)]+=.4;P[mv&(V(D,0,1)!=D)&(V(D,1,0)==D)]-=.6
    jt=gr&((V(D,-1,0)!=D)|(V(D,0,-1)!=D));P[jt]-=1.2
    TT=3.5+1.15*T+P;AZ_=np.where(gr,AZ,.5);t=np.clip(np.floor(TT+AZ_),0,6).astype(int)
    R=np.stack([np.stack([ramo(hx((mat or {}).get(x[1],x[0]) if x[0]!='vidro' else (mat or {}).get('vidro','5a6456')),j) for x in nm]) for j in(0,1)]);qq=(np.floor(q*3+AZ_)/3)[...,None];C=R[0][D,t]*(1-qq)+R[1][D,t]*qq
    return D,C,t,N,nome,nm
def salva(C,a,n):Image.fromarray(np.dstack([C.clip(0,255),a*255.]).astype(np.uint8)).save(n)
