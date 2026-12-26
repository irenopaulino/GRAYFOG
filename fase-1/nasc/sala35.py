"""sala da cabana pintada como o heroi: 5 tons por material, versao fria e quente, preto so em fresta e sombra de contato"""
import numpy as np,cv2,sys,json
from PIL import Image,ImageDraw
Z=np.load('r15/camadas.npz');D,N,AL,E,FR=[Z[k] for k in('D','nomes','AL','E','FR')];LI=np.log2(np.clip(Z['DI']+Z['IN'],1e-4,None));Y0=LI@[.25,.6,.15];Q0=LI[...,0]-LI[...,2];W,H=705,318;yy,xx=np.mgrid[0:H,0:W]
hx=lambda s:np.array([[int(c[i:i+2],16) for i in(0,2,4)] for c in s.split()],float)
V=lambda A,a,b:np.roll(np.roll(A,a,0),b,1);MV=((0,1),(0,-1),(1,0),(-1,0))
R=dict(   # frio | quente
 tora=('0f1216 20262a 2f373a 434c4b 5e6661','160f0f 34231b 53382a 775137 a3754a'),
 lado=('0d1014 1b2125 293134 3a4342 505854','140e0e 2c1f19 473125 684832 8c6544'),
 piso=('120f14 2a2127 3f302e 574337 715946','190e0f 40271d 66422a 91623a c29052'),
 mad=('100c0f 281a19 41291f 5f3f2a 815a3b','170b0c 401f13 6b3b1d 9c602d cb9048'),
 mad2=('0e0b0d 21171a 35241f 4c3428 694a34','150a0b 331a12 57311b 814f28 b07a3e'),
 pedra=('12171c 2a343b 42515a 60717a 85959a','1a1012 41302b 6b5243 9f7d5a d3ad7a'),
 sol=('151a1f 303a40 4b5a61 6b7b81 8f9d9f','1f1210 54382a 8c6040 c79a62 efd095'),
 couro=('14090f 301320 4e1c2a 6e2a34 8f3f43','1b080b 4a1518 762420 a4402b cf6d43'),
 pano=('0e1a20 1b3037 2b484f 40646a 608789','131a1c 2a3330 4a4f43 6d6a50 958a62'),
 fita=('1d1712 3c3120 5f4e2f 85703f a99254','1d1712 3c3120 5f4e2f 85703f a99254'),
 casaco=('14110f 2b251d 463b2c 655640 877557','19110d 38281a 5d4429 876640 b38e5b'),
 forno=('0a0808 170d0b 2a130d 451d0f 6b2f14',)*2,
 lat=('140f0d 3a2a1a 65491f 9a7230 d2a64c',)*2,ferro=('0a0b0e 17191e 262a30 3b4148 5a626a',)*2,
 cera=('4a3c30 7d6a50 ab9873 d6c79c f1e8c6',)*2,mostr=('57493a 8b7a5f b5a582 dccfa8 f3ebcd',)*2,feltro=('1a1614 38312c 595048 7d7367 a0968a',)*2)
R={k:(hx(a),hx(b)) for k,(a,b) in R.items()}
def meio(c):
    c=np.asarray(c,float);return np.stack([np.interp(np.arange(9)/2,np.arange(5),c[:,i]) for i in range(3)],1)
def morta(c,k):
    c=np.asarray(c,float);l=(c@[.3,.59,.11])[...,None];return l+(c-l)*k
CZ=np.array([[0x0f,0x11,0x12],[0x17,0x19,0x1a],[0x1f,0x21,0x21],[0x2d,0x30,0x30],[0x3d,0x41,0x42],[0x4c,0x51,0x52],[0x5d,0x63,0x65],[0x72,0x79,0x7b],[0x8a,0x92,0x95]],float)
def cinza(c,k=.42):   # puxa a rampa para os cinzas medidos na foto, guardando um resto da cor da peca
    return (c*(1-k)+CZ*k)*np.array([.93,1.,1.045])
def auto(b):
    b=np.asarray(b,float);t=[]
    for k,e in((.20,.35),(.42,.22),(.68,.1),(1,0),(1.28,0)):t.append(b*k*(1-e)+np.array([26,24,38])*e)
    c=np.array(t);return c.clip(0,255),(c*[1.18,.97,.72]+[3,1,0]).clip(0,255)
eh=lambda *n:np.isin(N,n)
def ruido(k):return np.random.default_rng(int(k)*7+5)
def modo(X,n=2):
    for _ in range(n):
        C=np.stack([V(X,a,b) for a,b in MV+((1,1),(1,-1),(-1,1),(-1,-1))]);ig=(C==X).sum(0);c=(C[:,None]==C[None]).sum(1);X=np.where((ig<=2)&(c.max(0)>1),np.take_along_axis(C,c.argmax(0)[None],0)[0],X)
    return X
def liso(A,k,s):
    O=np.zeros_like(A)
    for q in np.unique(k):
        m=(k==q).astype(np.float32);d=cv2.GaussianBlur(m,(0,0),s)+1e-6;b=cv2.GaussianBlur((A*m).astype(np.float32),(0,0),s)/d;O[m>0]=b[m>0]
    return O
# o casaco 3D sai: a parede entra no lugar dele
for q in np.where((N=='casaco').any(1))[0]:
    c_=N[q]=='casaco';D[q,c_]=D[q,95];N[q,c_]='parede';AL[q,c_]=AL[q,95];Y0[q,c_]=Y0[q,95];Q0[q,c_]=Q0[q,95]
# luz calculada (raios) de cada fonte, limpa de grao sem borrar a beira da sombra
LZ=np.load('r15/luz.npz');MIX=dict(ceu=.70,fogo=0.,lamp=.062,vela=0.)
def limpa(nome):
    O=0
    for q,s_ in(('D',1.1),('I',3.5)):
        A=LZ[f'{nome}_{q}'].astype(np.float32);A=np.stack([cv2.medianBlur(A[...,i],5) for i in range(3)],2);g_=np.unique(N,return_inverse=True)[1].reshape(H,W);k_=np.where(np.isin(N,['chao','parede','lado','tapete','lareira']),g_+5000,D);k_=np.where(N=='tapete',k_[230,300],k_)
        O=O+np.stack([np.exp(liso(np.log(A[...,i]+1e-5),k_,s_)) for i in range(3)],2)
    return O
