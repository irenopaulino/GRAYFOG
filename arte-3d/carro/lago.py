# Lago Negro desenhado direto no pixel. 705 x 478 (80 a mais em cima e embaixo para o celular em pe). uma folha por distancia
import numpy as np;from PIL import Image,ImageDraw
W,H,Y0=705,548,115;R=np.random.default_rng(4);yy,xx=np.mgrid[:H,:W];Y=yy-Y0
hx=lambda c:np.array([int(c[i:i+2],16) for i in(0,2,4)],np.uint8)
NEV=[hx(c) for c in('151c21','1f292f','2c393f','3e4d52','556567','728280','93a19a','b9c2b4')]   # neblina, do alto ate a lua
MAT=[hx(c) for c in('070a0b','0d1213','151d1c','202b28','30403a','485a50')]                      # mata de perto
CHA=[hx(c) for c in('0c0e10','15181a','1f2426','2a3032','384041','4b5554','667270')]               # chao e pedra
QUE=[hx(c) for c in('2b2318','46381f','6b5530','967a45','c4a563','ecd694','fff3cc')]              # luz do farol
class Folha:
    def __init__(s):s.c=np.zeros((H,W,3),np.uint8);s.a=np.zeros((H,W),bool)
    def p(s,m,c):s.c[m]=c;s.a|=m
    def ret(s,x,y,w,h,c):
        x,y=int(x),int(y)+Y0;a=slice(max(0,y),max(0,y+int(h))),slice(max(0,x),max(0,x+int(w)));s.c[a]=c;s.a[a]=True
    def pol(s,P,c):m=pol(P);s.p(m,c);return m
    def fio(s,P,c,l=1):q=Image.new('1',(W,H));ImageDraw.Draw(q).line([(a,b+Y0) for a,b in P],fill=1,width=l);m=np.array(q);s.p(m,c);return m
    def img(s):return Image.fromarray(np.dstack([s.c,(s.a*255).astype(np.uint8)]))
def pol(P):q=Image.new('1',(W,H));ImageDraw.Draw(q).polygon([(a,b+Y0) for a,b in P],fill=1);return np.array(q)
def onda(per,seed,p=4):   # contorno em degraus de p pontos
    r=np.random.default_rng(seed);n=W//per+3;v=r.random(n)*2-1;x=np.arange(W)//p*p/per;i=x.astype(int);f=x-i;f=f*f*(3-2*f);return v[i]*(1-f)+v[i+1]*f
