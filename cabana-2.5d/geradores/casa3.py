"""casa em corte: 3 andares, 42 px por metro, fundo puxado 9 px para o lado e 23 px para baixo por metro"""
from base import *
import sys
AND=sys.argv[1];SPP=int(sys.argv[2]) if len(sys.argv)>2 else 32
limpa();G={};grupo='fundo'
import base
_p=base.põe
def põe(*a,**k):
    o=_p(*a,**k);o['g']=grupo;return o
base.põe=põe
H=2.75;DP=4.2
esc=cor('esc',(.055,.050,.055),var=.12);pre=cor('pre',(.008,.008,.012));clara=cor('clara',(.33,.24,.165),var=.12);couro=cor('couro',(.17,.085,.055),var=.1);met=cor('met',(.17,.21,.225),var=.1);verde=cor('verde',(.10,.17,.145),var=.06);pap=cor('pap',(.68,.62,.47),var=.08);pap2=cor('pap2',(.44,.43,.37),var=.1);ver=cor('ver',(.42,.04,.04));tec=cor('tec',(.22,.055,.05),var=.05);tecb=cor('tecb',(.40,.31,.21));azul=cor('azul',(.10,.17,.23),var=.06);branco=cor('branco',(.52,.55,.52),var=.05);cinza=cor('cinza',(.10,.11,.12));dour=cor('dour',(.55,.36,.12));papelao=cor('papelao',(.36,.25,.15),var=.08);casaco=cor('casaco',(.15,.12,.085));vid=cor('vid',(.50,.68,.62),1.0);quente=cor('quente',(1,.62,.25),4)
osso=cor('osso',(.6,.57,.5));mus=cor('mus',(.09,.13,.10),var=.1)
def B(x,d,z,w,dp,h,m,rot=(0,0,0),t=0,pai=None):return cx((x,-d,z+h/2),(w,dp,h),m,rot,t,pai)
def C(x,d,z,r,h,m,r2=None,rot=(0,0,0)):return cil((x,-d,z+h/2),r,h,m,rot,r2)
def tabuas(a,b,m,vaos,h=.24,z0=0,z1=H):
    z=z0
    while z<z1-.02:
        hh=min(h,z1-z);cs=[a]+sorted(rd.uniform(a+.7,b-.7) for _ in range(int((b-a)/2.6)))+[b]
        for p,q in zip(cs,cs[1:]):
            seg=[(p,q)]
            for va,vb,zl,zh in vaos:
                if zl<z+hh/2<zh:seg=[k for s,e in seg for k in((s,min(e,va)),(max(s,vb),e)) if k[1]-k[0]>.05]
            for s,e in seg:B((s+e)/2,-.03,z,e-s-.024,.05,hh-.024,m)
        z+=hh
def papel(a,b,m,m2,vaos,rod):
    """papel de parede em faixas largas e lambri embaixo"""
    x=a;i=0
    while x<b-.02:
        w=min(.42,b-x);zs=[(.95,H)]
        for va,vb,zl,zh in vaos:
            if va<x+w/2<vb:zs=[k for s,e in zs for k in((s,min(e,zl)),(max(s,zh),e)) if k[1]-k[0]>.05]
        for s,e in zs:B(x+w/2,-.03,s,w,.05,e-s,m if i%2 else m2)
        x+=w;i+=1
    x=a
    while x<b-.02:w=min(.24,b-x);B(x+w/2,-.02,0,w-.02,.06,.92,rod);x+=w
    B((a+b)/2,.02,.90,b-a,.07,.07,esc)
def pedras(a,b,m,z0=0,z1=H,d=-.02,p=.06,alt=(.24,.36)):
    z=z0
    while z<z1-.03:
        h=min(rd.uniform(*alt),z1-z);h=z1-z if z1-z-h<.12 else h;x=a
        while x<b-.03:
            w=rd.uniform(.34,.72);w=b-x if b-x-w<.2 else w;B(x+w/2,d+rd.uniform(-.015,.015),z,w-.028,p,h-.028,m,t=.015);x+=w
        z+=h
def piso(a,b,m,w=.25,quad=0,fur=None):
    if quad:
        x=a;i=0
        while x<b-.01:
            for j in range(9):B(x+.25,(j+.5)*DP/9,-.05,.49,DP/9-.012,.05,m if(i+j)%2 else quad)
            x+=.5;i+=1
        return
    d=0
    while d<DP-.01: # tábuas correndo de lado, estreitando nada: linha horizontal como o mato da estrada
        ww=min(w,DP-d);cs=[a]+sorted(rd.uniform(a+.5,b-.5) for _ in range(int((b-a)/1.7)))+[b]
        for p,q in zip(cs,cs[1:]):
            sg=[(p,q)]
            if fur and d+ww/2<fur[2]:sg=[k for k in((p,min(q,fur[0])),(max(p,fur[1]),q)) if k[1]-k[0]>.04]
            for p_,q_ in sg:B((p_+q_)/2,d+ww/2,-.05,q_-p_-.024,ww-.02,.05,m)
        d+=ww
