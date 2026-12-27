"""folhas compactas: 1.25x, mesma paleta e contorno de sempre; o jogo reduz conforme a distância"""
import json,re,sys
from pix import *
from PIL import Image
FAL=[];ULT=np.zeros((576,496,4),np.uint8);ULT[100:370,200:300]=(60,70,80,255);E_=1.25;W,H=155,180;f=open('g3/dir.py').read();G9=range(9);G5=range(5);G33=range(33);a_=f.index("F=dict(");exec(f[a_:f.index("def baixo")]);meta=json.load(open('g3/img/meta.json')) if __import__('os').path.exists('g3/img/meta.json') else {}
CORTE={1:[],2:[45],3:[25,72],4:[14,50,86],5:[10,36,66,90]}
CZ=[['#1a1a1c','#2b2622','#433b33']]
RAMPA=dict(heroi=[['#1f2420','#30382e','#434d3c','#59644c'],['#1c2a46','#2c4870','#41689a','#6c95be'],['#7a4030','#b06f4c','#d99c72','#f0c49a'],['#55504c','#807a74','#aaa59c'],['#4a1a22','#7c2c32'],['#17171c','#2c2c32'],['#1c1210']],
 morto=[['#2e271f','#4d412e','#716145','#93825c'],['#1b1518','#35191c','#55262a'],['#5c6650','#8a9672','#b7bf95','#d8dbb4'],['#17161a','#2b292c'],['#5c161b','#94262a']],
 morta=[['#33292b','#54444a','#7a666a','#9c888a'],['#1b1518','#35191f','#552630'],['#5c6650','#8a9672','#b7bf95','#d8dbb4'],['#1a171c','#332d34'],['#5c161b','#94262a']])
