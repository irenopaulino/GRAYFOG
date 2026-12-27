# troca a cabeca em todas as poses do Fischer
import json,numpy as np,sys;from PIL import Image;from scipy import ndimage as nd
from rosto3d import cab as faz,CORES
YAW=-38;PX=1.62;DX=1
P=json.load(open('../../gd/jogo/dados/corpos.json'))['hP'];ab={k:np.array(Image.open(f'../orig/heroi_{k}.png').convert('RGB')) for k in 'abn'};out={k:v.copy() for k,v in ab.items()}
mt=lambda a:np.round(a[...,0]/16).astype(int)
a=ab['a'];q=P[0];T0=a[0:18,8:21];TM=mt(T0);K=np.isin(TM,(1,2,8,9));cb=np.argwhere(TM==9)[:].mean(0);ch=np.argwhere(TM==2).mean(0);ref=np.arctan2(*(cb-ch));CK=np.argwhere(K[:15]).mean(0)
CY=8.75;CX=13.5
base=faz(YAW,'curta',PX,CY,cx=CX)
def pesco(c):      # pescoco na sombra do queixo, escurecendo ao entrar na gola
    q,o,pe,n=c;y=np.arange(30)[:,None];lim=np.where(y<=15,4,np.where(y<=16,7,np.where(y<=17,8,4)));q=np.where((pe&(y>12))|(y>14),np.minimum(q,lim),q)
    v=sum(np.roll(o,k,a).astype(int) for k,a in((1,0),(-1,0),(1,1),(-1,1)));o=o&~((v<=1)&(y>10));
    c=[x for x in range(16,30) if 0<o[:14,x].sum()<=3]      # nariz: um ponto so, no tom da face
    for x in c:
        l=np.where(o[:14,x])[0];o[l[:-1],x]=False;q[l[-1],x]=9
    return q,o,pe,n
base=pesco(base)
def cola(i,dx,dy,cab,velho,pesc):
    x,y,w,h,sx,sy=P[i][:6];Q,O,PE,N=cab;H,W=O.shape
    for f in 'ab':
        s=out[f][sy:sy+h,sx:sx+w];o=ab[f][sy:sy+h,sx:sx+w];n=out['n'][sy:sy+h,sx:sx+w];mo=mt(o);bb=100
        yy,xx=np.mgrid[0:h,0:w];u,v=yy-dy,xx-dx;d=(u>=0)&(u<H)&(v>=0)&(v<W);op=np.zeros((h,w),bool);pe=op.copy();qq=np.zeros((h,w),int)
        op[d]=O[u[d],v[d]];pe[d]=PE[u[d],v[d]];qq[d]=Q[u[d],v[d]]
        jaq=np.isin(mo,(3,4));p=op&(velho|(mo==0)&~(pesc&pe)|jaq&~pe&(u<=18))
        s[p]=np.stack([np.full(p.sum(),224),qq[p],np.full(p.sum(),bb)],-1);n[p]=np.clip(128+120*N[u[p],v[p]]*[1,-1,1],0,255)
        sob=velho&~p;s[sob&pesc]=[224,4,bb];s[sob&~pesc]=0
quem=[]
import os
CA=json.load(open('pos.json')) if os.path.exists('pos.json') else {}
for i,q in enumerate(P):
    x,y,w,h,sx,sy=q[:6];s=a[sy:sy+h,sx:sx+w];best=tuple(CA.get(str(i),(0,0,0)))
    for yy in range(0,min(41,h-17)) if str(i) not in CA else ():
        for xx in range(0,w-12):
            e=(s[yy:yy+18,xx:xx+13][...,:2]==T0[...,:2]).all(2)[K].mean()
            if e>best[0]:best=(e,xx,yy)
    CA[str(i)]=[float(best[0]),int(best[1]),int(best[2])]
    if best[0]>.95:
        _,xx,yy=best;v=np.zeros((h,w),bool);v[yy:yy+18,xx:xx+13]=K&np.isin(mt(s)[yy:yy+18,xx:xx+13],(1,2,8,9));v[yy+18:yy+20,xx+1:xx+11]=mt(s)[yy+18:yy+20,xx+1:xx+11]==1;ps=np.zeros((h,w),bool);ps[yy+14:]=True;cola(i,xx-8+DX,yy,base,v,ps)
    else:
        m=mt(s);hh=np.argwhere(m==2);L,nn=nd.label(np.isin(m,(2,9,8,1)),np.ones((3,3)));k=np.bincount(L[m==2]).argmax();v=L==k;c0=np.argwhere(v&(m==2)).mean(0);c1=np.argwhere(v&(m==9)).mean(0)
        g=np.degrees(np.arctan2(*(c1-c0))-ref);yy,xx=np.mgrid[0:h,0:w];ck=np.argwhere(v&(np.hypot(yy-(c0[0]+c1[0])/2,xx-(c0[1]+c1[1])/2)<9)).mean(0);v&=np.hypot(yy-ck[0],xx-ck[1])<11.5
        cab=faz(YAW,'curta',PX,15,ang=g,cx=15);UU,VV=np.mgrid[0:30,0:30];RR=np.radians(g);AA=(UU-15)*np.cos(RR)-(VV-15)*np.sin(RR);BB=(UU-15)*np.sin(RR)+(VV-15)*np.cos(RR);cab=(cab[0],cab[1]&(AA<8),(AA>7.4)|((AA>4.4)&(BB<.6)),cab[3]);r=np.radians(g);bm=np.argwhere(base[1][:15]).mean(0)-[CY,CX];cen=[15+bm[0]*np.cos(r)+bm[1]*np.sin(r),15+bm[1]*np.cos(r)-bm[0]*np.sin(r)]
        pp=np.zeros((h,w),bool);nk=np.array([np.cos(r),-np.sin(r)]);pp=((yy-ck[0])*nk[0]+(xx-ck[1])*nk[1])>7
        cola(i,int(round(ck[1]-cen[1])),int(round(ck[0]-cen[0])),cab,v,pp);quem.append((i,round(g)))
json.dump(CA,open('pos.json','w'))
for k in 'abn':Image.fromarray(out[k]).save(f'../../gd/jogo/arte/heroi_{k}.png')
# conferencia
from ver import PAL,h as hx
C={**PAL,14:list(CORES),3:['1b1b18','20211d','303a31','303a31','47554f'],4:['524130']*5,5:['2e3336']*5,6:['20211d']*5,7:['b6c7b4']*5,8:['6f6f6b']*5,10:['232329']*5,11:['3d4648']*5,12:['161a1e']*5,13:['8fa293']*5}
def im(i,f='a',z=5):
    x,y,w,h,sx,sy=P[i][:6];s=out[f][sy:sy+h,sx:sx+w];m=mt(s);o=np.zeros((h,w,3),np.uint8);o[:]=(62,75,80)
    for k in C:
        for t in range(len(C[k])):o[(m==k)&(np.where((s[...,1]>=9)&(m!=14),3,s[...,1])==t)]=hx(C[k][t])
    return Image.fromarray(o).resize((w*z,h*z),0)
c=Image.new('RGB',(1700,1150),(62,75,80));X=0
for i in(0,30,80,120,325):I=im(i);c.paste(I,(X,0));X+=I.width+10
X=0;Y=580
for i in range(380,394):
    I=im(i,z=3)
    if X+I.width>1700:X=0;Y+=190
    c.paste(I,(X,Y));X+=I.width+8
c.save('v.png')