def janela(a,b,c,d,cortina=None,tab=(),v=None):
    m=(a+b)/2;B(m,-.09,c,b-a,.02,d-c,v or vid);PN=cor('pin',(.27,.40,.37),.75);PN2=cor('pin2',(.12,.19,.19),.6)
    for k,(u,hh,ww,mm) in enumerate(((.12,.55,.34,PN),(.42,.7,.4,PN),(.72,.5,.36,PN),(.95,.75,.4,PN2),(.25,.42,.4,PN2))):
        X=a+u*(b-a);q=[(max(a,min(b,X+ww*e*f/2)),c+(d-c)*hh*g) for e,f,g in((-1,1,0),(-1,.55,.4),(-1,.7,.4),(-1,.2,.8),(0,0,1),(1,.2,.8),(1,.7,.4),(1,.55,.4),(1,1,0))]
        pol(q,mm,.01,y=.07-k*.006)
    for x in(a-.06,b+.06):B(x,.04,c-.05,.12,.12,d-c+.1,esc)
    B(m,.04,d,b-a+.3,.12,.12,esc);B(m,.09,c-.12,b-a+.4,.2,.1,esc);B(m,0,c,.055,.05,d-c,esc);B(m,0,(c+d)/2+.02,b-a,.05,.05,esc)
    for z,g in tab:B(m,.12,z,b-a+.45,.035,.17,clara,(0,g,0))
    if cortina:
        C(m,.16,d+.14-(b-a+.7)/2,.024,b-a+.7,met,rot=(0,90,0)).location.z=d+.16
        for s in(-1,1):
            for i in range(3):x=m+s*((b-a)/2+.2-i*.12);B(x,.15+.03*(i%2),c-.3,.115,.04,d-c+.42,cortina,t=.012)
def moldura(x,d,z,w,h,m,g=0):B(x,.03,z,w,.04,h,dour if w<.6 else esc,(0,g,0));B(x,.055,z+.045,w-.09,.02,h-.09,m,(0,g,0))
def divisoria(x,m,porta=(1.45,2.65),nome=None,alt=H,cor2=None):
    global grupo;ant=grupo;grupo=nome or grupo
    pa,pb=porta;w=.24
    d=0
    while d<DP-.01:
        ww=min(w,DP-d);c=d+ww/2;z0=2.1 if pa<c<pb else 0
        B(x,c,z0,.09,ww-.02,alt-z0,m);d+=ww
    for q in(pa,pb):B(x,q,0,.16,.12,2.14,clara)
    B(x,(pa+pb)/2,2.08,.16,pb-pa+.24,.13,clara)
    B(x,DP-.05,0,.17,.14,alt,esc);B(x,DP/2,alt-.1,.13,DP,.1,esc)
    for a,b in((0,pa),(pb,DP)):B(x+.03,(a+b)/2,0,.09,b-a,.13,esc)
    grupo=ant
def luzfria(x,z,w,h,e,d=.0):area((x,-.12-d,z),(x-.9,-3.0,0),w,h,e,(.70,.90,.86))
def viga(a,b):
    x=a+.6
    while x<b:B(x,.10,H-.16,.16,.26,.15,esc);x+=1.15
def quadrinho(*a):moldura(*a)
def arandela(x,z=1.75):B(x,.04,z-.1,.1,.05,.24,met);C(x,.17,z,.10,.15,tecb,r2=.07);bol((x,-.17,z+.02),.055,quente);ponto((x,-.42,z-.02),16,(1,.66,.34),.06)
def cama(x,d):
    B(x,d,.22,2.0,.95,.14,esc);B(x,d,.36,1.94,.92,.18,branco);B(x+.3,d+.02,.42,1.35,.98,.17,azul,t=.02);B(x+.3,d+.46,.2,1.33,.05,.3,azul,t=.03);B(x-.72,d,.54,.42,.62,.13,osso,(0,-7,0))
    for s,h in((-1,1.15),(1,.75)):
        for e in(-.44,.44):B(x+s*1.02,d+e,0,.08,.08,h,clara)
        for z in(.42,h-.2):B(x+s*1.02,d,z,.05,.86,.14,clara)
