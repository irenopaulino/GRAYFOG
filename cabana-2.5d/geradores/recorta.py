import cv2,numpy as np
R=cv2.imread('referencias/fc4166ce-image.jpg')
S=cv2.resize(cv2.medianBlur(R,3),(368,368),interpolation=cv2.INTER_AREA);L=cv2.cvtColor(S,cv2.COLOR_BGR2GRAY).astype(int);B=S[:,:,0].astype(int)-S[:,:,2]
def solid(m,k=5):
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)))
    n,l,st,_=cv2.connectedComponentsWithStats(m);m=np.isin(l,[i for i in range(1,n) if st[i,4]>30])
    c,_=cv2.findContours(m.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);return m,c
def salva(n,x0,x1,y0,y1,m,limp=()):
    I=S.copy();o=np.dstack([I,m.astype(np.uint8)*255])[y0:y1,x0:x1];cv2.imwrite(f'cen/{n}.png',o);return o
# perto: tudo que é escuro, com a folhagem clara que fica entre os escuros
perto=(L<56);md,_=solid(perto,7)
D=salva('dir',235,368,0,300,md);E=salva('esq',0,130,0,300,md)
meio=(L<92)&(L>30);mm,_=solid(meio,3);M=salva('mei',112,205,60,290,mm)
far=(L<134);mf,_=solid(far,3);F=salva('lon',185,262,75,290,mf)
bg=lambda o:np.where(o[:,:,3:]>0,o[:,:,:3],np.uint8([200,120,220]))
h=300;q=[np.vstack([bg(o),np.full((h-o.shape[0],o.shape[1],3),255,np.uint8)]) for o in(E,D,M,F)]+[S[:300]]
z=np.hstack(q);cv2.imwrite('zz.png',cv2.resize(z,None,fx=2.3,fy=2.3,interpolation=0))
