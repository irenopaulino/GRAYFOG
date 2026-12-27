# filtro por plano: cada plano tem as proprias cores. o que se pega tem mais contraste, detalhe e contorno
from ve import *;from PIL import Image;from scipy import ndimage as nd;from scipy.cluster.vq import kmeans2;from scipy.spatial import cKDTree
W,H,Y0,E=705,548,115,3;a=le('c3.exr');G=(le('ids.exr')[...,0]*20).round().astype(int);h,w=G.shape
F,HOR,DC,EY=693.,92.,11.,(240-92)/63.;py,px=np.mgrid[:H,:W];px=px+.5;py=py+.5-Y0;rx,rz=(px-352.5)/F,-(py-HOR)/F;CX=(316-352.5)*12.35/F+.12;g=np.zeros((H,W));D=np.array([8,-1.5,-.95]);D/=np.linalg.norm(D)
for ly in(.78,2.12):
    for y in np.linspace(-1.6,2.6,50):
        d=y+DC;X,Z=rx*d-CX,EY+rz*d-.655;Yl=y-ly;r=np.sqrt(X*X+Yl*Yl+Z*Z)+1e-3;c=(X*D[0]+Yl*D[1]+Z*D[2])/r;g+=np.exp(-(np.arccos(np.clip(c,-1,1))/.13)**2)/(r*r+.25)*np.exp(-r*.18)*(Z>-.68)*(X>-.02)
d=.78+DC;q=(rx*d-CX+.03)**2*1.8+((EY+rz*d)-.655)**2;g1=9*np.exp(-(q/.0075)**2)+.5*np.exp(-q/.05);k=lambda z:np.repeat(np.repeat(z,E,0),E,1)[...,None]*np.array([1.,.66,.33])*.075
a=a+k(g)*np.where(np.isin(G,(5,6,7))[...,None],.25,1)+k(g1)
# planos: 0 fundo+agua 1 chao 3 troncos 4 carro 5 corpo 6 bolsa 7 sapato 8 deck 9 fita 10 pedra/planta
FT={0:1.7,1:1.45,3:1.15,4:1.75,5:1.35,6:1.6,7:2.6,8:1.5,9:1.5,10:1.6};ag=G==2;G[ag]=0;f=np.ones(12)
for i,v in FT.items():f[i]=v
a=a*f[G][...,None];L=a@np.array([.21,.72,.07]);a=a*((L*(1+L/1.6)/(1+L))/np.maximum(L,1e-5))[...,None];s=srgb(a);l=s.mean(2,keepdims=True)
sat=np.full(12,1.2);sat[5]=.55;sat[1]=1.35;s=np.clip(l+(s-l)*sat[G][...,None],0,1);curva=np.full(12,.45);curva[0]=0;curva[5]=.55;c_=curva[G][...,None];s=(1-c_)*s+c_*s*s*(3-2*s)
fu=(G==0)[...,None];s=np.where(fu,s*.80+np.array([.052,.072,.080]),s);s=np.where((G==5)[...,None],s+np.array([.010,.016,.024]),s);s=np.where((G==1)[...,None],s*np.array([1.04,1.,.94]),s);s=np.where((G==3)[...,None],s*np.array([.92,.98,1.0]),s);s=np.where((G==5)[...,None],np.where(s>.42,.42+(s-.42)*.45,s),s);s=np.clip(s,0,1)
liso=np.stack([nd.median_filter(s[...,i],7) for i in range(3)],-1);s=np.where(np.isin(G,(0,1,3))[...,None],liso,s)
def lab(c):
    c=np.where(c>.04045,((c+.055)/1.055)**2.4,c/12.92);M=np.array([[.4124,.3576,.1805],[.2126,.7152,.0722],[.0193,.1192,.9505]]);x=c@M.T/np.array([.95,1,1.09]);f=np.where(x>.008856,np.cbrt(x),7.787*x+.138);return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
