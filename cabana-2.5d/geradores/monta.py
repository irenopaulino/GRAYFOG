exec(open('cen/recorta.py').read().split('# perto:')[0])
rng=np.random.default_rng(5);BGR=lambda *c:np.array(c[::-1],float)
def cheio(m,k):
    m,c=solid(m,k);f=np.zeros(m.shape,np.uint8);cv2.drawContours(f,c,-1,1,-1);return f>0
def metade(x0,ax,y0,y1,m,lado,lim=999):
    """meia árvore da imagem, com o tronco na coluna 0"""
    I=S[y0:y1,x0:ax] if lado<0 else S[y0:y1,ax:x0];M=m[y0:y1,x0:ax] if lado<0 else m[y0:y1,ax:x0]
    if lado<0:I=I[:,::-1];M=M[:,::-1]
    M=M.copy();o=np.zeros_like(M)
    for y in range(M.shape[0]):   # só o que está ligado ao tronco, com furo pequeno perdoado
        f=0
        for x in range(M.shape[1]):
            if M[y,x]:o[y,x]=1;f=0
            else:
                f+=1
                if f>5:break
    H_,W_=o.shape;g=np.random.default_rng(ax);y=0;lar=np.zeros(H_)
    while y<H_:
        p=int(g.integers(5,12));t=min(1,(y+4)/(H_*.62));c=W_*t*g.uniform(.80,1.02);c0=c*g.uniform(.60,.78)
        for i in range(p):
            if y+i<H_:lar[y+i]=c0+(c-c0)*(i/p)**.8+g.uniform(-1,1)
        y+=p
    for y in range(H_):o[y,int(max(2,lar[y])):]=0
    n,l,st,_=cv2.connectedComponentsWithStats(o.astype(np.uint8),connectivity=8);o=l==(1+st[1:,4].argmax())
    return np.dstack([I,(o*255).astype(np.uint8)])
def junta(a,b,desl=0,esc=1.):
    """duas metades: a à esquerda; b à direita com os galhos em outra altura"""
    b=cv2.resize(b,(max(4,int(b.shape[1]*esc)),b.shape[0]),interpolation=0);h=a.shape[0];b=np.vstack([b[desl:],b[h-desl:]]) if desl>0 else b
    if desl>0: # afina a ponta de b para não ficar um degrau no topo
        for y in range(26):b[y,int(1+y*.55*b.shape[1]/40)+1:,3]=0
    return np.hstack([a[:,::-1],b[:h]])
perto=cheio(L<56,7)&(L<100);A=metade(235,309,8,296,perto,-1)
A[A[:,:,3]==0]=0
for y in range(222,A.shape[0]):A[y,int(max(9,34-(y-222)*.8+rng.integers(-3,4))):,3]=0
def base(t,cor,h0):  # pé da árvore bem fechado, como na imagem
    return t
P1=junta(cv2.resize(A,(82,288),interpolation=0),cv2.resize(A,(82,288),interpolation=0),13,.95);P2=junta(cv2.resize(A,(60,250),interpolation=0),cv2.resize(A,(60,250),interpolation=0),21,1.1);P3=junta(cv2.resize(A,(82,300),interpolation=0),cv2.resize(A,(82,300),interpolation=0),32,.85)[:,::-1]
def quant(t,k=9):
    m=t[:,:,3]>0;X=cv2.cvtColor(t[:,:,:3],cv2.COLOR_BGR2LAB)[m].astype(np.float32);cv2.setRNGSeed(2);_,l,c=cv2.kmeans(X,k,None,(3,40,.2),2,cv2.KMEANS_PP_CENTERS);o=np.zeros_like(t);o[m,:3]=cv2.cvtColor(c[l[:,0]].clip(0,255).astype(np.uint8)[None],cv2.COLOR_LAB2BGR)[0];o[m,3]=255;return o
P1,P2,P3=map(quant,(P1,P2,P3))
meio=cheio((L<92)&(L>30),3);Ma=metade(204,154,68,240,meio,1);Mb=metade(132,95,12,200,meio,1)
def recor(t,esc,cla): # tons da camada: escuro e claro, no máximo 4
    m=t[:,:,3]>0;l=cv2.cvtColor(t[:,:,:3],cv2.COLOR_BGR2GRAY).astype(float);p=np.percentile(l[m],[10,60,95]);u=np.floor(np.interp(l,p,[0,1.4,3.6]))/3;o=np.zeros_like(t);o[:,:,:3]=esc+(cla-esc)*u[...,None];o[:,:,3]=t[:,:,3];return o
