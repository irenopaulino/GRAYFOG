"""acabamento: linhas entre pecas, detalhes grandes, cabeca a mao, folhas para o jogo e luz em degraus"""
import pickle,numpy as np,cv2,json
from PIL import Image
PARTES=['nada','pele_cab','pele_mD','pele_mE','cabelo','jaq','mangaD','mangaE','gola','camisa','quadril','pernaD','pernaE','botaD','botaE','pescoco','pistola']
import os;ZUMBI=os.environ.get('ZUMBI')=='1'
ix=PARTES.index;MAT=np.array([0,1,1,1,2,3,3,3,3,4,5,5,5,6,6,1,13])   # 0 nada 1 pele 2 cabelo 3 jaqueta 4 camisa 5 jeans 6 bota 7 faca 8 grisalho
hx=lambda s:[[int(c[i:i+2],16) for i in(0,2,4)] for c in s.split()]
FRIA=[hx('000000 '*5),hx('2a1c1a 553b30 966753 cc8f6c e6ae86'),hx('121112 1d1a19 2b2623 423a34 5a5047'),hx('121517 24261f 383a2f 505344 696b59'),hx('190e0e 2a1614 43231b 5c3024 74402e'),hx('0a1520 15283a 244058 335373 3b5f80'),hx('0d0a0b 1a1416 2a2022 3b3031 4c4040'),hx('2a3236 59666d 8b999e b9c6c8 dfe8e6'),hx('2a2a28 4a4844 6e6a63 8c867c a8a296')]
QUENTE=[hx('000000 '*5),hx('2c1b16 623c2a a66c48 de9e68 f8ca90'),hx('141313 221d18 3a2e20 604a2e 8c6a3c'),hx('141412 2a261b 463d29 73603a a8864a'),hx('1c0d0b 38170f 5c2a18 8a4422 b8662e'),hx('0c1620 1c2e3f 32495c 4c6172 5a6b74'),hx('0f0a09 22160f 3a2719 5c3e24 805832'),hx('2e2c28 6a6152 a89470 e0c48c fff0c0'),hx('2c2820 54493a 80694a ac8a58 d4ae70')]
LIM=[[.3,.6,1.],[.34,.62,1.02],[.3,.7,1.1],[.46,.92,1.62],[.4,.8,1.2],[.41,.88,1.42],[.36,.8,1.24],[.3,.6,1.],[.3,.6,1.],[.34,.62,1.]]
RF=np.array(FRIA+[hx('131211 211f1e 353130 4d4845 6a6460')]);RQ=np.array(QUENTE+[hx('15120f 28211b 403730 5c5046 7c6c5c')]);RQ=np.round(RF*.45+RQ*.55).astype(int)
# 10 jeans, 11 jaqueta e 12 bota do lado de la: sempre mais escuros que os da frente, em qualquer luz
_lo=lambda A,k:np.round(A*np.array([.60,.63,.70])*k).astype(int)
RF=np.concatenate([RF,[_lo(RF[5],1),_lo(RF[3],1.06),_lo(RF[6],1)]]);RQ=np.concatenate([RQ,[_lo(RQ[5],.95),_lo(RQ[3],.95),_lo(RQ[6],.95)]]);LIM=LIM+[LIM[5],LIM[3],LIM[6]]
RF=np.concatenate([RF,[hx('08090b 191b1f 2c2f35 4a4f57 7c838c')]]);RQ=np.concatenate([RQ,[hx('0b0a09 211e1b 3d352c 6b5a42 b0905c')]]);LIM=LIM+[[.42,.8,1.25]]   # 13 pistola
if ZUMBI:                                                                     # o morto, na mesma familia do heroi: pano gasto e frio, pele cinza, podre arroxeado, sangue seco
    for k,a,b in((1,'20201c 4a4a3e 7a7864 a39f86 c6c1a5','231c15 5a4a34 937c58 c2a878 e6cf9c'),(2,'0d0d0e 191819 282626 3a3635 4f4a47','0f0c0b 1f1916 332821 4d3d2f 6c573f'),(3,'171817 33332f 545249 767162 969080','1c1611 43372a 6f5e40 98835a c0aa7a'),(4,'100607 230b0c 380f0e 4b1512 611d18','130706 2c0d0b 461410 5e1d17 782a20'),(5,'0f0c0c 211a19 342a27 493b36 5e4e47','110e0d 28211e 44372f 604d3f 7d6752'),(6,'0a090a 171415 272122 383031 4b4141','0d0a09 1f1713 34271e 503c2c 6f563e'),(7,'2a2720 5c5546 8e866e b9b092 dcd4b4','2e281d 685a3f a08d63 cdb888 f0e0b2'),(8,'111110 252420 3a3830 504c40 676253','15110d 2e261b 4c3e2a 6a573a 877252'),(9,'17161a 352f34 57494d 776562 948478','1b1412 40302a 684b3e 8c6a52 b08b6a')):RF[k]=hx(a);RQ[k]=np.round(np.array(hx(a))*.4+np.array(hx(b))*.6)
    RF[13]=hx('0c0506 1f090a 37100f 521b19 6e302a');RQ[13]=hx('100605 270c0a 451610 632619 813d2b');LIM[13]=[.4,.8,1.2];LIM[8]=LIM[3];LIM[9]=LIM[1]
    for k,q in((10,5),(11,3),(12,6)):RF[k]=_lo(RF[q],1);RQ[k]=_lo(RQ[q],.95)
    _t=np.random.default_rng(11).random((32,32,32))
    def ru(X,Y,Z,e):                                                           # mancha macia presa no corpo, nao na tela
        o=[]
        for a in(X,Y,Z):a=np.asarray(a,float)*e+50;i=np.floor(a).astype(int);f=a-i;o.append((i%32,(i+1)%32,f*f*(3-2*f)))
        (a,b,f),(c,d,g),(h,k,l)=o;m=lambda x,y,t:x*(1-t)+y*t;return m(m(m(_t[a,c,h],_t[b,c,h],f),m(_t[a,d,h],_t[b,d,h],f),g),m(m(_t[a,c,k],_t[b,c,k],f),m(_t[a,d,k],_t[b,d,k],f),g),l)
    def junto(m,n):                                                            # so mancha grande: ponto solto sai, buraquinho fecha
        m=m.copy()
        for inv in(0,1):
            a=~m if inv else m;q,l,st,_=cv2.connectedComponentsWithStats(a.astype(np.uint8),connectivity=4)
            for i in range(1,q):
                if st[i,4]<n:m[l==i]=bool(inv)
        return m
