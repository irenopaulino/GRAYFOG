"""objetos na mesma escala: 1.25x"""
import json,glob,os
from pix import *
O={};A=dict(barril=(48,60,44),caixa=(76,70,48),poste=(110,390,365),tronco=(120,96,60),pinho0=(250,580,535),pinho1=(270,500,455),pinho2=(230,410,370),moita5=(120,96,66),**{f'moita{k}':(72,64,44) for k in range(5)})
for n,(w,h,ay) in A.items():
    f=f'g3/ob/{n}.png'
    if not os.path.exists(f):print('falta',n);continue
    s=cv2.imread(f,-1);W,H=round(w*1.25),round(h*1.25);al=s[:,:,3:].astype(np.float32)/255;c=s[:,:,:3].astype(np.float32)*al;B=cv2.resize(al,(W,H),interpolation=cv2.INTER_AREA);C=cv2.resize(c,(W,H),interpolation=cv2.INTER_AREA)/np.maximum(B,1e-3)[...,None];m=B>(.34 if n[0] in'pm' and n!='poste' else .45);L=lab(C.clip(0,255));veg=n[:5] in('pinho','moita')
    if veg:
        # folhagem em manchas de 3x2, nos verdes da mata aprovada
        q=lambda z:cv2.resize(cv2.resize(z,(max(1,W//3),max(1,H//2)),interpolation=cv2.INTER_AREA),(W,H),interpolation=0);l=.55*q(L[:,:,0])+.45*L[:,:,0];p=np.percentile(l[m],[4,50,96]);t=np.interp(l,p,[0,.45,1]);Z=[(26,25,33),(35,36,43),(46,54,60),(66,83,90),(88,106,104),(116,132,120)] if n[0]=='p' else [(44,54,56),(64,76,74),(80,92,86),(100,112,98),(130,140,112),(158,162,128)]
        rg=np.random.default_rng(3).random((H//2+1,W//3+1));rg=np.kron(rg,np.ones((2,3)))[:H,:W];k=np.clip((t**1.15*6+(rg-.5)*.7).astype(int),0,5);o=np.array(Z,np.uint8)[k][:,:,::-1]
    else:
        v=L[:,:,0][m];p=np.percentile(v,[6,50,94]);L[:,:,0]=np.interp(L[:,:,0],[0,*p,100],[2,7,32,60,88]);L[:,:,1:]*=1.2;cv2.setRNGSeed(1);_,lb,P=cv2.kmeans(L[m].astype(np.float32),16,None,(3,60,.1),3,cv2.KMEANS_PP_CENTERS);z=np.zeros_like(L);z[m]=P[lb[:,0]];e=m&~(cv2.erode(np.pad(m,1).astype(np.uint8),np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8))[1:-1,1:-1]>0);z[e]=z[e]*np.array([.3,.5,.4])+np.array([2,0,0]);o=unlab(z)
    ys,xs=np.where(m);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;cv2.imwrite(f'g3/img/{n}.png',np.dstack([o,m.astype(np.uint8)*255])[y0:y1,x0:x1]);O[n]=[round(w*.625-float(x0),1),round(ay*1.25-float(y0),1)]
for k in(1,2):
    i=cv2.imread(f'velho/v23/jogo/copa{k}.png',-1);i=i[:np.where((i[:,:,3]>0).any(1))[0].max()+1];cv2.imwrite(f'g3/img/copa{k}.png',i);O[f'copa{k}']=[i.shape[1]/2,i.shape[0]-3]
O={k:v+[1.0 if k[:4]=='copa' else 1.25] for k,v in O.items() if k[:5]!='pinho'}
json.dump(O,open('g3/img/ob.json','w'));print(O)
F=np.full((700,1500,3),(108,140,150),np.uint8);x=5
for n in[]:
    i=cv2.imread(f'g3/img/{n}.png',-1);h,w=i.shape[:2]
    if x+w>1495:break
    F[690-h:690,x:x+w]=np.where(i[:,:,3:]>0,i[:,:,:3],F[690-h:690,x:x+w]);x+=w+6
cv2.imwrite('zz.png',F)
