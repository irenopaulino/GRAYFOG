# kitnet do Fischer em 3D (Blender/Cycles): mesma sala, camera e ajudantes dos outros comodos. entra no casa.py
import math as _m
def fo(x,d,z,w,dp,h,m,r=.09,rot=(0,0,0)):
    o=B(x,d,z,w,dp,h,m,rot);k=o.modifiers.new('b','BEVEL');k.width=min(r,w*.45,dp*.45,h*.45);k.segments=4
    for p in o.data.polygons:p.use_smooth=True
    return o
def tubo(P,r,m,n=8):
    for (a,b,c),(e,f,h_) in zip(P,P[1:]):
        v=Vector((e-a,-(f-b),h_-c));L=v.length;q=v.to_track_quat('Z','Y').to_matrix().to_4x4();V=[];F=[]
        for i in range(n):t=2*_m.pi*i/n;V+=[(r*_m.cos(t),r*_m.sin(t),-r*.3),(r*_m.cos(t),r*_m.sin(t),L+r*.3)]
        for i in range(n):j=(i+1)%n;F.append((2*i,2*j,2*j+1,2*i+1))
        M=Matrix.Translation((a,-b,c))@q;malha([tuple(M@Vector(u)) for u in V],F,[(0,0)]*(4*n),m)
def disco_(x,d,z,a,b,h,m,n=40):   # disco oval deitado no chao
    V=[(x+a*_m.cos(2*_m.pi*i/n),-(d+b*_m.sin(2*_m.pi*i/n)),z+h) for i in range(n)];malha(V,[tuple(range(n))],[(0,0)]*n,m)
def perfil(P,x,z,d,dp,m,gi=0):   # silhueta recortada e com espessura: e o que o filtro le melhor
    c,q=_m.cos(_m.radians(gi)),_m.sin(_m.radians(gi));P=[(x+a*c-b*q,z+a*q+b*c) for a,b in P];n=len(P);V=[(a,-(d+dp),b) for a,b in P]+[(a,-d,b) for a,b in P];F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(k,k+n,(k+1)%n+n,(k+1)%n) for k in range(n)]
    o=malha(V,F,[(0,0)]*sum(len(f) for f in F),m);bm_=__import__('bmesh');b=bm_.new();b.from_mesh(o.data);bm_.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(o.data);b.free();return o
def tubao(C,m,n=18,exp=2.0):   # corpo organico: aneis (centro, meia largura, meia profundidade, direcao)
    V=[];F=[];k=len(C)
    for i,(p,a,b) in enumerate(C):
        p=Vector(p);t=(Vector(C[min(k-1,i+1)][0])-Vector(C[max(0,i-1)][0])).normalized();u=Vector((0,-1,0));w=t.cross(u).normalized()
        for j in range(n):
            q=2*_m.pi*j/n;c,s_=_m.cos(q),_m.sin(q);V.append(tuple(p+w*a*abs(c)**(2/exp)*(1 if c>0 else -1)+u*b*abs(s_)**(2/exp)*(1 if s_>0 else -1)))
    for i in range(k-1):
        for j in range(n):h=(j+1)%n;F.append((i*n+j,i*n+h,(i+1)*n+h,(i+1)*n+j))
    F+=[tuple(range(n))[::-1],tuple(range((k-1)*n,k*n))];o=malha(V,F,[(0,0)]*sum(len(f) for f in F),m)
    bm_=__import__('bmesh');b=bm_.new();b.from_mesh(o.data);bm_.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(o.data);b.free()
    for p in o.data.polygons:p.use_smooth=True
    return o
def bez(P,n):
    R=[]
    for i in range(n+1):
        t=i/n;Q=[Vector(p) for p in P]
        while len(Q)>1:Q=[a.lerp(b,t) for a,b in zip(Q,Q[1:])]
        R.append(Q[0])
    return R