def comoda(x,d,w,h,n,m=couro,p=.5):
    B(x,d,.06,w,p,h-.06,m);B(x,d+.02,h,w+.1,p+.08,.05,clara)
    for k in range(n):hh=(h-.18)/n;B(x,d+p/2+.012,.1+k*hh,w-.12,.02,hh-.05,clara);[B(x+s*w*.22,d+p/2+.03,.1+k*hh+hh/2-.03,.09,.025,.035,dour) for s in((-1,1) if w>.7 else(0,))]
def abajur(x,d,z,m=verde,on=1):
    C(x,d,z,.09,.04,met);C(x,d,z,.018,.34,met);C(x,d,z+.28,.17,.17,m,r2=.085)
    if on:bol((x,-d,z+.27),.06,quente);ponto((x,-d-.05,z+.2),on,(1,.62,.30),.05)
def cadeira(x,d,g=0):
    E=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(E);E.location=(x,-d,0);E.rotation_euler[2]=math.radians(g)
    cx((0,0,.46),(.46,.44,.06),couro,pai=E)
    for a in(-.19,.19):cx((a,-.18,.22),(.055,.055,.45),clara,pai=E);cx((a,.18,.5),(.055,.055,1.0),clara,pai=E)
    for z in(.68,.88):cx((0,.18,z),(.4,.04,.12),couro,pai=E)
def prateleira(x,z,w,it,d=.16):
    B(x,d,z,w,.3,.05,clara)
    for s in(-1,1):B(x+s*(w/2-.1),d-.02,z-.2,.05,.22,.2,esc)
    q=x-w/2+.12
    while q<x+w/2-.1:
        k=rd.choice(it);w_=.1
        if k=='livro':w_=rd.uniform(.05,.09);B(q+w_/2,d,z+.05,w_-.008,.2,rd.uniform(.2,.3),rd.choice((tec,verde,azul,couro,tecb)))
        elif k=='vidro':w_=.13;h=rd.uniform(.14,.24);C(q+.055,d,z+.05,.05,h,rd.choice((met,verde,branco)));C(q+.055,d,z+.05+h,.035,.035,dour)
        elif k=='lata':w_=.16;C(q+.07,d,z+.05,.065,.17,rd.choice((tec,met,tecb)))
        elif k=='prato':w_=.17;C(q+.08,d,z+.05,.075,.05,branco)
        else:w_=.12
        q+=w_+.01
def estante(x,d,w,h,n,it=('livro','livro','livro','x'),caixa=esc):
    B(x,d+.02,0,w,.04,h,pre)
    for q in(-1,1):B(x+q*w/2,d+.2,0,.06,.4,h,couro)
    B(x,d+.2,h-.05,w+.08,.42,.06,couro);B(x,d+.2,0,w,.4,.1,couro)
    for k in range(n):z=.1+k*(h-.15)/n;B(x,d+.2,z-.03,w,.4,.045,clara);prateleira(x,z-.035,w-.02,it,d+.24) if k<n else 0
def lance(x,z0,m=None):
    m=m or CH1
    # 3,05 m de subida em 3,3 m: degrau de 19 cm por 21 cm, corrimão a 88 cm
    n=16;R=3.05/n;T=3.3/n
    for i in range(n):B(x+i*T+T/2,.62,z0+(i+1)*R-.05,T+.04,.86,.05,clara);B(x+i*T+.02,.62,z0+i*R,.035,.84,R-.04,m)
    a=math.degrees(math.atan2(3.05,3.3));L=math.hypot(3.05,3.3)
    for d in(.20,1.06):cx((x+1.65,-d,z0+1.525-.07),(L,.06,.27),couro,(0,-a,0))