# ---- desenho da luz: a janela projeta seus quatro vidros no chao, e o facho aparece na neblina do ar
VX=((200,229),(234,262));VY=((37,59),(64,103));K_L=.95;Y_A,Y_B=209.,286.
def chao_de(x,y):   # ponto do vidro -> ponto do chao
    v=(103-y)/66.;q=Y_A+v*(Y_B-Y_A);return x+(q-171)*K_L+4,q
def quadro_luz():
    q=(yy-Y_A)/(Y_B-Y_A);wy=103-q*66;wx=xx-(yy-171)*K_L-4;m=np.zeros((H,W),bool)
    for a,b in VX:
        for c,d in VY:m|=(wx>=a)&(wx<=b)&(wy>=c)&(wy<=d)
    return m
def facho():
    Dn=np.zeros((H,W),np.float32);n=64
    for a,b in VX:
        for c,d in VY:
            for i in range(n):
                s_=(i+.5)/n;P_=[]
                for x,y in((a,c),(b,c),(b,d),(a,d)):X,Y_=chao_de(x,y);P_.append([x+(X-x)*s_,y+(Y_-y)*s_])
                im=np.zeros((H,W),np.uint8);cv2.fillPoly(im,[np.round(np.array(P_)*8).astype(np.int32)],1,shift=3);Dn+=im*(1.25-.75*s_)/n*2.2
    return Dn
LANT=0;QL=quadro_luz();FA=facho()
RAIO={k:limpa(k) for k in MIX}
MAT=dict(parede='tora',lado='lado',chao='piso',estante='mad2',viga='mad',mesinha='mad',cabide='mad',caixilho='mad',porta='mad',lareira='pedra',soleira='sol',polt='couro',cortina='pano',casaco='casaco',fundo_l='forno',lenha='mad',varao='ferro',abajur='lat',fogo='forno')
# ---------------------------------------------------------------- enfeites desenhados ja no tamanho certo
class Enf:
    def __init__(s):s.C=np.zeros((H,W,3));s.M=np.zeros((H,W),bool)
    def m(s,fn,*a,**k):
        im=Image.new('L',(W*4,H*4));d=ImageDraw.Draw(im);getattr(d,fn)([tuple((c+.0)*4 for c in p) if isinstance(p,(tuple,list)) else p*4 for p in a[0]],fill=255,**k);return cv2.resize(np.array(im,np.float32),(W,H),interpolation=cv2.INTER_AREA)>127
    def p(s,m,r,t):
        t=np.broadcast_to(np.asarray(t),(H,W));c=R[r][0] if isinstance(r,str) else r;s.C[m]=c[np.clip(t,0,4)[m]];s.M|=m
def cil(x0,x1,luz=1):   # redondo: claro do lado da luz, escuro do outro
    u=(xx+.5-x0)/(x1-x0);u=u if luz>0 else 1-u;return np.digitize(u,[.14,.42,.74,.90])*0+np.where(u<.16,2,np.where(u<.46,3,np.where(u<.8,2,1)))
