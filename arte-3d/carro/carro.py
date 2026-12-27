# Mustang fastback 68 de perfil, pensado direto no tamanho final: 63 pontos por metro. frente para a direita.
import numpy as np;from PIL import Image,ImageDraw
P=63;S=6;MX,MZ=4.95,1.50;W,H=int(MX*P),int(MZ*P);w,h=W*S,H*S;X0=.13   # X0: folga na frente do para-choque
hx=lambda c:tuple(int(c[i:i+2],16) for i in(0,2,4))
L=['000000'];C={}
def cor(n,*c):C[n]=[len(L)+i for i in range(len(c))];L.extend(c)
cor('tinta','080b11','0f1620','182433','25364a','3a5068','5f788c','9db0b8')
cor('vidro','0b1014','18222a','2a3942','4b5f68','83979c')
cor('cromo','14181b','3a4346','6d7a7c','a9b5b3','e4e8de')
cor('pneu','07080a','121416','1f2325','33393b')
cor('roda','0d0f11','2b3032','565f61','8b9694','c5ccc6')
cor('luz','b0701f','f0bd58','fff3cc');cor('verm','3c0d12','8a1c24','d8443a');cor('amb','8a5518','d9942e')
im=np.zeros((h,w),np.uint8);yy,xx=np.mgrid[:h,:w];Z=MZ-(yy+.5)/(P*S)-.05;X=MX-X0-(xx+.5)/(P*S)      # X: metros a partir da frente
def curva(p,x):
    p=np.array(p,float);a,b=p[:,0],p[:,1];d=np.diff(b)/np.diff(a);m=np.r_[d[0],np.where(d[1:]*d[:-1]>0,2*d[1:]*d[:-1]/(d[1:]+d[:-1]+1e-12),0),d[-1]];i=np.clip(np.searchsorted(a,x)-1,0,len(a)-2);q=np.clip((x-a[i])/(a[i+1]-a[i]),0,1);D=a[i+1]-a[i]
    return (2*q**3-3*q**2+1)*b[i]+(q**3-2*q**2+q)*D*m[i]+(-2*q**3+3*q**2)*b[i+1]+(q**3-q**2)*D*m[i+1]
def poli(P_,n=0):
    q=Image.new('1',(w,h));ImageDraw.Draw(q).polygon([((MX-X0-x)*P*S,(MZ-.05-z)*P*S) for x,z in P_],fill=1);return np.array(q)
def fio(P_,l):
    q=Image.new('1',(w,h));ImageDraw.Draw(q).line([((MX-X0-x)*P*S,(MZ-.05-z)*P*S) for x,z in P_],fill=1,width=int(l*S),joint='curve');return np.array(q)
def poe(m,n,t):im[m]=(np.array(C[n],np.uint8)[np.clip(t,0,len(C[n])-1).astype(int)] if np.ndim(t)==0 else np.array(C[n],np.uint8)[np.clip(t[m],0,len(C[n])-1).astype(int)])
RF,RR=.905,3.645;RZ=.325
# contornos em metros
TOPO=[(0,.775),(.05,.812),(.25,.845),(.7,.885),(1.2,.918),(1.56,.945),(3.0,.985),(3.6,1.0),(4.2,.955),(4.50,.925),(4.60,.935),(4.66,.90)]
OMB=[(0,.745),(.05,.775),(.3,.805),(.8,.838),(1.4,.862),(2.2,.878),(2.8,.892),(3.3,.925),(3.7,.935),(4.2,.905),(4.55,.88),(4.66,.865)]
TETO=[(1.50,.93),(1.60,.985),(1.85,1.125),(2.08,1.238),(2.25,1.287),(2.55,1.315),(2.85,1.312),(3.15,1.275),(3.5,1.195),(3.9,1.085),(4.25,.985),(4.50,.925)]
T,O=curva(TOPO,X),curva(OMB,X);TE=curva(TETO,X)
baixo=np.where(X<.55,.30-.0*X,np.where(X>4.1,.30+(X-4.1)*.10,.225))
frente=np.where(Z>.52,.035*np.clip((.80-Z)/.28,0,1)*0+(.79-np.clip(Z,.5,.79))*.18,.05+(.52-Z)*.55);tras=4.66-np.where(Z>.62,(Z-.62)*.10,(.62-Z)*.30)
corpo=(Z<=T)&(Z>=baixo)&(X>=frente)&(X<=tras);cab=(Z<=TE)&(Z>=.86)&(X>=1.50)&(X<=4.5)
arco=lambda c,r,k=1.:((X-c)**2+((Z-RZ)/k)**2<r*r)
# ---- sombra embaixo e caixas de roda

