import numpy as np,cv2,sys;from PIL import Image
J='../../gd/jogo/arte/';LUT=np.array(Image.open(J+'lut.png'));B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47

for t in ['caso','esc','pis','lan','bal','car','gbal','gcar']:
    s=np.array(Image.open(f'an/m_{t}.png')).astype(np.float32)/255;h,w=[v//4 for v in s.shape[:2]];a=s[...,3:];A=cv2.resize(a,(w,h),interpolation=3);C=cv2.resize(s[...,:3]*a,(w,h),interpolation=3)/np.maximum(A,1e-3)[...,None];m=A>.42
    if t!='caso':   # ponto solto na borda some
        viz=sum(np.roll(m,d,(0,1)) for d in((1,0),(-1,0),(0,1),(0,-1)));solto=m&(viz<=1);m=m&~solto
    C+=.7*(C-cv2.GaussianBlur(np.where(m[...,None],C,C[m].mean(0)),(0,0),1.1))+(np.tile(B4,(h//4,w//4))[...,None]*.012 if t=='caso' else 0);q=np.clip(np.floor(np.clip(C,0,1)*31+.5),0,31).astype(int);o=LUT[q[...,1],q[...,2]*32+q[...,0]];o=o.astype(np.float32);l=np.clip(C@np.array([.3,.59,.11]),0,1);neu=np.ones_like(m) if t=='caso' else np.zeros_like(m) if t[-3:] in('bal','car') else (C.max(2)-C.min(2))<.16*np.maximum(C.max(2),.12)+.02
    g=np.floor(np.clip(l*(1.0 if t=='caso' else 1.12),0,1)*22+.5)/22*255;o=np.where(neu[...,None],np.dstack([g*.985,g,g*1.02]),o).clip(0,255);Image.fromarray(np.dstack([o*m[...,None],m*255]).astype(np.uint8)).save(J+f'm_{t}.png')
b=Image.open(J+'m_caso.png')
for t,x,y in(('esc',0,0),('pis',0,2),('lan',3,2),('bal',5,2),('car',7,2)):
    i=Image.open(J+f'm_{t}.png');k=Image.new('RGBA',i.size,(0,0,0,150));k.putalpha(i.getchannel('A').point(lambda v:v//2));b.alpha_composite(k,(14+x*28,15+y*28));b.alpha_composite(i,(12+x*28,12+y*28))
b.resize((1216,656),0).save('../mala_g.png')