def caveira(X,Z):   # boi de chifre longo: testa larga, orbita funda, focinho comprido
    y=-.10;O=L_('d8cba6');E=L_('120c0a');g('osso')
    tubao([((X,y,Z+z),w,p) for z,w,p in((.285,.070,.04),(.265,.125,.07),(.20,.140,.095),(.13,.150,.11),(.075,.172,.115),(.02,.160,.11),(-.05,.112,.10),(-.13,.088,.09),(-.24,.076,.08),(-.32,.080,.07),(-.385,.070,.055),(-.42,.040,.03))],O,22,2.3)
    g('osso2');tubao([((X,y-.075,Z+z),w,.05) for z,w in((.10,.018),(.02,.034),(-.10,.032),(-.20,.022))],L_('e6dab6'),12)
    for q in(-1,1):
        g('orbita');tubao([((X+q*(.105+.0*i),y-.085,Z+.052+dz),w,.055) for i,(dz,w) in enumerate(((.042,.018),(.030,.040),(0,.050),(-.030,.038),(-.044,.014)))],E,14)
        g('nariz');tubao([((X+q*.028,y-.075,Z+z),w,.03) for z,w in((-.215,.006),(-.27,.017),(-.33,.020),(-.375,.009))],E,10)
        g('chifre');B_=bez([(X+q*.11,y,Z+.225),(X+q*.34,y,Z+.14),(X+q*.62,y,Z+.16),(X+q*.72,y,Z+.40),(X+q*.79,y,Z+.52)],16);n=len(B_);r=lambda i:.058*(1-i/(n-1))**.72+.010
        g('base');tubao([(tuple(B_[i]),r(i)+.008,r(i)+.008) for i in range(0,3)],L_('7c6a4c'),14)
        g('chifre');tubao([(tuple(B_[i]),r(i),r(i)) for i in range(2,12)],L_('c2ad82'),14);g('ponta');tubao([(tuple(B_[i]),r(i),r(i)) for i in range(11,n)],L_('4a3826'),14)

def garrafa(x,d,z,c,h=.34,dt=0):
    g('garrafa')
    if dt:cil(x,d,z+.048,.048,h*.6,L_(c),rot=(0,90,0));cil(x+h*.6,d,z+.048,.024,h*.4,L_(c),rot=(0,90,0));return
    cil(x,d,z,.050,h*.62,L_(c));cil(x,d,z+h*.62,.050,h*.10,L_(c),r2=.026);cil(x,d,z+h*.72,.026,h*.28,L_(c));g('rotulo');cil(x,d,z+h*.16,.053,h*.30,L_('d8cca4'))
def lata(x,d,z,c,dt=0):
    g('lata')
    if dt:cil(x,d,z+.045,.045,.15,L_(c),rot=(0,90,0));return
    cil(x,d,z,.045,.15,L_(c));g('rotulo');cil(x,d,z+.05,.048,.05,L_('e0d6bc'))
def cinzeiro(x,d,z):
    g('ferro2');cil(x,d,z,.09,.045,L_('8a9296'),r2=.125);g('cinza');cil(x,d,z+.046,.095,.004,L_('3a3634'));g('cigarro')
    for a,b in((-.06,.02),(.0,-.03),(.055,.03)):B(x+a,d+b,z+.045,.030,.03,.065,L_('e8e0cc'))
def quadro3(x,z,w,h,mold,papel,gi=0):g('moldura');B(x,.02,z,w,.04,h,L_(mold),rot=(0,gi,0));g('papelq');B(x,.036,z+.03,w-.07,.03,h-.06,L_(papel),rot=(0,gi,0))
LT=('a83426','b8bec0','b8903c','3c6480');VB,VM,VE='3c5a34','7a4412','6a2a14'
def paredes():
    a,b=JX,JX+1.3;x=0;i=0
    while x<W:   # papel de parede listrado, em tiras
        w_=.20;m=L_(('756f4c','67623f')[i%2]);x1=min(W,x+w_)
        for z0,z1 in((1.02,3.1),):
            if x1>a and x<b:
                g('papel');B((x+x1)/2,-.03,2.2,x1-x,.06,.9,m)
                if x<a:B((x+a)/2,-.03,1.02,a-x,.06,1.2,m)
                if x1>b:B((b+x1)/2,-.03,1.02,x1-b,.06,1.2,m)
            else:g('papel');B((x+x1)/2,-.03,z0,x1-x,.06,z1-z0,m)
        x=x1;i+=1
    x=0
    while x<W:g('lambri');w_=.155;B(x+w_/2,-.025+rd.uniform(-.004,.004),0,w_-.008,.06,1.0,L_(rd.choice(('7a5030','6f472a','835836'))));x+=w_
    g('friso');B(W/2,.02,.98,W,.05,.06,L_('94643a'));B(W/2,.015,0,W,.05,.14,L_('5a3820'))
