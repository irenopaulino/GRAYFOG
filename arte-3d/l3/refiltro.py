# passa o filtro de novo em cima da arte retocada: 1) devolve a luz continua  2) paleta por plano  3) duas cores + quanto de cada (micropixel)
import numpy as np,sys;from PIL import Image;from scipy import ndimage as nd;from scipy.cluster.vq import kmeans2
D=np.load('arte.npz');C,C0,g,dk,mata,Z,d,cena,qm,T1,T2,M1,M2=[D[k] for k in('C','C0','g','dk','mata','Z','d','cena','qm','T1','T2','M1','M2')]
mata=mata&(g==0);H,W=g.shape;Y0=115;yy,xx=np.mgrid[:H,:W];Y=yy-Y0.__int__();HZ=121;hx=lambda c:np.array([int(c[i:i+2],16) for i in(0,2,4)],float)
b=np.array(Image.open('base/lago_b.png').convert('RGB')).astype(float);f=np.array(Image.open('base/lago_f.png').convert('L'))/240.;f=np.minimum(f,1)[...,None]
A=C.astype(float);mu=(C!=C0).any(2);A=np.where(mu[...,None],A,C0*f+b*(1-f))
igual=lambda cs:np.any([np.abs(C.astype(int)-hx(c)).sum(2)==0 for c in cs],0)
def rampa(t,ps,cs):cs=np.array([hx(c) for c in cs]);return np.stack([np.interp(t,ps,cs[:,i]) for i in range(3)],-1)
# ---- NOITE: luz so na nevoa da lua e no farol; o resto cai ate o preto
g[(g==8)&~dk]=0;Yf=Y.astype(float);esq=np.clip((xx-60)/300.,0,1)
CEU=lambda:rampa(-np.hypot((xx-560)/1.15,(Y-52)*1.05),[-400,-280,-190,-120,-66,-18],['0b0d10','191d21','2b3438','465a5d','70887f','b9cab7'])
ceu=igual(['4f6266','586c70','61777b','6b8285'])&(g==0)&Z&(Y<HZ);cc=CEU();A[ceu]=cc[ceu]
br=np.exp(-((xx-560)/88.)**2)*np.exp(-np.maximum(0,Y-HZ)/62.);velha=rampa(Yf,[121,140,165,200,240],['50656a','485c61','3f5359','37494f','2f4046']);nova=rampa(Yf,[121,140,165,200,240],['323e41','29343a','1e252a','12161a','090b0e'])+br[...,None]*np.array([52,66,58])
nova=nova*(np.clip((xx-348)/75.,0,1)**.8)[...,None]+np.array([10,19,23.])*np.clip((178-Y)/40.,0.1,1)[...,None]*(1-np.clip((xx-348)/75.,0,1))[...,None]
rl=np.random.default_rng(21);LU=np.zeros((H,W));
for q in range(150):
    y=int(HZ+2+82*rl.random()**1.25);k=(y-HZ)/84.;L_=int(rl.uniform(5,14)*(1+1.5*k));x=int(560+rl.normal()*(9+30*k)-L_/2);v_=(1-.55*k)*rl.uniform(.55,1.)
    if x>338:LU[y+Y0,x:min(W,x+L_)]=np.maximum(LU[y+Y0,x:min(W,x+L_)],v_)