for n in sys.argv[1:] or F:
    fr=[(a,k,j) for a,q,G in F[n] for k in range(len(q)) for j in range(len(G))];
    CL=[];VV=[];ms=[]
    for a,k,j in fr:
        s=cv2.imread(f'g3/an/{n}_{a}_{k}_{j}.png',-1)
        if s is None:FAL.append((n,a,k,j));s=ULT
        ULT=s;al=s[:,:,3:].astype(np.float32)/255;c=s[:,:,:3].astype(np.float32)*al;A=cv2.resize(al,(W,H),interpolation=cv2.INTER_AREA);C=(cv2.resize(c,(W,H),interpolation=cv2.INTER_AREA)/np.maximum(A,1e-3)[...,None]).clip(0,255);m=A>.42
        b_,g_,r_=[C[:,:,q] for q in(0,1,2)];l=.3*r_+.6*g_+.1*b_;rg=(r_-g_)/(l+12);gb=(g_-b_)/(l+12);ys=np.where(m.any(1))[0];y0,y1=ys.min(),ys.max();Y=np.arange(H)[:,None]*np.ones((1,W));alto=Y<y0+(y1-y0)*(.34 if a in('mira','tiro','anda','rec','saca') else .24) if a!='die' else np.ones_like(m)
        if n=='heroi':
            k_=np.zeros((H,W),int)                                  # casaco
            k_[(gb<-.10)&(rg<.02)]=1                                 # jeans
            k_[(rg>.22)&(gb<.09)]=4                           # camisa
            k_[(rg>.16)&(gb>.10)&(l>48)]=2                           # pele
            k_[(l<27)&(abs(rg)<.2)]=5                                # bota, arma
            if a!='die':k_[(k_==0)&(Y>y0+(y1-y0)*.54)&(gb<.07)]=1
            cz=(rg>.045)&(rg<.17)&(l>40)&alto|(gb<.0)&(gb>-.25)&(l>70)&alto;cz=cv2.morphologyEx(cz.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))>0
            k_[cz&(k_!=2)]=3
            pe=(k_==2).astype(np.uint8);perto=cv2.dilate(pe,np.ones((5,5),np.uint8))>0;q,lb,st,_=cv2.connectedComponentsWithStats(((k_==3)).astype(np.uint8));cab=np.zeros_like(m)
            if q>1:
                t=1+st[1:,4].argmax()
                if a=='die':t=min([z for z in range(1,q) if st[z,4]>14] or [t],key=lambda z:st[z,1])
                x,y,w,h=st[t,:4]
                k_[(k_==3)&(lb!=t)&((abs(Y-y)>16)|(a=='die'))]=1 if a=='die' else 0
                cab[max(0,y-2):y+21,max(0,x-6):x+w+7]=1;big=cab&perto&(l<74)&(Y>y+7)&(Y<y+15)&(rg<.3)&(gb<.14)&(k_!=3)&m;big&=(sum(np.roll(pe,z,0) for z in range(1,6))>0)&(sum(np.roll(pe,-z,0) for z in range(1,5))>0)
                k_[big]=6 if big.sum()>2 else 0
        else:
            k_=np.zeros((H,W),int)                                  # camisa
            pel=((rg<.13)&(l>56)&(gb>.06))|((rg<.21)&(l>112));verm=(rg>.30)&(gb<.13);baixo_=(Y>y0+(y1-y0)*.47)
            k_[pel]=2;k_[verm]=4
            gr=cv2.morphologyEx((verm|(l<34)).astype(np.uint8),cv2.MORPH_OPEN,np.ones((7,7),np.uint8))>0
            if a=='die':k_[(gr|verm)&(l<72)]=1
            else:k_[baixo_&~(pel&(l>78))&((l<76))]=1
            k_[(l<22)&(k_!=2)]=1
            cb=((abs(rg)<.12)&(gb<.12)&(l<66)&alto).astype(np.uint8);cb=cv2.morphologyEx(cb,cv2.MORPH_OPEN,np.ones((3,3),np.uint8));q,lb,st,_=cv2.connectedComponentsWithStats(cb)
            if q>1 and st[1:,4].max()>25:
                t=1+st[1:,4].argmax();k_[lb==t]=3;x,y,w,h=st[t,:4];z=np.zeros_like(m);z[y+3:y+22,max(0,x-3):x+w+4]=1;z&=(k_==0)&(l>50)&(cv2.dilate((lb==t).astype(np.uint8),np.ones((9,9),np.uint8))>0);k_[z]=2
        u=np.stack([(k_==q)&m for q in range(7)]).astype(np.float32);u=np.stack([cv2.GaussianBlur(q,(0,0),.7) for q in u]);u[6]*=1.5;u[2]*=1.15;k_=u.argmax(0)
        CL.append(k_);VV.append(l+.7*(l-cv2.GaussianBlur(np.where(m,l,np.median(l[m])),(0,0),2)));ms.append(m)
    RA=RAMPA[n];PP=np.array([[int(h[q:q+2],16) for q in(1,3,5)] for r in RA for h in r],np.uint8);base=np.cumsum([0]+[len(r) for r in RA]);IX=[np.full((H,W),255,np.uint8) for _ in ms]
    for q,r in enumerate(RA):
        v=np.concatenate([V[(K==q)&m] for V,K,m in zip(VV,CL,ms)])
        if not len(v):continue
        co=np.percentile(v,CORTE[len(r)]) if len(r)>1 else[]
        for V,K,m,I in zip(VV,CL,ms,IX):o=(K==q)&m;I[o]=base[q]+np.digitize(V[o],co)
    R=[];T=[];x=y=al_=0;LG=2048
    for i,m in zip(IX,ms):
        ys,xs=np.where(m);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;w,h=int(x1-x0),int(y1-y0)
        if x+w>LG:x=0;y+=al_+1;al_=0
        R.append([x,y,w,h,round(77.5-float(x0),1),round(117.5-float(y0),1)]);T.append((x,y,i[y0:y1,x0:x1]));x+=w+1;al_=max(al_,h)
    S=np.full((y+al_,LG),255,np.uint8)
    for x,y,i in T:S[y:y+i.shape[0],x:x+i.shape[1]]=i
    im=Image.fromarray(S,'P');pl=np.zeros((256,3),np.uint8);pl[:len(PP)]=PP;im.putpalette(pl.ravel().tolist());im.save(f'g3/img/{n}.png',transparency=255,optimize=True)
    b=0;M={'r':R,'p':PP.tolist()}
    for a,q,G in F[n]:M[a]=[b,len(q),len(G)];b+=len(q)*len(G)
    meta[n]=M;print(n,len(fr),S.shape)
json.dump(meta,open('g3/img/meta.json','w'))
print('faltam',len(FAL))