TAB=cor('TAB',(.19,.155,.14),var=.20);TAB2=cor('TAB2',(.135,.115,.12),var=.22);PAR1=cor('PAR1',(.20,.255,.225));PAR2=cor('PAR2',(.175,.225,.205));LAM=cor('LAM',(.15,.145,.145),var=.14);COZ=cor('COZ',(.31,.33,.29),var=.10);CH1=cor('CH1',(.235,.165,.12),var=.20);CH2=cor('CH2',(.20,.15,.125),var=.20);PD=cor('PD',(.165,.19,.21),var=.30);CIM=cor('CIM',(.17,.18,.19),var=.12);LA=cor('LA',(.36,.36,.31));LB=cor('LB',(.15,.19,.19));TER=cor('TER',(.05,.045,.05))
mundo((.42,.52,.58),.30)
area((9.5,-11,7),(9.5,-1,0.8),19,3,900 if AND!='baixo' else 420,(.62,.74,.86))
XI=7 if AND=='baixo' else 0
if AND in('cima','terreo','baixo'):B((19+XI)/2,DP+.03,-.30,19.2-XI,.06,.30,esc)
for x in np.arange(XI+.4,19,.62) if AND in('cima','terreo','baixo') else []:B(x,DP+.07,-.24,.2,.06,.2,TAB2)
B(19.07,DP/2,-.05,.14,DP,.16,esc) if AND in('cima','terreo','baixo') else 0;B(19.07,.03,0,.14,.1,H,esc) if AND!='teto' else 0
if AND=='terreo':
    # sala 0-7
    J=[(1.7,2.9,1.05,2.15)];tabuas(0,7,TAB,J);B(3.5,.02,0,7,.07,.16,esc);piso(0,7,CH1);janela(*J[0],cortina=cor('cs',(.36,.37,.31),var=.08));luzfria(2.3,1.6,1.1,1.0,130);viga(0,7)
    B(.0,DP/2,0,.09,DP,.01,esc);divisoria(0,TAB,(9,9));area((4.4,-4.5,1.6),(4.2,-2.4,0),.95,1.9,85,(.80,.94,.86));B(4.4,3.9,0,1.05,.5,.02,papelao);B(4.4,3.9,.012,.9,.38,.012,couro)
    LX=4.75;B(LX,.28,0,1.9,.5,1.35,cinza);B(LX,.2,1.35,1.2,.34,1.4,cinza)
    pedras(LX-.98,LX-.5,PD,0,1.32,.3,.6,(.18,.27));pedras(LX+.5,LX+.98,PD,0,1.32,.3,.6,(.18,.27));pedras(LX-.52,LX+.52,PD,.98,1.32,.3,.6,(.16,.2));pedras(LX-.62,LX+.62,PD,1.47,H,.2,.42,(.18,.27));B(LX,.36,1.34,2.25,.74,.13,clara);B(LX,.61,0,1.0,.02,.98,pre);B(LX,.86,0,2.1,.5,.08,PD)
    for i,g in enumerate((7,-10,18)):C(LX-.1+i*.13,.74,-.12+.05*(i==2),.06,.6,couro,rot=(0,90,g)).location.z=.15+.07*(i==2)
    for x,h,m in((-.85,.24,verde),(-.68,.17,tec),(.6,.28,met),(.82,.16,dour)):C(LX+x,.4,1.47,.055,h,m,r2=.045)
    quadrinho(LX-.05,0,1.72,.56,.44,azul,-4)
    # cabideiro, estante, relógio de parede
    C(.75,.55,0,.03,1.85,clara);C(.75,.55,0,.24,.05,clara);B(.75,.55,1.7,.5,.05,.05,clara)
    pol([(.42,.62),(1.08,.58),(1.04,1.5),(.9,1.68),(.6,1.68),(.46,1.5)],casaco,.16,y=-.78);B(.75,.80,.62,.03,.02,.95,esc);C(.75,.6,1.84,.21,.03,casaco);C(.75,.6,1.87,.125,.14,casaco,r2=.1)
    estante(6.4,0,.82,1.95,4)
    # tapete
    B(3.6,2.5,0,3.3,1.7,.012,tec);B(3.6,2.5,.008,3.05,1.45,.012,tecb);B(3.6,2.5,.016,2.85,1.25,.012,tec)
    for i in range(5):B(2.55+i*.53,2.5,.024,.24,.24,.012,tecb,(0,0,45))
    # hall 7-12
    papel(7,12,PAR1,PAR2,[],LAM);piso(7,12,CH1,fur=(9.15,10.8,1.12));viga(7,8);lance(7.5,0);lance(7.5,-3.05,CIM)
    for a,b,d in((9.15,10.8,1.12),):
        B(9.12,.6,0,.07,1.1,.07,esc);B((a+b)/2,d+.02,0,b-a,.07,.07,esc);B((a+b)/2,-.01,-1.4,b-a,.02,1.4,PD);grupo='grade'
        for x in(9.12,9.95,10.78):B(x,d+.02,0,.07,.07,.95,clara)
        B((a+b)/2,d+.02,.9,b-a+.1,.09,.07,clara);B((a+b)/2,d+.02,.5,b-a,.05,.05,clara)
    grupo='fundo'
    arandela(11.35);moldura(7.6,0,1.7,.4,.5,azul,-3)
    # cozinha 12-19
    J=[(14.2,15.5,1.2,2.1)];papel(12,19,COZ,cor('COZ2',(.275,.30,.27)),J,LAM);piso(12,19,LA,quad=LB);janela(*J[0],tab=((1.55,8),));luzfria(14.85,1.65,1.2,.9,150)
    B(14.7,.36,0,2.6,.64,.86,verde);B(14.7,.38,.86,2.7,.72,.06,clara)
    for i in range(5):B(13.65+i*.52,.69,.1,.47,.02,.62,mus);C(13.8+i*.52,.71,.45,.022,.03,dour,rot=(90,0,0))
    B(14.85,.4,.9,.72,.5,.03,met);C(14.85,.2,.92,.022,.3,met);B(14.85,.3,1.2,.04,.24,.04,met)
    for i in range(4):C(13.75,.42,.93+i*.03,.12,.025,branco)
    C(15.7,.4,.92,.1,.2,tec);B(12.7,.38,0,.8,.68,1.65,branco,t=.01);B(12.7,.73,.75,.76,.02,.86,osso);B(12.7,.73,.05,.76,.02,.66,osso);B(12.42,.76,.95,.04,.04,.35,met)
    B(16.75,.38,0,.95,.68,.9,cinza);B(16.75,.38,.9,1.0,.72,.05,met);B(16.75,.73,.18,.75,.02,.5,pre);B(16.75,.76,.72,.7,.04,.04,met);C(16.55,.4,.95,.14,.17,tec);C(16.95,.3,.95,.09,1.8,cinza)
    prateleira(17.95,1.62,1.35,('vidro','lata','vidro','x'));prateleira(17.95,1.1,1.35,('prato','lata','vidro','x'));B(18.0,.4,0,1.2,.6,.5,papelao);B(17.85,.4,.5,.6,.5,.34,papelao,(0,0,7))
    prateleira(13.1,2.05,1.2,('prato','vidro','lata'));C(14.2,2.0,2.35,.012,.6,esc)
    grupo='mesa';B(16.0,2.35,.70,1.7,.95,.07,clara)
    for a in(-.75,.75):
        for b in(-.38,.38):B(16.0+a,2.35+b,0,.09,.09,.7,couro)
    C(15.6,2.3,.77,.13,.03,branco);C(16.2,2.45,.77,.055,.12,tec);B(16.45,2.2,.77,.3,.24,.015,pap,(0,0,12));cadeira(14.85,2.35,80);grupo='fundo'
    grupo='polt';PX=2.25;d=1.55;B(PX,d,.12,1.1,.9,.3,tec);B(PX,d+.06,.40,.7,.75,.16,tec);B(PX,d-.36,.12,1.06,.24,1.0,tec,(-6,0,0))
    for s in(-1,1):B(PX+s*.5,d+.02,.12,.22,.92,.52,tec);C(PX+s*.5,d+.48,.55,.115,.04,tecb,rot=(90,0,0));B(PX+s*.45,d+.4,0,.08,.08,.14,esc)
    grupo='fundo'
    divisoria(7,TAB,(1.5,2.7),'div1');divisoria(12,LAM,(1.5,2.7),'div2');ponto((9.0,-2.2,2.3),80,(1,.72,.45),.12)
    0
