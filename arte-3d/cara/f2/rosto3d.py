# igual ao carro: 3D iluminado -> media por ponto -> cores da paleta. nada desenhado na mao
import numpy as np,sys;from PIL import Image;import c3
h=lambda c:[int(c[i:i+2],16) for i in(0,2,4)]
COR={1:(178,130,107),2:(58,50,45),3:(112,82,68),4:(26,21,19),5:(8,7,8)}
CORES=('0d0e11','171416','272120','302c2b','3b2b28','47413e','4b322b','5a4238','6f5449','7a5747','8f6a58','9b7a69','ab8066','bb9a86','c9a386');RAMPA=np.array([h(c) for c in CORES],float)
def cab(yaw,barba,px,cy,n=16,ang=0,cx=13.4):
    c3.BARBA=barba;m,I,ol=c3.rende(ang=ang,yaw=yaw,n=n,px=px,cx=cx,cy=cy)
    L=np.array([.62,.42,.62]);L/=np.linalg.norm(L);N=I[...,:3];k=(.27+.92*np.clip(N@L,0,1))*(.36+.64*I[...,3])
    borda=np.clip(-N[...,0]*.9+N[...,1]*.45-.45,0,1)*(1-np.clip(N[...,2],0,1))   # luar por tras
    C=np.zeros(m.shape+(3,))
    for a,v in COR.items():C[m==a]=v
    if barba=='curta':C[m==3]=(94,74,63)
    R=C*k[...,None]*1.12+borda[...,None]*np.array([70,84,88])*(m>0)[...,None]
    H,W=30,30;b=lambda q:q.reshape(H,n,W,n,-1).transpose(0,2,1,3,4).reshape(H,W,n*n,-1)
    M=b((m>0).astype(float));s=M.sum(2);R=(b(R)*M).sum(2)/np.maximum(s,1);op=s[...,0]>=n*n*.5
    # contraste local, como nitidez de lente: segura olho e boca sem desenhar
    from scipy.ndimage import gaussian_filter as g
    w=op.astype(float);bl=np.stack([g(R[...,i]*w,1.3)/np.maximum(g(w,1.3),1e-3) for i in range(3)],-1);R=np.clip(R+.32*(R-bl),0,255)
    q=(((R[...,None,:]-RAMPA)*[.9,1.2,.8])**2).sum(-1).argmin(-1);nn=(b(N)*M).sum(2);nn/=np.linalg.norm(nn,axis=-1,keepdims=True)+1e-9
    y,x=np.mgrid[0:H,0:W];pesc=(x<14)&(y>14)|(y>18)
    return q,op,pesc,nn