def chao_():
    g('chao');d=0
    while d<DP+.3:
        c=[-.1]+sorted(rd.uniform(.5,6.2) for _ in range(4))+[6.6]
        for a,b in zip(c,c[1:]):B((a+b)/2,d+.19,-.05,b-a-.006,.372,.05+rd.uniform(-.003,.003),L_(rd.choice(('7c5638','73502f','845d3c'))))
        d+=.38
    g('lino')
    for i in range(7):
        for j in range(11):B(6.62+.42*i+.21,j*.42+.21,-.05,.416,.416,.05,L_(('958c70','46443c')[(i+j)%2]))
    g('friso');B(6.61,2.2,0,.05,4.6,.012,L_('a88448'))
def lados():
    for x,q in((-.05,0),(W+.05,1)):
        for a,b in((-.1,1.42),(2.78,DP+.3)):
            g('ladop');B(x,(a+b)/2,1.0,.08,b-a,4.4,L_('6a6545'));g('ladol')
            n=max(1,round((b-a)/.24))
            for i in range(n):B(x,a+(b-a)*(i+.5)/n,0,.08,(b-a)/n-.012,1.0,L_('704a2c'))
        g('ladop');B(x,2.1,2.14,.08,1.36,3.2,L_('6a6545'));s_=1 if q==0 else -1
        g('caixilho');B(x+s_*.03,1.42,0,.14,.12,2.2,m1);B(x+s_*.03,2.78,0,.14,.12,2.2,m1);B(x+s_*.03,2.1,2.12,.14,1.48,.12,m1)
        c=L_('7a4a2c' if not q else '7e7a64');c2=L_('5e3822' if not q else '69664f');g('folha');B(x+s_*.01,2.1,0,.06,1.25,2.12,c)
        for z0,z1 in((.18,.86),(1.06,1.92)):
            for e_ in(-.29,.29):B(x+s_*.045,2.1+e_,z0,.03,.42,z1-z0,c2)
        g('latao');cil(x+s_*.07,1.62 if q else 2.56,1.0,.035,.05,L_('c09a4a'),rot=(0,90*s_,0))
        if not q:
            for z in(1.18,1.32,1.46):B(x+.06,2.58,z,.04,.09,.05,L_('c09a4a'))