B=lab(s)*np.array([1,1.3,1.3]);bl=lambda z:z.reshape(H,E,W,E,*z.shape[2:]).swapaxes(1,2).reshape(H,W,E*E,*z.shape[2:])
Gb=bl(G);ct=np.stack([(Gb==i).sum(2) for i in range(12)],2);
for i in(5,6,7,9):ct[...,i]=np.where(ct[...,i]>=3,ct[...,i]+5,ct[...,i])
g_=ct.argmax(2);Image.fromarray((g_*20).astype(np.uint8)).save('planos.png')
N={0:11,1:7,3:4,4:11,5:7,6:7,7:4,8:9,9:7,10:7};LIM={0:((3,60),(8,40),(20,20),(40,9)),1:((4,60),(16,40),(60,16)),3:((4,60),(20,40)),4:((1,60),(3,30)),5:((2,40),(4,20)),6:((1,40),),7:((1,40),),8:((2,60),(5,30)),9:((1,40),),10:((2,60),(6,30))}
R=np.zeros((H,W,3));R2=np.zeros((H,W,3));FR=np.ones((H,W));Bb,Sb=bl(B),bl(s);r=np.random.default_rng(2);tot=0
for i,n in N.items():
    m=g_==i
    if not m.any():continue
    P=B[G==i];p=1+np.clip(np.abs(P[:,1:]).sum(1)-14,0,60)*.3;K,_=kmeans2(P[r.choice(len(P),min(30000,len(P)),p=p/p.sum())],n,iter=25,minit='++',seed=4);tot+=n
    v=Bb[m];ok=Gb[m]==i;qi=cKDTree(K).query(v.reshape(-1,3))[1].reshape(ok.shape);c=np.stack([((qi==k)&ok).sum(1) for k in range(n)],1);o=np.full((H,W),-1);o[m]=c.argmax(1)
    for n_,lim in LIM[i]:
        for k in range(n):
            lb,_=nd.label(o==k);t=np.bincount(lb.ravel());z=(t[lb]<=n_)&(lb>0)
            if not z.any():continue
            for _ in range(8):
                b=np.full((H,W),1e9);nv=o.copy()
                for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):y=np.roll(o,(dy,dx),(0,1));zz=np.roll(z,(dy,dx),(0,1))|(y<0);e=np.linalg.norm(K[y]-K[k],axis=2)+zz*1e6;u=e<b;b=np.where(u,e,b);nv=np.where(u,y,nv)
                x=z&(b<lim)
                if not x.any():break
                o=np.where(x,nv,o);z=z&~x
    S3=s[G==i];qq=cKDTree(K).query(P)[1];pal=np.stack([np.bincount(qq,S3[:,j],n)/np.maximum(1,np.bincount(qq,minlength=n)) for j in range(3)],1);R[m]=pal[o[m]]
    m1=np.where(ok[...,None],v,0).sum(1)/np.maximum(1,ok.sum(1))[:,None];A_=K[o[m]];Kd=np.linalg.norm(K[None]-m1[:,None],axis=2);Kd[np.arange(len(Kd)),o[m]]=1e9;o2=Kd.argmin(1);V=K[o2]-A_;n2=(V**2).sum(1);fr=np.clip(((m1-A_)*V).sum(1)/np.maximum(n2,1e-6),0,.48);o2=np.where(n2>18**2,o[m],o2);R2[m]=pal[o2];FR[m]=1-fr
# riscos de terra: poucos, deitados, em grupos, maiores quanto mais perto
r=np.random.default_rng(12);pc=np.unique((R[g_==1]*255).round().astype(int),axis=0);pc=pc[(pc[:,0]-pc[:,2])<14];pc=pc[np.argsort(pc.sum(1))]/255.
for q in range(34):
    y0=int(r.uniform(240,425));x0=r.integers(0,W);e_=(y0-225)/90.
    for j in range(r.integers(2,5)):
        y=y0+Y0+int(r.integers(-1,2)*(2+2*e_));x=int(x0+r.normal()*(10+12*e_));L_=int(r.uniform(5,11)*(1+e_));al=1+(e_>1.2);
        if y+al>=H or x<0 or x+L_>=W or not(g_[y:y+al,x:x+L_]==1).all():continue
        k=np.abs(pc-R[y,x]).sum(1).argmin();
        if np.abs(pc[k]-R[y,x]).sum()>.02:continue
        k=k;c=pc[np.clip(k+(1 if j%2 else -1),0,len(pc)-1)]
        R[y:y+al,x:x+L_]=c;R2[y:y+al,x:x+L_]=c
# contorno escuro em volta do que se pega
for i in(5,6,7):
    m=g_==i;b=nd.binary_dilation(m)&~m&~np.isin(g_,(5,6,7));R[b]=R[b]*.30;R2[b]=R[b]
u8=lambda z:(np.clip(z,0,1)*255).round().astype(np.uint8);Image.fromarray(u8(R)).save('lago.png');Image.fromarray(u8(R2)).save('lago_b.png');Image.fromarray((FR*240).round().astype(np.uint8)).save('lago_f.png');print('cores',tot)
wa=bl(ag).sum(2)>=5;Image.fromarray((wa&(g_==0)).astype(np.uint8)*255).save('mascara.png')
for i,nm in((5,'corpo'),(6,'bolsa'),(7,'sapato'),(4,'carro'),(8,'deck')):
    m=nd.binary_closing(np.pad(g_==i,5),iterations=3)[5:-5,5:-5];b=nd.binary_dilation(m,np.ones((3,3)))&~m;Image.fromarray(np.dstack([np.full((H,W,3),255,np.uint8),b.astype(np.uint8)*255])).save(f'c_{nm}.png')
i=Image.fromarray(u8(R));f=Image.open('../carro/fischer.png');i.paste(f,(336,258+Y0-f.height),f);i.crop((0,Y0,705,Y0+318)).resize((1410,636),0).save('v.png');i.crop((300,Y0+150,650,Y0+290)).resize((1400,560),0).save('v2.png')
