import numpy as np;from PIL import Image,ImageDraw
def arvore(se,W=705,H=548,Y0=115):
    im=Image.new('1',(W*3,H*3));dr=ImageDraw.Draw(im);rr=np.random.default_rng(se)
    def ramo(x,y,a,l,w,n,sobe=.10):
        k=max(4,int(l/6))
        for q in range(k):
            a+=rr.normal()*.12+(np.pi/2-a)*sobe*.25;x2,y2=x+np.cos(a)*l/k,y-np.sin(a)*l/k;w2=max(.9,w*(1-.75/k));dr.line([(x*3,(y+Y0)*3),(x2*3,(y2+Y0)*3)],fill=1,width=max(3,int(w*3)));r=w*1.45;dr.ellipse([x2*3-r,(y2+Y0)*3-r,x2*3+r,(y2+Y0)*3+r],fill=1);x,y,w=x2,y2,w2
            if n and q>=k*.3 and q%2==0:ramo(x,y,a+(1 if (q//2)%2 else -1)*rr.uniform(.55,.95),l*(1-q/k*.5)*rr.uniform(.38,.55),max(1,w*.5),n-1)
        if n:ramo(x,y,a+rr.uniform(-.3,.3),l*.5,w*.7,n-1)
    # tronco sobe reto, depois tres galhos grandes; o da esquerda avanca sobre o lago
    x,y,w=693,240,15.
    for q in range(12):x2,y2=x-.7+rr.normal()*.7,y-10.2;dr.line([(x*3,(y+Y0)*3),(x2*3,(y2+Y0)*3)],fill=1,width=int(w*3));dr.ellipse([x2*3-w*1.45,(y2+Y0)*3-w*1.45,x2*3+w*1.45,(y2+Y0)*3+w*1.45],fill=1);x,y=x2,y2;w-=.6
    ramo(x,y+6,2.55,112,5.5,2);ramo(x,y,1.85,95,5.5,2);ramo(x,y+3,.8,60,4.5,1)
    m=np.array(im).reshape(H,3,W,3).mean((1,3))>.36
    for k in range(-17,18):
        X=693+k;h=int(20*(1-abs(k)/18)**1.7)
        if X<W:m[242-h+Y0:242+Y0-abs(k)//6,X]=True
    return m
if __name__=='__main__':
    o=Image.new('L',(1500,1000),130)
    for i in range(10):m=arvore(i+1)[60:345,420:705];o.paste(Image.fromarray(np.where(m,0,130).astype(np.uint8)),((i%5)*300,(i//5)*300))
    o.save('z3.png')