# cabeca: material e tom, escolhidos ponto a ponto. letra: h cabelo, g grisalho, p pele, b barba; numero = tom
CAB='''.. .. .. .. .. h0 h1 h0 h1 h1 h0 h0 .. .. ..
.. .. .. h0 h1 h2 h3 h3 h2 h3 h3 h2 h0 .. ..
.. .. h0 h2 h3 h2 h4 h3 h3 h4 h3 h2 h2 h0 ..
.. h0 h1 h2 h3 h3 h2 h3 h2 h3 h2 h3 h1 h0 ..
.. h0 h1 h2 h2 h2 h3 h1 h2 p2 h1 p3 p3 .. ..
.. h0 h1 h2 h2 h2 h2 h1 p2 p3 p3 p3 p4 .. ..
.. h0 h1 h1 h2 h2 h2 h1 p2 p2 b2 b1 b2 .. ..
.. .. h0 h1 h1 g2 h1 p2 p3 p2 g3 b0 p2 .. ..
.. .. h0 p2 p3 g1 h2 p2 p3 p3 p2 p2 p3 .. ..
.. .. h0 p3 p2 g2 p2 p3 p3 p4 p3 p2 p3 p3 ..
.. .. h0 p2 p1 b3 p2 p2 p3 p3 p3 p2 p2 .. ..
.. .. .. p1 p2 b3 b3 p2 p2 b3 b2 b2 b2 .. ..
.. .. .. p1 p2 b2 b3 b3 b3 b3 b2 p1 p2 .. ..
.. .. .. p2 p1 b2 b2 b3 b2 b3 b3 b3 b3 .. ..
.. .. .. p2 p2 p1 b2 b2 b2 b3 b4 b3 b3 .. ..
.. .. .. p3 p2 p2 p1 p1 b1 b1 b2 b1 .. .. ..
.. .. .. p3 p3 p2 p2 p1 p1 p1 p1 .. .. .. ..
.. .. .. .. p3 p3 p2 p2 p1 p1 p1 .. .. .. ..
.. .. .. .. .. p3 p3 p2 p2 p1 .. .. .. .. ..'''.split('\n')
if ZUMBI:CAB='''.. .. .. .. .. h0 h1 h1 h0 h1 h0 .. .. .. ..
.. .. .. h0 h1 h2 h3 h2 h1 h3 h2 h1 .. .. ..
.. .. h0 h2 h3 h2 h3 h2 h2 h3 h2 h2 h1 .. ..
.. h0 h1 h2 h2 h3 h2 h3 h2 p2 h3 h2 p2 .. ..
.. h0 h1 h2 h3 h2 h2 h1 p2 p3 h1 p3 p3 .. ..
.. h0 h1 h2 h2 h1 h1 p2 p2 p3 p3 p3 p4 .. ..
.. h0 h1 h1 h2 h1 p1 p2 b2 b1 b0 b0 p2 .. ..
.. .. h0 h1 p1 p2 p1 b2 b1 b0 w3 b0 p2 .. ..
.. .. h0 p1 p3 p1 p2 p3 b2 b1 b1 p2 p3 .. ..
.. .. h0 p1 p2 p2 p3 p4 p3 p2 p2 p2 p3 p3 ..
.. .. .. p1 p1 p2 b2 b1 p2 p3 p2 b1 p1 .. ..
.. .. .. p1 p2 p2 b1 b0 b1 p2 p2 p1 p2 .. ..
.. .. .. p1 p2 b2 b1 b1 f1 f0 f0 f0 .. .. ..
.. .. .. p1 p2 p2 b2 p1 f1 f0 f0 r2 .. .. ..
.. .. .. p1 p1 p2 p2 p2 p1 r1 r2 r2 p2 .. ..
.. .. .. p2 p1 b1 p1 p1 r1 r1 r1 .. .. .. ..
.. .. .. p2 p2 p2 b1 p1 p1 p1 r1 .. .. .. ..
.. .. .. .. p2 p2 b2 b1 p1 p1 .. .. .. .. ..
.. .. .. .. .. p2 p1 b1 p1 .. .. .. .. .. ..'''.split('\n')
BARBA={1:'33201a',2:'553428'}
v=lambda A,y,x:np.roll(A,(y,x),(0,1))
def limpa(p,z,N):
    """tira ponto que sobra de uma peca (menos de 3) e degrau solto na silhueta"""
    for k in range(1,16):
        n,l,st,_=cv2.connectedComponentsWithStats((p==k).astype(np.uint8),connectivity=4)
        for i in range(1,n):
            if st[i,4]<3 and k!=9:
                m=l==i;d=cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8))>0;q=p[d&~m];q=q[q>0];p[m]=np.bincount(q).argmax() if len(q) else 0
    viz=sum((v(p,*d)>0).astype(int) for d in((0,1),(1,0),(0,-1),(-1,0)));p[(viz<=1)&(p>0)]=0;p[(viz>=3)&(p==0)]=v(p,0,1)[(viz>=3)&(p==0)];return p