dentro=(X>.95)&(X<3.6)&(Z>.155)&(Z<.5);poe(dentro,'pneu',0)
# ---- lataria: a inclinacao de cada altura decide o que ela reflete
d=O-Z;e=np.where(Z>O,40+45*np.clip((Z-O)/np.maximum(T-O,.01),0,1),0.)
anca=np.exp(-((X-3.62)/.55)**2);para=np.exp(-((X-.75)/.6)**2)
VIN=curva([(0,.655),(.6,.675),(1.6,.685),(2.7,.70),(3.05,.72),(4.66,.70)],X);BAI=curva([(0,.45),(1.4,.45),(2.6,.465),(3.02,.50),(4.66,.47)],X)
e=np.where((Z<=O),np.interp(d,[0,.035,.09,.15],[42,30,14,5]),e);meio=(Z<VIN)&(Z>BAI)&(X>1.0)&(X<3.05)
sob=(Z<=VIN)&(Z>VIN-.030)&(X<3.05);e=np.where(sob,-30,e);e=np.where((Z<=VIN-.03)&(Z>BAI+.03),2-10*(VIN-Z)/.25,e);e=np.where((Z<=BAI+.03)&(Z>BAI),24,e);e=np.where(Z<=BAI,-14-70*np.clip(BAI-Z,0,.3),e)
fora=(X>=3.05)|(X<=.0);e=np.where(fora&(Z<=O),np.interp(d,[0,.035,.10,.18,.30,.45,.62],[42,30,17,6,-3,-16,-34]),e)
e=e+9*anca*(Z<O)*(d<.2)+4*para*(Z<O)*(d<.16)
t=np.digitize(e,[-24,-9,3.5,13,27,52])
# o reflexo do ceu no ombro afina nas pontas e quebra na coluna da porta: em bloco, nao em risco
bril=np.interp(X,[.0,.18,.5,1.5,1.62,2.5,2.98,3.2,3.7,4.3,4.6],[-.5,.1,.6,.7,.25,.5,.3,.7,1.,.45,-.6]);t=np.where((t>=5)&(bril<.2),4,t);t=np.where((Z>O)&(X>4.4),np.minimum(t,5),t)
t=np.where(X<.10,np.minimum(t,2+(Z>.7)),t);t=np.where((X>4.58),np.minimum(t,2),t)
poe(corpo,'tinta',t)
# cabine
te=np.where(TE-Z<.022,6,np.where(TE-Z<.045,5,np.where(TE-Z<.085,4,3)));te=np.where(X>2.95,np.where(TE-Z<.024,6,np.where(TE-Z<.055,5,np.where(TE-Z<.13,4,np.where(TE-Z<.24,3,2)))),te);te=np.where((X>3.75)&(te==6),5,te);te=np.where(X<2.10,np.where(TE-Z<.03,3,2),te)
c2=cab&(Z>T-.012);poe(c2,'tinta',te);poe(cab&(Z<=T+.01)&(Z>T-.02)&(X>1.6),'tinta',2)
# para-brisa: uma fatia fina de vidro na frente da coluna
pb=poli([(1.545,.955),(2.13,1.262),(2.20,1.262),(1.66,.955)]);poe(pb,'vidro',3);poe(poli([(1.50,.93),(2.10,1.262),(2.14,1.27),(1.56,.94)]),'vidro',4)
# vidro da porta: escuro, com a neblina do outro lado, banco e volante em silhueta
G=[(1.76,.958),(2.20,1.225),(2.34,1.252),(2.72,1.258),(2.86,1.245),(2.965,.972)];gl=poli(G);poe(gl,'vidro',2)
ot=gl&poli([(1.86,.99),(2.22,1.205),(2.70,1.225),(2.82,.99)]);poe(ot,'vidro',3)
poe(gl&poli([(2.40,.9),(2.36,1.03),(2.40,1.12),(2.50,1.14),(2.57,1.10),(2.62,.9)]),'vidro',1);poe(gl&poli([(2.70,.9),(2.67,1.04),(2.72,1.10),(2.80,1.09),(2.9,.9)]),'vidro',1);poe(gl&fio([(1.99,.93),(2.07,1.055)],2.2),'vidro',1);poe(gl&(Z<.995),'vidro',1)
poe(gl&poli([(2.20,1.3),(2.27,1.3),(2.06,.94),(1.97,.94)]),'vidro',4);poe(gl&poli([(2.32,1.3),(2.345,1.3),(2.14,.94),(2.11,.94)]),'vidro',4)
poe(fio(G+[G[0]],1.15),'cromo',2);poe(fio([G[1],G[2],G[3],G[4]],1.15),'cromo',3);poe(fio([G[5],G[0]],1.15),'cromo',4)
# grelha da coluna de tras: quatro talhos
for i in range(4):
    a=3.10+i*.085;poe(poli([(a,1.005),(a-.035,1.165-i*.022),(a+.005,1.165-i*.022),(a+.042,1.005)]),'tinta',0);poe(poli([(a+.042,1.005),(a+.005,1.165-i*.022),(a+.018,1.165-i*.022),(a+.056,1.005)]),'tinta',5)