# ============================== CEU: massas de neblina e a lua por tras
ceu=Folha();ceu.p(yy>=0,NEV[0]);LX,LY=520,82
def massa(y,am,per,se,c,mask=True):e=np.round(y+am*onda(per,se)+am*.45*onda(per//3,se+9));ceu.p((Y>=e[None])&mask,c)
massa(-38,12,120,1,NEV[1]);massa(0,12,110,2,NEV[2]);massa(38,10,120,3,NEV[3]);massa(78,8,130,5,NEV[4])
for rx,ry,c in((190,84,3),(120,50,4),(66,30,5)):
    k=onda(14,rx,3)[None]*5+onda(9,ry,3)[None]*2;m=((xx-LX)/rx)**2+((Y-LY-6+k*.5)/ry)**2<1;ceu.p(m&(ceu.c.sum(2)<int(NEV[c].astype(int).sum())),NEV[c])
m=(xx-LX)**2+(Y-LY)**2<17.5**2;ceu.p(m,NEV[7]);ceu.p(m&((xx-LX-5)**2+(Y-LY+4)**2>16**2),NEV[6])
def nuvem(x0,x1,y,h_,c,se):   # tira de nuvem: reta embaixo, em blocos em cima, some nas pontas
    x=np.arange(W);u=np.clip(np.minimum(x-x0,x1-x)/((x1-x0)*.35),0,1)**.6;t=np.round(h_*u*(.75+.45*onda(13,se,3)));ceu.p((Y<=y)&(Y>y-t[None])&(t[None]>0),c)
nuvem(430,545,90,5,NEV[5],31);nuvem(500,640,72,5,NEV[4],32);nuvem(300,470,30,7,NEV[3],33);nuvem(560,705,18,8,NEV[2],34);nuvem(380,600,-8,9,NEV[1],35);nuvem(180,420,4,8,NEV[1],36)
# ============================== PINHEIRO: galho por galho, luz da lua na direita
def pinho(F,x,yb,h,w,T,se,dens=1.):
    r=np.random.default_rng(se);top=yb-h;F.ret(x-max(1,h//70),yb-h//4,max(2,h//34),h//4,T[0]);g=[];y=top+h*.04
    while y<yb-h*.07:
        f=(y-top)/h;wi=max(1.5,w*f**.80)
        for s in(-1,1):g.append((y+r.uniform(-1.5,1.5)*(1+h/90),wi*r.uniform(.62,1.12),s,f))
        y+=max(3,h*.048*(.55+f*.9))*r.uniform(.85,1.2)
    for y,wi,s,f in g:F.pol([(x-s,y-h*.03),(x+s*wi*.72,y+wi*.42),(x-s,y+h*.075)],T[0])
    for y,wi,s,f in g[::-1]:
        dr=wi*.50;th=max(2.,h*.036*(.7+f));N=max(2,int(wi))
        for q in range(N):
            u=q/N;ya=y+dr*u**.85-(wi*.10*max(0,u-.7)/.3);t_=th*(1-u**2.2)+1;dente=int(r.integers(0,2+int(h/70))) if q%2 else 0;X=int(x+s*q)
            F.ret(X,ya,1,t_*.6+1,T[1]);F.ret(X,ya+t_*.6,1,t_*.4+dente+1,T[0])
            if s>0 and u>.15 and (q//4+int(y))%3:F.ret(X,ya,1,1 if h<110 else 2,T[2])
    F.ret(x,top-2,1,6,T[1])
def fila(F,L,T,se):
    for i,(x,yb,h,w) in enumerate(L):pinho(F,x,yb,h,w,T,se+i)
# margem de la, quase neblina
lon=Folha();mist=lambda a,b,f:(a*(1-f)+b*f).astype(np.uint8);HZ=122
T4=[NEV[3],mist(NEV[3],NEV[4],.35),mist(NEV[3],NEV[4],.7)];r=np.random.default_rng(3);xs=[8,22,40,52,70,86,97,116,131,150,163,182,199,214,232,247,262,283,298,318,331,352,369,392,412,438,455,480,506,540,566,585,604,618,640,655,672,690,702]
e=np.round(HZ-5-2.5*onda(40,7));lon.p((Y>=e[None])&(Y<HZ),T4[0])
for i,x in enumerate(xs):h=int((52 if x<400 else 26 if x<560 else 38)*r.uniform(.6,1.25));pinho(lon,x,HZ-3,h,int(h*.20)+2,T4,100+i,.9)
# margem do meio, ponta que entra no lago
mei=Folha();T2=[MAT[3],mist(MAT[3],NEV[2],.6),mist(NEV[2],NEV[3],.4)];x=np.arange(W);e=np.round(HZ-6-3*onda(30,8)+np.clip((x-330)/50,0,1)**2*14);mei.p((Y>=e[None])&(Y<HZ+4)&(xx<384),T2[0])
fila(mei,[(208,118,92,17),(232,120,128,23),(258,119,104,19),(282,121,140,25),(306,121,98,18),(326,122,116,20),(345,123,70,14),(361,124,48,10)],T2,200)
# ============================== AGUA: reflexo, faixas e o caminho da lua
ag=Folha();K=onda(26,12,6)
tons=[(HZ,NEV[4]),(HZ+7,NEV[3]),(HZ+20,NEV[2]),(HZ+40,NEV[1]),(HZ+66,NEV[0])]
for y,c in tons:ag.p(Y>=y,c)
ag.p(Y<HZ,NEV[4]);ag.a[:]=Y>=HZ
r=np.random.default_rng(8)
for y,c in tons[1:]:   # a troca de faixa e feita de tracos deitados
    for k in range(26):l=int(r.integers(12,46));q=int(r.integers(0,W));d=int(r.integers(1,6));ag.ret(q,y-d,l,1,c);l=int(r.integers(12,40));q=int(r.integers(0,W));ag.ret(q,y+d,l,1,ag.c[y-2+Y0,5])
MA=mei.a.copy();MA[HZ+Y0:]=False;ref=np.zeros((H,W,3),np.uint8);rm=np.zeros((H,W),bool)
for y in range(HZ,HZ+74):
    d=y-HZ;s=HZ-1-int(d*1.25)+Y0;o=int(round(np.sin(y*1.7)*(1+d*.05)))
    if s<0:break
    if d>8 and (y%5==0 or (y%7==3 and d>22)):continue
    m=np.roll(MA[s],o)&(np.arange(W)<384);mei.a[y+Y0]|=m;mei.c[y+Y0][m]=np.where((np.arange(W)//9+y)%11==0,1,0)[m][:,None]*(NEV[1].astype(int)-MAT[2])+MAT[2] if d>5 else MAT[3]
    m2=np.roll(lon.a[s],o)&~m&(d<30)&(y%3>0);ag.c[y+Y0][m2]=(NEV[3] if d<8 else NEV[2] if d<20 else NEV[1])
for y in range(HZ+1,HZ+84):   # caminho da lua: tracos que abrem e rareiam
    d=y-HZ
    if y%2 and d>10:continue
    for k in range(3 if d<30 else 2):
        l=int(r.uniform(3,9)+d*.12);q=int(LX+r.normal()*(5+d*.24)-l/2);c=NEV[6] if abs(q+l/2-LX)<5+d*.08 else NEV[5] if d<50 else NEV[4];ag.ret(q,y,l,1,c)
for k in range(46):y=int(HZ+12+r.random()**.8*68);l=int(8+(y-HZ)*.3*r.uniform(.5,1.4));q=int(r.integers(0,W));ag.ret(q,y,l,1,NEV[min(4,max(1,4-(y-HZ)//18))]);ag.ret(q+3,y+1,l-4,1,NEV[0])
# pier velho ao longe, a direita
pi=Folha();M=[hx(c) for c in('10100f','1c1c1a','2f302c','4b4d46','6c6f65')]
for i,x in enumerate((598,622,646,670,694)):
    pi.ret(x,150,4,27+i,M[1]);pi.ret(x+3,150,1,27+i,M[3]);pi.ret(x,143-(i%2)*3,4,8,M[1]);pi.ret(x+3,143-(i%2)*3,1,8,M[3]);pi.ret(x,143-(i%2)*3,4,1,M[4])
    for k in range(9):pi.ret(x+int(np.sin(k*1.9)*1.6),179+i+k*2,4,1,NEV[0] if k<7 else NEV[1])
pi.pol([(588,154),(705,151),(705,161),(588,158)],M[2]);pi.fio([(588,154),(705,151)],M[4]);pi.fio([(588,155),(705,152)],M[3]);pi.fio([(588,158),(705,161)],M[0],2)
for x in range(594,705,9):pi.ret(x,155,1,4,M[1])
pi.pol([(628,155),(634,155),(633,159),(629,159)],NEV[2])
# ============================== CHAO da frente
ch=Folha();x=np.arange(W);MG=np.round(np.where(x<330,186,186+ (1-np.exp(-np.clip(x-330,0,None)/70.))*21)+2.2*onda(24,14)+1.2*onda(9,15,2)).astype(int)   # linha da agua
ter=Y>=MG[None];ch.p(ter,CHA[2]);D=Y-MG[None]
ch.p(ter&(D<7+2*onda(12,16,2)[None])&(xx>322),CHA[1])
def mancha(cx,cy,rx,ry,c,se):   # poca de tom: borda em blocos
    k=onda(11,se,3)[None]*.28+onda(23,se+3,4)[None]*.25;q_=np.clip(1-((xx-cx)/rx)**2,0,1);m=np.abs(Y-cy)<np.floor(ry*np.sqrt(q_)*(1+k)*np.clip(q_*5,0,1));ch.p(m&ter&(D>8),c);return m&ter
for q in((120,300,170,17,3),(420,302,150,15,3),(640,268,90,13,3),(250,262,110,9,3),(560,330,200,14,3),(80,352,160,14,3),(330,372,190,16,3),(120,402,200,14,1),(560,398,210,15,1),(40,240,80,10,1),(230,226,160,8,1),(690,330,90,14,1),(470,366,120,10,1)):mancha(*q[:4],CHA[q[4]],int(q[0]+q[1]))
# marcas de pneu: vem do canto e endireitam nas rodas de tras
for y0,x1,y1 in((276,92,226),(246,80,214)):
    for q in range(x1):
        u=q/x1;yc=y1+(y0-y1)*(1-u)**2;l=int(5+3*(1-u));ch.ret(q,yc-l//2,1,l,CHA[1])
        if q%4<2:ch.ret(q,yc-l//2+1,1,l-2,CHA[0])
        if (q//9)%3:ch.ret(q,yc-l//2-1,1,1,CHA[3])
# pocas de chuva, com o ceu dentro
def poca(cx,cy,rx,ry,se):
    k=onda(13,se,3)[None]*.22;q=((xx-cx)/rx)**2+((Y-cy)/ry)**2;ch.p((q<1.16+k)&ter,CHA[1]);ch.p((((xx-cx)/rx)**2+((Y-cy-1)/ry)**2<1+k)&ter,NEV[2]);m=(((xx-cx-rx*.1)/(rx*.8))**2+((Y-cy-ry*.35)/(ry*.62))**2<1+k)&ter;ch.p(m,NEV[3]);ch.ret(cx-rx*.35,cy+ry*.3,rx*.5,1,NEV[5]);ch.ret(cx+rx*.1,cy+ry*.6,rx*.35,1,NEV[4])
poca(212,276,46,6,3);poca(590,292,38,5,4);poca(120,384,60,7,6);poca(430,352,44,6,7)
# pedrinhas: so na beira e em punhados. claro em cima, sombra embaixo
def seixo(x,y,a,T):
    b=max(1,int(a*.55));ch.ret(x-a+1,y+b,2*a,1,CHA[0])
    for d in range(-b,b):l=int(round(a*np.sqrt(max(.1,1-((d+.5)/b)**2))));ch.ret(x-l,y+d,2*l,1,T[2] if d==-b else T[1] if d<b-1 or b<2 else T[0])
    if a>2:ch.ret(x-a//2,y-b+1,a,1,T[2])
r=np.random.default_rng(17)
def luzF(x,y):return ((x-452)/150)**2+((y-226)/26)**2<1 and x>338
def tomP(x,y):return QUE[2:5] if luzF(x,y) else CHA[3:6]
S_=[]
for i in range(150):x_=int(r.integers(326,W));a=int(r.choice((1,2,2,3,3,4)));S_.append((x_,int(MG[x_]+2+abs(r.normal())*7),a))
for cx,cy in((330,250),(520,276),(660,240),(60,268),(300,312),(620,336),(180,340)):
    for i in range(7):S_.append((int(cx+r.normal()*15),int(cy+r.normal()*4),int(r.choice((2,3,4,5)))))
# ---- farol no chao: comeca no carro, abre, em tres tons
def cone(k,dy=0):
    a=(xx>326+k*10)&(xx<610-k*46);u=np.clip((xx-326)/280,0,1);c=209+u*14;hw=(5+u*27)*(1-k*.27)+1.8*onda(9,41+k,3)[None]*(.4+u);f=np.clip((610-k*46-xx)/70,0,1)**.5;return a&(abs(Y-c)<hw*f)&ter
for k,t in((0,1),(1,2),(2,3)):
    m=cone(k);ch.p(m&(D>1),QUE[t])
for i in range(34):   # traços do chao dentro da luz
    q=int(r.integers(350,570));y=int(212+r.random()*30);l=int(r.integers(5,16));m=np.zeros((H,W),bool);m[y+Y0,q:q+l]=True;ch.p(m&cone(1)&~cone(2),QUE[1+2*(i%2)]);ch.p(m&cone(2),QUE[4 if i%3 else 2])
for i in range(60):q=int(r.integers(0,W));y=int(r.integers(228,396));l=int(r.integers(5,20));m=np.zeros((H,W),bool);m[y+Y0,q:q+l]=True;ch.p(m&ter&~cone(0),CHA[1] if i%2 else CHA[3])
for q in sorted(S_,key=lambda q:q[1]):seixo(*q,tomP(*q[:2]))
# espuma na linha da agua
for x_ in range(332,W):
    if (x_//13)%4:ch.ret(x_,MG[x_]-1,1,1,NEV[5] if (x_//7)%3 else NEV[6])
    if (x_//17)%3==0:ch.ret(x_,MG[x_]-4,1,1,NEV[3])
# ============================== PEDRAS grandes em facetas
def rocha(F,x,y,w,h,T,q=0,quente=False):
    f=[(0,1),(.06,.55),(.22,.18),(.45,0),(.70,.06),(.90,.38),(1,1)];
    if q:f=[(1-a,b) for a,b in f]
    P=[(x+a*w,y-h+b*h) for a,b in f];F.pol(P,T[2]);t=lambda a,b:(x+(1-a if q else a)*w,y-h+b*h)
    F.pol([t(.22,.18),t(.45,0),t(.70,.06),t(.62,.30),t(.36,.36)],T[4]);F.pol([t(.70,.06),t(.90,.38),t(1,1),t(.72,1),t(.62,.30)],T[3] if not q else T[1]);F.pol([t(0,1),t(.06,.55),t(.22,.18),t(.36,.36),t(.30,1)],T[1] if not q else T[3]);F.fio([t(.24,.17),t(.45,0),t(.69,.05)],T[5])
    F.fio([t(.62,.32),t(.58,.62),t(.66,.95)],T[0]);F.ret(x-1,y-1,w+3,2,CHA[0])
    if quente:F.pol([t(.02,.95),t(.07,.56),t(.21,.22),t(.27,.36),t(.16,.95)],QUE[4]);F.fio([t(.07,.56),t(.21,.22)],QUE[5])
rocha(ch,548,216,44,25,CHA,0,True);rocha(ch,588,214,24,13,CHA,1);rocha(ch,652,222,50,22,CHA,1);rocha(ch,636,223,20,10,CHA,0);rocha(ch,334,198,26,12,CHA,0)
# taboas na agua, a direita
for i in range(15):
    a=int(612+i*6.4+r.normal()*2);b=int(MG[min(a,W-1)]+1);h=int(r.uniform(22,50));k=r.uniform(-.14,.14);T=(MAT[1],MAT[3]) if i%3 else (MAT[2],MAT[4]);ch.fio([(a,b),(a+k*h*.5,b-h*.6),(a+k*h,b-h)],T[0]);ch.fio([(a+1,b),(a+1+k*h*.5,b-h*.6)],T[1])
    if i%2:ch.ret(a+k*h-1,b-h-7,3,8,hx('2a1f16'));ch.ret(a+k*h+1,b-h-7,1,7,hx('4a3828'))
# ============================== MATA de perto, atras do carro
mt=Folha();E=np.round(150-6*onda(36,50)-4*onda(13,51,3)+np.clip((x-250)/85,0,1)**1.6*44).astype(int);mt.p((Y>=E[None])&(Y<196)&(xx<338),MAT[1])
def tronco(x,w,se,top=-125,yb=192):
    r=np.random.default_rng(se);k=(1.2*onda(20,se)[:1])[0];mt.pol([(x-w*.42,top),(x+w*.42,top),(x+w*.5,yb-26),(x+w*.72,yb),(x-w*.72,yb),(x-w*.5,yb-26)],MAT[1])
    for i in range(int(w*.9)):   # casca: placas compridas
        a=x-w*.44+r.random()*w*.84;b=r.uniform(top,yb-30);l=r.uniform(14,46);mt.ret(a,b,1+(w>24 and i%2),l,MAT[0] if i%2 else MAT[2])
    for a,t in((.40,4),(.30,3)):
        b=top
        while b<yb-18:l=r.uniform(8,34);mt.ret(x+w*a-(1 if t==3 else 0),b,2 if w>20 else 1,l,MAT[t] if r.random()<.8 else MAT[2]);b+=l
for q in((-6,30,1),(62,38,2),(128,20,3),(176,30,4),(238,16,5),(276,12,6)):tronco(*q)
def ramo(x,y,L,s,T,se):   # galho caido de pinheiro, com pingentes
    r=np.random.default_rng(se)
    for q in range(int(L)):
        u=q/L;ya=y+L*.30*u**1.5;t=(1-u)*7+3;X=x+s*q;d=int(r.integers(3,13)*(1-u*.55)) if (q//2)%3 else 1;mt.ret(X,ya,1,t+d,T[1]);mt.ret(X,ya,1,max(1,t*.35),T[2] if s>0 and q%5 else T[1]);mt.ret(X,ya+t*.7,1,t*.3+d,T[0])
for i,q in enumerate(((62,-74,70,1),(62,-40,58,-1),(176,-66,74,1),(62,-22,64,1),(176,-34,60,-1),(176,-20,66,1),(-6,-4,56,1),(128,-10,42,1),(62,12,52,-1),(238,-40,56,1),(238,-6,46,1),(176,16,50,1),(128,24,34,-1),(62,28,46,1),(276,-22,44,1),(276,8,36,1),(238,28,34,1),(276,34,26,1))):ramo(*q,[MAT[0],MAT[1],MAT[3]],300+i)
def samambaia(x,y,L,T,se):
    r=np.random.default_rng(se)
    for i in range(7):
        an=np.pi*(.10+.80*(i+.5)/7);l=L*r.uniform(.8,1.1)
        for q in range(int(l)):
            u=q/l;X=x+np.cos(an)*q;Y_=y-np.sin(an)*q+u*u*l*.55;f=int((1-u)*4)+1;mt.ret(X,Y_,1,1,T[2]);
            if q%2==0:mt.ret(X,Y_+1,1,f,T[1] if np.cos(an)>0 else T[0])
r=np.random.default_rng(23)
for i in range(30):a=int(r.uniform(-5,322));b=int(E[max(0,a)]+10+r.random()*14);samambaia(a,b,int(r.uniform(12,21)),[MAT[1],MAT[2],MAT[3]] if i%3 else [MAT[2],MAT[3],MAT[4]],400+i)
# ============================== CENA DO CRIME
cr=Folha()
def poste(x,y,h):cr.ret(x-3,y,7,2,CHA[0]);cr.ret(x-1,y-h,3,h,hx('4a4f4d'));cr.ret(x-1,y-h,1,h,QUE[3] if x<560 else hx('6c7370'));cr.ret(x+1,y-h,1,h,hx('24282a'));cr.ret(x-1,y-h,3,1,hx('9aa29c'))
AM=[hx(c) for c in('6e5312','b88a1c','e8bd3a','ffe27a')];PT=[(384,206,46),(462,209,46),(540,212,46),(606,217,44)]
def fita(a,b,sag,pi_=0):
    n=b[0]-a[0]
    for q in range(n):
        u=q/n;y=a[1]*(1-u)+b[1]*u+4*sag*u*(1-u);k=((q+pi_)//5)%4==0;tor=(q%47)<2;cr.ret(a[0]+q,y,1,5,hx('15140f') if k else AM[2]);cr.ret(a[0]+q,y,1,1,hx('2c2a20') if k else AM[3]);cr.ret(a[0]+q,y+4,1,1,hx('0c0b09') if k else AM[1])
for a,b,g in zip(PT,PT[1:],(9,7,10)):fita((a[0],a[1]-a[2]+3),(b[0],b[1]-b[2]+3),g,a[0])
for q in PT:poste(*q)
for q in range(16):cr.ret(606+q*.5,176+q,4,1,AM[2] if (q//4)%3 else hx('15140f'))   # ponta solta
# o saco preto: um volume so, comprido, deitado. brilho largo em cima, tres dobras grandes, ziper reto
SA=[hx(c) for c in('07080a','101418','1a2026','28323a','3d4b55','667a84','9db0b2')]
bx,by=392,240;L=138;AX=np.arange(W);cur=lambda p:np.interp(AX,[bx+a*L for a,_ in p],[b for _,b in p])
top=cur([(0,6),(.03,13),(.08,17),(.16,18),(.23,17),(.33,24),(.45,25),(.56,22),(.70,19),(.84,16),(.92,18),(.97,16),(1,6)]);bai=cur([(0,0),(.04,-3),(.3,-5),(.8,-4),(1,0)]);top=np.convolve(np.pad(top,4,'edge'),np.ones(9)/9,'valid')
h_=by-Y;m=(xx>=bx)&(xx<=bx+L)&(h_<=top[None])&(h_>=bai[None]);v=(h_-bai[None])/(top-bai)[None];U=(xx-bx)/L
cr.p(((xx-bx-L/2)/(L/2+9))**2+((Y-by-3)/6)**2<1,CHA[0])
# cada dobra grande e um rolo: lado da lua claro, lado de tras escuro
ro=np.interp(U,[0,.12,.26,.30,.42,.55,.60,.74,.80,.90,1],[.0,.06,-.12,.05,.14,.0,-.13,.08,-.12,.10,-.25]);inc=v+ro*(v>.18)
t=np.digitize(inc,[.16,.40,.66,.86]);cr.p(m,SA[0])
for k in range(5):cr.p(m&(t==k),SA[k])
rid=m&((top[None]-h_)<2)&(ro>.02);cr.p(rid,SA[5]);cr.p(m&((top[None]-h_)<1)&(ro>.07),SA[6])
for a in(.275,.59,.785):   # vinco entre os rolos
    P=[(bx+a*L+q*.9,by-(bai[int(bx+a*L)]+(top-bai)[int(bx+a*L)]*(.92-q*.10))) for q in range(8)];cr.fio(P,SA[0]);cr.fio([(p[0]+1,p[1]) for p in P[:5]],SA[4])
m2=m&(np.abs(v-.36-.03*np.sin(U*20))<.035)&(U>.46)&(U<.72);cr.p(m2,SA[3])   # reflexo do chao
Zp=[(bx+34,by-14),(bx+60,by-17),(bx+90,by-13),(bx+126,by-11)];cr.fio([(a,b+1) for a,b in Zp],SA[0]);cr.fio(Zp,hx('77858a'));cr.ret(bx+32,by-16,4,3,hx('d7dcd2'))
for q in(bx+62,bx+104):cr.fio([(q,by-3),(q+2,by+3),(q+12,by+3),(q+14,by-3)],hx('0b0d0f'),3);cr.fio([(q,by-3),(q+2,by+3),(q+12,by+3),(q+14,by-3)],hx('4f5f66'))
# aberto na cabeca: rosto de lado olhando para o ceu, cabelo molhado escorrendo, roxo no pescoco
PE=[hx(c) for c in('5a5450','8f887e','bdb5a4','e2dac6')];CB=[hx(c) for c in('0d0807','1c110c','33200f','55371f')]
cr.pol([(bx+2,by-5),(bx+5,by-15),(bx+14,by-21),(bx+26,by-20),(bx+38,by-13),(bx+36,by-5),(bx+16,by-1)],SA[0]);cr.fio([(bx+5,by-15),(bx+14,by-21),(bx+26,by-20),(bx+38,by-13)],SA[5]);cr.fio([(bx+2,by-4),(bx+16,by),(bx+36,by-4)],SA[4])
cr.pol([(bx+5,by-6),(bx+6,by-13),(bx+11,by-16),(bx+17,by-13),(bx+20,by-6),(bx+14,by-4)],CB[1])
cr.pol([(bx+9,by-5),(bx+3,by-8),(bx-4,by-1),(bx-9,by+4),(bx-5,by+5),(bx+2,by+2),(bx+12,by-3)],CB[1]);cr.fio([(bx+4,by-7),(bx-2,by-1),(bx-7,by+4)],CB[3]);cr.fio([(bx+8,by-5),(bx+1,by),(bx-3,by+4)],CB[2]);cr.fio([(bx+7,by-13),(bx+11,by-15)],CB[3])
f_=["..........3.......",".........33.......","...h333..333.L.33.","..hH3333033333L333",".hHH3322003322L332",".HHH22222222222222","hHHH2222122222221.","HHHHH22111222211..","HHHHHH1111111.....",".HHHHHH..........."]
cr.pol([(bx+22,by-12),(bx+34,by-11),(bx+35,by-6),(bx+20,by-8)],PE[1]);cr.ret(bx+25,by-12,9,1,PE[2]);cr.ret(bx+26,by-11,6,3,hx('5b3a5a'));cr.ret(bx+27,by-11,3,1,hx('7d5478'))
for j,l in enumerate(f_):
    for i,c in enumerate(l):
        if c!='.':cr.ret(bx+7+i,by-18+j,1,1,{'0':CB[0],'L':hx('8a4f50'),'h':CB[3],'H':CB[1]}.get(c) if c in '0LhH' else PE[int(c)])
cr.ret(bx+13,by-14,3,2,hx('7d5478'))
# mao que escapou do saco
cr.pol([(bx+46,by-4),(bx+52,by-2),(bx+54,by+2),(bx+48,by+3)],PE[2]);cr.fio([(bx+47,by-4),(bx+53,by-2)],PE[3])
for a,b,c,d in((54,0,60,2),(54,1,59,4),(52,3,56,6)):cr.fio([(bx+a,by+b),(bx+c,by+d)],PE[2]);cr.ret(bx+c,by+d,1,1,PE[1])
# sapato, bolsa, marcadores
def sap(x,y):
    V=[hx(c) for c in('3d0a12','7a1522','b92a34','ec6a5c')];cr.ret(x-1,y,17,1,CHA[0]);cr.pol([(x,y-1),(x,y-3),(x+4,y-4),(x+9,y-7),(x+13,y-10),(x+15,y-9),(x+14,y-5),(x+9,y-2),(x+4,y-1)],V[2]);cr.fio([(x+13,y-6),(x+14,y-1)],V[1],1);cr.fio([(x+1,y-1),(x+8,y-1)],V[0]);cr.fio([(x+4,y-4),(x+9,y-7),(x+13,y-10)],V[3]);cr.ret(x+7,y-5,4,2,V[0])
sap(356,236)
def bol(x,y):
    V=[hx(c) for c in('140b0a','2e1713','552a1f','87492f','c98a4e')];cr.ret(x-2,y,24,2,CHA[0]);cr.fio([(x+3,y-12),(x+5,y-20),(x+11,y-23),(x+16,y-19),(x+17,y-12)],V[1],2);cr.fio([(x+5,y-20),(x+11,y-23)],V[3]);cr.pol([(x,y),(x+1,y-11),(x+4,y-14),(x+16,y-14),(x+19,y-11),(x+20,y)],V[2]);cr.pol([(x+1,y-10),(x+4,y-14),(x+16,y-14),(x+19,y-10),(x+12,y-6),(x+8,y-6)],V[3]);cr.ret(x,y-9,2,9,V[4]);cr.ret(x+4,y-14,12,1,V[4]);cr.ret(x+17,y-8,3,8,V[1]);cr.ret(x+1,y-1,18,1,V[0]);cr.ret(x+9,y-8,3,3,QUE[5]);cr.ret(x+9,y-6,3,1,QUE[3])
bol(538,242)
def marc(x,y,n):
    cr.ret(x-1,y,12,1,CHA[0]);cr.pol([(x,y-1),(x+3,y-10),(x+7,y-10),(x+9,y-1)],AM[2]);cr.pol([(x+7,y-10),(x+9,y-1),(x+11,y-2),(x+8,y-10)],AM[0]);cr.ret(x+3,y-10,4,1,AM[3])
    D_={1:['010','110','010','010','111'],2:['110','001','010','100','111'],3:['110','001','010','001','110']}[n]
    for j,l in enumerate(D_):
        for i,c in enumerate(l):
            if c=='1':cr.ret(x+3+i,y-7+j,1,1,hx('1a1408'))
marc(376,247,1);marc(526,254,3);marc(446,252,2)
# ============================== monta
car=Image.open('carro.png');CX,CY=12,225   # canto e linha dos pneus
cf=Folha();cf.p(((xx-166)/152)**2+((Y-CY+1)/6)**2<1,CHA[0]);s=cf.img();s.paste(car,(CX,CY-car.height+4+Y0),car)
# facho na neblina: dois degraus
a=np.zeros((H,W),np.uint8);fx,fy=CX+car.width-7,CY-41
for n,af,v in((250,.17,14),(180,.13,24),(105,.10,38)):
    d=(xx-fx)//3*3;e_=np.sqrt(np.clip(1-(np.clip(d-n*.55,0,None)/(n*.45))**2,0,1));m=(d>0)&(d<n)&(np.abs(Y-fy-d*.12)<(2+d*af)*e_);a[m]=v
fac=Image.fromarray(np.dstack([np.full((H,W,3),hx('f2d899'),np.uint8),a]))
F=dict(ceu=ceu.img(),lon=lon.img(),agua=ag.img(),mei=mei.img(),pier=pi.img(),mata=mt.img(),chao=ch.img(),crime=cr.img(),carro=s,facho=fac)
# neblina rasteira: duas tiras que emendam na propria ponta
def bruma(se,y,al,c):
    r=np.random.default_rng(se);x=np.arange(W);f=sum(np.sin(x*2*np.pi*k/W+r.random()*6)*a for k,a in((2,.5),(5,.3),(11,.2)));f=np.repeat(f[::4],4)[:W];a=np.zeros((H,W),np.uint8);g=np.round(al*f)
    a[(Y<y+3)&(Y>y-g[None])&(g[None]>0)]=34;a[(Y<y+1)&(Y>y-g[None]*.55)&(g[None]>2)]=58
    return Image.fromarray(np.dstack([np.full((H,W,3),c,np.uint8),a]))
F['bruma']=bruma(5,HZ+3,17,NEV[5]);F['bruma2']=bruma(9,190,16,NEV[4])
if __name__=='__main__':
    T=Image.new('RGBA',(W,H))
    import os;os.makedirs('sai',exist_ok=True)
    for k in('ceu','lon','agua','mei','bruma','pier','mata','bruma2','chao','crime','carro','facho'):
        i=F[k];T.alpha_composite(i);i.save('sai/'+k+'.png')
    f=Image.open('fischer.png');T.alpha_composite(f,(344,274+Y0-f.height));T=T.convert('RGB');T.save('cena.png');print(len(T.getcolors(99999)));T.crop((0,Y0,W,Y0+318)).resize((1410,636),0).save('v.png');T.crop((350,Y0+185,600,Y0+262)).resize((1500,462),0).save('v2.png')