if AND=='cima':
    # escritório 0-7 trancado
    tabuas(0,7,TAB2,[]);B(3.5,.02,0,7,.07,.16,esc);piso(0,7,CH2);viga(0,7);divisoria(0,TAB2,(9,9));MX=3.55
    B(MX,.03,1.05,2.7,.05,1.28,papelao)
    for z in(1.0,2.33):B(MX,.05,z,2.84,.07,.07,esc)
    for s in(-1,1):B(MX+s*1.38,.05,1.0,.08,.07,1.4,esc)
    B(MX-.05,.07,1.42,.92,.015,.66,cor('mapa',(.40,.47,.36)),(0,-2,0))
    for a,b,g in((-.22,.32,14),(.05,.12,-12),(.2,.42,28)):B(MX-.05+a,.085,1.42+b,.26,.01,.09,cor('mapa2',(.22,.33,.30)),(0,g,0))
    PH=[(-1.05,.86,-5),(-1.0,.30,4),(.72,.84,3),(1.1,.5,-6),(.75,.22,5)]
    for a,b,g in PH:B(MX+a,.07,1.05+b,.32,.015,.38,pap,(0,g,0));B(MX+a,.085,1.05+b+.09,.25,.01,.26,cinza,(0,g,0));bol((MX+a,-.1,1.05+b+.24),.065,pap2,(1,.3,1.2));B(MX+a,.098,1.05+b+.09,.17,.01,.09,pap2,(0,g,0))
    for a,b,g in((-.62,.12,-4),(-.6,.95,5),(.32,.1,6),(1.12,.98,3),(1.13,.1,-3)):B(MX+a,.07,1.05+b,.24,.012,.2,pap2,(0,g,0))
    def fio(p,q):
        a=np.array(p);b=np.array(q);v=b-a;B(MX+(a[0]+b[0])/2,.12,1.05+(a[1]+b[1])/2-.015,float(np.hypot(*v)),.015,.03,ver,(0,-math.degrees(math.atan2(v[1],v[0])),0))
    for a,b,g in PH:fio((a,b+.34),(.0,.74))
    B(MX,.62,.70,2.3,.9,.07,clara)
    for s in(-1,1):comoda(MX+s*.85,.6,.5,.66,3,p=.8)
    B(MX-.05,.62,.77,.5,.38,.13,verde);B(MX-.05,.5,.88,.46,.18,.13,verde);B(MX-.05,.45,1.0,.3,.015,.22,pap,(-10,0,0));B(MX-.05,.80,.86,.38,.12,.02,pre)
    for i in range(5):B(MX+.55+.02*i,.7,.77+i*.015,.32,.24,.013,pap if i%2 else pap2,(0,0,8*i-14))
    abajur(MX-.75,.62,.77,verde,60);B(MX+.95,.6,.77,.24,.2,.1,pre);B(MX+.95,.6,.88,.32,.07,.06,pre)
    for x in(5.55,6.1):
        B(x,.36,0,.52,.6,1.32,met)
        for k in range(4):B(x,.675,.06+k*.315,.45,.02,.28,verde);B(x,.7,.2+k*.315,.14,.025,.03,dour)
    B(5.8,.36,1.32,.7,.44,.28,papelao,(0,0,6));estante(1.05,0,1.35,2.15,5)
    B(6.3,1.2,0,.6,.5,.38,papelao,(0,0,-10))
    grupo='cad';cadeira(3.6,1.55,165);grupo='fundo'
    # corredor 7-12
    papel(7,12,PAR1,PAR2,[],LAM);piso(7,12,CH2,fur=(9.15,10.8,1.12));viga(7,12);lance(7.5,-3.05)
    B((9.15+10.8)/2,-.01,-1.4,1.65,.02,1.4,LAM);grupo='grade';B(9.12,.6,0,.07,1.1,.07,esc);B(9.975,1.14,0,1.65,.07,.07,esc)
    for x,d in((9.12,1.14),(9.95,1.14),(10.78,1.14),(9.12,.12)):B(x,d,0,.07,.07,.95,clara)
    B(9.95,1.14,.9,1.75,.09,.07,clara);B(9.95,1.14,.5,1.65,.05,.05,clara);B(9.12,.62,.9,.09,1.05,.07,clara);B(9.12,.62,.5,.05,1.0,.05,clara)
    grupo='fundo';arandela(8.95);comoda(8.2,.3,.95,.8,2,p=.42);C(7.95,.3,.85,.07,.22,azul,r2=.05);moldura(8.25,0,1.32,.7,.9,met);moldura(9.7,0,1.45,.46,.58,cinza,3);moldura(10.7,0,1.5,.42,.42,azul,-3)
    ponto((9.0,-2.2,2.3),76,(1,.72,.45),.12);0
    # quarto 12-19
    J=[(16.1,17.4,1.05,2.15)];papel(12,19,cor('Q1',(.24,.235,.25)),cor('Q2',(.21,.21,.23)),J,LAM);piso(12,19,CH2);viga(12,19);janela(*J[0],cortina=cor('cq',(.33,.20,.17),var=.06));luzfria(16.75,1.6,1.2,1.0,170)
    cama(14.2,.62);moldura(14.2,0,1.5,.62,.46,verde,3);comoda(12.6,.3,.55,.62,2,p=.45);abajur(12.6,.3,.67,tecb,0)
    B(18.25,.34,0,1.2,.6,2.05,couro)
    for s in(-1,1):B(18.25+s*.29,.655,.1,.54,.02,1.85,clara);C(18.25+s*.07,.68,1.0,.03,.03,dour,rot=(90,0,0))
    B(18.3,.36,2.05,.8,.44,.26,papelao);comoda(16.75,.3,1.1,.75,3,p=.45);B(16.5,.3,.8,.24,.05,.28,dour);B(16.5,.33,.83,.18,.02,.21,pap2)
    B(15.3,2.6,0,2.2,1.3,.012,azul);B(15.3,2.6,.008,1.95,1.08,.012,tecb);B(15.3,2.6,.016,1.8,.95,.012,azul)
    divisoria(7,TAB2,(1.5,2.7),'div1');divisoria(12,LAM,(1.5,2.7),'div2')
    grupo='folha'
    for i in range(5):B(7.0,1.62+i*.24,.02,.07,.228,2.05,couro)
    for z in(.35,1.6):B(7.05,2.1,z,.05,1.16,.14,esc)
    B(7.08,2.55,.95,.06,.14,.22,dour);C(7.1,2.55,1.1,.05,.06,dour,rot=(0,90,0));grupo='fundo'
