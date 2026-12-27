# poe o render 3D (esquerda + chao) dentro da cena v58 e devolve A,g. carro, saco, bolsa, sapato, deck, fita e lago nao sao tocados
def _n(a,k):return a.reshape(H,k,W,k,-1).mean((1,3))
r_=np.array(Image.open('e3/a.png')).astype(float)/255;K_=r_.shape[0]//H;al=r_[...,3:];li=np.where(r_[...,:3]>.04045,((r_[...,:3]+.055)/1.055)**2.4,r_[...,:3]/12.92)*al
li=_n(li,K_);al=_n(al,K_)[...,0];ex=float(__import__('os').environ.get('EX','1.6'));li=li*ex;li=li/(1+.35*li);S3=np.where(li>.0031308,1.055*np.maximum(li,1e-9)**(1/2.4)-.055,12.92*li)*255   # ja vem multiplicado pelo alfa
i_=(np.array(Image.open('e3/ids.png'))[...,0]/25.5).round().astype(int);i_=i_.reshape(H,3,W,3).swapaxes(1,2).reshape(H,W,9);ct=np.stack([(i_==k).sum(2) for k in range(7)],2);ct[...,3]=ct[...,3]*2;ID=ct.argmax(2)
fch=fa&(xx>316);esqm=(mata|((g==3)&(xx<300))|((g==0)&((xx<340)|((xx<470)&(al>.35)&(Y<206))|((ID==3)&(al>.35)&(Y>192)&(Y<236))))|((g==1)&(Y<214)&(xx<372)))&(g!=4);solo=(g==1)|(g==10)|((g==0)&(Y>236));fch&=~(esqm&(al>.5));sl_=solo&(xx>372)&(xx<560)&(Y<228);fino=sl_&~nd.binary_opening(np.where(xx>372,solo,True),np.ones((1,15)));reg=(esqm|solo)&~dk
JU=(sl_&(Y<214))|fino;reg&=~JU;A[JU]=nova[JU]
fx_=xx.astype(float);ce_=np.where((Y<HZ)[...,None],cc,nova);nev=np.clip((335-xx)/70.,0,1)[...,None]*np.clip((160-Y)/60.,0,1)[...,None];ce_=ce_*(1-nev*.6)+hx('41504f')*nev*.6*(.55+.45*np.clip(fx_/330.,0,1))[...,None]
# noite: o claro mora no farol; a frente cai no preto, a mata fica um tom abaixo
fx=xx.astype(float);frente=(1-.95*np.clip((Y-263)/30.,0,1)**.8)*np.where((ID==3)&(Y>250),1.75,1);ladoe=.45+.55*np.clip((fx-120)/230.,0,1);ladod=1-.62*np.clip((fx-470)/170.,0,1)
pe=np.where(Y>=200,frente*ladoe*ladod*.92,.62+.55*np.clip((fx-10)/360.,0,1)**1.3);S3=S3*pe[...,None];ce_=ce_
lc=S3.mean(2);vol=np.clip(lc/(nd.gaussian_filter(lc,(3,4))+3),.35,1.7)**1.6;S3=np.where((ID==3)[...,None],S3*vol[...,None],S3)
B3=S3+ce_*(1-al[...,None]);
for k in range(3):B3[...,k]=np.where(np.isin(ID,(3,)),B3[...,k],nd.median_filter(B3[...,k],(3,7) if False else 3));B3[...,k]=np.where(np.isin(ID,(1,2))&(Y>200),nd.median_filter(B3[...,k],(3,9)),B3[...,k])
A[reg]=B3[reg]
A[fch&~solo]=nova[fch&~solo]
T3=reg&np.isin(ID,(5,6))&(Y<200);C3=reg&(ID==3);G3=reg&~T3&~C3;VZ=reg&(ID==0)&(Y<HZ)

# facho: ar iluminado de verdade, some com a distancia. soma por cima do que esta atras
rx,rz=(fx+.5-352.5)/693.,-(Y+.5-92.)/693.;CX_=(316-352.5)*12.35/693+.16;D_=np.array([8,-1.0,-.62]);D_/=np.linalg.norm(D_);gl=np.zeros((H,W))
for ly in(.78,2.12):
    for y in np.linspace(-1.6,3.2,60):
        d_=y+11;X_,Z_=rx*d_-CX_,2.35+rz*d_-.655;Yl=y-ly;q_=np.sqrt(X_*X_+Yl*Yl+Z_*Z_)+1e-3;c_=(X_*D_[0]+Yl*D_[1]+Z_*D_[2])/q_;gl+=np.exp(-(np.arccos(np.clip(c_,-1,1))/.15)**2)/(q_*q_+.9)*np.exp(-q_*2.2)*(X_>-.02)
gl=np.clip(gl*float(__import__('os').environ.get('GL','.22')),0,.85);atr=(g!=4)&(g!=5)&(g!=6)&(g!=7)&~dk&(Y<232);A[atr]=(A+(np.array([196,164,104])-A*.6)*gl[...,None])[atr];FAC=atr&(gl>.05)&~reg

# mata do outro lado: mesma nevoa da mata de ca
lg_=((T2|T1)&Z&(Y<HZ)&(g==0))&~reg;A[lg_]=(A*.66+cc*.34)[lg_]
# a agua reflete a mata: espelho na linha onde a terra encontra a agua, tremido e mais escuro
agu=(g==0)&(Y>=HZ)&~reg&~dk&(Y<236);terra_=reg&(Y<206)&(ID>0);rn=np.random.default_rng(6);tr_=np.repeat(rn.integers(-2,3,H//2+1),2)[:H]
bs_=np.array([(np.where(terra_[:,x]&(ID[:,x]<3))[0].max()+1 if (terra_[:,x]&(ID[:,x]<3)).any() else 0) for x in range(W)]);bs_=nd.median_filter(bs_,9)
for x in range(326,470):
    c_=np.where(terra_[:,x])[0]
    if len(c_)==0:continue
    b_=max(bs_[x],HZ+Y0) if bs_[x] else c_.max()+1
    for y in range(b_,min(H,236+Y0)):
        if not agu[y,x]:continue
        k_=y-b_;o_=b_-1-int(k_*1.15);xs=min(W-1,max(0,x+tr_[y]*(1 if k_>4 else 0)))
        if o_<0:break
        if terra_[o_,xs]:f_=.72*np.exp(-k_/70.);A[y,x]=A[y,x]*(1-f_)+A[o_,xs]*.62*f_
# nevoa baixa, a mesma nos dois lados, na linha da agua
nb=np.exp(-((Y-119)/9.)**2)*(.10+.22*np.exp(-((fx-520)/190.)**2));m_=((g==0)|(T3&(fx>250)))&~dk&(Y<150)&(g!=4);A[m_]=(A*(1-nb[...,None])+hx('8fa293')*nb[...,None])[m_]

# luz continua na mata e no barranco (igual a lataria): alisa dentro de cada tom, sem borrar o recorte
al_=T3&~AMx if 'AMx' in globals() else T3
S9=np.stack([nd.gaussian_filter(np.where(al_,A[...,k],0),(4,1.6))/np.maximum(nd.gaussian_filter(al_.astype(float),(4,1.6)),1e-3) for k in range(3)],-1);pt_=al_&(np.abs(A-S9).sum(2)<26);A[pt_]=S9[pt_]