nova=nova*(1-LU[...,None]*.8)+hx('b6c7b4')*LU[...,None]*.8
agua=igual(['4c6064','465a5f','40545a','3a4d53'])&~dk&(Y>=HZ)&Z;fa=igual(['4c5a58','626860','7f7a68'])&(g==0);sob=(g==0)&Z&~dk&(Y>=165)&(A.sum(2)>200)&~fa&~agua&(xx>500);rs=(g==0)&Z&~dk&(Y>=HZ)&~agua&~fa;A[rs]=(A*np.clip(nova/velha,0,1.05))[rs];A[agua]=nova[agua];A[sob]=nova[sob]
# pinheiros do fundo: silhueta quase preta, so o pe some na nevoa
pf=T2&Z&(Y<HZ)&(g==0);v=np.clip((Y-70)/51.,0,1)**2*np.exp(-((xx-560)/130.)**2);A[pf]=(hx('1c2226')*(1-v[...,None]*.42)+hx('70887f')*v[...,None]*.42)[pf];p1=T1&~T2&Z&(Y<HZ)&(g==0);A[p1]=(hx('3d4a4d')*.55+cc*.45)[p1]
# mata: nevoa fria no meio, preto embaixo e na esquerda
fb=np.clip((xx-270)/68.,0,1)[...,None]*np.clip((112-Y)/30.,0,1)[...,None];m=mata;fz=rampa(Yf,[-115,-20,50,105,140],['2a3438','425256','6a8079','7d9488','505e5f'])*(.66+.34*esq[...,None]);fz=fz*(1-fb)+cc*fb;A[m]=fz[m]
m=M1&mata;A[m]=(rampa(Yf,[-115,20,110],['20282c','36444a','4a5d60'])*(.66+.34*esq[...,None]))[m];m=M2&mata;A[m]=(rampa(Yf,[-115,40,140],['101316','161a1e','1c2226']))[m]
m=igual(['3c4d52'])&mata;A[m]=(rampa(Yf,[105,150],['252d32','15191d']))[m];m=igual(['28363a','1f2a2d'])&mata;A[m]=(rampa(Yf,[134,158],['101216','000000']))[m]
A[g==3]=np.where(A[g==3].mean(1,keepdims=True)>36,A[g==3]*.3,0)
u=np.clip((xx-318)/270.,0,1);cy=189+u*10;hw=4+27*u;v=np.exp(-((Y-cy)/(hw*.62))**2)*np.clip(1-u,0,1)**.7*.82;A[fa]=(nova*(1-v[...,None])+hx('d8c79a')*v[...,None])[fa]
# chao: claro so no meio, onde estao as pistas; preto na frente, embaixo do carro e nas pontas
ch=(g==1)|(g==10);lz=np.exp(-((xx-455)/175.)**2-((Y-238)/62.)**2);lz=np.maximum(lz,.55*np.exp(-((xx-350)/120.)**2-((Y-262)/40.)**2));marr=ch&(xx>540)&(Y<246)&(A[...,0]>A[...,2]+6);A[marr]=hx('2b302c');A[ch]=(A*(np.clip(.06+1.02*lz,0,1))[...,None])[ch]
tq=np.exp(-(np.maximum(0,xx-352)/105.)**2-(np.maximum(0,352-xx)/38.)**2-((Y-232)/17.)**2);fr_=np.exp(-((xx-590)/85.)**2-((Y-246)/26.)**2);A[ch]=(A.mean(2,keepdims=True)*np.array([1.08,1.02,.84]))[ch];A[ch]=(A+tq[...,None]*np.array([118,101,68])+fr_[...,None]*np.array([7,11,8]))[ch]
exec(open('junta.py').read())
# arvore morta na margem: preto puro contra a claridade
from arv import arvore
AM=arvore(8);dk=dk&~AM;g[AM]=3   # na frente de tudo
A[AM]=0
# lataria: devolve a luz continua (era chapada), para o micropixel e o shader pegarem
car=g==4;mx,mn=A.max(2),A.min(2);lat=car&(A[...,2]>A[...,0]+9)&(A.sum(2)>40)&~((xx>128)&(xx<206)&(Y>150)&(Y<173));tp=np.where(car.any(0),car.argmax(0),0)
def liso(z,m,sy,sx):w=m.astype(float);return np.stack([nd.gaussian_filter(z[...,i]*w,(sy,sx))/np.maximum(nd.gaussian_filter(w,(sy,sx)),1e-3) for i in range(3)],-1)
esc_=car&(A.sum(2)<=60);S_=liso(A,lat,2.6,9);viva=np.abs(A-S_).sum(2)>95;A[lat&~viva]=S_[lat&~viva]
sl=np.clip((Y-168)/52.,0,1);lx=np.exp(-((xx-215)/120.)**2);A[car]=(A*(1.0-.62*sl**1.3*(~(np.minimum(np.hypot(xx-86,Y-211.),np.hypot(xx-259,Y-211.))<14.5)))[...,None]*(.55+.45*lx)[...,None])[car]
rod=car&(np.minimum(np.hypot(xx-86,Y-211.),np.hypot(xx-259,Y-211.))<21);cz=A.mean(2,keepdims=True);A[rod]=(cz*np.array([.97,1.,1.03]))[rod]
hl=car&(xx>306)&(C[...,0]>200)&(C[...,2]<230);A[hl]=C[hl]
sm=g==5;ts=np.where(sm.any(0),sm.argmax(0),0);v=yy-ts[None];A[sm]=(A*.62)[sm];A[g==7]=np.clip(A[g==7]*1.55+np.array([18,2,3]),0,255);m=sm&(v<2)&(xx>405);A[m]=A[m]*.4+hx('cad6c9')*.6;q=sm&(xx<424)&(v<13);A[q]+=(np.clip((424-xx)/24.,0,1)*np.clip(1-v/13.,0,1))[...,None][q]*np.array([95,62,26]);A[dk]=(A*(.30+.62*np.clip((215-Y)/45.,0,1)*np.exp(-((xx-575)/90.)**2)+.12)[...,None])[dk];A[(g==9)]*=.9
w_=np.array(Image.open('mascara.png'));w_[AM]=0;w_[reg]=0;Image.fromarray(w_).save('mascara.png');g[AM]=3
# ---- planos do filtro
P=g.copy();P[(g==0)]=0;P[(g==0)&(Y>=HZ)]=11;P[mata]=12;P[(T2|T1)&Z&(g==0)&(Y<HZ)]=13;P[fa&(g==0)]=11;P[dk]=8;P[T3]=3;P[G3]=1;P[C3]=2;P[VZ]=0;P[JU]=11;P[FAC]=11;P[reg&(ID!=0)&(Y<175)&(xx<475)&~C3]=3;P[(P==8)&~dk]=11
N={0:10,11:11,12:11,13:4,1:8,3:4,4:12,5:11,6:7,7:4,8:14,9:7,10:7}
def lab(c):
    c=c/255.;c=np.where(c>.04045,((c+.055)/1.055)**2.4,c/12.92);M=np.array([[.4124,.3576,.1805],[.2126,.7152,.0722],[.0193,.1192,.9505]]);x=c@M.T/np.array([.95,1,1.09]);q=np.where(x>.008856,np.cbrt(np.maximum(x,1e-9)),7.787*x+.138);return np.stack([116*q[...,1]-16,650*(q[...,0]-q[...,1]),260*(q[...,1]-q[...,2])],-1)