if AND=='baixo':
    pedras(7,19,PD);piso(7,19,CIM,w=.52);viga(7,19);divisoria(7,PD,(9,9));lance(7.5,0,CIM)
    # depósito 7-12
    B(11.45,.35,0,.6,.5,.42,papelao,(0,0,-6));B(11.4,.35,.42,.44,.4,.3,papelao,(0,0,8));arandela(8.95,1.9);C(10.6,.35,0,.22,.62,met);C(10.6,.35,.62,.23,.04,esc);prateleira(11.2,1.55,1.3,('vidro','lata','vidro','x'),.18);prateleira(8.2,1.9,1.1,('vidro','lata','lata','x'),.18)
    ponto((9.0,-2.2,2.3),60,(1,.72,.45),.12);0
    # caldeira 12-19
    cil((17.6,-.62,.95),.52,1.6,cinza);cil((17.6,-.62,1.85),.52,.22,met,r2=.2);cil((17.6,-.62,2.4),.1,.9,met);B(17.6,1.12,.45,.5,.06,.42,met);B(17.6,1.16,.55,.34,.03,.2,cor('brasa',(1,.32,.08),2.5));ponto((17.6,-1.6,.6),34,(1,.42,.16),.1)
    for z in(.3,1.5):cil((17.6,-.62,z),.545,.07,met)
    B(18.6,.35,1.7,.9,.1,.1,met)
    B(13.6,.42,.80,1.9,.7,.08,clara)
    for s in(-1,1):B(13.6+s*.82,.42,0,.12,.6,.8,couro)
    B(13.6,.42,.2,1.7,.55,.06,couro);B(13.6,.03,1.15,1.7,.04,.85,papelao)
    for i,(h,m) in enumerate(((.42,met),(.3,met),(.5,clara),(.36,met),(.45,tec))):B(12.95+i*.32,.08,1.85-h,.06,.04,h,m);B(12.95+i*.32,.08,1.85-h,.16,.05,.1,met)
    B(13.1,.45,.88,.42,.3,.24,tec);B(14.05,.45,.88,.34,.24,.02,pap,(0,0,-10))
    C(13.6,1.2,2.2,.012,.55,esc);C(13.6,1.2,2.02,.19,.15,verde,r2=.07);bol((13.6,-1.22,2.02),.07,quente);ponto((13.6,-1.35,1.9),75,(1,.70,.40),.1);0
    for s_ in(-1,1):B(15.75+s_*.75,.25,0,.07,.4,2.0,clara)
    for z in(.35,.9,1.45):prateleira(15.75,z,1.5,('vidro','lata','vidro','lata','x'),.25)
    divisoria(12,PD,(1.5,2.7),'div2')
