import sys;sys.path.insert(0,'.');import luz_padrao as LP
"""pinta um comodo da casa com a receita da sala: 9 meios tons por material, frio e quente, preto so em fresta"""
import numpy as np,cv2,sys
from PIL import Image,ImageDraw
_s=open('sala35.py').read()
W,H=705,318;yy,xx=np.mgrid[0:H,0:W]
exec(_s[_s.index("hx=lambda s"):_s.index("eh=lambda *n")])
exec(_s[_s.index("def ruido(k)"):_s.index("# o casaco 3D sai")])
exec(_s[_s.index("class Enf:"):_s.index("def cil(")])
exec(_s[_s.index("def abeto("):_s.index("def poca(")])
R.update({k:(hx(a),hx(b)) for k,a,b in(
 ('esmalte','1a1e1f 3a4040 5f6766 88908c b2b8b0','1f1712 4a3a2c 7a644a a88c66 d2b48a'),
 ('lencol','1b1f20 3d4344 666d6c 8f9691 b9bdb4','211812 4e3e30 7f6a50 ab9270 d6bd96'),
 ('verde','0f1412 1f2a25 33433b 4b5c51 68786a','15120c 2c2a1a 4a462c 6b6440 8f8658'),
 ('cortica','15110e 2c241c 473a2c 63523e 806c52','1b110b 3b2818 634428 8c643c b48850'),
 ('papelao','15120f 2b251e 453b30 615444 7e6f5a','1b120c 3a2818 5e4429 86643e ad8656'),
 ('cimento','0f1214 1d2225 2e3538 424a4d 596265','17110e 30251d 4f3e30 725a45 977a5e'),
 ('ferrug','100e0d 211b18 352b26 4c3d36 66534a','170d09 34201a 563526 7c4e36 a26a48'),
 ('bloco','0e1215 1c2327 2d363b 414c51 586469','17110e 32271f 524134 765f4b 9b7f64'))})
MAT=dict(parede='tora',lado='lado',chao='piso',caixilho='mad',porta='mad',folha='mad2',movel='mad',alto='mad2',mesa='mad',cama='mad',roupeiro='mad2',estante='mad2',escada='mad',cabide='mad',alcapao='mad2',caixa='papelao',tampo='pedra',pia='ferro',fogao='esmalte',gelad='esmalte',ferro='ferro',colcha='pano',lencol='lencol',cortina='pano',varao='ferro',arquivo='verde',caixaluz='verde',mural='cortica',caldeira='ferrug',tapete='couro')
PX=lambda X,d=0.:1.5*(235+(X-4.7)*42*(1+.043*(d-2.1)));PY=lambda d,z:1.5*(113+23*d-42*z)
JX=dict(quarto=5.15,cozinha=2.75,escritorio=1.25)
VY=((37,59),(64,103));Y_A,Y_B=209.,286.;K_L=.95
E_=None

B4=(np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16+1/32)[yy%4,xx%4]
def pont(v,faixa=.46):   # degrade em micropixel: tom chapado, e so na passagem entre dois tons entra a grade
    lo=np.floor(v);f=np.clip((v-lo-.5)/faixa+.5,0,1);return (lo+(f>B4)).astype(int)
def macio(A,M,s):
    m=M.astype(np.float32);return np.where(M,cv2.GaussianBlur((A*m).astype(np.float32),(0,0),s)/(cv2.GaussianBlur(m,(0,0),s)+1e-6),A)
class P_(Enf):
    def r(s,x0,y0,x1,y1,c):   # retangulo de cor chapada
        x0,y0,x1,y1=[int(round(v)) for v in(x0,y0,x1,y1)];s.C[y0:y1,x0:x1]=hx(c)[0];s.M[y0:y1,x0:x1]=True
    def l(s,x0,y0,x1,y1,c):
        n=int(max(abs(x1-x0),abs(y1-y0)))+1
        for i in range(n):x,y=int(round(x0+(x1-x0)*i/max(1,n-1))),int(round(y0+(y1-y0)*i/max(1,n-1)));s.C[y,x]=hx(c)[0];s.M[y,x]=True
    def a(s,linhas,x,y,pal):   # desenho ponto a ponto; x,y = canto de cima
        for j,l in enumerate(linhas):
            for i,k in enumerate(l):
                if k!='.':s.C[int(y)+j,int(x)+i]=hx(pal[k])[0];s.M[int(y)+j,int(x)+i]=True