A=np.clip(A,0,255);A=np.where((A.sum(2)<16)[...,None],0,A);B=lab(A);R=np.zeros((H,W,3));R2=R.copy();FR=np.ones((H,W));rg=np.random.default_rng(3);tot=0
# detalhe pequeno nao leva pontilhado: so area calma
var=nd.maximum_filter(B[...,0],3)-nd.minimum_filter(B[...,0],3);borda=(nd.maximum_filter(P,3)!=P)|(nd.minimum_filter(P,3)!=P);calmo=(var<3.2)&~borda;calmo=nd.uniform_filter(calmo.astype(float),5)>.55;calmo&=(var<3.2)&~np.isin(P,(6,7,9));mac=(P==4)&(var<9);calmo|=mac;calmo&=~AM;calmo|=(((P==3)|((P==1)&reg))&(var<7))|((P==2)&(var<13));calmo&=~AM;calmo&=~((P==12)&(M1|M2))
# ---- PALETA unica da cena
FRIO=['000000','0d0e11','161a1e','2e3336','3d4648','425256','505e5f','647570','70887f','8fa293','b6c7b4','cad6c9'];ACO=[]
QUEN=['16110a','2a2217','3e332d','524130','796e5a','d2b58a','e0a14a','f9f5db'];SANG=['2b110e','4a110c','94494e','c0363a'];TODAS=FRIO+QUEN+SANG
PON=['20211d','2a2217','524130','796e5a','a49575','c8b996'];CEUc=FRIO;US={0:FRIO,12:FRIO,13:FRIO,11:FRIO+PON+QUEN[5:7],1:['000000','0d0e11','16110a']+PON[:5],3:FRIO[:3],4:['000000','0d0e11','161a1e','2e3336','425256','505e5f','70887f','b6c7b4','cad6c9']+QUEN[5:]+SANG,5:FRIO+QUEN[2:5],6:QUEN[:1]+SANG+QUEN[4:7],7:SANG+['000000'],8:FRIO[:8]+QUEN[:5],9:QUEN+['000000'],10:FRIO[:8]+PON[:3]+QUEN[2:6]}
usadas=set()
US[1]=['000000','0d0e11','16110a','161a1e','20211d','2a2217','3e332d','524130','796e5a','a49575','c8b996'];US[2]=['000000','0d0e11','161a1e','20211d','2e3336','303a31','47554f','647570','8fa293'];US[3]=['000000','0d0e11','161a1e','2e3336','3d4648','425256','505e5f']
for i in range(14):
    m=P==i
    if not m.any():continue
    pal=np.array([hx(c) for c in US[i]]);K=lab(pal);n=len(K);v=B[m];dd=np.linalg.norm(v[:,None]-K[None],axis=2);o=dd.argmin(1);fam=np.array([0 if (c in FRIO+ACO and i!=1) else 1 for c in US[i]]);a=K[o];best=dd.min(1)*1.0;o2=o.copy();fr=np.zeros(len(v))
    for k in range(n):
        V=K[k]-a;n2=(V**2).sum(1);t_=np.clip(((v-a)*V).sum(1)/np.maximum(n2,1e-6),0,.5);e=np.linalg.norm(v-a-V*t_[:,None],axis=1)+.015*np.sqrt(n2)*(t_>0);u_=(e<best-1e-6)&(n2>1e-3)&(n2<(26 if i in(0,11) else 13 if i==1 else 20 if i in(2,4) else 17 if i==3 else 14)**2)&(fam[k]==fam[o]);best[u_]=e[u_];o2[u_]=k;fr[u_]=t_[u_]
    fr[~calmo[m]]=0;fr[fr<(.05 if i in(0,1,11) else .11)]=0;o2[fr==0]=o[fr==0];R[m]=pal[o];R2[m]=pal[o2];FR[m]=1-fr;usadas|={US[i][k] for k in np.unique(np.r_[o,o2])}
tot=len(usadas)
u8=lambda z:np.clip(z,0,255).round().astype(np.uint8);Image.fromarray(u8(R)).save('lago.png');Image.fromarray(u8(R2)).save('lago_b.png');Image.fromarray((FR*240).round().astype(np.uint8)).save('lago_f.png');print('cores',tot)
# ---- previa igual ao jogo
az=np.array(Image.open('../gd/jogo/arte/azul.png').convert('L')).astype(float);qt=float(sys.argv[1]) if len(sys.argv)>1 else 1.
n=np.floor(FR*240/20+.5)/12;fo=np.clip((n-.5)/qt+.5,0,1);o=az[(yy-Y0)%64,xx%64]<np.floor(fo*255+.5);X=u8(np.where(o[...,None],R,R2));i=Image.fromarray(X);i.crop((25,Y0+140,335,Y0+240)).resize((1550,500),0).save('z1.png');i.crop((335,Y0+20,705,Y0+240)).resize((1480,880),0).save('z2.png');fi=Image.open('../carro/fischer.png');i.paste(fi,(338,258+Y0-fi.height),fi);i.crop((0,Y0,705,Y0+318)).resize((1410,636),0).save('v.png')
