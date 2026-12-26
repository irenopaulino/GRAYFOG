from base import *
import json,sys
P={}
for a in('cima','terreo','baixo','teto','fora'):
    for q in json.load(open(f'cab2/{a}.json')):
        w,h=(880,130) if a=='teto' else (440,290) if a=='fora' else (880,224)
        P[a,q],_=blocos(f'{a}_{q}',w,h,n=44,passo=5.,min_=6,linha=.66,brilho=1.0);cv2.imwrite(f'cab2/p_{a}_{q}.png',P[a,q])
def cola(D,S,x,y,fl=0):
    if fl:S=S[:,::-1]
    h,w=S.shape[:2];x0=max(0,-x);y0=max(0,-y);S=S[y0:,x0:];y=max(0,y);x=max(0,x);h=min(S.shape[0],D.shape[0]-y);w=min(S.shape[1],D.shape[1]-x);m=S[:h,:w,3]>0;D[y:y+h,x:x+w][m]=S[:h,:w][m]
T=np.zeros((790,880,4),np.uint8);T[:]=(48,42,40,255);cola(T,P['teto','fundo'],0,0)
M=json.load(open('inv/img/meta.json'))['heroi'];HR=cv2.imread('inv/img/heroi.png',-1)
def hero(x,z,k,a='idle',f=0,fl=0,up=0):
    n=M[a][0]+f;s=HR[n//10*104:n//10*104+104,n%10*124:n%10*124+124];cola(T,s,x-(62 if not fl else 61),118+k*224+(258+z-130)-96-up,fl)
for i,a in enumerate(('cima','terreo','baixo')):
    for q in json.load(open(f'cab2/{a}.json')):cola(T,P[a,q],0,118+i*224)
hero(230,40,0);hero(480,30,0,'walk',4);hero(640,30,0,'walk',9);hero(170,45,1,'walk',3);hero(362,38,1,'walk',12);hero(560,30,1);hero(790,40,1);hero(460,40,2);hero(740,30,2,'walk',5)
cv2.imwrite('cab2/tudo.png',T);cv2.imwrite('zz.png',cv2.resize(T[:,:,:3],None,fx=2,fy=2,interpolation=0))