MA=junta(Ma,Ma,11,.95);MB=junta(Mb,Mb,14,1.05)
def cola(D,t,x,yb):
    h,w=t.shape[:2];H,W=D.shape[:2];x-=w//2;y=yb-h
    for q in(x-W,x,x+W):
        a,b=max(0,q),min(W,q+w);c=max(0,y);e=min(H,yb)
        if a<b and c<e:s=t[c-y:e-y,a-q:b-q];d=D[c:e,a:b];k=s[:,:,3]>0;d[k]=s[k]
def faixa(W,H,esc,cla,xs,hs,pe):
    D=np.zeros((H,W,4),np.uint8)
    for x,h in zip(xs,hs):
        t=(MA,MB)[rng.integers(2)];t=t if rng.random()<.5 else t[:,::-1];w=int(t.shape[1]*h/t.shape[0]*rng.uniform(.8,1.05));t=cv2.resize(t,(w,h),interpolation=0);cola(D,recor(t,esc,cla),int(x),H-rng.integers(0,6))
    n=np.convolve(np.tile(rng.random(W//4+1),3),np.ones(9)/9,'same');n=np.repeat(n,4)[W:2*W]
    for x in range(W):D[H-int(pe*(.6+.9*n[x])):,x]=(*esc,255)
    return D
def espalha(W,p,j):x=np.arange(0,W,p).astype(float);return x+rng.uniform(-j,j,len(x))
# longe: duas camadas pálidas; meio1 azulado; meio2 mais escuro em grupos, deixando clareiras
W=1000;x=espalha(W,46,16);l1=faixa(W,250,BGR(130,150,139),BGR(140,159,147),x,rng.integers(110,175,len(x)),50);x=espalha(W,74,24);l2=faixa(W,250,BGR(110,133,125),BGR(122,144,134),x,rng.integers(105,190,len(x)),34);k=l2[:,:,3]>0;l1[k]=l2[k];cv2.imwrite('cen/img/longe.png',l1)
W=1200;x=np.concatenate([c+np.array([-62,0,55,96])+rng.uniform(-8,8,4) for c in(110,420,760,1040)]);cv2.imwrite('cen/img/meio1.png',faixa(W,262,BGR(80,99,102),BGR(96,116,115),x,rng.integers(130,215,len(x)),22))
W=1420;x=np.concatenate([c+np.array([-40,22])+rng.uniform(-10,10,2) for c in(60,400,700,1090)]);cv2.imwrite('cen/img/meio2.png',faixa(W,300,BGR(62,80,85),BGR(80,98,100),x,rng.integers(185,262,len(x)),12))
for n,t in(('copa1',P1),('copa2',P2),('copa3',P3)):cv2.imwrite(f'cen/img/{n}.png',t)
# frente: silhuetas da própria imagem
f=S[290:336,122:330];m=(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)<66)&(f[:,:,2].astype(int)-f[:,:,0]<30);m[34:]=1;n,l,st,_=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=8);m=l==l[45,100];m=np.vstack([np.zeros((4,208),bool),m]);x=0
F=np.zeros((50,980),bool);x=0
while x<980:
    a=rng.integers(0,90);w=rng.integers(80,118);p=m[:,a:a+w];p=p[:,::-1] if rng.random()<.5 else p;w=min(p.shape[1],980-x);F[:,x:x+w]|=p[:,:w];x+=max(4,w-3)
o=np.zeros((50,980,4),np.uint8);o[F]=(36,30,36,255);cv2.imwrite('cen/img/frente.png',o)
# chão
W,H=2400,140;pr=lambda n,s:(lambda v:(v-v.min())/(v.max()-v.min()))(np.interp(np.arange(W),np.linspace(0,W,W//s),np.convolve(np.r_[rng.random(W//s)],np.ones(n)/n,'same')))
AR=[BGR(*c) for c in((226,203,158),(218,192,146),(204,176,134),(188,156,120))];VE=[BGR(*c) for c in((86,106,106),(112,132,125),(138,156,140),(164,180,156),(190,198,164))]
G=np.zeros((H,W,4),np.uint8);sup=26+pr(3,34)*12+pr(3,9)*5;inf=112-pr(3,40)*14-pr(3,11)*6
yy=np.arange(H)[:,None];G[:,:,:3]=AR[0];G[:,:,3]=(yy>14)*255
def tracos(n,ya,yb,cs,wm,cond=None):
    for _ in range(n):
        y=int(rng.integers(ya,yb));x=int(rng.integers(0,W));w=int(2+rng.exponential(wm))
        if cond is None or cond(x,y):G[y,x:x+w,:3]=cs[rng.integers(len(cs))]
dentro=lambda x,y:sup[x]+4<y<inf[x]-3
man=cv2.resize(cv2.GaussianBlur(rng.random((36,150)).astype(np.float32),(0,0),1.3),(W,H),interpolation=0);man=(man-man.min())/(man.max()-man.min());G[man>.62,:3]=AR[1];G[man>.76,:3]=AR[2]
tracos(3600,20,130,AR[:3],7,dentro);tracos(650,20,130,[AR[3],AR[2]],5,dentro);tracos(420,20,130,[VE[3],VE[4],VE[2]],7,dentro);tracos(60,20,130,[BGR(70,58,56)],3,dentro)
# mato em blocos deitados, do escuro do fundo ao claro da beira; só a borda tem lâmina em pé
def bloco(x,y,q,sd=.7):
    c=VE[int(np.clip(q+rng.normal(0,sd),0,4))];w=int(rng.integers(2,8));h=1 if rng.random()<.6 else 2;y=max(0,y);G[y:y+h,x:x+w,:3]=c;G[y:y+h,x:x+w,3]=255
topo=9+pr(5,14)*5
for x in range(W):t=int(topo[x]);G[:t,x,3]=0;G[t:int(sup[x]),x,:3]=VE[0];G[t:int(sup[x]),x,3]=255
for x in range(W):
    for y in range(int(topo[x]),int(sup[x])+3):
        if rng.random()<.42:bloco(x,y,-.2+4.1*max(0,(y-topo[x])/(sup[x]-topo[x]))**1.2)
for x in range(0,W,1):
    if rng.random()<.34:
        y=int(topo[x]);h=int(rng.gamma(2,1.7))+1;G[max(0,y-h):y+2,x,:3]=VE[int(rng.integers(0,3))];G[max(0,y-h):y+2,x,3]=255
for _ in range(900):
    x=int(rng.integers(0,W));y=int(topo[x]+rng.random()*(sup[x]-topo[x]));h=int(rng.integers(3,7));q=(y-topo[x])/(sup[x]-topo[x]);G[max(int(topo[x]),y-h):y,x,:3]=VE[int(np.clip(q*4+1,1,4))]
for _ in range(1500):
    x=int(rng.integers(0,W-14));y=int(sup[x]+rng.gamma(1.5,3.2));G[min(H-1,max(8,y)),x:x+int(rng.integers(3,13)),:3]=VE[rng.integers(2,5)]
for x in range(W):
    for y in range(int(inf[x]),H-1):
        if y<inf[x]+4 and rng.random()<.5:continue
        if rng.random()<.45:bloco(x,y,3.9-3.4*(y-inf[x])/30)
for _ in range(1300):
    x=int(rng.integers(0,W));y=int(inf[x]+rng.random()*22);h=int(rng.integers(2,6));G[y-h:y,x,:3]=VE[int(np.clip(4.2-(y-inf[x])/8,1,4))]
for _ in range(1100):
    x=int(rng.integers(0,W-14));y=int(inf[x]-rng.gamma(1.4,3));G[min(H-1,y),x:x+int(rng.integers(3,12)),:3]=VE[rng.integers(2,5)]
# tufos soltos na areia
for _ in range(34):
    x=int(rng.integers(20,W-40));y=int(rng.integers(50,96));w=int(rng.integers(8,24))
    for i in range(w):
        h=int(rng.integers(1,3+4*np.sin(np.pi*(i+.5)/w)));G[y-h:y+1,x+i,:3]=VE[rng.integers(1,5)]
cv2.imwrite('cen/img/chao.png',G)
h=300;bg=lambda o:np.vstack([np.where(o[:,:,3:]>0,o[:,:,:3],np.uint8([200,120,220])),np.full((h-o.shape[0],o.shape[1],3),255,np.uint8)]) if o.shape[0]<=h else o[:h,:,:3]
cv2.imwrite('zz3.png',np.hstack([bg(t) for t in(P1,P2,P3,MA,MB)]))