def enfeites():
    e=Enf();m,p=e.m,e.p
    # relogio de lareira
    x,y=342,110;cx_=x+.5
    corpo=m('polygon',[(x-10,y-4),(x-10,y-13),(x-8,y-19),(x-4,y-22),(x+5,y-22),(x+9,y-19),(x+11,y-13),(x+11,y-4)]);p(corpo,'mad',np.where(yy<y-19,3,np.where(xx>x+7,3,np.where(xx<x-7,1,2))))
    r=np.hypot(xx-x,yy-(y-13));p(r<7.6,'lat',np.where(xx+yy>x+y-13,3,1));p(r<6.4,'mostr',np.where((xx-x)+(yy-y+13)<-5,2,3))
    for a,b in((0,-5),(0,5),(5,0),(-5,0)):e.C[y-13+b,x+a]=R['mostr'][0][1]
    for i in range(5):e.C[y-13-i,x]=R['mad'][0][0]
    for i in range(1,4):e.C[y-13+i//2,x+i]=R['mad'][0][0]
    b=m('rectangle',[(x-12,y-4),(x+12.9,y-.1)]);p(b,'mad',np.where(yy==y-4,3,np.where(yy==y-1,0,2)))
    # vela no castical
    x,y=414,110
    c=m('rectangle',[(x-2,y-16),(x+2.9,y-4)]);p(c,'cera',np.where(yy<y-14,4,np.where(xx>x+1,2,np.where(xx<x-1,3,3))));e.C[y-12:y-9,x-2]=R['cera'][0][4]
    c=m('rectangle',[(x-3,y-5),(x+3.9,y-3)]);p(c,'lat',np.where(xx<x,3,2));c=m('ellipse',[(x-6,y-4),(x+7,y)]);p(c,'lat',np.where(yy<=y-3,3,np.where(xx<x-2,2,1)))
    FL=hx('8a3416 d8682a f6b04a ffe9a8 fff8dc');c=m('polygon',[(x+.5,y-25),(x+3,y-20),(x+2.5,y-17),(x-1.5,y-17),(x-2,y-20)]);p(c,FL,np.where(yy<y-21,1,2));e.C[y-20:y-17,x]=FL[3];e.C[y-18,x+1]=FL[3];e.M[y-26:y-16,x-4:x+5]=False;e.M[80:93,x-5:x+6]=False;e.C[y-19:y-16,x]=hx('1a1816')[0];e.M[y-19:y-16,x]=True
    # quadro da serra
    x0,x1,y0,y1=359,397,64,102;c=(xx>=x0)&(xx<x1)&(yy>=y0)&(yy<y1);t=np.where((yy-y0<2)|(xx-x0<1),3,np.where((y1-yy<3)|(x1-xx<2),1,2));p(c,'lat',np.where(c&(yy-y0==0),4,t))
    c=(xx>=x0+4)&(xx<x1-4)&(yy>=y0+4)&(yy<y1-4);p(c,'mad2',0);c=(xx>=x0+5)&(xx<x1-4)&(yy>=y0+5)&(yy<y1-4);PA=hx('22363a 3f5f62 6a8b88 9db4a8 c3cfba')
    X=xx-x0;s1=y0+17-6*np.exp(-((X-13)/5.)**2)-4*np.exp(-((X-26)/6.)**2);s2=y0+22-3*np.exp(-((X-24)/4.)**2)-2*np.exp(-((X-8)/4.)**2);t=np.where(yy>=y0+27,2,np.where(yy>s2,0,np.where(yy>s1,1,np.where(yy>y0+12,4,3))));p(c,PA,t);e.C[c&(yy==y0+29)&(X>9)&(X<20)]=PA[3];e.C[c&(np.hypot(X-27,yy-y0-10)<2.2)]=hx('e8b070')[0];e.C[c&(yy==y0+5)]=PA[1]
    for i in range(1,9):e.C[y0-i,378]=R['ferro'][0][1];e.M[y0-i,378]=1
    # lampiao de querosene
    x,y=308,148;c=m('ellipse',[(x-8,y-8),(x+9,y+0)]);p(c,'lat',np.where(yy>=y-2,0,np.where((xx<x-1)&(yy<y-4),4,np.where(xx<x+4,2,1))));c=m('rectangle',[(x-4,y-11),(x+4.9,y-7)]);p(c,'lat',np.where(xx<x-1,3,np.where(xx<x+3,2,1)))
    VD=hx('5e3a1c b0682a eeaa48 ffe39a fff6d2');g=m('polygon',[(x-3,y-11),(x-6,y-16),(x-6,y-19),(x-3,y-25),(x+4,y-25),(x+7,y-19),(x+7,y-16),(x+4,y-11)]);r=np.hypot((xx-x)/1.,(yy-(y-17))/1.7);p(g,VD,np.where(r<1.6,4,np.where(r<2.7,3,np.where(r<4.2,2,1))));e.C[g&(xx==x-5)&(yy>y-21)&(yy<y-15)]=VD[3]
    c=m('polygon',[(x-4,y-25),(x-2,y-29),(x+3,y-29),(x+5,y-25)]);p(c,'lat',np.where(xx<x,3,1));e.C[y-26,x-3:x+4]=R['lat'][0][0]
    al=np.abs(np.hypot((xx-x-.0)/9.5,(yy-(y-18))/15.)-1)<.055;al&=(yy<y-9)&~e.M;p(al,'ferro',np.where(xx<x,3,2))
    # sobretudo do detetive no gancho
    x=127;mg=m('polygon',[(x-15,74),(x-21,88),(x-24,112),(x-24,122),(x-17,123),(x-15,108),(x-12,92)]);p(mg,'casaco',np.where(xx<x-20-(yy-88)*.06,1,np.where(xx<x-17-(yy-88)*.06+(yy<90)*3,3,2)));e.C[mg&(yy==117)]=R['casaco'][0][1]
    mg=m('polygon',[(x+16,74),(x+22,88),(x+25,112),(x+25,122),(x+18,123),(x+16,108),(x+13,92)]);p(mg,'casaco',np.where(xx>x+21,1,2));e.C[mg&(yy==117)]=R['casaco'][0][0]
    c=m('polygon',[(x-6,68),(x+7,68),(x+15,73),(x+17,84),(x+14,102),(x+17,138),(x-16,138),(x-13,102),(x-16,84),(x-14,73)]);u=xx-x;tn=np.where(u<-11,3,np.where(u<0,2,np.where(u>10,1,2)));tn=np.where((yy>105)&((u==-9)|(u==-4)&(yy>112)|(u==6)&(yy>109)|(u==11)),1,tn);tn=np.where((yy>105)&((u==-8)|(u==7)&(yy>109)),3,tn);tn=np.where((yy<101)&((u==-10)&(yy>82)|(u==9)&(yy>84)),1,tn);p(c,'casaco',tn)
    KC=R['casaco'][0]
    for y_ in range(86,138):e.C[y_,x+1]=KC[1] if y_<103 or y_>105 else KC[0]
    e.C[137:138,x-15:x+17]=KC[1]
    la=m('polygon',[(x-6,68),(x+.5,86),(x-4,88),(x-10,80),(x-9,71)]);p(la,'casaco',np.where(u<-6,4,3));lb=m('polygon',[(x+7,68),(x+1,86),(x+5,88),(x+11,80),(x+10,71)]);p(lb,'casaco',np.where(u>7,2,3))
    for L_ in(la,lb):e.C[c&~L_&V(L_,1,0)]=KC[1]
    fo=m('polygon',[(x-5,68),(x+6,68),(x+.8,83)]);p(fo,'casaco',np.where(yy<71,1,0))
    ci=c&(yy>=101)&(yy<=104);p(ci,'casaco',np.where(yy==101,3,np.where(yy==104,0,1)));e.C[101:105,x-1:x+4]=R['lat'][0][2];e.C[102:104,x:x+3]=KC[0]
    for a in(-11,5):
        q=(xx>=x+a)&(xx<x+a+7)&(yy>=111)&(yy<=113);p(q,'casaco',np.where(yy==111,3,np.where(yy==113,0,2)))
    for y_ in(92,97,109,116):e.C[y_,x+3]=KC[4]
    # chapeu no gancho
    x,y=160,90;c=m('polygon',[(x-6,y-3),(x-7,y-11),(x-5,y-14),(x-1,y-13),(x+3,y-15),(x+7,y-12),(x+7,y-3)]);p(c,'feltro',np.where(xx<x-4,3,np.where(xx>x+4,1,2)));c=m('rectangle',[(x-7,y-6),(x+7.9,y-3.1)]);p(c,'couro',1)
    c=m('ellipse',[(x-13,y-6),(x+14,y+1)])&(yy>=y-4);p(c,'feltro',np.where(yy==y-4,4,np.where(yy>=y-1,1,np.where(xx<x+5,3,2))))
    return e
# ---------------------------------------------------------------- Oregon: abeto na neblina, vidro embacado, madeira encharcada
def abeto(x,topo,base,w,sem):   # silhueta cheia: saias de galho caidas, uma mais larga que a outra, ponta fina
    r=ruido(sem);m=np.zeros((H,W),bool);m[topo:topo+5,x]=True;y=topo+4;n=0
    while y<base:
        l=2+(y-topo)/max(1,base-topo)*w;h_=int(5+n*.7);le,ld=l*r.uniform(.8,1.1),l*r.uniform(.8,1.1)
        for q in range(h_):
            if y+q<base:u=.35+.65*(q+1)/h_;m[y+q,int(x-le*u):int(x+ld*u)+1]=True
        y+=h_-1;n+=1
    return m
def poca(cx,cy,rx,ry,sem):   # agua escorre pela tabua: a borda acompanha as juntas do chao
    r=ruido(sem);a=np.zeros((H,W),bool);fx=D*0+np.where(eh('chao'),D,-1)
    for y in range(int(cy-ry),int(cy+ry)+1):
        l=rx*np.sqrt(max(0,1-((y-cy)/(ry+.5))**2));t_=(y-171)//13;d=ruido(sem*50+t_).uniform(-.22,.22)*rx;b=1.8*np.sin(y*1.1+sem);x0,x1=int(cx-l+d+b),int(cx+l+d*1.2-b)
        if x1>x0:a[y,x0:x1+1]=True
    return a
POCAS=[(128,240,34,7,4),(262,298,66,10,9),(528,262,30,6,5)]
FX=[]
def molha(C):
    C=C.astype(float).copy();vd=eh('janela')
    # la fora: tres filas de abeto alto sumindo na neblina
    ceu=hx('8b9496')[0];C[vd]=ceu;C[vd&(yy<58)]=hx('838c8f')[0];C[vd&(yy<46)]=hx('7a8386')[0]
    for col,L_ in(('7b8689',((205,50,9),(217,44,10),(240,47,10),(256,52,9))),('626e71',((211,60,9),(228,54,10),(250,58,10))),('434e51',((201,42,13),(262,38,14),(222,74,9)))):
        c=hx(col)[0]
        for i,(x,tp_,w_) in enumerate(L_):C[abeto(x,tp_,104,w_,x)&vd]=c
        C[vd&(yy>90)]=C[vd&(yy>90)]*.75+ceu*.25
    # vidro embacado embaixo e nos cantos, com escorridos limpos
    for a,b in VX:
        for c,d in VY:
            m=vd&(xx>=a)&(xx<=b)&(yy>=c)&(yy<=d);e=np.minimum((d-yy)/((d-c)*.55),np.minimum(xx-a,b-xx)/7.);e=np.clip(1-e+.12*np.sin(xx*.9+a),0,1);k=np.round(e*3)/3*.42*m;C=C*(1-k[...,None])+hx('a3acae')[0]*k[...,None];r=ruido(a+c)
            for _ in range(0):
                x=int(r.integers(a+3,b-2));y=int(r.integers(c+2,c+(d-c)//2));n=int(r.integers(8,(d-c)-4))
                for q in range(n):
                    if y+q>=d:break
                    if vd[y+q,x]:C[y+q,x]=C[y+q,x]*.80
                    if q in(n//3,2*n//3):x+=int(r.integers(-1,2))
                y=min(y+n,d-1)
                if vd[y,x]:C[y,x]=hx('c3cbcc')[0]
    return C
# ---------------------------------------------------------------- luz e forma
def monta(fogo=0.,SO=None):
    dur=eh('parede','chao','lado');Y=np.where(dur,liso(Y0,np.unique(N,return_inverse=True)[1].reshape(H,W),5.),liso(Y0,D,1.2));Q=np.where(dur,liso(Q0,np.unique(N,return_inverse=True)[1].reshape(H,W),6.),liso(Q0,D,1.5))
    for n_ in('lareira','lado','soleira'):
        M=eh(n_);kk=D if n_!='lado' else D*50+(yy+(D*37)%60)//64;_,iv=np.unique(np.where(M,kk,-1),return_inverse=True);iv=iv.ravel();c_=np.bincount(iv);Y=np.where(M,(np.bincount(iv,Y.ravel())/c_)[iv].reshape(H,W),Y);Q=np.where(M,(np.bincount(iv,Q.ravel())/c_)[iv].reshape(H,W),Q)
    Q=np.where(eh('lado')&(xx<200),-1,Q)
    if fogo:Y=np.where(eh('chao','tapete'),Y+np.log2(1+fogo*FR*1.3*(np.hypot((xx-379)/150,(yy-195)/90)<1)),Y)
    T=2.15+1.05*(Y+1.6);P=np.zeros((H,W));K=np.zeros((H,W),bool);JU=K.copy()   # P = relevo da peca, K = fresta preta
    e=enfeites();cs=eh('casaco')
    # parede: toras inteiras, redondas; luz em cima, barriga, sombra embaixo e fresta
    ps=eh('parede');toras=[]
    M=ps;base=[]
    for k in np.unique(D[M]):
        a=np.where((D==k).any(1))[0];base.append((a[0],a[-1]))
    bs=sorted({b for a,b in base if b-a>8});CE=[];[CE.append(b) for b in bs if not CE or b-CE[-1]>6]
    ant=-1
    for j,b in enumerate(CE+[171]):
        fx=ps&(yy>ant)&(yy<=b);h=b-ant;u=(yy-ant-1)
        P[fx]+=np.select([u==0,u<=2,u<=h*.34,u<=h*.62,u<=h*.84],[-.35,.55,.75,.0,-.55],-1.15)[fx];K|=fx&(yy==b)&(b<165)
        r=ruido(j+3);P[fx]+=r.uniform(-.22,.22)
        for _ in range(9):   # veio comprido, quase sem contraste
            x=int(r.integers(82,600));y=ant+2+int(r.integers(2,max(3,h-4)));n=int(r.integers(18,60));P[y:y+1,x:x+n]-=.55*ps[y:y+1,x:x+n]
        if r.random()<.75:  # um no por tora
            x=int(r.integers(95,600));y=ant+int(h*.45);P[y-1:y+3,x:x+7]-=.5*ps[y-1:y+3,x:x+7];P[y:y+2,x+2:x+5]-=1.
        ant=b
    FX[:]=CE;rod=ps&(yy>158);P[rod]=np.where(yy[rod]==159,.9,-.1);K&=~rod;K|=ps&(yy==158)
    # chao: tabua com tom proprio, junta 1 tom abaixo, fresta preta so na ponta
    for n_ in('chao','lado'):
        M=eh(n_)
        for k in np.unique(D[M]):
            m=D==k;r=ruido(k);P[m]+=r.uniform(-.30,.30)
            ys,xs=np.where(m)
            if len(ys)<60:continue
            y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
            for _ in range(max(1,len(ys)//420)):
                if n_=='chao':
                    y=int(r.integers(y0+2,max(y0+3,y1-1)));x=int(r.integers(x0,max(x0+1,x1-14)));n=int(r.integers(12,44));P[y,x:x+n]-=.5*m[y,x:x+n]
                else:
                    x=int(r.integers(x0,x1+1));y=int(r.integers(y0,max(y0+1,y1-20)));n=int(r.integers(15,50));P[y:y+n,x]-=.5*m[y:y+n,x]
        em=M&(((V(D,-1,0)!=D)&(V(N,-1,0)==n_)) if n_=='chao' else ((V(D,0,-1)!=D)&(V(N,0,-1)==n_)));JU|=em
        em2=M&(((V(D,0,-1)!=D)&(V(N,0,-1)==n_)) if n_=='chao' else False);JU|=em2
        if n_=='chao':
            K|=em&(V(em2,-1,-1)|V(em2,-1,0)|V(em2,-1,1)|V(em2,0,0)|V(em2,0,1));lu=M&V(em,1,0);P[lu]+=.35
    P[eh('chao')&(yy>300)]-=.35;P[eh('parede')&(yy<18)]-=.55;P[eh('parede')&(yy<8)]-=.4
    # movel: aresta de cima pega luz, a de baixo e o lado longe do fogo escurecem
    lado_=np.where(xx<379,1,-1)
    for n_,a,b in(('estante',.9,-.9),('viga',1.1,-1.1),('mesinha',1.,-.9),('cabide',1.,-.9),('caixilho',.9,-.9),('porta',.7,-.7),('lareira',.8,-.9),('soleira',.5,-.8),('casaco',1.,-.6),('polt',.7,-.7)):
        M=eh(n_);c=M&(V(D,1,0)!=D);d=M&(V(D,-1,0)!=D);P[c]+=a;P[d&~c]+=b
        de=M&np.where(xx<379,V(D,0,-1)!=D,V(D,0,1)!=D);es=M&np.where(xx<379,V(D,0,1)!=D,V(D,0,-1)!=D);P[de&~d]+=.45;P[es&~c]-=.6
        K|=d&(V(N,-1,0)==n_)&(V(D,0,1)==D)&(V(D,0,-1)==D)&(n_ in('estante','mesinha','viga','polt'))
    P[eh('casaco')]+=1.05;P[eh('cabide')]+=.5;P[eh('abajur')&(yy>118)]-=1.2
    M=eh('soleira')&(yy<195);P[M]-=.9;[P.__setitem__(D==k,P[D==k]+ruido(k).uniform(-.5,.5)) for k in np.unique(D[M])];M=eh('lareira');[P.__setitem__(D==k,P[D==k]+ruido(k).uniform(-.45,.45)) for k in np.unique(D[M])]
    for k in np.unique(D[eh('estante','viga','mesinha','porta','caixilho')]):   # veio do movel
        m=D==k;ys,xs=np.where(m);r=ruido(k)
        if len(ys)<150:continue
        dt=xs.max()-xs.min()>=ys.max()-ys.min()
        for _ in range(len(ys)//160):
            y=int(r.integers(ys.min()+1,ys.max()));x=int(r.integers(xs.min(),xs.max()));n=int(r.integers(6,18));s=(slice(y,y+1),slice(x,x+n)) if dt else (slice(y,y+n),slice(x,x+1));P[s]-=.6*m[s]
    # cortina: cada dobra e um rolo
    M=eh('cortina')
    for k in np.unique(D[M]):
        m=D==k;ys,xs=np.where(m)
        if xs.max()-xs.min()>16:continue
        x0,x1=xs.min(),xs.max()+1;u=(xx-x0)/(x1-x0);u=np.where(xx<231,u,1-u);P[m]+=np.select([u<.25,u<.55,u<.8],[-.7,.1,.75],-.3)[m];P[m&(yy>132)]-=.4;P[m&(yy<30)]-=.7
    # livro: lombada redonda, topo claro, pe na sombra
    M=eh('livros')
    for k in np.unique(D[M]):
        m=D==k;ys,xs=np.where(m);x0,x1=xs.min(),xs.max();y0,y1=ys.min(),ys.max();P[m]+=ruido(k).uniform(-.2,.3);P[m&(xx==x1)]-=1.;P[m&(xx==x0)]+=.3;P[m&(yy<=y0+2)]-=.9;P[m&(yy>=y1)]-=.8
        if x1-x0>=3 and y1-y0>12:
            for q in(y0+5,y1-4):P[m&(yy==q)&(xx<x1)]+=1.3
    # sombra de contato no chao e sombra na parede
    ch=eh('chao','tapete')
    for n_,w_,h_,f_ in(('mesinha',1.15,7,1.3),('polt',1.12,9,1.4),('estante',1.06,7,1.3),('soleira',1.0,5,.9)):
        ys,xs=np.where(eh(n_));c=(xs.min()+xs.max())/2;l=(xs.max()-xs.min())/2*w_;b=ys.max();b=b-5 if n_ in('mesinha','polt') else b-1;v=((xx-c)/l)**4+((yy-b)/h_)**2;P[ch&(v<.35)]-=.5
    ys,xs=np.where(eh('abajur'));v=((xx-581)/16)**2+((yy-188)/4.5)**2;P[ch&(v<1)]-=1.2
    P[eh('chao')&(yy<175)]-=.9;P[eh('chao')&(yy>=175)&(yy<179)]-=.4;tp=eh('tapete');P[eh('chao')&(V(tp,2,0)|V(tp,1,0))]-=1.1
    dn=eh('estante','cabide','casaco','cortina','viga','lareira','caixilho')|e.M;pr=eh('parede','lareira')
    s=np.zeros((H,W),bool)
    for i in range(1,6):s|=np.where(xx<379,V(dn&eh('cabide','cortina','caixilho')|e.M&(xx<200),i,-min(i,4)),V(dn&eh('estante'),i,min(i,5)))
    P[s&eh('parede')&~dn]-=.95
    s=np.zeros((H,W),bool)
    for i in range(1,5):s|=V(e.M&(yy<111)&(xx>300),i,2)
    P[s&eh('lareira')&~e.M]-=1.;vi=eh('viga')
    for i in range(1,8):P[V(vi,i,0)&eh('lareira','parede')&~vi]-=.25
    # quina da sala
    P[eh('parede')&((xx<92)|(xx>612))]-=.7
    # janela: luz fria deitada no chao, em dois vidros
    def vid(a,b):X=xx+(yy-205)*.75;return eh('chao')&(yy>204)&(yy<252)&(X>a)&(X<b)
    # reflexo do fogo na madeira perto da soleira
    # ---- tarde de neblina: o ceu entra pela janela; brasa e lampiao quase nao iluminam
    fr=RAIO['ceu']*MIX['ceu'];qe=RAIO['fogo']*MIX['fogo']*(1+fogo*1.1)+RAIO['lamp']*MIX['lamp']*(1+fogo*.6)+RAIO['vela']*MIX['vela'];lm=np.array([.3,.59,.11]);a_=fr@lm;b_=qe@lm
    TB=eh('chao','parede')
    kk=np.where(eh('chao'),D*300+(xx+(D*17)%7)//7,np.digitize(yy,CE,right=True)*300+(xx+(np.digitize(yy,CE,right=True)*13)%11)//11+900000);_,iv=np.unique(np.where(TB,kk,-1),return_inverse=True);iv=iv.ravel();c_=np.bincount(iv)
    pl=lambda A:np.where(TB,np.where(np.abs(np.log2(((np.bincount(iv,A.ravel())/c_)[iv].reshape(H,W)+1e-5)/(A+1e-5)))<.5,(np.bincount(iv,A.ravel())/c_)[iv].reshape(H,W),A),A)
    b_=np.where((xx>404)&(xx<450)&(yy<104),b_*.12,b_)
    tp=eh('tapete');a_=np.where(tp,.030-.012*np.clip((xx-300)/150.,-1,1),a_);fl=eh('chao')|tp
    poc=np.clip(1-np.hypot((xx-304)/92.,(yy-200)/34.),0,1);b_=np.where(fl,b_*.5+poc**1.3*.060*(1+fogo*.6),b_);b_=np.where(tp,poc**1.2*.03,b_)
    a_=a_*(1-.45*np.clip((xx-430)/230.,0,1))*(1-.40*np.clip((yy-270)/48.,0,1))
    if LANT:a_=np.full((H,W),.100);b_=np.full((H,W),.048)
    a_,b_=pl(a_),pl(b_);a_=a_ if LANT else np.where(QL&fl,np.where(tp,.30,.34)*(1.12-.35*(yy-Y_A)/(Y_B-Y_A)),a_);EXP=np.log2((a_+b_+.0055*np.clip(1.15-np.abs(xx-420)/420.,.3,1))/.030);T=1.45+.62*EXP-.55*eh('tapete')-.35*(eh('lado')&(xx<200))+.95*eh('livros')+.75*eh('estante');T=np.where(T>2.6,2.6+(T-2.6)*.55,T);gf=np.clip(b_/(a_+b_+.004),0,1)*np.clip((T-.7)/.8,0,1);gc=1-gf;lz=np.clip((T-.4)/2.2,0,1)
    # recorte: aresta virada para o fogo acende em ambar, virada para a janela acende em cinza frio
    ob=eh('polt','mesinha','estante','viga','lareira','cabide');bv=lambda k:ob&(V(N,0,k)!=N)
    rq=eh('polt')&bv(-1)&(yy<205)&(yy>158)
    rf=eh('polt')&((V(N,1,0)!=N)|(V(N,0,1)!=N)&(yy<200));T=T+1.5*rf+2.2*rq;gf=np.where(rq,1.,np.where(rf,0,gf));lz=np.clip((T-.4)/2.2,0,1)
    P=np.where(P>0,P*(.25+.5*lz),P*(.50+.30*lz))
    TT=(T+P)*2;t=np.round(TT).astype(int);t=np.clip(t,0,8);t=np.where(eh('livros','casaco','abajur','varao'),t,np.where(P==np.round(P,9),t,t))
    fino=eh('livros','caixilho','cabide','varao','abajur','mesinha');t=np.where(fino,t,modo(t,1));
    pj=eh('lareira','soleira');JU|=pj&(((V(D,-1,0)!=D)&(V(N,-1,0)==N))|((V(D,0,-1)!=D)&(V(N,0,-1)==N)));t[JU]=np.clip(t[JU]-np.where(pj[JU],3,2),0,8);t[K]=0;t[eh('soleira')]=np.minimum(t[eh('soleira')],7-1*(yy[eh('soleira')]>194));t[eh('soleira')&(yy>194)&((xx<333)|(xx>426))]=3
    # quente ou frio: troca de paleta na junta das pecas do chao, liso no resto
    qv=Q.copy()
    for n_ in('chao',):
        M=eh(n_);kk=D*400+(xx+ (D*13)%11)//8;_,iv=np.unique(np.where(M,kk,-1),return_inverse=True);iv=iv.ravel();qv=np.where(M,(np.bincount(iv,Q.ravel())/np.bincount(iv))[iv].reshape(H,W),qv)
    qt=qv>.12;mx=np.round(np.clip(gf*1.5-.25,0,1)*4)/4;mx=np.where(eh('chao','parede','lado','tapete'),modo((mx*4).astype(int),2)/4,mx);qt|=eh('soleira')&(yy<195);qt=np.where(eh('parede'),modo(qt.astype(int),3)>0,qt);C=np.zeros((H,W,3))
    for n_,r in MAT.items():
        M=eh(n_)
        if M.any():a,b=cinza(meio(morta(R[r][0],.42))),meio(morta(R[r][1],.88));C[M]=a[t[M]]*(1-mx[M])[:,None]+b[t[M]]*mx[M][:,None]
    for k in np.unique(D[eh('porta')]):
        m=D==k;xs=np.where(m)[1]
        if np.ptp(np.median(AL[m],0))<.006 and np.median(AL[m])<.02:C[m]=np.where((xx-xs.min()<2)[m][:,None],hx('16110f')[0],hx('0a0b0e')[0])
    C[eh('lado')&(xx>664)]=np.where(((D%2)==0)[eh('lado')&(xx>664)][:,None],hx('0b0d10')[0],hx('0e1114')[0])
    M=eh('cortina')
    for k in np.unique(D[M]):
        m=D==k;xs=np.where(m)[1]
        if xs.max()-xs.min()>16:C[m]=hx('0f0d0b 1a1712 2b2519 43392a 574a34')[np.clip(np.where(yy[m]==yy[m].min(),4,np.where(yy[m]==yy[m].max(),1,3)),0,4)]
    srgb=lambda x:255*np.where(x<=.0031308,12.92*x,1.055*np.clip(x,1e-9,None)**(1/2.4)-.055)
    for k in np.unique(D[eh('livros')]):
        m=D==k;a,b=auto(srgb(np.median(AL[m],0))*.85);a=cinza(meio(morta(a,.42)),.3);b=meio(morta(b,.6));C[m]=a[t[m]]*(1-mx[m])[:,None]+b[t[m]]*mx[m][:,None]
    # tapete: desenho em 5 fios, luz em degraus largos
    M=eh('tapete');FI=hx('5c2a26 3c2022 2c3a44 8c7d60 201617');a=srgb(AL[M]);i=((a[:,None]-hx('8a2a30 4a1420 2a4a68 c8a868 2a1018')[None])**2).sum(2).argmin(1);ix=np.full((H,W),-1);ix[M]=i;
    for j,b in enumerate(FI):
        m=M&(ix==j);A_,B_=auto(b);B_=np.array(A_)*[1.1,.98,.86];B_=np.minimum(B_,b*1.22+6);a=cinza(meio(morta(A_,.50)),.28);bq=meio(morta(B_,.85));tt=np.clip(np.round((T+P+.35)*2).astype(int),0,8);tt=modo(np.where(M,tt,2),2);C[m]=a[tt[m]]*(1-mx[m])[:,None]+bq[tt[m]]*mx[m][:,None]
    # janela: vidro com a serra; abajur e fogo
    M=eh('janela');v=srgb(np.clip(E[M],0,1));pal=hx('4b5254 666d6f 7b8385 8a9295 939b9e');C[M]=pal[np.argmin(((v[:,None]*[1,1,1]-hx('5a7d80 7a9896 98aea6 a9bcae ffffff')[None])**2).sum(2),1)]
    ab=eh('abajur')&(yy<118);u=(xx-581)/12.;C[ab]=hx('1a1716 26211e 332c27 40382f')[np.clip(np.where(yy[ab]<98,1,2)+(np.abs(u[ab])<.45)*1-(np.abs(u[ab])>.85)*1,0,3)];C[ab&(yy>=115)]=hx('1c1816')[0]
    # boca da lareira: tijolo com fuligem, cinza fria amontoada, dois tocos queimados
    M=eh('fundo_l','fogo','lenha');F=hx('07080a 0b0d10 11151a 181d22 20262b');g=(xx-354)/50.;tm=np.where(yy>166,2,np.where(yy>150,1,0))+np.where((g>.55)&(yy>152),1,0);tm=np.where((g<.12)|(yy<142),0,tm);C[M]=F[np.clip(tm,0,4)][M];tj=M&((yy%7==0)|((xx+(yy//7%2)*7)%14==0))&(yy<172);C[tj]=C[tj]*.62
    r=ruido(31);al_=np.array([5.2*np.exp(-((x-377)/13.)**2)+2.2*np.exp(-((x-392)/6.)**2)+.6*np.sin(x*.8) for x in range(W)]);CI=hx('24282a 34393b 474d4f 5b6263');m=M&(180-yy<=al_[xx]+1);ta=np.where(180-yy>=al_[xx],3,np.where(xx>378,1,2));C[m]=CI[ta][m]
    for x0,y0,n,dy in((364,174,24,-.10),(371,170,20,.16)):
        for q in range(n):
            y=int(round(y0+q*dy))
            for k,c in enumerate(('3a4043','16181a','0c0d0f','060708')):
                if M[y+k,x0+q]:C[y+k,x0+q]=hx(c)[0] if not(k==0 and q%5==3) else hx('16181a')[0]
        C[y0:y0+3,x0]=hx('4a4f51')[0]
    ar=eh('lareira')&(V(M,0,1)|V(M,0,-1)|V(M,-1,0));C[ar]=C[ar]*.55
    fu=eh('lareira')&(yy>112)&(yy<150)&(np.hypot((xx-379)/26.,(yy-146)/27.)<1);C[fu]=C[fu]*.68
    C[eh('')]=hx('07080b')[0];
    for x in(122,139,160):
        for a,b,c_ in((0,0,3),(0,1,2),(1,0,2),(1,1,1),(2,1,1),(-1,0,1),(-1,1,0)):C[60+a,x+b]=R['lat'][0][c_]*.5
    ne=np.where(eh('cortina','caixilho'),.10,.02);ne=np.where(eh('janela',''),0,ne);C=C*(1-ne[...,None])+np.array([112,121,124.])*ne[...,None]
    lu=np.clip(.16+.30*np.clip(T,0,3),0,1.);brl=e.M&((e.C.max(2)>215)&(np.hypot(xx-308,yy-131)<14));lu=np.round(lu*7)/7;q=morta(e.C,.5)*lu[...,None]*(np.array([.92,1.,1.02])+mx[...,None]*np.array([.18,-.03,-.2]));C[rq]=np.where((eh('estante')|eh('viga'))[rq][:,None],hx('6e4626')[0],hx('54403a')[0]);ha=np.hypot(xx-308,(yy-131)/1.1);C=np.where(((ha<30)&~e.M)[...,None],C+np.where(ha<17,1.,.5)[...,None]*np.array([26,15,4.]),C);C[e.M]=np.where(brl[e.M][:,None],e.C[e.M],q[e.M])
    return molha(C).round().clip(0,255).astype(np.uint8),t
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(3) as ex:S=[a for a,_ in ex.map(monta,(0.,.16,.34))]
    J=json.load(open('r15/niveis6.json'))[0]
    LANT=1;Image.fromarray(monta(0.)[0]).save('r15/sala_l.png');LANT=0
    for i,a in enumerate(S):Image.fromarray(a).save(f'r15/n35_{i}.png')
    print('cores',len(np.unique(S[0].reshape(-1,3),axis=0)),S[0].mean().round(1),'preto %.1f%%'%(100*(S[0].max(2)<34).mean()))
    Image.fromarray(S[1]).resize((2115,954),0).save('r15/n35.png')
    # facho: camada separada, vai por cima dos bonecos
    print('facho',np.percentile(FA[FA>0],[10,50,90,99]).round(2));z=np.clip(FA/np.percentile(FA[FA>0],92),0,1)*np.clip(1.15-(yy-60)/300.,.4,1);z=cv2.medianBlur((np.round(cv2.GaussianBlur(z.astype(np.float32),(0,0),1.6)*6)*40).astype(np.uint8),7)/240.;A=np.zeros((H,W,4),np.uint8);A[...,:3]=(168,184,190);A[...,3]=(z*112).astype(np.uint8);A[eh('janela'),3]=0;Image.fromarray(A).save('r15/facho.png')
    b=S[1].astype(float);k=A[...,3:]/255.;Image.fromarray((b*(1-k)+A[...,:3]*k).astype(np.uint8)).resize((2115,954),0).save('r15/n35.png')
    # breu: escuridao que mora na porta; vai por cima dos bonecos, em degraus que seguem as toras e tabuas
    lin=np.where(yy<171,yy//19*7,(yy-171)//13*11);jg=((lin*37)%17-8)*1.6;v=np.clip((xx+jg-505-.10*np.abs(yy-190))/125.,0,1);v=np.maximum(v,np.clip((yy+((xx//23*13)%7)-286)/60.,0,1)*.6);v=np.maximum(v,np.clip((70-yy+((xx//31*11)%9))/90.,0,1)*.55*np.clip((np.hypot((xx+jg*2.2-231)/110.,(yy//9*9-60)/80.)-.75)/.9,0,1))
    v=np.round(v**.9*8)/8;v=cv2.medianBlur((v*240).astype(np.uint8),5)/240.;A=np.zeros((H,W,4),np.uint8);A[...,:3]=(4,5,7);A[...,3]=(v*.90*255).astype(np.uint8);Image.fromarray(A).save('r15/breu.png')
    # vulto na neblina: homem de chapeu parado entre os pinheiros, so no vidro
    im=Image.new('L',(W*4,H*4));d=ImageDraw.Draw(im);q=lambda *p:[(a*4,b*4) for a,b in p];x=246
    d.ellipse([(x-3.6)*4,66*4,(x+3.6)*4,76*4],fill=255);d.polygon(q((x-7,69),(x+7,69),(x+7,70.4),(x-7,70.4)),fill=255);d.polygon(q((x-3.8,69),(x-3.2,64.5),(x+3.2,64.2),(x+3.8,69)),fill=255);d.polygon(q((x-2,75),(x+2,75),(x+3,78),(x+9,81),(x+10.5,90),(x+10,104),(x-10,104),(x-10.5,90),(x-9,81),(x-3,78)),fill=255)
    m=cv2.resize(np.array(im,np.float32),(W,H),interpolation=cv2.INTER_AREA)>120;m&=eh('janela');A=np.zeros((H,W,4),np.uint8);A[m]=(62,70,73,255);A[m&~V(m,0,-1)]=(80,89,92,255);A[m&(yy>94)]=(76,84,87,255);Image.fromarray(A[30:110,190:270]).save('r15/vulto.png')
    # neblina rasteira: faixa que emenda nas pontas, tres degraus
    r=np.random.default_rng(5);F=np.zeros((64,W))
    for k in range(1,9):
        a=2*np.pi*k*xx[:64]/W;F+=np.sin(a+r.uniform(0,6)+yy[:64]*r.uniform(-.05,.05))*r.uniform(.5,1)/k**.6
    F=(F-F.min())/np.ptp(F);u=yy[:64]/63.;F=np.clip(F*1.5-.25,0,1)*np.sin(np.pi*np.clip(u,0,1))**.8;F=np.round(F*4)/4;F=cv2.medianBlur((F*240).astype(np.uint8),5)/240.
    A=np.zeros((64,W,4),np.uint8);A[...,:3]=(150,166,172);A[...,3]=(F*64).astype(np.uint8);Image.fromarray(A).save('r15/nevoa.png')
