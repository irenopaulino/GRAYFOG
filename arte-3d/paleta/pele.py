# tons do rosto do Fischer: pele, cabelo e barba. entram na trava de cor so para ele: cenario nenhum cai nesses tons
import numpy as np;from PIL import Image
h=lambda c:[int(c[i:i+2],16) for i in(0,2,4)]
PELE_F=['3b2b28','6f5449','9b7a69','bb9a86'];PELE_Q=['4b322b','7a5747','ab8066','c9a386'];CAB=['171416','272120','302c2b','47413e'];BAR=['1b1817','272120','302c2b','3d3633']
L=np.array(Image.open('lut0.png').convert('RGB'))
from paleta import T
bk=lambda c:tuple(int(round(v/255*31)) for v in h(c));oc={bk(c):c for c in T};print('em cima do cenario:',[(c,oc[bk(c)]) for c in set(PELE_F+PELE_Q+CAB+BAR) if bk(c) in oc])
for c in PELE_F+PELE_Q+CAB+BAR:
    r,g,b=[int(round(v/255*31)) for v in h(c)];L[g,b*32+r]=h(c)
import sys;sys.path.insert(0,'../cara/op');ROSTO=('0d0e11','171416','272120','302c2b','3b2b28','47413e','4b322b','5a4238','6f5449','7a5747','8f6a58','9b7a69','ab8066','bb9a86','c9a386')
for c in ROSTO:
    r,g,b=[int(round(v/255*31)) for v in h(c)];print(c,oc.get((r,g,b))) if (r,g,b) in oc else None;L[g,b*32+r]=h(c)
Image.fromarray(L).save('../gd/jogo/arte/lut.png')
for o,n in(('ph0','heroi'),('pc0','casa')):
    p=np.array(Image.open(o+'.png').convert('RGBA'))
    for m,f,q in((1,PELE_F,PELE_Q),(2,CAB,CAB),(11,BAR,BAR),(9,BAR,BAR)):
        for s in range(4):p[m*2,s+1,:3]=h(f[s]);p[m*2+1,s+1,:3]=h(q[s])
    P=np.zeros((30,15,4),np.uint8);P[:28,:5]=p
    for i,c in enumerate(ROSTO):P[28:30,i]=h(c)+[255]
    # OITO tons por material, entre o mais escuro e o mais claro dele
    usa={bk(c):h(c) for c in list(T)+PELE_F+PELE_Q+CAB+BAR+list(ROSTO)}
    for m in range(1,14):
        for q in(0,1):
            r=p[m*2+q,1:5,:3].astype(float);lum=r.sum(1);esc=r[0]*.45
            if m==1:R=[h(c) for c in('272120','3b2b28','4b322b','5a4238','6f5449','8f6a58','9b7a69','ab8066')]
            else:
                pts=np.stack([esc,r[0]*.78,r[0],(r[0]+r[1])/2,r[1],(r[1]+r[2])/2,r[2],(r[2]+r[3])/2]);R=pts
            for i,c in enumerate(R):
                c=[int(round(v)) for v in c];b=tuple(int(round(v/255*31)) for v in c);c=usa.setdefault(b,c);P[m*2+q,5+i]=list(c)+[255];L[b[1],b[2]*32+b[0]]=c
    Image.fromarray(P).save(f'../gd/jogo/arte/paleta_{n}.png')
Image.fromarray(L).save('../gd/jogo/arte/lut.png')
