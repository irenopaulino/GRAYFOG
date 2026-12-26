"""poses da primeira versão com o pé travado no chão: a perna no ar não encosta antes da hora e a de apoio recua em ritmo constante"""
import math,numpy as np
from passo import sola2,pts,Rz
S=lambda t:math.sin(2*math.pi*t);C=lambda t:math.cos(2*math.pi*t)
CFG=dict(walk=(25,6,42,0,.35),run=(42,14,78,-6,.6),boa=(22,14,30,-2,.3),ruim=(13,16,12,-2,.07))
_m={}
class Trava:
    def __init__(s,corpo,tipo):
        s.A,s.k0,s.k1,s.off,s.folga=CFG[tipo];s.m=sola2(corpo);fr=s.baixo(s.pose(.25));a,b=0,60. # calcanhar sobe até o corpo ficar na altura do próximo pé
        for _ in range(30):
            c=(a+b)/2;p=s.pose(.75)
            if s.baixo((p[0],p[1],p[2]+c))<fr:b=c
            else:a=c
        s.fi=(a+b)/2;s.x0=s.x(s.apoio(.25));s.x1=s.x(s.apoio(.75));s.S=2*(s.x0-s.x1)
    def pose(s,t,dk=0):
        h=-s.A*S(t);k=s.k0+s.k1*max(0,C(t))**1.3+dk;w=np.clip(C(t)/.35,0,1);w=w*w*(3-2*w);h+=s.off;return h,k,-(h+k)*(1-.55*w)
    def baixo(s,p):return min(q[0] for q in pts(s.m,*p))
    def x(s,p):return pts(s.m,*p)[1][1] # ponta do pé, que é o ponto que não pode sair do lugar
    def apoio(s,t):
        u=np.clip(((t-.25)/.5-.45)/.55,0,1);h,k,f=s.pose(t);return h,k,f+s.fi*u*u*(3-2*u)
    def acha(s,t,alvo,df):
        f=lambda c:(lambda p:s.baixo((p[0],p[1],p[2]+df)))(s.pose(t,c))
        if f(0)>=alvo-1e-4:return 0
        a,b=0,95.
        for _ in range(30):
            c=(a+b)/2
            if f(c)>=alvo:b=c
            else:a=c
        return b
    def pisa(s,p):
        alvo=s.x0+(s.x1-s.x0)*p;a,b=.25,.75
        for _ in range(30):
            c=(a+b)/2
            if s.x(s.apoio(c))>alvo:a=c
            else:b=c
        return s.apoio((a+b)/2)
    def par(s,t): # L pisa em t=.25
        q=(t-.25)%1;p=(q%.5)/.5;ap=s.pisa(p);g=s.baixo(ap);ts=.75+.5*p;df=s.fi*max(0,1-p/.4)**2;h,k,f=s.pose(ts,s.acha(ts,g+s.folga*math.sin(math.pi*p)**.8,df));ar=(h,k,f+df)
        return (ar,ap) if q>=.5 else (ap,ar)
class Manca:
    """zumbi: a perna boa dá o passo grande, a ruim arrasta; cada pé de apoio continua travado no chão"""
    def __init__(s,corpo):
        s.B,s.R=Trava(corpo,'boa'),Trava(corpo,'ruim')
        for x,y in((s.B,s.R),(s.R,s.B)):
            fr=y.baixo(y.pose(.25));a,b=0,45.
            for _ in range(30):
                c=(a+b)/2;p=x.pose(.75)
                if x.baixo((p[0],p[1],p[2]+c))<fr:b=c
                else:a=c
            x.fi=(a+b)/2;x.x1=x.x(x.apoio(.75))
        s.dB,s.dR=s.B.x0-s.B.x1,s.R.x0-s.R.x1;s.S=s.dB+s.dR;s.q=s.dB/s.S
    def par(s,t): # L (boa) pisa em t=0; devolve pernas e fase de cada uma
        if t<s.q:X,Y,p=s.B,s.R,t/s.q
        else:X,Y,p=s.R,s.B,(t-s.q)/(1-s.q)
        ap=X.pisa(p);g=X.baixo(ap);ts=.75+.5*p;df=Y.fi*max(0,1-p/.4)**2;h,k,f=Y.pose(ts,Y.acha(ts,g+Y.folga*math.sin(math.pi*p)**.8,df));ar=(h,k,f+df);return (ap,ar) if t<s.q else (ar,ap)
def pernas(corpo,tipo,t):
    k=(repr(sorted(corpo.items())),tipo)
    if k not in _m:_m[k]=Manca(corpo) if tipo=='manca' else Trava(corpo,tipo)
    return _m[k].par(t)
if __name__=='__main__':
    import sys;sys.argv=['x','0']
    from anim import P_,perna
    import cv2
    c=P_['heroi']['corpo'];L=[]
    for n,(A,k0,k1,off,_) in list(CFG.items())[:2]:
        T=Trava(c,n);print(n,'ciclo px',round(T.S*4.2,2),'calcanhar',round(T.fi,1),'pe',np.round(T.m[2:],2).tolist())
        for modo in(0,1):
            im=np.full((190,1500,3),235,np.uint8);kk=[]
            for i in range(12):
                t=i/12;l,r=T.par(t) if modo else [(h+off,k,f) for h,k,f in(perna(t,A,k0,k1),perna(t+.5,A,k0,k1))]
                g=min(T.baixo(l),T.baixo(r));cx=60+i*122;hy=170+g*9;kk.append((round(l[1]),round(l[0])))
                for p,cor in((r,(170,150,130)),(l,(40,40,160))):
                    a=Rz(T.m[0],p[0]);b=a+Rz(T.m[1],p[0]+p[1]);u,v=pts(T.m,*p);P=[(int(cx+q[1]*9),int(hy-q[0]*9)) for q in(np.zeros(2),a,b,u,v)]
                    for q,w in zip(P,P[1:]):cv2.line(im,q,w,cor,5,cv2.LINE_AA)
            print(kk);L.append(im)
    cv2.imwrite('pau.png',np.vstack(L))