# entrada de ar atras da porta
poe(poli([(3.05,.735),(3.20,.70),(3.17,.60),(3.05,.52),(3.02,.60)]),'tinta',0);poe(fio([(3.055,.74),(3.21,.70),(3.18,.60)],1.1),'tinta',5)
# portas
for q in([(1.60,.90),(1.615,.70),(1.60,.45),(1.55,.27)],[(2.975,.93),(2.985,.72),(2.955,.45),(2.93,.27)]):poe(fio(q,1.)&corpo&~cab,'tinta',0);poe(fio([(a-.017,b) for a,b in q[:2]],1.)&corpo&~cab,'tinta',4)
poe(poli([(2.70,.815),(2.86,.82),(2.86,.795),(2.70,.79)]),'cromo',4);poe(poli([(2.70,.795),(2.86,.80),(2.86,.78),(2.70,.775)]),'cromo',1)
# soleira cromada
poe(poli([(1.32,.262),(3.24,.262),(3.24,.232),(1.32,.232)]),'cromo',3);poe(poli([(1.32,.236),(3.24,.236),(3.24,.218),(1.32,.218)]),'cromo',1)
# ---- rodas
for c,r in((RF,.378),(RR,.378)):
    a=arco(c,r)&(Z>.15)&corpo;poe(arco(c,r+.022)&corpo&(Z>.26),'tinta',np.where(Z>RZ+.24,5,np.where(Z>RZ+.05,4,2)));poe(a,'pneu',0)
    R_=np.hypot(X-c,Z-RZ);A=np.arctan2(Z-RZ,-(X-c));poe(R_<.325,'pneu',1);poe((R_<.325)&(R_>.30)&(A>.5)&(A<2.75),'pneu',3);poe((R_<.262)&(R_>.232),'pneu',2)
    poe(R_<.222,'roda',np.where(A>0,3,1));poe((R_<.222)&(R_>.196)&(A>.6)&(A<2.5),'roda',4);poe(R_<.186,'roda',0)
    for i in range(5):
        g=np.pi/2+i*2*np.pi/5;u=(-(X-c))*np.cos(g)+(Z-RZ)*np.sin(g);v=-(-(X-c))*np.sin(g)+(Z-RZ)*np.cos(g);b=(u>0)&(u<.20)&(abs(v)<.036-.05*u*0+.012*(u>.15));poe(b,'roda',np.where(v*np.cos(g)>0.004,3,2))
    poe(R_<.062,'roda',2);poe(np.hypot(X-c-.0,Z-RZ-.008)<.042,'roda',4);poe(np.hypot(X-c,Z-RZ+.022)<.026,'roda',1)
