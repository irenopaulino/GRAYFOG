import json,numpy as np,sys;from PIL import Image
G='/tmp/claude-0/s/831870821635/scratchpad/gd/jogo/';h=json.load(open(G+'dados/corpos.json'))['hP'];rng=np.random.default_rng(3);C=rng.integers(60,255,(16,3));C[0]=(20,20,20)
o=Image.new('RGB',(186*9,156*4))
for r,f in enumerate('ab'):
    a=np.array(Image.open(G+f'arte/heroi_{f}.png'))
    for k,i in enumerate([0,20,75,118,140,180,191,240,317+9,336+9,356,360,361,368,374,384,393,400]):
        x,y,w,H,sx,sy,_=h[i];t=a[sy:sy+H,sx:sx+w].astype(float);m=np.round(t[...,0]/16).astype(int).clip(0,15);c=C[m]*(.45+.12*np.minimum(t[...,1:2],5));c[m==0]=20
        q=np.full((156,186,3),20.);q[y:y+H,x:x+w]=c;o.paste(Image.fromarray(q.clip(0,255).astype(np.uint8)),(186*(k%9),156*(k//9+2*r)))
o.save('/tmp/claude-0/s/831870821635/scratchpad/fis/ve.png');print({k:C[k].tolist() for k in range(16)})
a,b=[np.array(Image.open(G+f'arte/heroi_{f}.png')).astype(int) for f in 'ab'];d=a!=b;print('dif canais',d[...,0].sum(),d[...,1].sum(),d[...,2].sum())
