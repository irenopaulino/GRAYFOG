# retoque a mao, ponto a ponto, por cima da base 3D. mesma camera. coordenadas da tela do jogo
import numpy as np;from PIL import Image,ImageDraw;from scipy import ndimage as nd
H,W,Y0=548,705,115;C=np.array(Image.open('base/lago.png').convert('RGB'));g=np.array(Image.open('base/planos.png'))//20;C0=C.copy();yy,xx=np.mgrid[:H,:W];Y=yy-Y0
hx=lambda c:np.array([int(c[i:i+2],16) for i in(0,2,4)],np.uint8)
def pol(P):q=Image.new('1',(W,H));ImageDraw.Draw(q).polygon([(a,b+Y0) for a,b in P],fill=1);return np.array(q)
def fio(P,l=1):q=Image.new('1',(W,H));ImageDraw.Draw(q).line([(a,b+Y0) for a,b in P],fill=1,width=l);return np.array(q)
def ret(x,y,w,h):m=np.zeros((H,W),bool);m[int(y)+Y0:int(y+h)+Y0,max(0,int(x)):int(x+w)]=True;return m
def p(m,c):C[m]=hx(c)
R=np.random.default_rng(6)
# ================= tira da base o carro e o saco antigos; entram as pecas novas no fim
ca=nd.binary_dilation(g==4,np.ones((3,3)));tp0=np.where((g==4).any(0),(g==4).argmax(0),0)
for x in np.where(ca.any(0))[0]:
    r_=np.where(ca[:,x])[0];t0=max(0,r_[0]-2);tr=g[t0,x]==3
    for y in r_:
        if y-Y0<203:g[y,x]=3 if tr else 0;C[y,x]=C[t0,x] if tr else hx('1f2a2d')
        else:g[y,x]=1;C[y,x]=hx('050706')
g[ret(312,150,42,53)&(g!=3)&(g!=9)&(g!=0)]=0
sa=nd.binary_dilation(g==5,np.ones((3,3)))&(g!=6)&(g!=9)
for y in range(H):
    for x in np.where(sa[y])[0]:
        j=x
        while j>340 and (sa[y,j] or g[y,j] in(5,6,7,9)):j-=1
        C[y,x]=C[y,j-2] if y-Y0<224 else hx('151a18');g[y,x]=1
# ================= HORIZONTE: ceu em 4 faixas redondas, duas fileiras de pinheiro inteiras, margem reta, reflexo espelhado
HZ=121;CEU=['4f6266','586c70','61777b','6b8285'];FD,FR=('4d6165','3f5257');AG=['4c6064','465a5f','40545a','3a4d53']
def pinho(m,x,yb,h,w):   # silhueta: andares de galho com a barra em dentes, cada um cobre o de baixo
    x=int(x);n=max(4,int(h/7));m[yb-h+Y0:yb+Y0,x]=True
    for i in range(n):
        a=yb-h+h*.06+(h*.92)*i/n;b=yb-h+h*.06+(h*.92)*(i+1.45)/n;l=1+w*((i+1)/n)**.9
        for y in range(int(a),min(yb,int(b)+1)):
            u=max(0,(y-a)/max(1,b-a));r=int(round(l*u**.85));dy=(y+i)%2;m[y+Y0,max(0,x-r+dy):x+r+1-dy]=True
        yb_=min(yb-1,int(b)+1)
        for k in range(-int(l),int(l)+1,3):m[min(yb-1,yb_)+Y0,min(W-1,max(0,x+k))]=True
