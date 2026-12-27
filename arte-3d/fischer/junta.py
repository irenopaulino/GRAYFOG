"""junta os quadros do Fischer nas folhas do jogo"""
import json,numpy as np,cv2,glob;from PIL import Image
J='/tmp/claude-0/s/831870821635/scratchpad/gd/jogo/';Q='/tmp/claude-0/s/831870821635/scratchpad/fis/g/q/';W,H=186,156;R=4
d=json.load(open('/tmp/claude-0/s/831870821635/scratchpad/confere/godot/dados/corpos.json'));SF=0
def le(f):return np.array(Image.open(Q+f).convert('RGBA')).astype(np.float32)/255
def quadro(c,n):
    """reduz para o ponto do jogo: cor, relevo e parte (1 tronco, 2 perna)"""
    s=le(c);a=s[...,3:];A=cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA);C=cv2.resize(s[...,:3]*a,(W,H),interpolation=cv2.INTER_AREA)/np.maximum(A,1e-3)[...,None];m=A>.5
    bl=cv2.GaussianBlur(np.where(m[...,None],C,C[m].mean(0)),(0,0),1.6);C=C+.75*(C-bl);l=C.mean(2,keepdims=True);C=l+(C-l)*1.22
    if c[0]=='a':v=(C[...,1]>C[...,0]*.93)&(C[...,2]<C[...,1]*1.12)&m;C[v]*=np.array([.86,1.14,.92])
    C=np.clip(C*.74,0,1);t=le(n);b=t[...,3:];N=cv2.resize(t[...,:3]*b,(W,H),interpolation=cv2.INTER_AREA)/np.maximum(cv2.resize(b,(W,H),interpolation=cv2.INTER_AREA),1e-3)[...,None]
    xy=(N[...,:2]-.5)/.47;z=np.sqrt(np.clip(1-(xy**2).sum(-1),.02,1));p=np.where(N[...,2]>.5,5,3);return C,np.dstack([xy,z]),np.where(m,p,0)
F=[];hP=[];x=y=al=0;LG=2048;ac=0;LN=list(d['LN']);CN=[];hE=[];hip=[]
import os
def tem_(q):return os.path.exists(Q+f'p_{q:03d}.json')
EXTRA={'emira':(418,19),'etiro':(437,19),'ebomba':(456,19),'erec':(475,4),'esaca':(479,3)}
for q_ in range(482):
    q=q_
    if not tem_(q):q=min([k for k in range(418,482) if tem_(k)],key=lambda k:abs(k-q_));print('FALTA',q_,'usa',q)
    A=quadro(f'a_{q:03d}.png',f'n_{q:03d}.png');B=quadro(f'b_{q:03d}.png',f'm_{q:03d}.png') if os.path.exists(Q+f'm_{q:03d}.png') and os.path.exists(Q+f'b_{q:03d}.png') else A
    # mancha solta de um ponto sai
    u=(A[2]>0)|(B[2]>0);ys,xs=np.where(u);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;w,h=int(x1-x0),int(y1-y0)
    if x+w>LG:x=0;y+=al;al=0
    hP.append([int(x0),int(y0),w,h,x,y,ac]);F.append((x,y,[[z[y0:y1,x0:x1] for z in K] for K in(A,B)]));x+=w;al=max(al,h);ac+=w*h
    p=json.load(open(Q+f'p_{q:03d}.json'));hip.append(p['quadril'][1]);hE.append([round(p['olho'][0]),round(p['olho'][1])])
    if 'lan' in p and q<len(LN) and isinstance(LN[q],list):LN[q]=[round(p['lan'][0]),round(p['lan'][1])]+LN[q][2:]
    if 317<=q_<355 or 418<=q_<456:dy=2.8 if q_<355 else 0;CN.append([p['cano'][0],round(p['cano'][1]+dy,1),p['ferr'][0],round(p['ferr'][1]+dy,1)])
LN+=[0]*(482-len(LN))
S_=(y+al,LG);print(S_)
for k,(cod,cor,rel) in enumerate([('heroi_a','heroi_ca','heroi_n'),('heroi_b','heroi_cb','heroi_nb')]):
    a,c,n=[np.zeros((*S_,3),np.uint8) for _ in range(3)];n[:]=(128,128,248)
    for x,y,K in F:
        C,N,P=K[k];h,w=P.shape;a[y:y+h,x:x+w,0]=P*16;a[y:y+h,x:x+w,1]=(P>0)*2;a[y:y+h,x:x+w,2]=100;c[y:y+h,x:x+w]=(C*255+.5)*(P>0)[...,None];n[y:y+h,x:x+w]=np.clip(N*120+128,0,255)
    for f,i in((cod,a),(cor,c),(rel,n)):Image.fromarray(i).save(J+f'arte/{f}.png',optimize=True)
i=d['MV'];i.update({k:{'i':a,'n':n} for k,(a,n) in EXTRA.items()});d['AN']=[[0,int(round(hip[i['andam']['i']+k]-hip[i['mira']['i']+9]))] for k in range(24)]
d['hP'],d['hE'],d['LN'],d['CN']=hP,hE,LN,CN;json.dump(d,open(J+'dados/corpos.json','w'),separators=(',',':'));print(d['AN'],CN[0],CN[9])
