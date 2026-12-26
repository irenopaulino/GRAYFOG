"""chão visto de cima, em metros de verdade (42 pontos = 1 m); o jogo é que inclina, ponto a ponto, pela câmera"""
import cv2,numpy as np
c=cv2.imread('velho/v23/jogo/chao.png',-1)[:,:,:3];LX,LZ=2300,1250
def pal(a,k):
    X=cv2.cvtColor(a.reshape(-1,1,3).astype(np.float32)/255,cv2.COLOR_BGR2LAB).reshape(-1,3);cv2.setRNGSeed(1);_,_,P=cv2.kmeans(X[::7],k,None,(3,40,.1),3,cv2.KMEANS_PP_CENTERS);P=P[P[:,0].argsort()];return (cv2.cvtColor(P[:,None].astype(np.float32),cv2.COLOR_LAB2BGR)*255).round().astype(np.uint8)[:,0]
A=np.array([(134,104,78),(166,133,97),(190,157,114),(207,176,130),(221,192,146),(232,206,163)],np.uint8)[:,::-1];G=np.array([(50,60,62),(64,76,74),(80,92,86),(96,108,96),(112,124,106),(130,140,116),(150,156,132)],np.uint8)[:,::-1];print(A[:,::-1].tolist(),G[:,::-1].tolist())
g=np.random.default_rng(4)
def no(cx,cy,s=0):
    r=np.random.default_rng(s);z=r.random((LZ//cy+3,LX//cx+3)).astype(np.float32);return cv2.resize(z,None,fx=cx,fy=cy,interpolation=cv2.INTER_CUBIC)[:LZ,:LX]
def bl(cx,cy,s):return np.kron(np.random.default_rng(s).random((LZ//cy+1,LX//cx+1)),np.ones((cy,cx)))[:LZ,:LX].astype(np.float32)
yy,xx=np.mgrid[0:LZ,0:LX].astype(np.float32)
# clareira: estrada larga que atravessa e abre no meio
zc=690+26*np.sin(xx/230)+14*np.sin(xx/97+1);larg=150+150*np.exp(-((xx-1150)/520)**2)+18*np.sin(xx/71)+10*np.sin(xx/33+2);d=(np.abs(yy-zc)-larg)/38+(no(60,60,1)-.5)*1.7+(no(17,17,2)-.5)*1.1+(bl(5,5,3)-.5)*.75
mato=np.clip(d+.5,0,1)
# terra: manchas grandes, socos de luz, rastros de pneu e pedrinhas
t=.62+(no(120,90,5)-.5)*.75+(no(28,22,6)-.5)*.5+(bl(7,6,7)-.5)*.20
for o in(-46,46):
    k=np.abs(yy-zc-o-6*np.sin(xx/140));t-=np.exp(-(k/11)**2)*(.22+.14*(((xx//7)%2)*(k<8)))
s=.42+(no(90,70,10)-.5)*.7+(no(20,20,11)-.5)*.5+(bl(7,6,12)-.5)*.34
q=lambda v,P:P[np.clip((v*len(P)).astype(int),0,len(P)-1)]
def limpa(v,P):
    k=np.clip((v*len(P)).astype(int),0,len(P)-1).astype(np.uint8);z=k[::3,::3]
    for _ in range(2):z=cv2.medianBlur(z,3)
    return P[np.kron(z,np.ones((3,3),np.uint8))[:LZ,:LX]]
q=limpa
mato=np.kron(cv2.medianBlur((mato[::4,::4]>.5).astype(np.uint8),5),np.ones((4,4),np.uint8))[:LZ,:LX].astype(float)
sub=np.clip(s*.95-.10*np.clip(d-1.2,0,4),0,.99);im=np.where((mato>.5)[...,None],q(sub,G),q(np.clip(t,0,.99),A))
b=(mato>.5);e=b&~(cv2.erode(b.astype(np.uint8),np.ones((5,3),np.uint8))>0);im[e]=(im[e]*.72).astype(np.uint8)
for _ in range(420):
    x,y=int(g.uniform(4,LX-8)),int(g.uniform(4,LZ-8))
    if b[y,x]:continue
    w=int(g.choice([2,3,3,4,6]));h=max(2,w*3//4);im[y+1:y+1+h,x:x+w+1]=A[0];im[y:y+h,x:x+w]=A[5] if g.random()<.5 else G[3];im[y:y+1,x:x+w]=A[5]
for _ in range(160):
    x,y=int(g.uniform(4,LX-8)),int(g.uniform(4,LZ-8));im[y:y+2,x:x+int(g.integers(2,5))]=[(38,58,92),(48,80,120),(40,48,66)][int(g.integers(3))]
np.save('g3/mato.npy',d);cv2.imwrite('g3/img/chao.png',im);small=cv2.resize(d,(LX//10,LZ//10));open('g3/mato.json','w').write(__import__('json').dumps([''.join(chr(48+int(np.clip((v+3)*8,0,60))) for v in r) for r in small]))
cv2.imwrite('zz.png',im[350:1050,700:1700])