MAD={'1':'20150f','2':'3c2719','3':'5b3c26','4':'7c5636','5':'a07448'}
def quadro(e,x,y,w,h,tipo):
    e.r(x,y,x+w,y+h,'3a2a1a');e.r(x,y,x+w,y+1,'7a5c38');e.r(x,y+h-1,x+w,y+h,'1a110b');e.r(x+w-1,y+1,x+w,y+h,'221810');e.r(x+2,y+2,x+w-2,y+h-2,'8f8a78')
    if tipo=='gente':
        c=x+w//2;e.r(x+3,y+3,x+w-3,y+h-3,'5a5a52');m=np.hypot(xx-c,(yy-y-h*.42))<w*.14;e.C[m]=hx('a59c88')[0];m=(np.hypot((xx-c)/(w*.27),(yy-y-h*.86)/(h*.25))<1)&(yy<y+h-3);e.C[m]=hx('2c2d2c')[0]
    elif tipo=='serra':
        e.r(x+3,y+3,x+w-3,y+h-3,'7c8788');s=y+h*.55+3*np.sin((xx-x)*.5);m=(yy>s)&(yy<y+h-3)&(xx>=x+3)&(xx<x+w-3);e.C[m]=hx('3c4a4a')[0];e.r(x+3,y+h-6,x+w-3,y+h-3,'2a3434')
    else:e.r(x+3,y+3,x+w-3,y+h-3,'c0b89e');[e.r(x+5,y+5+3*i,x+w-5-(i%2)*3,y+6+3*i,'6d6858') for i in range((h-8)//3)]
def coisas(Q,luz):
    e=P_()
    if Q=='corredor':
        x,y=int(PX(4.40,.2)),int(PY(.2,.80))   # telefone de disco
        e.a(['..1111111111..','.133333333331.','13311....11331','111.122221.111','...12233221...','..1223553221..','..1235115321..','.122355553221.','12222222222221','11111111111111'],x-7,y-10,{'1':'0c0d0e','2':'232628','3':'3b4043','5':'9b978a'})
        for i,(X,z,w,h,t) in enumerate(((3.45,1.92,20,26,'gente'),(4.35,2.02,30,22,'serra'),(5.25,1.90,18,24,'gente'))):quadro(e,int(PX(X)),int(PY(0,z)),w,h,t)
        x,y=int(PX(5.0,.2)),int(PY(.2,.80));e.a(['.555.','54445','.444.','.333.','33333'],x-2,y-5,{'5':'8a8778','4':'6c695c','3':'4a483f'})
        x,y=int(PX(6.52)),int(PY(0,1.02));e.r(x,y,x+4,y+7,'8a6d34');e.r(x+1,y+1,x+2,y+3,'d0ac5e');e.r(x+1,y+4,x+3,y+6,'0b0a09')
        x,y=int(PX(8.05)),int(PY(0,1.66));m=e.m('polygon',[(x-5,y),(x+5,y),(x+9,y+50),(x-9,y+52)]);e.p(m,'feltro',np.where(xx<x-2,2,np.where(xx>x+4,0,1)))
        x=int(PX(8.65));e.l(x,y,x+1,y+48,'2c3136');m=e.m('polygon',[(x-1,y+8),(x+2,y+8),(x+4,y+34),(x+1,y+46),(x-3,y+34)]);e.p(m,'feltro',np.where(xx<x,1,0))
    if Q=='quarto':
        x,y=int(PX(3.72,.2)),int(PY(.2,.62));e.r(x-4,y-2,x+5,y,'6a4c2a');e.r(x-1,y-9,x+2,y-2,'8a6a3c');m=e.m('polygon',[(x-4,y-19),(x+5,y-19),(x+9,y-8),(x-8,y-8)]);e.C[m]=np.where((np.abs(xx-x)<4)[...,None],hx('b7a988' if not luz else 'ffdf9a')[0],hx('8d8168' if not luz else 'e8b05a')[0])[m];e.M|=m
        x,y=int(PX(4.0,.3)),int(PY(.3,.62));quadro(e,x-5,y-14,11,14,'')
        e.r(x-3,y-12,x+1,y-3,'a8a290');e.r(x+1,y-12,x+4,y-3,'4a4236');e.l(x+1,y-12,x+2,y-4,'e0dac4')
        x,y=int(PX(2.0)),int(PY(0,2.05));quadro(e,x,y,34,24,'serra')
        x,y=int(PX(4.45)),int(PY(0,2.0));e.r(x,y,x+15,y+21,'b9b3a0');e.r(x,y,x+15,y+6,'6d2f28')
        for j in range(4):
            for i in range(5):e.r(x+2+i*2.4,y+8+j*3,x+3+i*2.4,y+9+j*3,'5c584c')
        e.r(x+8,y+13,x+12,y+17,'7a2a22');e.r(x+9,y+14,x+11,y+16,'b9b3a0')
        for q in(-3,3):
            x,y=int(PX(7.75,.63))+q,int(PY(.63,1.02));e.r(x-1,y,x+1,y+6,'9a7a40')
        x,y=int(PX(3.85,.47)),int(PY(.47,.22));[e.r(x-2,y-14*k,x+2,y-14*k+2,'9a7a40') for k in(0,1)]
    if Q=='cozinha':
        x,y=int(PX(6.72,.70)),int(PY(.70,1.52));e.r(x+6,y,x+19,y+15,'c9c2ac');[e.r(x+8,y+3+3*i,x+17-(i%2)*3,y+4+3*i,'6a6454') for i in range(4)];e.r(x+11,y-1,x+14,y+1,'8c2f28');e.r(x+6,y+14,x+19,y+15,'8a8472')
        x,y=int(PX(5.35,.35)),int(PY(.35,.87));e.a(['....111....','..11...11..','..1.....1..','...22222...','..2344322..','.23444333211','.23443332.1.','.2333333211.','.1222222211.','..11111111..'],x-6,y-10,{'1':'101214','2':'2c3236','3':'4a5358','4':'74807f'})
        x,y=int(PX(3.40,.10)),int(PY(.10,.87));e.a(['.3333.','3....3','3....3','2.....','2.....','2.....','22....'],x-3,y-7,{'3':'8a979a','2':'56636a'})
        for X,c in((2.15,'7a4a3a'),(2.35,'8f8a78')):x,y=int(PX(X,.3)),int(PY(.3,.87));e.r(x-3,y-7,x+3,y,c);e.r(x+3,y-5,x+5,y-2,'4a453c');e.r(x-3,y-7,x+3,y-6,'b0a894')
        for i in range(4):x,y=int(PX(4.45,.25)),int(PY(.25,.87))-2*i;e.r(x-9+i,y-2,x+9-i,y-1,'aaa796');e.r(x-9+i,y-1,x+9-i,y,'5f5e55')
        x,y=int(PX(2.62,.63)),int(PY(.63,.70));e.r(x-6,y,x+7,y+16,'6a7a74');e.r(x-6,y,x-3,y+16,'8c9a92');e.r(x+4,y,x+7,y+16,'46544f');e.r(x-6,y+12,x+7,y+13,'8c3a30')
        x,y=int(PX(4.1,2.75)),int(PY(2.75,0));e.a(['.3333.','3....3','2....2','.2222.'],x-3,y-5,{'3':'8a8474','2':'4c483e'})
        for X in(1.42,2.08,4.99,5.71):x,y=int(PX(X,.36)),int(PY(.36,1.68));e.r(x-1,y,x+1,y+4,'9a7a40')
    if Q=='porao':
        x0=PX(2.95);y0=PY(0,1.82)   # ferramentas penduradas
        e.r(x0+3,y0+3,x0+15,y0+8,'5c666a');e.r(x0+3,y0+3,x0+15,y0+4,'8a9698');e.r(x0+8,y0+8,x0+11,y0+28,'6b4a2e')
        m=e.m('polygon',[(x0+24,y0+5),(x0+52,y0+9),(x0+52,y0+13),(x0+24,y0+17)]);e.p(m,'ferro',np.where(yy<y0+10,4,3));e.r(x0+17,y0+4,x0+25,y0+18,'5b3a24');e.r(x0+19,y0+8,x0+23,y0+14,'20150f')
        e.a(['3..3','33.3','.333','.33.','.33.','.22.','.22.','.22.','.22.','.22.','.22.','2222','2..2'],x0+60,y0+4,{'3':'7a8688','2':'4c565a'})
        for i,c in enumerate(('8c3a30','a5803c','3c5a5c')):e.r(x0+72+i*7,y0+4,x0+75+i*7,y0+12,c);e.r(x0+73+i*7,y0+12,x0+74+i*7,y0+22,'8a9698')
        e.r(x0+93,y0+4,x0+95,y0+30,'3b4246')
        x,y=int(PX(3.35,.4)),int(PY(.4,.89));e.r(x-14,y-11,x+14,y,'7a2a22');e.r(x-14,y-11,x+14,y-9,'a8483a');e.r(x+12,y-9,x+14,y,'4a1814');e.r(x-4,y-14,x+4,y-13,'8a9698');e.r(x-4,y-13,x-3,y-11,'5c666a');e.r(x+3,y-13,x+4,y-11,'5c666a');e.r(x-2,y-8,x+2,y-5,'b09050')
        x=int(PX(4.45,.4));e.r(x-10,y-3,x+8,y,'9b8f78');e.r(x-10,y-3,x+8,y-2,'c4b89c')
        x0,x1=int(PX(5.46,.15)),int(PX(5.98,.15));y0,y1=int(PY(.15,1.84)),int(PY(.15,1.12));e.r(x0+3,y0+4,x1-3,y1-4,'15191a')
        for i in range(4):X_=x0+6+i*5;e.r(X_,y0+18,X_+4,y0+32,'2b3130');e.r(X_+1,y0+(20 if luz and i in(1,3) else 26),X_+3,y0+(24 if luz and i in(1,3) else 30),'c8bfa0')
        e.r(x0+7,y0+7,x1-7,y0+14,'c4bb9e');e.l((x0+x1)/2,y0+13,(x0+x1)/2+(5 if luz else -5),y0+8,'8c2f28')
        for j,z in enumerate((.13,.61,1.09,1.57)):
            r=ruido(j+60);x=PX(6.45,.3)
            while x<PX(7.80,.3):
                w=int(r.integers(7,10));h_=int(r.integers(11,17));
                if r.random()<.78:
                    y=int(PY(.3,z));c=[('3a2a14','6b4c20','93702f'),('2a1512','56261e','7a3a2c'),('1a2620','33463a','546a56'),('2a2a26','4a4a42','6c6c60')][int(r.integers(0,4))]
                    e.r(x,y-h_,x+w,y,c[1]);e.r(x,y-h_,x+1,y,c[0]);e.r(x+w-1,y-h_,x+w,y,c[0]);e.r(x+2,y-h_+3,x+3,y-3,c[2]);e.r(x,y-h_-3,x+w,y-h_,'5c666a');e.r(x,y-h_-3,x+w,y-h_-2,'8a9698')
                    if r.random()<.5:e.r(x+3,y-h_+5,x+w-1,y-h_+10,'b5ad98')
                x+=w+int(r.integers(1,4))
        x=int(PX(4.75,1.3));y=int(PY(1.3,2.35));e.r(x,0,x+1,y-7,'15181a');e.r(x-2,y-7,x+3,y-3,'3b4246');m=np.hypot(xx-x-.2,yy-y-1)<4.6;e.C[m]=hx('4a4f4c' if not luz else 'ffe8b0')[0];m2=np.hypot(xx-x+1,yy-y)<1.8;e.C[m2]=hx('7c837e' if not luz else 'fffbe6')[0];e.M|=m
        x,y=int(PX(.42,.6)),int(PY(.6,.92));e.r(x-9,y+14,x+9,y+30,'1a1412');[e.r(x-7,y+17+4*i,x+7,y+18+4*i,'4a3c34') for i in range(3)]
    if Q=='escritorio':
        x0,x1,y0,y1=int(PX(3.64)),int(PX(5.86)),int(PY(.05,2.12)),int(PY(.05,1.26))
        mx,my=x0+44,y0+6;e.r(mx,my,mx+42,my+34,'b8b196');e.r(mx+41,my,mx+42,my+34,'7d7763')   # mapa do condado
        m=(xx>=mx+1)&(xx<mx+41)&(yy>=my+1)&(yy<my+33);u,v_=xx-mx,yy-my;f=np.sin(u*.32+1)*3+np.sin(v_*.4)*2
        e.C[m&(v_<12+f*.7)]=hx('8d9a80')[0];e.C[m&(np.abs(v_-20-f)<1.3)]=hx('74909a')[0];e.C[m&(np.abs(u-16-v_*.35)<.8)]=hx('8a6a4a')[0];e.C[m&((u%10==0)|(v_%10==0))]*=.93
        FT=[(x0+6,y0+5),(x0+7,y0+32),(x0+94,y0+4),(x0+112,y0+24),(x0+92,y0+34)]
        for i,(a,b) in enumerate(FT):
            e.r(a,b,a+15,b+18,'c9c4b2');e.r(a+1,b+1,a+14,b+14,'55564f');c=a+7;m=np.hypot(xx-c,yy-b-6)<2.6;e.C[m]=hx('aaa08a')[0];m=(np.hypot((xx-c)/5.,(yy-b-14)/5.)<1)&(yy<b+14);e.C[m]=hx('262726')[0];e.r(c,b-1,c+2,b+1,'a83a2e')
        for a,b,w_,h_ in((x0+25,y0+4,14,11),(x0+26,y0+38,13,13),(x0+112,y0+5,17,13),(x0+48,y0+42,30,9)):
            e.r(a,b,a+w_,b+h_,'c4bca2');[e.r(a+2,b+2+2*i,a+w_-2-(i%3)*2,b+3+2*i,'78725f') for i in range((h_-3)//2)]
        PR=[(mx+14,my+12),(mx+30,my+8),(mx+24,my+20),(mx+20,my+27),(mx+33,my+24)]
        for(a,b),(p,q) in zip(FT,PR):e.l(a+8,b,p,q,'9a2f26')
        yb=int(PY(.45,.81));x=int(PX(4.55,.45))   # maquina de escrever
        e.a(['....ccccccccccc....','....cbbbbbbbbbc....','....cbbbbbbbbbc....','.44.ccccccccccc.44.','4444444444444444444','.33333333333333333.','.3322222222222233..','333255555555552333.','3322222222222222333','3325555555555552233','3111111111111111113','.11111111111111111.'],x-9,yb-13,{'c':'d2ccb8','b':'c2bba4','4':'59646a','3':'39424a','2':'1a1f24','5':'8a8c84','1':'0c0f12'})
        x=int(PX(5.55,.45));e.r(x-6,yb-2,x+7,yb,'6a5024');e.r(x,yb-14,x+2,yb-2,'9a7a40');m=e.m('polygon',[(x-9,yb-20),(x+11,yb-20),(x+13,yb-13),(x-12,yb-13)]);e.C[m]=np.where((yy<yb-17)[...,None],hx('4c7a5c' if luz else '2c4236')[0],hx('2f5a42' if luz else '1c2c24')[0])[m];e.M|=m
        if luz:e.r(x-10,yb-13,x+12,yb-12,'fff0b8')
        x=int(PX(5.10,.5));yb2=int(PY(.6,.81));e.r(x-9,yb2-7,x+9,yb2,'2a2f33');e.r(x-9,yb2-7,x+9,yb2-6,'59646a');e.r(x-6,yb2-5,x+3,yb2-2,'0e1113');e.r(x-5,yb2-4,x-3,yb2-3,'a8a290');e.r(x,yb2-4,x+2,yb2-3,'a8a290');e.r(x+5,yb2-4,x+7,yb2-2,'8c2f28')
        x=int(PX(3.95,.5));[e.r(x-9+(i*7)%3,yb2-2-2*i,x+8+(i*5)%3,yb2-2*i,c) for i,c in enumerate(('8f8872','b5ad94','a49c84','c8c0a8'))]
        for i in range(4):y=int(PY(.68,.05+i*.32+.20));x=int(PX(6.95,.68));e.r(x-5,y,x+5,y+2,'98a094');e.r(x-6,y-6,x+6,y-2,'b0aa94')
        for q in(-1,1):
            for i in range(3):x,y=int(PX(4.75+q*.8,1.0)),int(PY(1.0,.05+i*.225+.13));e.r(x-3,y,x+3,y+2,'9a7a40')
    return e
def facho(dx):
    Dn=np.zeros((H,W),np.float32);n=64;VX=((200+dx,229+dx),(234+dx,262+dx))
    for a,b in VX:
        for c,d in VY:
            for i in range(n):
                s_=(i+.5)/n;P=[]
                for x,y in((a,c),(b,c),(b,d),(a,d)):q=Y_A+(103-y)/66.*(Y_B-Y_A);X=x+(q-171)*K_L+4;P.append([x+(X-x)*s_,y+(q-y)*s_])
                im=np.zeros((H,W),np.uint8);cv2.fillPoly(im,[np.round(np.array(P)*8).astype(np.int32)],1,shift=3);Dn+=im*(1.25-.75*s_)/n*2.2
    q=(yy-Y_A)/(Y_B-Y_A);wy=103-q*66;wx=xx-(yy-171)*K_L-4;m=np.zeros((H,W),bool)
    for a,b in VX:
        for c,d in VY:m|=(wx>=a)&(wx<=b)&(wy>=c)&(wy<=d)
    return Dn,m
CFG=dict(   # quanto de ceu e de lampada, clarao do ambiente, tapete, centro da luz
 corredor=dict(ceu=.45,lamp=.06,amb=2.0,cx=60),quarto=dict(ceu=.70,lamp=.05,amb=2.0,cx=400),cozinha=dict(ceu=.70,lamp=.04,amb=2.0,cx=250),porao=dict(ceu=.55,lamp=.16,amb=2.0,cx=350),escritorio=dict(ceu=.70,lamp=.09,amb=2.0,cx=330))
FRIA=dict(porao=120);NIVEL=None
LAMPADA=dict(quarto=(295,118,295,190),escritorio=(403,112,403,190),porao=(355,67,355,215))
def cor_lampada(Q,luz,lan,eh,mx):
    m=np.zeros((H,W))
    if luz and Q in LAMPADA:
        x,y,u,v_=LAMPADA[Q];m=LP.lampada(eh,pont,x,y,u,v_,1.5 if Q=='porao' else 1.,('mesa','movel'))*.9
    return np.maximum(m,.20) if lan else m
def monta(Q,luz=0,lan=0):
    Z=np.load(f'r15/c_{Q}.npz');D,N,AL=Z['D'].copy(),Z['nomes'].copy(),Z['AL'];eh=lambda *n:np.isin(N,n);CF=CFG[Q];dx=int(round((JX[Q]-1.95)*57.3)) if Q in JX else None;por=Q=='porao'
    def limpa(k):
        g_=np.unique(N,return_inverse=True)[1].reshape(H,W);k_=np.where(eh('chao','parede','lado','tapete'),g_+5000,D);return sum(np.exp(liso(np.log(cv2.medianBlur(Z[f'{k}_{q}'],5)+1e-5),k_,s_)) for q,s_ in(('D',1.1),('I',3.5)))
    a_=limpa('ceu')*CF['ceu'];b_=limpa('lamp')*CF['lamp']*luz;e=coisas(Q,luz);P=np.zeros((H,W));K=np.zeros((H,W),bool);JU=K.copy()
    ps=eh('parede')
    if por:   # bloco de concreto: um tom por bloco, junta rebaixada
        for k in np.unique(D[ps]):m=D==k;pass
        ju=ps&((V(D,-1,0)!=D)|(V(D,0,-1)!=D));JU|=ju;P[ps&V(ju,1,0)&~ju]+=.45;CE=[]
    else:
        base=[]
        for k in np.unique(D[ps]):
            a=np.where((D==k).any(1))[0];base.append((a[0],a[-1]))
        bs=sorted({b for a,b in base if b-a>8});CE=[];[CE.append(b) for b in bs if not CE or b-CE[-1]>6];ant=-1
        for j,b in enumerate(CE+([171] if CE[-1]<165 else [])):
            fx=ps&(yy>ant)&(yy<=b);h=b-ant;u=(yy-ant-1);P[fx]+=np.where(u==0,-.2,.85-2.0*np.clip(u/max(1,h-1),0,1)**1.25)[fx];K|=fx&(yy==b)&(b<165);r=ruido(j+hash(Q[0])%1+3);r.uniform()
            for _ in range(8):x=int(r.integers(82,600));y=ant+2+int(r.integers(2,max(3,h-4)));n=int(r.integers(18,60));P[y:y+1,x:x+n]-=.55*ps[y:y+1,x:x+n]
            if r.random()<.75:x=int(r.integers(95,600));y=ant+int(h*.45);P[y-1:y+3,x:x+7]-=.5*ps[y-1:y+3,x:x+7];P[y:y+2,x+2:x+5]-=1.*ps[y:y+2,x+2:x+5]
            ant=b
        rod=ps&(yy>158);P[rod]=np.where(yy[rod]==159,.9,-.1);K&=~rod;K|=ps&(yy==158)
    for n_ in('chao','lado'):
        M=eh(n_)
        for k in np.unique(D[M]):
            m=D==k;r=ruido(k);r.uniform();ys,xs=np.where(m)
            if len(ys)<60:continue
            y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
            for _ in range(max(1,len(ys)//420)*(0 if por else 1)):
                if n_=='chao':y=int(r.integers(y0+2,max(y0+3,y1-1)));x=int(r.integers(x0,max(x0+1,x1-14)));n=int(r.integers(12,44));P[y,x:x+n]-=.5*m[y,x:x+n]
                else:x=int(r.integers(x0,x1+1));y=int(r.integers(y0,max(y0+1,y1-20)));n=int(r.integers(15,50));P[y:y+n,x]-=.5*m[y:y+n,x]
        em=M&(((V(D,-1,0)!=D)&(V(N,-1,0)==n_)) if n_=='chao' else ((V(D,0,-1)!=D)&(V(N,0,-1)==n_)));JU|=em
        if n_=='chao':
            em2=M&((V(D,0,-1)!=D)&(V(N,0,-1)==n_));JU|=em2;K|=em&(V(em2,-1,-1)|V(em2,-1,0)|V(em2,-1,1)|V(em2,0,0)|V(em2,0,1));P[M&V(em,1,0)]+=.35
    P[eh('chao')&(yy>300)]-=.35;P[ps&(yy<18)]-=.55;P[ps&(yy<8)]-=.4;cx=CF['cx']
    dura=('estante','movel','alto','mesa','cama','roupeiro','folha','caixilho','porta','cabide','alcapao','caixa','tampo','fogao','gelad','arquivo','caixaluz','mural','escada','caldeira','colcha','lencol','pia')
    MV_=eh(*dura);c=MV_&(V(D,1,0)!=D);d=MV_&(V(D,-1,0)!=D);P[c]+=.9;P[d&~c]-=.9;de=MV_&np.where(xx<cx,V(D,0,-1)!=D,V(D,0,1)!=D);es=MV_&np.where(xx<cx,V(D,0,1)!=D,V(D,0,-1)!=D);P[de&~d]+=.45;P[es&~c]-=.6;K|=d&(V(N,-1,0)==N)&(V(D,0,1)==D)&(V(D,0,-1)==D)&eh('estante','movel','mesa','alto','roupeiro','arquivo','gelad')
    for k in np.unique(D[eh('estante','movel','mesa','alto','roupeiro','folha','cama','porta','caixilho','alcapao')]):
        m=D==k;ys,xs=np.where(m);r=ruido(k)
        if len(ys)<150:continue
        dt=xs.max()-xs.min()>=ys.max()-ys.min()
        for _ in range(len(ys)//160):y=int(r.integers(ys.min()+1,ys.max()));x=int(r.integers(xs.min(),xs.max()));n=int(r.integers(6,18));s=(slice(y,y+1),slice(x,x+n)) if dt else (slice(y,y+n),slice(x,x+1));P[s]-=.6*m[s]
    if eh('colcha').any():   # dobra do pano: barriga de cima clara, caimento em gomos
        M=eh('colcha');P[M]+=.35*np.sin(xx[M]*.21+yy[M]*.35)*(yy[M]>PY(1.0,.58));P[M]-=.6*(yy[M]>PY(1.02,.45))
    M=eh('cortina')
    for k in np.unique(D[M]):
        m=D==k;xs=np.where(m)[1]
        if xs.max()-xs.min()>16:continue
        x0,x1=xs.min(),xs.max()+1;u=(xx-x0)/(x1-x0);u=np.where(xx<231+dx,u,1-u);P[m]+=np.select([u<.25,u<.55,u<.8],[-.7,.1,.75],-.3)[m];P[m&(yy>132)]-=.4;P[m&(yy<30)]-=.7
    M=eh('livros')
    for k in np.unique(D[M]):
        m=D==k;ys,xs=np.where(m);x0,x1=xs.min(),xs.max();y0,y1=ys.min(),ys.max();P[m]+=ruido(k).uniform(-.2,.3);P[m&(xx==x1)]-=1.;P[m&(xx==x0)]+=.3;P[m&(yy<=y0+2)]-=.9;P[m&(yy>=y1)]-=.8
        if x1-x0>=3 and y1-y0>12:
            for q in(y0+5,y1-4):P[m&(yy==q)&(xx<x1)]+=1.3
    # sombra de contato: no chao embaixo de cada movel, e na parede do lado longe da luz
    ch=eh('chao','tapete');mv=eh('estante','movel','mesa','cama','roupeiro','caixa','fogao','gelad','arquivo','caldeira','escada')
    for i in range(1,7):P[ch&V(mv,i,0)]-=.24
    for i in range(1,4):P[ch&V(mv,i,(2 if cx<350 else -2)*i)]-=.15
    dn=(~eh('parede','chao','lado','','fora','tapete','janela'))|e.M;s=np.zeros((H,W),bool)
    for i in range(1,6):s|=np.where(xx<cx,V(dn,i,-min(i,4)),V(dn,i,min(i,5)))
    P[s&ps&~dn]-=.95;P[eh('chao')&(yy<175)]-=.9;P[eh('chao')&(yy>=175)&(yy<179)]-=.4;tp=eh('tapete');P[eh('chao')&(V(tp,2,0)|V(tp,1,0))]-=1.1;P[ps&((xx<92)|(xx>612))]-=.7
    if lan:a_=np.full((H,W),.066);b_=np.full((H,W),.030)
    a_=a_*(1-.40*np.clip((yy-270)/48.,0,1));TB=eh('chao','parede')
    kk=np.where(eh('chao'),D*300+(xx+(D*17)%7)//7,(D if por else np.digitize(yy,CE,right=True))*300+(xx+(np.digitize(yy,CE or [0],right=True)*13)%11)//11+900000);_,iv=np.unique(np.where(TB,kk,-1),return_inverse=True);iv=iv.ravel();c_=np.bincount(iv)
    pl=lambda A:np.where(TB,np.where(np.abs(np.log2(((np.bincount(iv,A.ravel())/c_)[iv].reshape(H,W)+1e-5)/(A+1e-5)))<.5,(np.bincount(iv,A.ravel())/c_)[iv].reshape(H,W),A),A)
    a_,b_=[np.where(eh('chao'),macio(q_,eh('chao'),5.),np.where(eh('parede'),macio(q_,eh('parede'),5.),np.where(eh('lado'),macio(q_,eh('lado'),5.),q_))) for q_ in(a_,b_)];fl=ch;FA=None;a_=a_ if lan else LP.claridade(a_,eh('chao'),D,FRIA.get(Q,cx) if dx is None else 231+dx,NIVEL);a_=a_ if lan else LP.tapete(a_,eh('tapete'),cx if dx is None else 231+dx)
    if dx is not None:
        FA,QL=facho(dx)
        if not lan:a_=np.where(QL&fl,np.where(tp,.30,.34)*(1.12-.35*(yy-Y_A)/(Y_B-Y_A)),a_)
    EXP=np.log2((a_+b_+.0055*CF['amb'])/.030);T=1.45+.62*EXP-.45*tp+.95*eh('livros')+.6*eh('estante','arquivo','roupeiro','folha')+.35*eh('movel','mesa','cama')-.25*eh('gelad','fogao','lencol');T=np.where(T>2.6,2.6+(T-2.6)*.55,T)-(0 if lan else 1.15)*breu_v(Q)*np.where(luz,.45,1.);gf=np.clip(b_/(a_+b_+.004),0,1)*np.clip((T-.7)/.8,0,1);lz=np.clip((T-.4)/2.2,0,1);P=np.where(P>0,P*(.25+.5*lz),P*(.50+.30*lz))
    t=np.clip(np.round((T+P)*2).astype(int),0,8);fino=eh('livros','caixilho','cabide','varao','ferro','escada','movel','alto');t=np.where(fino,t,modo(t,1));gr=eh('chao','parede','lado','movel','mesa','roupeiro','estante','arquivo','gelad','fogao','caldeira','caixa','tampo','cama','colcha','folha','porta');t=np.where(gr,np.clip(pont(T+P)*2,0,8),t);t[JU]=np.clip(t[JU]-2,0,8);t[K]=0
    mx=np.round(np.clip(gf*1.5-.25,0,1)*4)/4;mx=np.where(eh('chao','parede','lado','tapete'),pont(np.clip(gf*1.5-.25,0,1)*3)/3,mx);mx=cor_lampada(Q,luz,lan,eh,mx);C=np.zeros((H,W,3));mt=dict(MAT)
    if por:mt.update(parede='bloco',chao='cimento',lado='bloco')
    for n_,r in mt.items():
        M=eh(n_)
        if M.any():a,b=cinza(meio(morta(R[r][0],.42))),meio(morta(R[r][1],.88));C[M]=a[t[M]]*(1-mx[M])[:,None]+b[t[M]]*mx[M][:,None]
    for n_ in('fora',''):C[eh(n_)]=hx('07080b')[0]
    srgb=lambda x:255*np.where(x<=.0031308,12.92*x,1.055*np.clip(x,1e-9,None)**(1/2.4)-.055)
    for k in np.unique(D[eh('livros')]):m=D==k;a,b=auto(srgb(np.median(AL[m],0))*.85);a=cinza(meio(morta(a,.42)),.3);b=meio(morta(b,.6));C[m]=a[t[m]]*(1-mx[m])[:,None]+b[t[m]]*mx[m][:,None]
    if tp.any():   # tapete: barra, losangos e fios, na perspectiva do chao
        ys,xs=np.where(tp);y0,y1=ys.min(),ys.max();v=(yy-y0)/(y1-y0);X=4.7+((xx+.5)/1.5-235)/42/(1+.043*(((yy/1.5-113)/23)-2.1));x0,x1=X[tp].min(),X[tp].max();u=X-x0;w_=x1-x0;bo=np.minimum(np.minimum(u,w_-u)/.9,np.minimum(v,1-v)*.55)
        p_=(u-w_/2)%1.05-.525;lo=np.abs(p_)/.40+np.abs(v-.5)/.30;ix=np.select([bo<.03,bo<.06,(bo<.115)&(np.abs((u*7)%1-.5)<.25)&(np.abs(bo-.088)<.02),bo<.115,bo<.135,lo<.28,lo<.45,lo<.62,(lo<.95)&(lo>.80)],[4,3,3,2,3,3,2,1,3],0)
        FI=[hx(c)[0] for c in((('5c2a26','3c2022','2c3a44','8c7d60','201617'),('26403c','1c2c2a','5a3028','8c8468','141c1a'),('54422c','3a2c1e','2c3a44','8f8468','1c1610'))[('corredor','quarto','escritorio').index(Q)])]
        for j,b in enumerate(FI):
            m=tp&(ix==j);A_,B_=auto(b);B_=np.minimum(np.array(A_)*[1.1,.98,.86],b*1.22+6);a=cinza(meio(morta(A_,.50)),.28);bq=meio(morta(B_,.85));tt=np.clip(np.round((T+P+.35)*2).astype(int),0,8);tt=np.clip(pont(T+P+.35)*2,0,8);C[m]=a[tt[m]]*(1-mx[m])[:,None]+bq[tt[m]]*mx[m][:,None]
    lu=np.clip(.16+.30*np.clip(T,0,3),0,1.);lu=np.round(lu*7)/7;br=e.M&luz&(e.C.max(2)>225);lu=np.where(br,1.1,lu);C[e.M]=(morta(e.C,.62)*lu[...,None]*(np.array([.92,1.,1.02])+mx[...,None]*np.array([.18,-.03,-.2])))[e.M]
    if br.any():ys,xs=np.where(br);ha=np.hypot(xx-xs.mean(),(yy-ys.mean())/1.1);C=np.where(((ha<30)&~e.M)[...,None],C+np.where(ha<17,1.,.5)[...,None]*np.array([26,15,4.]),C)
    vd=eh('janela')&~e.M
    if vd.any():   # abetos na neblina, vidro embacado
        ceu=hx('8b9496')[0];C[vd]=ceu;C[vd&(yy<58)]=hx('838c8f')[0];C[vd&(yy<46)]=hx('7a8386')[0];r=ruido(JX[Q]*100)
        for col,L_ in(('7b8689',((205,50,9),(217,44,10),(240,47,10),(256,52,9))),('626e71',((211,60,9),(228,54,10),(250,58,10))),('434e51',((201,42,13),(262,38,14),(222,74,9)))):
            for x,tp_,w_ in L_:C[abeto(int(x+dx+r.integers(-7,8)),int(tp_+r.integers(-5,9)),104,w_,x+dx)&vd]=hx(col)[0]
            C[vd&(yy>90)]=C[vd&(yy>90)]*.75+ceu*.25
        for a,b in((200+dx,229+dx),(234+dx,262+dx)):
            for c,d in VY:m=vd&(xx>=a)&(xx<=b)&(yy>=c)&(yy<=d);f_=np.minimum((d-yy)/((d-c)*.55),np.minimum(xx-a,b-xx)/7.);f_=np.clip(1-f_+.12*np.sin(xx*.9+a),0,1);k=np.round(f_*3)/3*.42*m;C=C*(1-k[...,None])+hx('a3acae')[0]*k[...,None]
    return C.round().clip(0,255).astype(np.uint8),FA,vd,eh
def degrau(v,mb=5):v=np.round(np.clip(v,0,1)**.9*8)/8;return cv2.medianBlur((v*240).astype(np.uint8),mb)/240.
def breu_v(Q):   # canto escuro: agora e tom do proprio cenario, sem camada por cima
    c={'corredor':np.minimum((xx-120)/190.,(700-xx)/90.),'quarto':(330-xx)/190.,'cozinha':(xx-400)/190.,'porao':(xx-150)/150.,'escritorio':(xx-360)/210.}[Q];return np.maximum(np.clip(c,0,1)*.42,np.clip((yy-280)/50.,0,1)*.6)
def breu(Q):
    lin=np.where(yy<171,yy//19*7,(yy-171)//13*11);jg=((lin*37)%17-8)*1.6;X=xx+jg;c={'corredor':np.minimum((X-120)/190.,(700-X)/90.),'quarto':(330-X)/190.,'cozinha':(X-400)/190.,'porao':(X-150)/150.,'escritorio':(X-360)/210.}[Q]
    v=np.clip(c,0,1)*.88;v=np.maximum(v,np.clip((yy+((xx//23*13)%7)-286)/60.,0,1)*.6);jw=PX(JX[Q])+37 if Q in JX else 110;v=np.maximum(v,np.clip((70-yy+((xx//31*11)%9))/90.,0,1)*.55*np.clip((np.hypot((X-jw)/110.,(yy//9*9-60)/80.)-.75)/.9,0,1));A=np.zeros((H,W,4),np.uint8);A[...,:3]=(4,5,7);A[...,3]=(degrau(v)*.90*255).astype(np.uint8);return A
def faz(Q):
    S,FA,vd,eh=monta(Q);L_=monta(Q,0,1)[0];k_=S.sum(2)>L_.sum(2);L_[k_]=S[k_];O=dict(s=S,l=L_,b=breu(Q))
    if Q in('porao','escritorio','corredor','quarto','cozinha'):O['a']=monta(Q,1)[0]
    A=np.zeros((H,W,4),np.uint8);A[...,:3]=(168,184,190)
    if FA is not None:z=np.clip(FA/np.percentile(FA[FA>0],92),0,1)*np.clip(1.15-(yy-60)/300.,.4,1)
    elif Q=='porao':x=PX(1.35,.6);w_=22+yy*.10;z=np.clip(1.15-np.abs(xx-x-yy*.05)/w_,0,1)*np.clip(1.1-yy/230.,0,1)*.8
    else:z=np.clip(1-np.abs(yy-205-(xx-30)*.10)/(52+(xx-30)*.12),0,1)*np.clip(1-(xx-24)/230.,0,1)*.75*(xx>24)
    A[...,3]=(cv2.medianBlur((np.round(cv2.GaussianBlur(np.clip(z,0,1).astype(np.float32),(0,0),1.6)*6)*40).astype(np.uint8),7)/240.*112).astype(np.uint8);A[vd,3]=0;O['f']=A
    for k,v in O.items():Image.fromarray(v).save(f'r15/d_{Q}_{k}.png')
    return Q
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    L=sys.argv[1:] or list(CFG)
    with ProcessPoolExecutor(4) as ex:print(list(ex.map(faz,L)))
    T=Image.new('RGB',(1410,318*len(L)))
    for i,Q in enumerate(L):
        pass
    pass