import math
DXY=(0,0)
NC=None   # relevo do rosto: sempre o mesmo, tirado da pose parada
def finaliza(q,xc=None,calma=False,yc=None):
    p,N,z,R,fa,hj=[np.array(a) for a in q[:6]];ex=q[6] if len(q)>6 else {};gira=abs(ex.get('ang',0))>25;p=limpa(p,z,N);H,W=p.shape
    # cabeca desenhada entra presa no lugar da cabeca do modelo
    ca=np.isin(p,[1,4]);ys,xs=np.where(ca);y0=ys.min() if yc is None else yc;x0=xs[ys<y0+12].min() if xc is None else xc;yy,xx=np.mgrid[0:H,0:W]
    p[ca|((p==15)&((yy<y0+17) if not gira else (np.hypot(yy-hj[1],xx-hj[0])<9)))]=0
    S=np.zeros((H,W,3),np.float32);w=np.zeros((H,W),np.float32)                 # relevo alisado dentro da peca
    for k in range(1,17):
        m=(p==k).astype(np.float32)
        if m.sum():g=1.4 if k in(11,12,10) else 1.2;a=cv2.GaussianBlur(m,(0,0),g)+1e-4;s=cv2.GaussianBlur(N.astype(np.float32)*m[...,None],(0,0),g)/a[...,None];S[p==k]=s[p==k]
    S/=np.linalg.norm(S,axis=2,keepdims=True)+1e-6
    M=MAT[p];tom=np.full((H,W),9);des=np.zeros((H,W))                          # tom 9 = quem decide e a luz
    des[np.isin(p,[3])]-=.22;des[np.isin(p,[7,12,14])]-=.06                                             # lado de la mais escuro
    abaixo=np.isin(p,[10,11,12])&(np.isin(v(p,1,0),[5,6,7])|np.isin(v(p,2,0),[5,6,7])|np.isin(v(p,3,0),[5,6,7]));des[abaixo]-=.35   # sombra da jaqueta na calca
    des[(p==5)&((v(p,0,1)==6)|(v(p,0,2)==6)|(v(p,0,3)==6))]-=.22                               # sombra da manga no corpo
    ln=np.zeros((H,W),bool);s=p>0
    ln|=s&(~(v(s,0,1)))&~np.isin(p,[2,3])                                        # contorno nas costas
    ln|=np.isin(p,[13,14])&~v(s,-1,0)
    for a,b in((5,6),(5,7),(11,12),(10,12),(5,8)):                               # linha entre pecas, no lado que fica atras
        for d in((0,1),(0,-1),(1,0),(-1,0)):
            o=(p==a)&(v(p,*d)==b);t=(p==b)&(v(p,*d)==a)
            if (a,b)==(5,6):ln|=o&(d in((0,1),(0,-1)))
            elif (a,b)==(5,7):ln|=t
            elif b==12:ln|=(p==12)&(v(p,*d)==a)&(d[0]==0)
            else:ln|=(p==5)&(v(p,*d)==8)&(d==(1,0))
    bar=np.isin(p,[5,6,7])&np.isin(v(p,-1,0),[0,2,3,10,11,12]);ln|=bar&(p!=7)
    # detalhes do modelo em medida do corpo em pe: bolso da frente e ziper viram linha de 1 ponto
    X,Y,Zr=R[...,0],R[...,1],R[...,2];j=p==5
    # barriga lisa: nenhuma linha atravessando o casaco
    # os dois bolsos de aba do casaco original, no lugar deles: contorno fechado e aba mais clara
    for x0_,x1_,yb,ya,yt in((-1.6,-.5,3.0,4.0,4.6),(-1.85,-.55,1.1,1.75,2.3)):
        d_=j&(X>x0_)&(X<x1_)&(Y>yb)&(Y<yt)&(Zr>.2)&~ln
        if d_.sum()<14 or ZUMBI:continue
        den=v(d_,0,1)&v(d_,0,-1)&v(d_,1,0)&v(d_,-1,0);ab=d_&den&(Y>=ya);tom[d_&~den]=1;tom[d_&den&(Y<ya)&v(Y>=ya,1,0)]=1;des[ab]+=.22;des[d_&den&(Y<ya)]+=.06
    # dobras: vinco escuro com o claro embaixo, presos no pano (acompanham perna e braco) e obedecendo a luz
    for q_ in(10,11,12):
        m=p==q_
        if not m.any():continue
        w_=m.astype(np.float32);a_=cv2.GaussianBlur(w_,(0,0),2.2)+1e-4;S5=cv2.GaussianBlur(S*w_[...,None],(0,0),2.2)/a_[...,None];S[m]=(S5*.7+S*.3)[m]*.92
        des[m]+=.04+.05*np.sin(Y[m]*1.9+Zr[m]*2.6+q_)*np.cos(Y[m]*.8-Zr[m]*3.1)
    def vinco(q_,D,onde,fd=.45,fl=.30):
        m=(p==q_)&~ln&(tom==9);a=m&(D>=0)&(v(D,-1,0)<0)&(v(p,-1,0)==q_)&onde;des[a]-=fd;b=v(a,1,0)&m&~a;des[b]+=fl
    for q_ in(11,12):
        # poucas dobras: virilha, atras do joelho e barra. o resto da perna e volume
        for c,k_,a,b in((-.55,.6,.3,2),(-3.75,-.7,-1,.15)):vinco(q_,Y-c-k_*(Zr-.4),(Zr>a)&(Zr<b),.32,.16)
        m=(p==q_)&~ln;des[m]+=-.16*np.exp(-(((Y[m]+4.35)/.45)**2+((Zr[m]-.8)/.4)**2))
        co=m&(tom==9)&(Zr<.28)&(v(Zr,0,-1)>=.28)&(Y<-.4);des[co]-=.2
        m=(p==q_)&(tom==9)&~ln;bz=m&(Y<-7.0);des[bz&(v(Y,1,0)>=-7.0)]-=.5                       # bainha
    U=-X                                                                                        # manga: medida do ombro ao punho
    for c,k_,a,b in((3.45,.35,-1,.6),):vinco(6,-(U-c)-k_*(Zr-.6),(Zr>a)&(Zr<b),.42,.26);vinco(7,-(-U-c)-k_*(Zr-.6),(Zr>a)&(Zr<b),.42,.26)
    pu=(p==6)&False;des[pu&~ln]-=.55                                         # punho da manga
    if ZUMBI:
        A=np.abs(X);G=lambda e,k=0.:ru(X+k,Y,Zr,e)
        # manga curta esfarrapada
        man=np.isin(p,[6,7]);pele=man&(A>3.35+.55*(G(2.6)-.5));bar_=man&~pele&(v(pele,0,1)|v(pele,0,-1)|v(pele,1,0)|v(pele,-1,0));M[pele]=1;tom[bar_]=1
        # barra da camisa em trapos: a calca e a cintura aparecem embaixo
        trap=(p==5)&(Y<1.35+.75*(ru(X*2.2,0*Y,Zr*2.2,1.)-.35));trap=junto(trap,8);M[trap]=5;des[trap]-=.35;tom[(p==5)&~trap&v(trap,-1,0)]=1
        cam=(p==5)&~trap
        # frente abotoada, gola e o bolso do peito, no mesmo traco do casaco do heroi
        tira=cam&(Zr>.3)&(X<.02)&(v(X,0,-1)>=.02);tom[tira&(Y<6.0)]=1
        gola=cam&(Y>5.75+.25*np.clip(Zr,-1,1));des[gola]+=.16;tom[cam&~gola&v(gola,1,0)]=1
        d_=cam&(X>-1.55)&(X<-.5)&(Y>3.55)&(Y<4.75)&(Zr>.15)
        if d_.sum()>=14:
            den=v(d_,0,1)&v(d_,0,-1)&v(d_,1,0)&v(d_,-1,0);tom[d_&~den]=1;ab=d_&den&(Y>4.3);des[ab]+=.2;tom[d_&den&(Y<=4.3)&v(Y>4.3,1,0)]=1
        # dobras do pano: da axila para a barriga e na cintura
        for c,k_,a,b in((4.35,-.55,-1.3,.2),(3.1,-.45,-1.2,.9),(2.15,.35,-1.,1.5)):vinco(5,Y-c-k_*Zr,(Zr>a)&(Zr<b)&cam&~d_,.40,.24)
        # encardido: axila, costas e barriga
        su=cam&((np.hypot((Y-1.6)/.9,(Zr+.2)/1.1)<.7+.6*(G(1.6)-.3))|(np.hypot((Y-4.5)/.7,(Zr-.1)/.5)<.6+.6*(G(1.8)-.3)));su=junto(su&~d_,14);M[su]=8
        # rasgos: carne e costela aparecendo, com o pano escuro em volta
        def rasgo(cy,cz,ry,rz,inc,costela=True):
            a,b=Y-cy,Zr-cz;u=a*math.cos(inc)+b*math.sin(inc);w_=-a*math.sin(inc)+b*math.cos(inc);q=cam&(X<.2)&((u/ry)**2+(w_/rz)**2<1+.9*(G(3.1)-.5));q=junto(q,9)
            if q.sum()<9:return
            M[q]=9;den=v(q,1,0)&q;tom[q&~den]=0;des[q]+=.05;tom[q&den]=9
            if costela:c_=q&den&(np.sin(Y*7.5+Zr*1.6)>.35);M[c_]=1;des[c_]+=.12
            nu=q&den&((u/ry)**2+(w_/rz)**2<.22);M[nu]=13
        rasgo(3.2,-.35,.95,.55,.5)
        # sangue seco: escorreu da boca pelo peito em filetes, e em volta do rasgo da barriga
        fil=6.6-(.5+2.9*np.clip(ru(X*2.4,0*Y,0*Y+3,1.)-.22,0,1));sg_=cam&(Zr>.2)&(A<1.25)&(Y>fil);sg_|=cam&(Zr>.1)&(np.hypot((Y-2.6)/.75,(X+.9)/.6)<.75+.7*(G(2.4,9)-.5));sg_=junto(sg_,10);M[sg_]=4;tom[sg_&(tom<9)&(M==4)]=1
        # pele: podre em manchas, mordida no antebraco, maos sujas de sangue
        nu=M==1;nu&=np.isin(p,[2,6,7]);pod=junto(nu&(p!=7)&(np.hypot((A-5.4)/.45,(Zr-.6)/.6)<1),7);M[pod]=9
        mo=nu&(p!=7)&(np.hypot((A-4.45)/.55,(Zr-ru(X,Y,Zr,.3)*0-.75)/.5)<1+.6*(G(3,2)-.5));mo=junto(mo,6);M[mo]=4;des[mo]-=.1;ce=mo&v(mo,0,1)&v(mo,0,-1)&v(mo,1,0)&v(mo,-1,0);M[ce]=13
        dd=nu&(A>6.05+.9*(G(2.2,7)-.5));M[junto(dd,6)]=4
        # calca: joelho rasgado, lama na barra, barra esfiapada
        for q_,mt in((11,8),(12,12),(10,12)):
            pe=p==q_;la=pe&(Y<-5.9+1.7*(G(1.3,3)-.5));la=junto(la,12);
            if q_==11:M[la]=8
            else:des[la]-=.12
        cx=p==11;lm=None
        jo=cx&(np.hypot((Y+3.55)/.62,(Zr-.75)/.62)<1+.7*(G(2.8,1)-.5));jo=junto(jo,9)
        if jo.sum()>8:
            den=jo&v(jo,1,0);M[jo]=9;tom[jo&~den]=0;tom[den]=9;fe=den&(np.hypot((Y+3.6)/.3,(Zr-.8)/.32)<1);M[fe]=13;ba=cx&~jo&(Y<-3.9)&(Y>-5.2)&(Zr>.35)&(ru(X*3,0*Y,Zr*3,1.)>.52);M[junto(ba,8)]=4
    # faca: carimbo limpo. a lamina tem sempre o mesmo tamanho e so usa inclinacoes de degrau certo
    a,b,c=fa;dx_,dy_=c[0]-b[0],c[1]-b[1];sg=1 if dx_>=0 else -1;inc=np.clip(dy_/max(abs(dx_),1e-3),-1,1);inc=min((-1,-.5,-.25,0,.25,.5,1),key=lambda t_:abs(t_-inc))
    if xc is not None:                                                         # fora do golpe a lamina nunca vira para o rosto
        sg=1;inc=1 if b[0]<96 else .5 if b[0]<108 else 0                       # mao atras: lamina para baixo. mao na frente: lamina para a frente
    if calma:inc,sg=.25,1                                                      # andando ou parado a lanterna aponta para a frente, um pouco para baixo
    # lanterna de metal: rabo atras do punho, corpo de 3 pontos, cabeca de 5 com o vidro aceso na ponta
    bx,by=int(round(b[0])),int(round(b[1]));LAN=None
    qy=lambda t_:by+int(np.floor(abs(inc)*abs(t_)+.5))*(1 if inc*t_>=0 else -1)
    ult=[t_ for t_ in range(-9,9) if 0<=bx+sg*t_<W and (p[qy(t_)-1:qy(t_)+2,bx+sg*t_]==2).any()]
    if not(ex.get('sem_faca') or ZUMBI):
        mx_=max(ult) if ult else 0
        def pt(x,y,mt,tm):
            if 0<=x<W and 0<y<H and p[y,x] not in(2,6):M[y,x]=mt;tom[y,x]=tm;ln[y,x]=False;S[y,x]=(0,.7,.7)
        for t_ in range(-6,mx_+9):
            x,y=bx+sg*t_,qy(t_)
            if t_<mx_+4:pt(x,y-1,13,3);pt(x,y,13,2);pt(x,y+1,13,1)
            elif t_<mx_+8:
                pt(x,y-2,13,3);pt(x,y-1,13,4 if t_==mx_+5 else 3);pt(x,y,13,2);pt(x,y+1,13,1);pt(x,y+2,13,1)
            else:
                for q_ in(-2,-1,0,1,2):pt(x,y+q_,7,4)
                LAN=(x+sg,y,round(float(inc*sg),2),sg)
    for g_ in((5,8),(6,),(7,),(10,11),(12,),(2,),(3,),(13,),(14,)):
        m=np.isin(p,g_);
        if m.sum()<12:continue
        dt=cv2.distanceTransform(np.pad(m.astype(np.uint8),1),cv2.DIST_L2,5)[1:-1,1:-1];r_=max(3.,np.percentile(dt[m],92));u_=np.clip(dt/r_,0,1);des[m]+=(-.34*(1-u_)**1.6+.08*u_)[m]
    for fr_,tr_,fo in(((6,),(5,8,9,10,11,12),.34),((5,8),(7,10,11,12),.30),((11,),(12,),.34)):
        a_=np.isin(p,fr_).astype(np.float32);b_=np.isin(p,tr_);oc=cv2.GaussianBlur(np.roll(a_,(2,1),(0,1)),(0,0),2.6);des[b_]-=(fo*1.6*np.clip(oc,0,.6))[b_]
    # caimento do casaco: do sovaco e do cotovelo, em sombra macia
    m=(p==5)&~ln;des[m]-=.13*np.exp(-((Y[m]-3.0+.9*(Zr[m]-.6))/.42)**2)*(Zr[m]<.9)+.10*np.exp(-((Y[m]-1.9-.5*(Zr[m]-.4))/.35)**2)*(Zr[m]<.7)
    for q_ in(6,7):m=(p==q_)&~ln;U_=np.abs(U[m]);des[m]-=.17*np.exp(-((U_-3.55-.5*(Zr[m]-.4))/.22)**2)-.07*np.exp(-((U_-3.0)/.35)**2)
    # cabeca
    BM={'h':2,'g':8,'p':1,'b':9,'r':4,'w':7,'f':13}
    yy_,xx_=np.mgrid[0:H,0:W];fo=np.isin(p,[1,4])&(gira|(yy_<y0+17)&(yy_>y0-6));M[fo]=0;ln[fo]=False;tom[fo]=9
    if not gira:
        for r,l in enumerate(CAB):
            for c_,k in enumerate(l.split()):
                if k!='..':
                    y,x=y0+r,x0+c_
                    if r>=15 and MAT[p[y,x]]==3 and (c_<5 or r>=17 and R[y,x,2]<.2):continue
                    M[y,x]=BM[k[0]];tom[y,x]=int(k[1]);ln[y,x]=False;S[y,x]=NC[r,c_] if NC is not None else (N[y,x] if np.abs(N[y,x]).sum()>.1 else (.3,.5,.8))
    else:                                                                      # caindo: a mesma cabeca, girada em volta do pescoco
        a_=math.radians(ex['ang']);ca_,sa_=math.cos(a_),math.sin(a_);G_=[l.split() for l in CAB]
        for y in range(max(0,int(hj[1])-26),min(H,int(hj[1])+27)):
            for x in range(max(0,int(hj[0])-26),min(W,int(hj[0])+27)):
                a,b=x-hj[0],y-hj[1];c_=int(round(a*ca_+b*sa_-DXY[0]));r=int(round(-a*sa_+b*ca_-DXY[1]))
                if 0<=r<len(G_) and 0<=c_<15 and G_[r][c_]!='..' and not(r>=15 and MAT[p[y,x]]==3):
                    k=G_[r][c_];M[y,x]=BM[k[0]];tom[y,x]=int(k[1]);ln[y,x]=False;n0=NC[r,c_] if NC is not None else np.array([.3,.5,.8]);S[y,x]=(n0[0]*ca_+n0[1]*sa_,-n0[0]*sa_+n0[1]*ca_,n0[2])
    esc=(ln|(tom==0))&(M==3);n_,l_,st,_=cv2.connectedComponentsWithStats(esc.astype(np.uint8),connectivity=8)
    for i in range(1,n_):
        if st[i,4]<4:ln[l_==i]=False;tom[l_==i]=9
    cl=(tom==3)&(M==3)&~(v(tom,1,0)==0);tom[cl&~np.isin(M,[2,8])]=9
    tom[ln]=0
    if ZUMBI:
        # pescoco: tronco fino da largura do heroi, da base da cabeca ate dentro da gola; a gola sobe e encosta na nuca
        cheio=M>0;fe=cv2.morphologyEx(np.pad(cheio.astype(np.uint8),12),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))[12:-12,12:-12]>0
        if not gira:lug=(yy>=y0+11)&(yy<y0+26)&(xx<x0+12)&(xx>x0-6)
        else:lug=np.hypot(yy-hj[1],xx-hj[0])<9
        vao=fe&~cheio&lug;M[vao]=1;tom[vao]=1;S[vao]=(.1,.3,.9)
        # sem traco preto: o que era linha vira sombra macia do proprio pano
        pano=np.isin(M,[3,5,8,10,12,6])&(p!=0);li=pano&(ln|(tom<=1));fora=li&ln&(~v(cheio,0,1)|~v(cheio,0,-1)|~v(cheio,1,0)|~v(cheio,-1,0));ln[pano]=False;tom[pano]=9
        ln[np.isin(M,[1,9,4,13])&(p!=0)]=False;x_=np.isin(M,[9,13,1,4])&np.isin(p,[2,5,6,7,11])&(tom==0);tom[x_]=1
        w_=(pano&~li);viz=cv2.blur(np.where(w_,des,0).astype(np.float32),(5,5))/(cv2.blur(w_.astype(np.float32),(5,5))+1e-4)
        junta_=np.zeros((H,W),bool)                                                # preto so na fresta entre duas pecas, onde ja ha sombra
        for d in((0,1),(0,-1),(1,0),(-1,0)):junta_|=(v(p,*d)!=p)&(v(p,*d)>0)
        fresta=junto(li&~fora&junta_&(viz<-.24),6);sola=np.isin(p,[13,14])&~v(cheio,1,0)
        # fosco: a luz quase nao faz volume; quem da forma sao as linhas, as manchas e a textura
        S=S*.70+np.array([.12,.22,.62])*.30;des=np.clip(des,-.45,.2)*.85
        des[li&~fora]-=.24;des[fora]-=.10
        pan=np.isin(M,[3,8]);cal=np.isin(M,[5,10,12]);pe_=np.isin(M,[1,9])&np.isin(p,[2,6,7]);X_,Y_,Z_=X,Y,Zr
        a1=ru(X_*1.0,Y_*1.0,Z_*1.0,3.4)*.65+ru(X_,Y_,Z_,1.5)*.35                   # pano gasto: tufos de 2 a 3 pontos
        a2=ru(X_*1.6,Y_*.55,Z_*1.6,3.1)*.7+ru(X_,Y_,Z_,1.2)*.3                     # calca: fio em pe
        a3=ru(X_,Y_,Z_,3.0)*.6+ru(X_,Y_,Z_,1.1)*.4                                 # pele: veia e hematoma
        des[pe_]-=.24;0
        zc=(np.hypot((Y-1.7)/1.0,(Zr+.3)/1.3)<1)|(np.hypot((Y-5.9)/.6,(Zr+.6)/.7)<1)                     # camisa: barra e ombro
        zk=(np.hypot((Y+3.5)/1.0,(Zr-.6)/1.)<1)|(Y<-6.3)|(np.hypot((Y+.6)/.7,(Zr+.8)/.6)<1)              # calca: joelho, barra e traseiro
        for m,a,f_ in((pan&zc,a1,.30),(cal&zk,a2,.28)):
            m=m&(tom==9);des[m&junto(m&(a>.62),4)]+=f_;des[m&junto(m&(a<.38),4)]-=f_
    if ZUMBI:tom[fresta|sola]=0
    for a_,b_,c_ in((12,8,10),(12,5,10),(7,3,11),(14,6,12)):M[(p==a_)&(M==b_)]=c_
    return M,tom,S,des,dict(cabeca=(int(x0),int(y0)),lan=LAN)