if AND=='fora':
    F1=cor('F1',(.15,.195,.235),var=.22);F2=cor('F2',(.26,.31,.34),var=.10)
    V=[(1.3,2.6,1.35,2.5),(6.3,7.6,1.35,2.5),(1.3,2.6,4.2,5.2),(6.3,7.6,4.2,5.2),(3.88,4.92,.3,2.42)]
    B(4.8,-.12,0,9.6,.02,6.2,esc);tabuas(0,9.6,F1,V,h=.21,z0=.3,z1=6.3);B(4.8,.02,0,9.6,.1,.3,PD);B(0,.05,0,.2,.16,6.3,F2);B(4.8,.05,3.05,9.6,.08,.16,F2)
    pedras(0,9.6,PD,0,.3,.06,.08,(.3,.31))
    noite=cor('noite',(.05,.075,.09))
    B(7.0,-.09,1.35,1.3,.02,1.15,quente if 0 else cor('luz',(.95,.50,.17),1.0))
    for k,(a,b,c,d) in enumerate(V[:4]):
        m=(a+b)/2;w=b-a
        if k!=1:B(m,-.06,c,w,.02,d-c,noite);B(m-.2,-.04,c+.35,.3,.01,.55,azul)
        for x in(a-.07,b+.07):B(x,.05,c-.05,.15,.13,d-c+.1,F2)
        B(m,.06,d,w+.4,.18,.15,F2);B(m,.1,c-.13,w+.44,.24,.1,F2);B(m,0,c,.06,.05,d-c,F2);B(m,0,(c+d)/2,w,.05,.06,F2)
    for m,z,g in((1.95,1.7,9),(1.95,2.12,-5),(6.95,4.65,-8)):B(m,.17,z,1.95,.04,.18,clara,(0,g,0))
    # porta, varanda e degraus: mesma porta de 2,10 m
    for i in range(5):B(3.98+i*.21,.03,.32,.195,.06,2.08,clara)
    for z in(.65,1.95):B(4.4,.07,z,1.0,.03,.13,F2)
    B(4.78,.1,1.3,.05,.06,.14,dour)
    for x in(3.82,4.98):B(x,.06,.3,.15,.16,2.15,F2)
    B(4.4,.06,2.42,1.32,.18,.16,F2)
    B(4.4,.42,.0,2.5,.84,.28,F1);B(4.4,.42,.26,2.6,.9,.06,clara);B(4.4,1.02,0,1.5,.3,.15,clara)
    for x in(3.25,5.55):B(x,.78,.3,.13,.13,2.45,F2)
    B(4.4,.42,2.74,2.7,1.0,.1,F2)
    for i in range(12):B(3.06+i*.244,.5,2.86,.225,1.15,.05,TAB2,(16,0,0))
    # beiral
    B(4.8,.35,6.0,10.6,.8,.2,esc);B(4.8,.72,5.85,10.7,.07,.3,F2)
    for x in np.arange(-.3,9.8,.5):B(x,.4,5.9,.1,.6,.13,F2)
    C(9.0,.5,0,.3,.8,met);C(9.0,.5,.8,.31,.05,esc)
    for i in range(3):cil((.62+i*.2,-.35,.12),.11,.5,couro,(90,0,0))
    for i in range(2):cil((.72+i*.2,-.35,.32),.11,.5,couro,(90,0,0))
    ponto((7.0,-.9,1.9),26,(1,.6,.28),.25)