def moveis():
    # caixa de som, toca-disco e discos: cada um com seu espaco
    g('caixa');B(.26,.26,.05,.32,.34,.74,L_('4a3020'));g('ferro');cil(.26,.435,.60,.085,.02,L_('17171a'),rot=(90,0,0));cil(.26,.435,.29,.125,.02,L_('17171a'),rot=(90,0,0));g('ferro2');cil(.26,.455,.29,.045,.015,L_('5a5c60'),rot=(90,0,0))
    X=1.10;g('movel');B(X,.28,.10,1.02,.50,.06,m1);B(X-.48,.28,.10,.06,.50,.66,m2);B(X+.48,.28,.10,.06,.50,.66,m2);B(X,.28,.74,1.10,.56,.07,m1);B(X,.05,.12,.94,.03,.64,L_('1c120c'))
    for q in(-.44,.44):B(X+q,.48,0,.08,.08,.11,m2)
    x=X-.42;co=0
    while x<X+.36:w_=(.055,.075,.055,.09)[co%4];g('discos');B(x+w_/2,.32,.16,w_-.003,.36,(.50,.47,.50,.52,.45)[co%5],L_(('8f3a28','c8bc98','365462','b8903c','43583a','6a4a2a','54303a')[co%7]));x+=w_;co+=1
    g('toca');B(X,.29,.81,.72,.46,.12,L_('8a5834'));g('ferro');cil(X-.06,.30,.93,.20,.02,L_('141416'));g('vermelho');cil(X-.06,.30,.951,.07,.004,L_('c04830'));g('ferro2');tubo([(X+.27,.18,.98),(X+.24,.38,.97),(X+.09,.42,.96)],.018,L_('c0c6c8'))
    g('tampa');B(X,.06,.94,.72,.025,.34,L_('5c7074'))
    # sofa: volumes grandes e retos
    X=2.76;g('sofa');B(X,.50,.12,1.80,.84,.24,L_('6e4026'));fo(X,.16,.30,1.86,.28,.68,L_('7c4a2c'),.05)
    for q in(-1,1):fo(X+q*.95,.53,.08,.26,.92,.62,L_('744428'),.05)
    g('almofada')
    for i in range(3):fo(X+(i-1)*.555,.62,.36,.545,.66,.17,L_('9a6038'),.035);fo(X+(i-1)*.555,.36,.50,.545,.18,.40,L_('8a5230'),.045)
    g('pe');[B(X+q*.95,.92,0,.07,.07,.10,m2) for q in(-1,1)]
    g('fronha');fo(X-.54,.52,.53,.46,.15,.32,L_('b8aa84'),.05,rot=(-12,6,0))
    g('manta');c_=L_('3f5a64');x=X+.55;fo(x,.17,.60,.50,.36,.42,c_,.03);fo(x,.42,.52,.50,.14,.42,c_,.03);fo(x,.68,.525,.50,.62,.04,c_,.015);fo(x,.985,.22,.50,.035,.34,c_,.012)
    # mesa de centro: so o que conta historia
    X=2.72;g('mesa');B(X,1.18,.34,1.42,.50,.06,L_('96603a'));[B(X+q*.63,1.18+e_*.19,0,.08,.08,.34,m2) for q in(-1,1) for e_ in(-1,1)]
    garrafa(X-.55,1.14,.40,'9a5418',.36);g('vidro');cil(X-.36,1.24,.40,.050,.10,L_('9cacac'));g('uisque');cil(X-.36,1.24,.40,.053,.05,L_('c07a2c'))
    cinzeiro(X-.06,1.20,.40);g('pizza');B(X+.40,1.19,.40,.44,.38,.05,L_('bca070'));lata(X+.40,1.16,.45,LT[0])
    # mesinha: telefone na frente, abajur atras, os dois livres da janela
    X=4.03;g('movel');B(X,.27,.54,.54,.48,.06,m1);B(X,.27,.26,.48,.42,.28,m2);B(X,.49,.31,.40,.02,.18,m3);[B(X+q*.21,.27+e_*.18,0,.06,.06,.26,m2) for q in(-1,1) for e_ in(-1,1)];g('latao');B(X,.51,.385,.05,.02,.035,L_('c09a4a'))
    g('fone');B(X-.10,.34,.60,.24,.20,.09,L_('b03022'));B(X-.10,.32,.70,.30,.075,.055,L_('d04030'));g('rotulo');B(X-.10,.445,.625,.08,.012,.055,L_('e0d4b0'))
    g('latao');cil(X+.13,.20,.60,.09,.03,L_('9a7a40'));cil(X+.13,.20,.62,.020,.52,L_('9a7a40'));g('cupula');cil(X+.13,.20,1.10,.22,.32,L_('e8c486'),r2=.14,n=28)
    # TV reta, inteira abaixo do peitoril
    X=5.15;g('caixote');B(X,.36,0,.92,.54,.05,m2);B(X-.44,.36,.05,.05,.54,.26,m2);B(X+.44,.36,.05,.05,.54,.26,m2);B(X,.36,.29,.98,.60,.05,L_('86603c'));[B(X,.62,.055+i*.118,.82,.02,.105,L_('7a5434')) for i in range(2)]
    g('tv');B(X,.36,.34,.86,.48,.56,L_('70462a'));g('ferro');B(X-.10,.605,.385,.60,.02,.47,L_('1b1b1d'));g('tela');B(X-.10,.62,.42,.52,.02,.40,L_('8fb0c4'));g('latao');[cil(X+.32,.605,z,.045,.03,L_('b8a878'),rot=(90,0,0)) for z in(.79,.67)];g('ferro');[B(X+.32,.605,.42+i*.06,.13,.014,.028,L_('1b1b1d')) for i in range(3)]
    B(X-.02,.34,.90,.20,.12,.05,L_('232326'));g('ferro2');tubo([(X-.05,.34,.95),(X-.25,.34,1.36)],.012,L_('c4cacc'));tubo([(X+.01,.34,.95),(X+.21,.34,1.36)],.012,L_('c4cacc'))
    garrafa(JX+.13,.12,.97,VB,.32);garrafa(JX+.30,.12,.97,VM,.28);lata(JX+1.15,.12,.97,LT[0])
    g('persiana')
    for i in range(5):B(JX+.65,.055,2.10-i*.085,1.24,.05,.045,L_(('b0a47c','988c66')[i%2]),rot=(0,(0,0,0,1.2,3.)[i],0))
    # carrinho de bebida, tres garrafas por andar
    X=6.30;g('latao')
    for z in(.24,.72):B(X,.30,z,.60,.38,.04,L_('9a7444'))
    [B(X+q*.28,.30+e_*.17,.06,.032,.032,.84,L_('a8844c')) for q in(-1,1) for e_ in(-1,1)];g('ferro');[cil(X+q*.28,.49,.05,.05,.03,L_('17171a'),rot=(90,0,0)) for q in(-1,1)]
    for i,(c,h_) in enumerate(((VM,.36),('b0b8aa',.32),(VB,.38))):garrafa(X-.17+i*.17,.30,.76,c,h_)
    for i,(c,h_) in enumerate(((VE,.34),(VB,.36),(VM,.32))):garrafa(X-.17+i*.17,.30,.28,c,h_)
    # cozinha
    ve,cl_=L_('7c7048'),L_('8c8054');g('armario');B(7.34,.31,.08,1.18,.58,.76,ve);B(7.34,.30,0,1.16,.50,.08,L_('20180e'));[B(7.34+(i-1)*.385,.615,.13,.345,.03,.66,cl_) for i in range(3)];g('tampo');B(7.34,.33,.84,1.24,.66,.06,L_('b8a888'))
    g('latao');[B(7.34+(i-1)*.385+.11,.64,.62,.03,.02,.09,L_('d0b468')) for i in range(3)]
    g('azulejo');[B(6.78+.19*i,-.006,.90+.19*j,.186,.03,.186,L_(('b4a880','aea27a')[(i*3+j)%2])) for i in range(14) for j in range(4)]
    g('ferro2');B(7.08,.36,.895,.50,.38,.012,L_('66747a'));tubo([(7.08,.10,.90),(7.08,.10,1.16),(7.08,.26,1.16),(7.08,.26,1.08)],.022,L_('a8b4b6'));g('louca');[cil(6.98,.38,.90+i*.035,.12-.012*i,.028,L_(('d0ccba','a8b0a8')[i%2])) for i in range(3)]
    g('vermelho');B(7.50,.22,.90,.17,.12,.24,L_('a83828'));g('louca');cil(7.76,.28,.90,.06,.12,L_('d0ccba'))
    g('armarioa');B(7.24,.17,1.68,.98,.32,.66,ve);[B(7.24+q*.245,.345,1.72,.44,.03,.58,cl_) for q in(-1,1)];B(7.24,.18,2.34,1.06,.38,.06,L_('8c8054'));g('latao');[B(7.24+q*.08,.37,1.78,.03,.02,.09,L_('d0b468')) for q in(-1,1)]
    X=8.27;g('fogao');B(X,.33,.04,.62,.62,.82,L_('bcb8a6'));B(X,.06,.86,.62,.05,.18,L_('bcb8a6'));g('ferro');B(X,.33,.86,.56,.52,.015,L_('26282b'));B(X,.655,.26,.46,.02,.30,L_('1a1614'));B(X,.645,.72,.58,.02,.10,L_('3a3c3e'));g('ferro2');B(X,.68,.60,.50,.03,.035,L_('c4cacc'));[B(X-.21+i*.14,.665,.75,.045,.025,.045,L_('d0ccba')) for i in range(4)]
    g('ferro');cil(X-.05,.36,.885,.14,.06,L_('202022'),r2=.17);tubo([(X+.10,.38,.93),(X+.32,.46,.95)],.022,L_('202022'));g('pano');B(X-.11,.71,.34,.15,.02,.27,L_('a84830'))
    g('coifa');B(X,.24,1.60,.64,.44,.13,L_('7c8480'));B(X,.12,1.73,.26,.20,1.3,L_('6c7470'))
    X=8.98;g('gelad');fo(X,.36,.03,.70,.66,1.02,L_('7a9686'),.02);fo(X,.36,1.07,.70,.66,.48,L_('7a9686'),.02);g('ferro2');B(X-.27,.71,.72,.045,.04,.26,L_('c8ceca'));B(X-.27,.71,1.15,.045,.04,.22,L_('c8ceca'));g('bilhete');B(X+.08,.70,1.22,.18,.012,.20,L_('d8cc9c'));B(X+.06,.70,.64,.20,.012,.26,L_('c8bc98'))
    for j,n in enumerate((3,2,1)):[lata(X-.13+i*.13+j*.065,.34,1.55+j*.155,LT[(i*2+j)%4]) for i in range(n)]
    # parede: tudo com folga entre uma coisa e outra
    caveira(2.80,1.93)
    g('ferro');[B(X+q*.072,.185,1.99,.075,.03,.085,L_('17100c')) for q in(-1,1)];[B(X+q*.035,.19,1.68,.03,.02,.06,L_('17100c')) for q in(-1,1)]
    # escopeta de bombeamento, de perfil: coronha, caixa, telha e cano
    X,Z_=2.80,1.36;md_=L_('8a5630');fe=L_('4c5256');g('ganchos');[B(X+q,.04,Z_-.10,.055,.08,.07,L_('4a2c1a')) for q in(-.26,.36)]
    g('coronha');perfil([(-.66,.045),(-.66,-.135),(-.60,-.140),(-.36,-.060),(-.30,-.115),(-.235,-.105),(-.21,-.01),(-.21,.055),(-.34,.055)],X,Z_,.06,.05,md_)
    g('aco');perfil([(-.215,.065),(-.215,-.030),(.04,-.030),(.04,.065)],X,Z_,.055,.06,fe);perfil([(-.17,-.030),(-.17,-.085),(-.05,-.085),(-.05,-.030),(-.075,-.030),(-.075,-.060),(-.145,-.060),(-.145,-.030)],X,Z_,.07,.03,fe);B(X+.36,.085,Z_+.022,.66,.04,.040,fe);B(X+.30,.080,Z_-.030,.52,.04,.036,L_('34383c'));B(X+.66,.09,Z_+.06,.03,.03,.025,fe);g('telha');B(X+.23,.095,Z_-.050,.25,.06,.070,md_)
    # violao na parede, de frente e inteiro
    X,Z_=1.80,1.46;cp=[(.0,-.235),(.09,-.232),(.155,-.195),(.185,-.13),(.175,-.06),(.135,-.005),(.115,.045),(.130,.10),(.140,.145),(.120,.195),(.065,.225)];P=cp+[(-a,b) for a,b in cp[:0:-1]]
    g('violaob');perfil([(a*1.10,b*1.07-.002) for a,b in P],X,Z_,.03,.05,L_('5a2e14'));g('violao');perfil(P,X,Z_,.05,.05,L_('c47c34'));g('ferro');cil(X,.105,Z_+.045,.058,.006,L_('1c100a'),rot=(90,0,0));B(X,.105,Z_-.125,.15,.012,.035,L_('2a1a10'));g('braco');B(X,.105,Z_+.10,.052,.03,.60,L_('3c2416'));g('maovi');perfil([(-.045,0),(.045,0),(.06,.16),(-.06,.16)],X,Z_+.70,.10,.03,L_('7a4a26'));g('latao');[B(X+q*.068,.12,Z_+.73+i*.05,.025,.02,.025,L_('d0b468')) for q in(-1,1) for i in range(3)]
    g('papelq');B(.79,.02,1.63,1.40,.02,.72,L_('d8d2c4'));g('fita');[B(.79+a*.67,.035,1.63+.345+b*.335,.07,.01,.05,L_('b8ac84'),rot=(0,a*b*40,0)) for a in(-1,1) for b in(-1,1)];quadro3(3.72,1.72,.36,.44,'34200f','8c988e');quadro3(3.72,1.42,.36,.24,'34200f','c8bea0')
    for i,(r_,c) in enumerate(((.27,'1c140e'),(.235,'c0b084'),(.18,'1e1e1e'),(.13,'c0b084'),(.08,'a83426'))):g('alvo'+str(i));cil(6.34,.02+i*.012,1.56,r_,.012,L_(c),rot=(90,0,0),n=28)
    g('luminoso');B(6.34,.05,2.02,.68,.08,.36,L_('1c1418'))
    for i,(a,b,c) in enumerate(((1.95,.92,'5a2a16'),(1.88,.87,'a05028'),(1.56,.71,'b87438'),(1.24,.56,'843c20'),(.90,.40,'ac5c2e'))):g('tapete'+str(i));disco_(3.05,2.42,.012+i*.003,a,b,0,L_(c))
    # chao: dois grupinhos, sem amontoar
    garrafa(1.24,.86,0,VB);garrafa(1.42,.92,0,VM);lata(1.62,.98,0,LT[2])
    garrafa(4.40,.86,0,VM);garrafa(4.57,.80,0,VB);lata(4.42,1.10,0,LT[1],1);lata(5.86,.84,0,LT[3]);lata(6.02,.92,0,LT[0])