def ancora(R,INFO):
    """a cabeca fica presa na junta do pescoco: mesma distancia em toda pose"""
    H_=np.array([q[5][:2] for q in R],float);p=limpa(np.array(R[0][0]),None,None);ca=np.isin(p,[1,4]);ys,xs=np.where(ca);y0=ys.min();x0=xs[ys<y0+12].min();dx,dy=x0-H_[0,0],y0-H_[0,1];global DXY;DXY=(dx,dy);XY=H_+[dx,dy]
    for n,v in INFO.items():
        if v is None or n=='atk':continue
        a,c=v[:2]
        if n in('idle','walk','run','mix0','mix1'):XY[a:a+c,0]=XY[a:a+c,0].mean();
    C=[False]*len(R)
    for n in[z for z in('idle','walk','arrw',*[f'frew{k}' for k in range(8)]) if z in INFO]:
        for k in range(INFO[n][0],INFO[n][0]+INFO[n][1]):C[k]=True
    for n in INFO:a,c=INFO[n][:2];d=XY[a:a+c,0];print(n,'cabeca x',np.round(np.ptp(d),1),'y',np.round(np.ptp(XY[a:a+c,1]),1),'junta x',np.round(np.ptp(H_[a:a+c,0]),1))
    return np.round(XY).astype(int),C