if AND=='teto':
    e=.45;top=2.55;f=lambda x:top*(1-abs(x-9.5)/(9.5+e))
    x=-.3
    z=0
    while z<top-.1:
        w=(9.5+e)*(1-(z+.12)/top);cs=[9.5-w]+sorted(rd.uniform(9.5-w,9.5+w) for _ in range(int(w)))+[9.5+w]
        for p,q in zip(cs,cs[1:]):
            if q-p>.06:B((p+q)/2,-.03,z,q-p-.024,.05,.216,TAB2)
        z+=.24
    B(9.5,.2,-.02,19.6,.4,.2,esc)
    for x in(3.4,6.4,9.5,12.6,15.6):B(x,.2,0,.17,.2,f(x),esc)
    a=math.degrees(math.atan2(top,9.5+e));L=math.hypot(top,9.5+e)
    for q in(-1,1):
        cx((9.5+q*(9.5+e)/2,-.3,top/2),(L,.6,.2),esc,(0,q*a,0))
        n=40
        for k in range(n):
            u=(k+.5)/n;cx((9.5+q*(9.5+e)*(1-u),-.34,top*u+.15),(L/n*1.2,.8,.06),TAB2 if k%3 else esc,(0,q*(a-3),0))
# inclina tudo para o corte
bpy.context.view_layer.update()
S=Matrix(((1,9/42,0,0),(0,1,0,0),(0,23/42,1,0),(0,0,0,1)))
for o in list(bpy.context.scene.objects):
    if o.type=='MESH':
        M=S@o.matrix_world;o.data.transform(M);o.parent=None;o.matrix_world=Matrix();o.data.update()
    elif o.type=='LIGHT':o.location=(S@o.matrix_world).translation
W_,H_=880,224;x0,ytop=60,246-130
if AND=='teto':H_=130;ytop=124
if AND=='fora':W_,H_,x0,ytop=440,290,20,256
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=W_/42;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=((W_/2-x0)/42,-30,(ytop-H_/2)/42);o.rotation_euler=(math.radians(90),0,0);bpy.context.scene.camera=o
obs=[o for o in bpy.context.scene.objects if o.type=='MESH'];grs=['fundo']+sorted({o['g'] for o in obs}-{'fundo'})
s=bpy.context.scene;ids={}
import json
for q in grs:
    for o in obs:o.visible_camera=o['g']==q
    s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=SPP;s.cycles.use_denoising=False;s.cycles.max_bounces=4;s.render.resolution_x=W_*3;s.render.resolution_y=H_*3;s.render.film_transparent=True;s.view_settings.view_transform='Standard'
    rende(f'cab2/{AND}_{q}_luz.png')
s.cycles.samples=1;s.cycles.pixel_filter_type='BOX';s.cycles.filter_width=.01
for k,o in enumerate(obs,1):
    m=bpy.data.materials.new('id');m.use_nodes=True;N=m.node_tree.nodes;N.clear();e=N.new('ShaderNodeEmission');u=N.new('ShaderNodeOutputMaterial');v=[(k*7919>>q&15)*17/255 for q in(0,4,8)];e.inputs[0].default_value=(*[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v],1);m.node_tree.links.new(e.outputs[0],u.inputs[0]);o.data.materials.clear();o.data.materials.append(m)
for q in grs:
    for o in obs:o.visible_camera=o['g']==q
    rende(f'cab2/{AND}_{q}_id.png')
json.dump(grs,open(f'cab2/{AND}.json','w'))