# ---- frente: bico, farol aceso, para-choque
poe(poli([(.0,.775),(.12,.79),(.14,.56),(.06,.53),(.03,.56)]),'tinta',2);poe(poli([(-.01,.79),(.16,.825),(.16,.795),(-.01,.76)]),'tinta',4)
poe(poli([(-.005,.735),(.075,.75),(.095,.585),(.03,.575),(.005,.60)]),'cromo',3);poe(poli([(-.035,.70),(.045,.725),(.055,.61),(-.02,.60),(-.045,.65)]),'luz',1);poe(poli([(-.045,.69),(.02,.705),(.025,.62),(-.035,.615)]),'luz',2)
def choque(Q,H_):
    m=poli(Q);poe(m,'cromo',2);a,b=H_;zc=curva([(q[0],q[1]) for q in sorted(a)],X);poe(m&(Z>zc-.022),'cromo',4);poe(m&(Z<=zc-.045)&(Z>zc-.075),'cromo',1);poe(m&(Z<=zc-.075),'cromo',3)
choque([(-.075,.50),(-.05,.535),(.10,.525),(.50,.505),(.515,.44),(.12,.425),(-.05,.42),(-.08,.45)],([(-.08,.52),(-.04,.535),(.1,.525),(.5,.505)],0))
choque([(4.735,.55),(4.71,.585),(4.55,.58),(4.14,.565),(4.12,.50),(4.55,.485),(4.71,.475),(4.74,.50)],([(4.12,.565),(4.55,.58),(4.71,.585),(4.74,.56)],0))
poe(poli([(.33,.60),(.43,.60),(.43,.57),(.33,.57)]),'amb',1);poe(poli([(4.28,.66),(4.38,.66),(4.38,.63),(4.28,.63)]),'verm',1)
poe(poli([(4.625,.83),(4.665,.83),(4.67,.64),(4.63,.64)]),'verm',1);poe(poli([(4.645,.80),(4.67,.80),(4.67,.72),(4.645,.72)]),'verm',2)
poe(poli([(4.28,.345),(4.60,.33),(4.60,.285),(4.28,.30)]),'cromo',2);poe(poli([(4.52,.335),(4.62,.33),(4.62,.285),(4.52,.29)]),'cromo',3)
# retrovisor e antena
poe(poli([(1.80,1.035),(1.93,1.035),(1.945,.985),(1.90,.965),(1.81,.975)]),'cromo',3);poe(poli([(1.80,1.035),(1.93,1.035),(1.93,1.018),(1.80,1.018)]),'cromo',4)
# ---- um ponto da tela = a cor que mais aparece nele
B=im.reshape(H,S,W,S).transpose(0,2,1,3).reshape(H,W,-1);n=len(L);ct=np.stack([(B==k).sum(2) for k in range(n)],2);ct[...,0]=np.where(ct[...,0]>S*S/2,99,0);o=ct.argmax(2)
# tira ponto sozinho: vira a cor mais comum em volta
FIX=set(C['luz']+C['verm']+C['amb']+C['cromo']+C['roda'])
for _ in range(2):
    q=o.copy()
    for y in range(1,H-1):
        for x in range(1,W-1):
            v=o[y,x]
            if v and v not in FIX and v not in(o[y-1,x],o[y+1,x],o[y,x-1],o[y,x+1]):V=[k for k in o[y-1:y+2,x-1:x+2].ravel() if k!=v];q[y,x]=max(set(V),key=V.count)
    o=q
A=np.array([hx(c) for c in L],np.uint8)[o];A=np.dstack([A,np.where(o>0,255,0).astype(np.uint8)]);A[(o==0)]=0;Image.fromarray(A).save('carro.png');print(W,H,len(np.unique(o)))
Image.fromarray(A).resize((W*4,H*4),0).save('z.png');bg=Image.new('RGB',(W*4,H*4),(101,113,112));z=Image.open('z.png');bg.paste(z,(0,0),z);bg.save('zb.png')
