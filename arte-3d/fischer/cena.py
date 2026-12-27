import numpy as np,cv2;from PIL import Image
LUT=np.array(Image.open('../../gd/jogo/arte/lut.png'));BG=Image.open('../../confere/fotos/limpo.png').convert('RGB')
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47
f=112/ (np.ptp(np.where(np.array(Image.open('an/noite_idle_0.png'))[:,:,3]>128)[0])+1)
def spr(n,g=1.,di=.012):
    s=np.array(Image.open(f'an/noite_{n}.png')).astype(np.float32)/255;a=s[...,3:];w,h=round(s.shape[1]*f),round(s.shape[0]*f)
    A=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA);C=cv2.resize(s[...,:3]*a,(w,h),interpolation=cv2.INTER_AREA)/np.maximum(A,1e-3)[...,None];m=A>.5
    bl=cv2.GaussianBlur(np.where(m[...,None],C,C[m].mean(0)),(0,0),1.6);C=C+.75*(C-bl);l=C.mean(2,keepdims=True);C=l+(C-l)*1.22
    vd=(C[...,1]>C[...,0]*.93)&(C[...,2]<C[...,1]*1.12)&m;C[vd]*=np.array([.86,1.14,.92])
    C=np.clip(C*g,0,1);C+=np.tile(B4,(h//4+1,w//4+1))[:h,:w,None]*di;q=np.clip(np.floor(C*31+.5),0,31).astype(int);o=LUT[q[...,1],q[...,2]*32+q[...,0]]
    return np.dstack([o,m*255]).astype(np.uint8)
def poe(n,cx,g):
    im=BG.copy();s=spr(n,g);ys,xs=np.where(s[...,3]>0);y1=ys.max()+1;mx=int(np.median(xs));a=np.array(im)
    # sombra no chao
    x0=round((cx)/3);yy=584//3
    for dy,lw in((-2,20),(-1,27),(0,30),(1,27),(2,19)):
        r=a[(yy+dy)*3:(yy+dy)*3+3,(x0-lw)*3:(x0+lw)*3];r[:]=(r*.25).astype(np.uint8)
    im=Image.fromarray(a);S=Image.fromarray(s).resize((s.shape[1]*3,s.shape[0]*3),0);im.paste(S,((x0-mx)*3,(yy-y1+1)*3),S);return im
import sys;g=float(sys.argv[1])
a=poe('idle_0',920,g);b=poe('mira_12',920,g);o=Image.new('RGB',(1600,1450));o.paste(a,(0,0));o.paste(b,(0,730));o.save('cena.png');a.crop((690,230,1010,600)).resize((960,1110),0).save('perto.png')
