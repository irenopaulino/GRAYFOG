import json,numpy as np,sys;from PIL import Image;import cv2
G='/tmp/claude-0/s/831870821635/scratchpad/gd/jogo/';d=json.load(open('/tmp/claude-0/s/831870821635/scratchpad/confere/godot/dados/corpos.json'));h=d['hP'];A=np.array(Image.open('/tmp/claude-0/s/831870821635/scratchpad/cara/f2/v71/heroi_a.png'))
o=Image.new('RGB',(558*4,468*2),(90,90,90))
for k,z in enumerate(sys.argv[1].split(',')):
    f=z[-1];q=int(z[:-1]);x,y,w,H,sx,sy,_=h[q];m=np.zeros((156,186),np.uint8);m[y:y+H,x:x+w]=(A[sy:sy+H,sx:sx+w,0]>8)*255
    im=Image.open(f'q/{f}_{q:03d}.png').resize((558,468));b=Image.new('RGB',im.size,(90,90,90));b.paste(im,(0,0),im);b=np.array(b)
    e=cv2.resize(m,(558,468),interpolation=0);c,_=cv2.findContours(e,0,2);b=cv2.drawContours(b.copy(),c,-1,(255,0,0),1);o.paste(Image.fromarray(b),(558*(k%4),468*(k//4)))
    if f=='a':print(q,json.load(open(f'q/p_{q:03d}.json')),d['hE'][q],d['LN'][q] if q<len(d['LN']) else '',d['CN'][q-317] if 317<=q<355 else '')
o.save('../conf.png')
