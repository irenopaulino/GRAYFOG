# cabeca do Fischer em 3D, em cm. x frente, y cima, z lado, origem no ouvido. anatomia por planos: testa, orbita, malar, maxilar, queixo
import numpy as np
from cabeca import el,cap,box,su
V=lambda *a:np.array(a,float);BARBA='curta';CAB=1.;CARECA=False
def ss(a,b,x):
    t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def tira(f,g,k):return -su(-f,g,k)
def pele(p):
    s=p.copy();s[...,2]=np.abs(s[...,2]);x,y=p[...,0],p[...,1]
    f=el(p,(-.7,5.0,0),(9.2,7.7,7.3))
    f=su(f,el(p,(3.2,5.6,0),(5.9,6.0,6.1)),1.8)                        # testa larga
    f=su(f,box(p,(3.6,-1.2,0),(4.2,6.0,4.6),3.4),2.0)                  # bloco do rosto
    f=su(f,cap(s,(.2,-3.6,5.2),(1.6,-6.4,4.6),1.0,1.1),2.4)            # canto do maxilar
    f=su(f,cap(s,(1.6,-6.4,4.4),(7.0,-8.3,1.2),1.1,1.4),2.4)          # linha do maxilar
    f=su(f,box(p,(7.4,-8.0,0),(1.5,1.5,1.9),1.2),1.7)                  # queixo quadrado
    f=su(f,cap(s,(2.2,.5,6.0),(6.2,-.2,4.1),.7,1.0),2.6)             # malar
    f=su(f,el(s,(3.4,-2.6,2.9),(4.6,5.6,3.75)),2.2)                    # bochecha cheia
    f=su(f,cap(s,(8.5,3.7,1.0),(6.6,3.9,4.5),.6,.4),1.3)               # arcada
    f=tira(f,el(s,(9.5,2.35,3.0),(1.7,.85,1.8)),.9)                  # orbita
    f=su(f,el(s,(6.75,2.25,3.05),(1.3,.95,1.5)),.25)                     # globo
    f=su(f,cap(s,(7.75,2.95,1.9),(7.1,2.75,4.3),.24,.2),.3)          # palpebra de cima
    f=su(f,cap(s,(7.55,1.45,2.0),(7.0,1.6,4.0),.16,.12),.5)            # palpebra de baixo
    f=su(f,cap(p,(8.5,3.2,0),(10.3,-.4,0),.62,.72),.75)                # dorso reto do nariz
    f=su(f,el(p,(10.25,-.75,0),(.95,.75,.9)),.45);f=su(f,el(s,(8.9,-1.1,.95),(.95,.65,.6)),.6)
    f=su(f,el(p,(7.3,-4.2,0),(1.9,2.9,3.7)),1.8)                       # boca
    f=su(f,cap(s,(9.35,-3.55,0),(8.1,-3.9,2.2),.3,.15),.45);f=su(f,cap(s,(9.25,-4.75,0),(8.1,-4.45,2.0),.38,.15),.5)
    f=tira(f,cap(s,(9.95,-4.15,0),(8.5,-4.2,2.4),.16,.14),.2);f=tira(f,cap(s,(9.6,-5.9,0),(9.0,-5.9,1.2),.35,.3),.6)
    f=su(f,cap(p,(-1.2,-3,0),(-2.4,-17,0),5.6,6.5),2.2)                # pescoco
    f=su(f,cap(s,(-1.6,-2.5,5.6),(1.8,-15,2.0),1.1,1.0),1.0)           # musculo do pescoco
    o=tira(el(s,(-.5,.7,7.0),(1.75,3.1,.8)),el(s,(0,1.0,7.9),(1.05,2.0,.75)),.3);return su(f,o,.3)
def ondas(p):
    x,y,z=p[...,0],p[...,1],p[...,2];return np.sin(z*1.4+np.sin(x*.35)*1.3)*.26+np.sin(x*.5+y*.9)*.18
