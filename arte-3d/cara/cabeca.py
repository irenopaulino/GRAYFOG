# cabeca do Fischer em 3D, ja desenhada no tamanho final (1 unidade = 1 ponto do jogo): poucas formas, grandes e limpas
import numpy as np
from scipy import ndimage as nd
SS=8
def el(p,c,r):
    q=(p-np.array(c,float))/np.array(r,float);k=np.sqrt((q**2).sum(-1));g=np.sqrt(((q/np.array(r,float))**2).sum(-1))+1e-6;return k*(k-1)/g
def cap(p,a,b,ra,rb):
    a=np.array(a,float);b=np.array(b,float);d=b-a;t=np.clip(((p-a)@d)/(d@d),0,1);return np.sqrt(((p-a-t[...,None]*d)**2).sum(-1))-(ra+(rb-ra)*t)
def box(p,c,h,r):
    q=np.abs(p-np.array(c,float))-np.array(h,float)+r;return np.sqrt((np.maximum(q,0)**2).sum(-1))+np.minimum(q.max(-1),0)-r
def su(a,b,k):
    h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def campo(p):
    s=p.copy();s[...,2]=np.abs(s[...,2]);x,y,z=p[...,0],p[...,1],p[...,2]
    cr=el(p,(-.4,-2.6,0),(5.1,4.9,4.1))
    f=box(p,(2.2,.9,0),(2.9,4.6,3.1),1.5);f=su(f,cr,1.2)
    jw=box(p,(2.0,4.4,0),(3.1,2.2,2.7),1.5);f=su(f,jw,1.0)
    f=su(f,cap(s,(4.6,-1.5,0),(4.4,-1.4,2.3),.8,.7),.6)                 # testa/sobrancelha
    f=np.maximum(f,-el(s,(5.1,-.1,1.9),(1.3,.75,1.1)))                  # orbita
    f=su(f,cap(p,(5.0,-.9,0),(6.3,1.3,0),.45,.85),.45)                  # nariz
    f=su(f,cap(p,(-1.0,4,0),(-2.2,11,0),2.5,2.7),.8)                    # pescoco
    f=np.minimum(f,el(s,(-.9,.3,3.7),(1.15,1.7,.8)))                    # orelha
    h=el(p,(-.7,-2.9,0),(5.9,5.3,4.8));h=su(h,cap(p,(-.5,-6.4,.4),(3.7,-5.7,.3),1.7,1.5),1.4)   # cabelo penteado para tras, topo mais alto na frente
    lim=np.where(y<-4.3,9,np.where(y<-1.2,2.0+.35*(-1.2-y),np.where(y<1.0,.6,-2.2-.35*(y-1))))
    h=np.maximum(h,(x-lim)*.8);h=np.maximum(h,(y-3.6)*.9)
    b=np.minimum(box(p,(2.1,4.5,0),(3.55,2.6,3.1),1.6),box(p,(1.0,2.6,0),(1.7,2.6,3.35),1.0))
    b=np.maximum(b,np.where(x<2,1.0,np.where(x<4,1.0+(x-2)*.75,2.35))-y);b=np.maximum(b,-(box(p,(5.9,3.55,0),(.9,.42,1.7),.3)))
    return np.stack([f,h,b],-1)
MAT=np.array([1,2,9])
def rende(ang=0,yaw=16,pitch=0,W=34,H=34,cx=14.,cy=8.5):
    """devolve material, tom 0..1, normal, por ponto"""
    n=SS;xs=(np.arange(W*n)+.5)/n-cx;ys=(np.arange(H*n)+.5)/n-cy;X,Y=np.meshgrid(xs,ys)
    a,w=np.radians(ang),np.radians(yaw)
    # tela -> cabeca
    Rz=np.array([[np.cos(a),np.sin(a),0],[-np.sin(a),np.cos(a),0],[0,0,1]]);Ry=np.array([[np.cos(w),0,-np.sin(w)],[0,1,0],[np.sin(w),0,np.cos(w)]])
    M=Ry@Rz;o=np.stack([X,Y,np.full_like(X,14.)],-1)@M.T;d=M@np.array([0,0,-1.])
    ok=(X**2+Y**2)<14**2;O=o[ok];t=np.zeros(len(O))
    for _ in range(38):t+=.85*campo(O+t[:,None]*d).min(-1)
    P=O+t[:,None]*d;C=campo(P);hit=(C.min(-1)<.06)&(t<30);m=MAT[C.argmin(-1)]*hit
    e=.05;N=np.stack([campo(P+e*v).min(-1)-campo(P-e*v).min(-1) for v in np.eye(3)],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-9
    ao=np.clip(campo(P+N*1.3).min(-1)/1.3,0,1);Ns=N@M
    Mm=np.zeros(X.shape,int);Mm[ok]=m;A=np.zeros(X.shape);A[ok]=ao;NN=np.zeros(X.shape+(3,));NN[ok]=Ns
    bl=lambda q:q.reshape(H,n,W,n,-1).transpose(0,2,1,3,4).reshape(H,W,n*n,-1)
    mb=bl(Mm)[...,0];c=np.stack([(mb==k).sum(2) for k in MAT],-1);tot=c.sum(-1);mat=np.where(tot>=n*n*.5,MAT[c.argmax(-1)],0)
    q=(mb==mat[...,None]);s=np.maximum(q.sum(2),1);nr=(bl(NN)*q[...,None]).sum(2)/s[...,None];nr/=np.linalg.norm(nr,axis=-1,keepdims=True)+1e-9
    aa=(bl(A)[...,0]*q).sum(2)/s;ea=np.array([M.T@np.array(v,float) for v in((4.55,-.35,2.6),(4.6,-1.75,2.7),(5.6,3.6,1.0))])
    return mat,aa,nr,[(cx+v[0],cy+v[1]) for v in ea]
def pinta(ang=0,yaw=16,limpa=True):
    mat,ao,N,(olho,sob,boca)=rende(ang,yaw)
    a=np.radians(ang);up=np.array([np.sin(a),-np.cos(a)]);fr=np.array([np.cos(a),np.sin(a)])
    k=N[...,:2]@(fr*.45+up*.62)+N[...,2]*.42;k=k*(.45+.55*ao)
    T=np.zeros(mat.shape,int)
    for m,l in((1,(.16,.40,.80)),(2,(.18,.50,.84)),(9,(.12,.42,.9))):
        q=mat==m;T[q]=1+(k[q]>l[0])+(k[q]>l[1])+(k[q]>l[2])
    if limpa:      # nenhum ponto sozinho: cada tom vira um bloco
        for _ in range(3):
            for m in(1,2,9):
                q=mat==m
                for t in(1,2,3,4):
                    lb,n=nd.label(q&(T==t));
                    for i in range(1,n+1):
                        g=lb==i
                        if g.sum()<(3 if m==1 else 4):
                            v=nd.binary_dilation(g)&q&~g
                            if v.any():T[g]=np.bincount(T[v]).argmax()
    F=np.full(mat.shape,-1)
    # olho cansado e sobrancelha: poucos pontos, no lugar certo
    def ponto(c,dx,dy,m,t):
        x=int(np.floor(c[0]+dx*fr[0]-dy*up[0]));y=int(np.floor(c[1]+dx*fr[1]-dy*up[1]))
        if mat[y,x]==1 or m==9 and mat[y,x]:mat[y,x]=m;T[y,x]=t
    for dx in(-1,0,1):ponto(sob,dx,0,2,1)
    ponto(olho,0,0,2,0);ponto(olho,-1,0,1,1);ponto(olho,-1,1,1,2);ponto(olho,0,1,1,1)
    return mat,T,N