def ilumina(M,tom,S,des,luzes,amb=.30):
    """luz em degraus. luzes=[(direcao,forca,quente)]"""
    F=np.full(M.shape,amb)+des;Q=np.zeros(M.shape)
    for d,f,q in luzes:
        d=np.array(d,float);d/=np.linalg.norm(d);k=np.clip(S@d,0,1)*f;F=F+k;Q+=k*q
    L_=np.array(LIM)[M];nv=1+(F[...,None]>L_).sum(2);fix=tom<9;aj=np.clip(np.round((F-.72)*1.6),-1,1);nf=np.where(tom==0,0,np.clip(tom+aj,1,4));nv=np.where(fix,nf,nv).astype(int);qu=Q>.5
    A,B=RF,RQ;C=np.where(qu[...,None],B[M,nv],A[M,nv]);O=np.zeros((*M.shape,4),np.uint8);O[...,:3]=C;O[...,3]=(M>0)*255;return O
PADRAO=[((.55,.55,.62),.95,0)];FOGO_D=[((.3,.7,.6),.45,0),((.95,-.1,.25),1.15,1)];FOGO_E=[((.3,.7,.6),.45,0),((-.95,-.1,.25),1.15,1)];FOGO_T=[((.3,.8,.5),.25,0),((.8,-.1,-.5),.9,1),((-.8,-.1,-.5),.9,1)]
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    R=pickle.load(open('r15/quadros.pkl','rb'));R[112:130]=pickle.load(open('r15/atk_cru.pkl','rb'));INFO=pickle.load(open('r15/movs.pkl','rb'))[1];XY,CALMA=ancora(R,INFO)
    _,_,S_,_,_=finaliza(R[0],int(XY[0,0]),True,int(XY[0,1]));k_=CAB if isinstance(CAB,list) else CAB.split('\n');NC=S_[XY[0,1]:XY[0,1]+len(k_),XY[0,0]:XY[0,0]+15].copy();print('rosto com relevo fixo',NC.shape)
    with ProcessPoolExecutor(4) as ex:Fs=list(ex.map(finaliza,R,XY[:,0].tolist(),CALMA,XY[:,1].tolist(),chunksize=8))
    pickle.dump(Fs,open('r15/final.pkl','wb'))