T1=np.zeros((H,W),bool);T2=T1.copy()
for x in range(338,712,11):pinho(T1,x+R.integers(-2,3),HZ-2,int((25+13*np.sin(x*.021+1)+R.integers(-5,6))*(1 if x<450 or x>590 else .72)),6)
for x,h,w in((372,40,8),(389,54,10),(405,36,8),(424,62,11),(443,42,9),(459,26,7),(484,20,6),(505,24,6),(531,18,5),(556,24,6),(573,38,8),(588,58,10),(606,78,13),(625,54,10),(643,84,14),(662,60,11),(681,88,14),(700,66,12)):pinho(T2,x,HZ-2,h,w)
e=np.round(HZ-7-2.2*np.sin(np.arange(W)*.045)-1.5*np.sin(np.arange(W)*.13+1)).astype(int);T2|=(Y>=e[None])&(Y<HZ)
esc=C.astype(int).sum(2);# mata atras do carro: neblina, duas fileiras de pinheiro alto e mato rasteiro. sem furo
def alto(m,x,yb,h,w,se):
    r=np.random.default_rng(se);x=int(x);n=int(h/12);m[max(0,yb-h+Y0):yb+Y0,x:x+2]=True
    for i in range(n):
        a=yb-h+h*.95*i/n;l=(3+w*((i+1)/n)**.85)
        for s_ in(-1,1):
            l_=int(l*r.uniform(.72,1.12));y0=a+r.uniform(-2,2);q=r.uniform(.42,.58)
            for k in range(l_):
                u=k/l_;yt=y0+k*q-(2.5*max(0,u-.7)/.3);es=(1-u)*13+2+(k//3%2)*2;X=x+s_*k
                if 0<=X<W:m[max(0,int(yt)+Y0):max(0,int(yt+es)+Y0),X]=True
mata=(g==0)&(xx<372)&(esc<215)&(Y<HZ+26);mata=nd.binary_opening(mata,np.ones((2,2)));lb,_=nd.label(mata);q=np.bincount(lb.ravel());mata&=q[lb]>160
M1=np.zeros((H,W),bool);M2=M1.copy()
for i,(x,h,w) in enumerate(((20,190,22),(60,215,24),(118,205,24),(152,230,26),(196,200,24),(232,240,26),(272,205,24),(300,228,24),(330,170,20))):alto(M1,x,150,h,w,i)
for i,(x,h,w) in enumerate(((128,235,30),(205,218,30),(262,250,32),(312,196,28),(345,138,20))):alto(M2,x,158,h,w,i+40)
xa=np.arange(W);e1=np.round(112-6*np.sin(xa*.05)-3*np.sin(xa*.17+2)-2*((xa//3)%2)).astype(int);e2=np.round(140-5*np.sin(xa*.04+1)-3*np.sin(xa*.21)-2*((xa//2)%2)).astype(int)
e1=e1+np.round(np.clip((xa-318)/34.,0,1)**2*46).astype(int);e2=e2+np.round(np.clip((xa-300)/46.,0,1)**2*48).astype(int)
bor=np.where(yy-Y0<HZ+4,370,352);LE=(g==0)&(xx<bor);fo=np.zeros((H,W,3),np.uint8);fo[:]=hx('566a6e');fo[Y>40]=hx('5b6f73');fo[Y>85]=hx('506367')
fo[M1]=hx('46585d');m=(Y>=e1[None])&(xx<350);fo[m]=hx('3c4d52');fo[M2]=hx('33444a');li=M2&~np.roll(M2,1,0)&((xx//5)%3>0);fo[li]=hx('3f5358');m=(Y>=e2[None])&(xx<348);fo[m]=hx('28363a');m=(Y>=e2[None]+9)&(xx<340);fo[m]=hx('1f2a2d')
mata=LE&((xx<338)|M1|M2|((Y>=e1[None])&(xx<350)))
Z=(xx>=338)&~mata;C[mata]=fo[mata];ar=np.ones((H,W),int)
d=np.hypot((xx-565)/1.25,Y-38);cz=np.digitize(-d,[-175,-120,-72])
cena=np.zeros((H,W,3),np.uint8)
for i in range(4):cena[cz==i]=hx(CEU[i])
cena[T1&(Y<HZ)]=hx(FD);cena[T2]=hx(FR)
# luz fria so no lado de quem olha a lua, em um risco por andar
top=T2&~np.roll(T2,1,1)&(Y<HZ-9)&((Y//3)%2==0);cena[top]=hx('566b70')
# agua
for i,(a,b) in enumerate(((HZ,HZ+16),(HZ+16,HZ+36),(HZ+36,HZ+62),(HZ+62,400))):cena[(Y>=a)&(Y<b)]=hx(AG[i])
for y in range(HZ+1,HZ+70):
    k=y-HZ;s=HZ-1-int(k*1.15)+Y0;o=int(round(1.4*np.sin(y*.9)))*(k>10);l1=np.roll(T1[s],o);l2=np.roll(T2[s],o);i=0 if k<16 else 1 if k<36 else 2
    if k>14 and y%6==0:continue
    cena[y+Y0][l1]=hx(['45595d','405459','3b4e54'][i]);cena[y+Y0][l2]=hx(['3a4c51','374a4f','35474d'][i])
cena[ret(338,HZ,W,1)]=hx('6b8285');cena[ret(338,HZ+1,W,1)&(((xx//17)%3)>0)]=hx('586c70')
for a,b in((HZ+16,0),(HZ+36,1),(HZ+62,2)):   # passagem entre faixas: tracos deitados
    for k in range(16):l=int(R.integers(10,34));cena[ret(R.integers(338,W),a-1-R.integers(0,4),l,1)]=hx(AG[b+1]);cena[ret(R.integers(338,W),a+R.integers(0,4),l,1)]=hx(AG[b])
for k in range(34):y=int(HZ+5+R.random()*62);l=int(R.integers(8,22)*(1+(y-HZ)/50));cena[ret(565+R.normal()*(22+(y-HZ)*.6)-l/2,y,l,1)]=hx('6b8285' if k%2 and y<HZ+44 else '586c70')
quente=(C[...,0].astype(int)-C[...,2]>4)&(Y>HZ+40);u=(g==0)&Z&~quente;C[u]=cena[u]
# facho do farol sobre a agua: borda limpa
qm=np.zeros((H,W),bool);C[(g==0)&Z]=cena[(g==0)&Z];fr_=np.clip((xx-318)/250.,0,1)
for k,(co,al,fim) in enumerate((('4c5a58',1.,585),('626860',.68,535),('7f7a68',.40,480))):
    ub=np.clip((xx-318)/(fim-318.),0,1);cy=189+fr_*10;hw=(3+26*fr_*al)*np.sqrt(np.clip(1-ub**5,0,1))*al**.3;hw=np.round(hw);m=(g==0)&(xx>=318)&(xx<fim)&(np.abs(Y-np.round(cy))<=hw)&~((Y%7==3)&(k==0)&(xx>470));C[m]=hx(co);qm|=m
# ================= DECK redesenhado em perspectiva
def P(x,y,z):k=693/(11+y);return 352.5+x*k,92+(2.35-z)*k
DX=lambda y:4.30+(y-.7)*.20
# apaga o deck velho: continua a agua (ou o facho) da esquerda
for y in range(Y0+100,Y0+236):
    lin=g[y]==8
    for x in np.where(lin)[0]:
        j=x
        while j>340 and g[y,j]!=0:j-=1
        C[y,x]=C[y,j] if j>340 and qm[y,j] and x<560 else cena[y,x] if Y[y,x]<224 else hx('232a28')
dk=np.zeros((H,W),bool);livre=np.isin(g,(0,8,1))
def d_(m,c,al=True):
    m=m&livre;C[m]=hx(c)
    if al:dk[m]=True
def mix(a,b,t):return ''.join('%02x'%int(round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t)) for i in(0,2,4))
def tab(y0,y1,hw):
    a,b=P(DX(y0)-hw,y0,.34),P(DX(y0)+hw,y0,.34);c,e_=P(DX(y1)+hw,y1,.34),P(DX(y1)-hw,y1,.34);return [a,b,c,e_]
def peca(arq,E,q=.5):
    a=np.array(Image.open(arq).convert('RGBA')).astype(float).reshape(H,E,W,E,4).swapaxes(1,2).reshape(H,W,E*E,4);al=a[...,3:]/255;return (a[...,:3]*al).sum(2)/np.maximum(al.sum(2),1e-3),al.mean(2)[...,0]>=q
RB,am=peca('p_deck.png',3);am&=(Y<=233)&~np.isin(g,(6,9));t=np.clip((212-Y)/70.,0,1)[...,None]
RB=RB*1.38+4;cz_=RB.mean(2,keepdims=True);RB=RB*.62+cz_*.38*np.array([.97,1.,1.02]);C[am]=np.clip(RB,0,255).astype(np.uint8)[am];dk|=am
# reflexo dos postes: so nos tres da esquerda e da direita, embaixo do deck, na agua
for x in range(530,705):
    c_=np.where(am[:,x])[0]
    if len(c_) and c_[-1]-Y0<222 and c_[-1]-Y0>150:
        for k in range(1,16):
            y=c_[-1]+k
            if k%5<3 and y-Y0<222 and g[y,x] in(0,8) and not am[y,x]:C[y,x]=hx('2b3a40')
# ================= PEDRAS da beira: tampa clara, corpo, pe escuro
for x0,x1,y0,y1,qt in((655,705,205,240,0),(316,386,204,228,0),(0,95,280,320,0)):
    m=(g==10)&(xx>=x0)&(xx<x1)&(Y>=y0)&(Y<=y1);m=nd.binary_opening(m,np.ones((3,3)));tp=np.where(m.any(0),m.argmax(0),0);al=m.sum(0);v=(yy-tp[None])/np.maximum(1,al[None]);C[m]=hx('2c3634');C[m&(v>.72)]=hx('171d1c');C[m&(v<.42)]=hx('43524f');C[m&(yy-tp[None]<2)]=hx('6d8180')
    if qt:C[m&(xx<x0+22)&(v>.25)&(v<.75)]=hx('5a4a30')
# restos no chao: volta a cor da terra em volta
for x0,x1,y0,y1 in((590,665,234,262),(690,705,262,290)):
    
    for y in range(y0+Y0,y1+Y0):
        for x in range(x0,x1):
            if g[y,x] in(1,10,0):C[y,x]=C[y,x0-(4 if x0<680 else 3)] if g[y,x0-4]==1 else hx('2f342f')
m=ret(326,196,24,14)&np.isin(g,(1,10))&(C[...,0].astype(int)>C[...,2]);C[m]=hx('232a28')
# manchas de luz no chao, menos laranja
m=(g==1)&(C[...,0].astype(int)-C[...,2]>38);C[m]=(C[m]*.55+hx('2f342c')*.45).astype(np.uint8)
# ================= CARRO aprovado, de lado, e SACO: entram inteiros, sem risco por cima
cr=np.array(Image.open('../carro/carro.png').convert('RGBA'));CXa,CYa=12,235-cr.shape[0]+Y0;m=np.zeros((H,W),bool);m[CYa:CYa+cr.shape[0],CXa:CXa+cr.shape[1]]=cr[...,3]>127;q=np.zeros_like(C);q[CYa:CYa+cr.shape[0],CXa:CXa+cr.shape[1]]=cr[...,:3];C[m]=q[m];g[m]=4
RB,am=peca('p_saco.png',4);am&=~np.isin(g,(6,9));base_=np.where(am.any(0),H-1-am[::-1].argmax(0),0)
for x in np.where(am.any(0))[0]:C[base_[x]-1:base_[x]+3,x]=hx('050706')
C[am]=np.clip(RB*1.05+np.array([5,6,8]),0,255).astype(np.uint8)[am];g[am]=5
for nm,m in(('carro',g==4),('corpo',g==5)):
    m=nd.binary_closing(np.pad(m,5),iterations=3)[5:-5,5:-5];q=nd.binary_dilation(m,np.ones((3,3)))&~m;Image.fromarray(np.dstack([np.full((H,W,3),255,np.uint8),q.astype(np.uint8)*255])).save(f'c_{nm}.png')
# ---------- isto e so a ARTE. quem transforma em pixel art e o filtro (refiltro.py)
np.savez('arte.npz',C=C,C0=C0,g=g,dk=dk,mata=mata,Z=Z,d=d,cena=cena,qm=qm,T2=T2,T1=T1,M1=M1,M2=M2)
w=(np.array(Image.open('base/mascara.png'))>0)|((g==8)&(Y<222));w&=~dk;w&=~mata;Image.fromarray(w.astype(np.uint8)*255).save('mascara.png')
m=nd.binary_closing(np.pad(dk,5),iterations=3)[5:-5,5:-5];q=nd.binary_dilation(m,np.ones((3,3)))&~m;Image.fromarray(np.dstack([np.full((H,W,3),255,np.uint8),q.astype(np.uint8)*255])).save('c_deck.png')
