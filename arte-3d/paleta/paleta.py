import numpy as np;from PIL import Image,ImageDraw,ImageFont
# cores medidas na imagem que o dono do jogo escolheu
P=[('Nevoa',['000000','0d0e11','161a1e','232329','2e3336','3d4648','425256','505e5f','647570','70887f','8fa293','b6c7b4','cad6c9']),('Sombra roxa',['241e22']),('Areia',['16110a','2a2217','3e332d','524130','605544','796e5a','a49575','c8b996','d2b58a','f9f5db']),('Cinza',['34302f','574c4a','6f6f6b','89847b','b0ac98']),('Ferrugem',['38200f','5e3a22','7d5136','9d7057','bf9173','e1b49a']),('Sangue',['2b110e','4a110c','82473e','94494e','c0363a']),('Mato',['20211d','303a31','47554f','939b82']),('Farol',['b5702e','e0a14a'])]
T=[c for _,l in P for c in l];n=len(T);rgb=np.array([[int(c[i:i+2],16) for i in(0,2,4)] for c in T],np.uint8)
def lab(c):
    c=c/255.;c=np.where(c>.04045,((c+.055)/1.055)**2.4,c/12.92);M=np.array([[.4124,.3576,.1805],[.2126,.7152,.0722],[.0193,.1192,.9505]]);x=c@M.T/np.array([.95,1,1.09]);q=np.where(x>.008856,np.cbrt(np.maximum(x,1e-9)),7.787*x+.138);return np.stack([116*q[...,1]-16,500*(q[...,0]-q[...,1]),200*(q[...,1]-q[...,2])],-1)
K=lab(rgb.astype(float))
def perto(c):   # tom certo primeiro; saturacao da paleta e mais baixa, entao a cor pesa menos que a luz
    L=lab(c.astype(float));L=L*np.array([1,.86,.86]);return np.linalg.norm((L[...,None,:]-K)*np.array([1.25,1,1]),axis=-1).argmin(-1)
if __name__=='__main__':
    Image.fromarray(rgb[None]).save('grayfog_paleta.png');open('grayfog.hex','w').write('\n'.join(T)+'\n')
    v=np.round(np.arange(32)*255/31);b,g,r=np.meshgrid(v,v,v,indexing='ij');o=rgb[perto(np.stack([r,g,b],-1).reshape(-1,3))].reshape(32,32,32,3)
    q=np.round(rgb/255*31).astype(int)
    for i in range(n):o[q[i,2],q[i,1],q[i,0]]=rgb[i]   # cor que ja e da paleta fica como esta
    Image.fromarray(o.transpose(1,0,2,3).reshape(32,1024,3)).save('../gd/jogo/arte/lut.png')
    F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18);im=Image.new('RGB',(1090,30+len(P)*88),(12,14,17));d=ImageDraw.Draw(im);y=18
    for nm,l in P:
        d.text((20,y),nm.replace('Nevoa','Névoa'),font=F,fill=(216,199,154))
        for i,c in enumerate(l):d.rectangle((20+i*81,y+26,20+i*81+77,y+72),fill='#'+c,outline=(40,46,52))
        y+=88
    im.save('paleta.png');print(n)