def campo(p):
    x,y,z=p[...,0],p[...,1],p[...,2];az=np.abs(z);f=pele(p);N=np.full(f.shape,99.)
    if CARECA:return np.stack([f,N,N,N,N],-1)
    lin=8.7+1.2*np.exp(-((az-3.9)/1.3)**2);az2=az;fr=np.where(y>lin,99,np.where(y>3.4,2.3+.5*(y-3.4),np.where(y>-.3,1.5,-2.4+.62*y)))
    g=.3+CAB*.5*ss(2,11,y)+CAB*.55*np.exp(-((x-3.8)/3)**2-((y-11.5)/2.6)**2);g=g*(.12+.88*ss(-3.5,3,y))
    h=f-g-ondas(p)*ss(4,9,y);h=np.maximum(h,(x-fr)*.7);h=np.maximum(h,(-4.2-.35*(x+3)-y)*.8);ou=np.where(az>5.4,-(np.sqrt((x+.4)**2+((y-.8)*.62)**2)-2.0),-9);h=np.maximum(h,ou)
    ch=np.where(x<1.8,.9,np.where(x<6.2,.9-(x-1.8)*.78-.5*np.sin((x-1.8)/4.4*np.pi),-2.3))
    ba=f-(.16+.42*ss(-3,-8,y));ba=np.maximum(ba,(y-ch)*.8);ba=np.maximum(ba,(.6+.42*np.minimum(y+4,0)*-1*-1*-1-x)*.8) if False else np.maximum(ba,(.5-.75*np.minimum(y+4.5,0)-x)*.7);ba=np.maximum(ba,-10.4-y)
    ba=np.maximum(ba,-(np.sqrt(((y+4.2)/.7)**2+(az/2.4)**2+np.minimum(x-8.0,0)**2)-1)*.5)
    so=f-.26;so=np.maximum(so,np.abs(y-(3.95-.05*(az-2.6)**2))-.5);so=np.maximum(so,np.abs(az-3.0)-1.9);so=np.maximum(so,5.8-x)
    ol=np.maximum(f-.06,(np.sqrt(((y-2.15)/.85)**2+((az-3.0)/1.1)**2)-1)*.5);ol=np.maximum(ol,5.5-x)
    return np.stack([f,h,ba,so,ol],-1)
def rende(ang=0,yaw=20,pitch=0,px=1.52,n=10,W=30,H=30,cx=13.2,cy=8.9):
    e=px/n;xs=((np.arange(W*n)+.5)/n-cx)*px;ys=-((np.arange(H*n)+.5)/n-cy)*px;X,Y=np.meshgrid(xs,ys)
    a,w,q=np.radians(ang),np.radians(yaw),np.radians(pitch)
    Rz=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]);Ry=np.array([[np.cos(w),0,-np.sin(w)],[0,1,0],[np.sin(w),0,np.cos(w)]]);Rx=np.array([[1,0,0],[0,np.cos(q),-np.sin(q)],[0,np.sin(q),np.cos(q)]])
    M=Ry@Rx@Rz;ok=(X**2+Y**2)<19**2;O=np.stack([X,Y,np.full_like(X,22.)],-1)[ok]@M.T;d=M@V(0,0,-1);t=np.full(len(O),6.);viv=np.arange(len(O))
    for _ in range(70):
        c=campo(O[viv]+t[viv][:,None]*d).min(-1);t[viv]+=.7*c;viv=viv[(np.abs(c)>.01)&(t[viv]<40)]
        if not len(viv):break
    P=O+t[:,None]*d;hit=t<39;Q=P[hit];C=campo(Q);m=C.argmin(-1)+1
    G=lambda v:campo(v).min(-1);N=np.stack([G(Q+.06*v)-G(Q-.06*v) for v in np.eye(3)],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-9
    ao=np.ones(len(Q))
    for r in(.5,1.2,2.4,4.):ao-=.21*np.clip(1-G(Q+N*r)/r,0,1)
    LL=M@(V(.45,.72,.5)/np.linalg.norm(V(.45,.72,.5)));sh=np.ones(len(Q));u=np.full(len(Q),.5)
    for _ in range(14):
        c=G(Q+N*.25+u[:,None]*LL);sh=np.minimum(sh,np.clip(.5+3*c/u,0,1));u+=np.clip(c,.35,2.5)
    ao=np.clip(ao,0,1)*(.42+.58*sh)
    f=np.zeros(X.shape,int);I=np.zeros(X.shape+(4,));k=np.zeros(ok.sum(),int);k[hit]=m;f[ok]=k;J=np.zeros((ok.sum(),4));J[hit]=np.c_[N@M,np.clip(ao,0,1)];I[ok]=J
    ol=M.T@V(8.0,2.45,3.1);return f,I,(cx+ol[0]/px,cy-ol[1]/px)
def luz(I,amb=.22):
    L=V(.5,.55,.67);L/=np.linalg.norm(L);return (amb+np.clip(I[...,:3]@L,0,1))*(.35+.65*I[...,3])
