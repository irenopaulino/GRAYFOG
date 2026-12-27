from elenco import *;import sys,time
S=lambda t:math.sin(2*math.pi*t);Cc=lambda t:math.cos(2*math.pi*t)
def braco(sw,ab,lado,tor=0):
    d=-1 if lado=='L' else 1;return R((sw,0,0))@R((0,tor*d,0))@R((0,0,d*(47-ab)))
def corpo_(hL,kL,hR,kR,bL,bR,cL,cR,esp=2,cab=0,yaw=0,fL=None,fR=None,abL=8,abR=8,roll=0,tw=0,root=None,ded=20,abre=2):
    p=dedos(ded);p.update({'upperleg01.L':(hL,0,-1+abre),'upperleg01.R':(hR,0,1-abre),'lowerleg01.L':(kL,0,0),'lowerleg01.R':(kR,0,0),'foot.L':(-(hL+kL) if fL is None else fL,0,0),'foot.R':(-(hR+kR) if fR is None else fR,0,0),'upperarm01.L':braco(bL,abL,'L'),'upperarm01.R':braco(bR,abR,'R'),'lowerarm01.L':(cL,0,0),'lowerarm01.R':(cR,0,0),'clavicle.L':(0,0,-6),'clavicle.R':(0,0,6),'head':(cab,yaw,roll),'neck01':(cab*.5,yaw*.4,0)})
    for n in('spine04','spine03','spine02'):p[n]=(esp,tw/3,0)
    if root:p['root']=root
    return p
def perna(t,A,k0,k1):
    h=-A*S(t);k=k0+k1*max(0,Cc(t))**1.3;f=-(h+k) if Cc(t)<.1 else -(h+k)*.45;return h,k,f
def vara(g):g=math.radians(g);return (0,math.sin(g),math.cos(g))
def _dir(pitch,ab,s): # pitch>0 = para a frente, ab>0 = para fora do corpo; s=-1 direita, 1 esquerda
    a,b=math.radians(pitch),math.radians(ab);return np.array([s*math.sin(b),-math.cos(a)*math.cos(b),math.sin(a)*math.cos(b)])
def _giro(e,g):
    e=e/np.linalg.norm(e);g=math.radians(g);Z=np.array([[0,-e[2],e[1]],[e[2],0,-e[0]],[-e[1],e[0],0]]);return np.eye(3)+math.sin(g)*Z+(1-math.cos(g))*Z@Z
def maos(p,pega=True):
    """esquerda em punho; direita em volta do cabo"""
    from hum import molde,rig,palma
    V=molde(P_['heroi']['corpo']);o,b,j,_=rig();J=lambda x,e:V[j[b[x][e]]].mean(0);n=lambda v:v/np.linalg.norm(v)
    for L in'LR':
        k_,d_,n_=palma(V,L);gr=pega and L=='R'
        for f_ in(2,3,4,5):
            w_=n(J(f'finger{f_}-1.{L}','tail')-J(f'finger{f_}-1.{L}','head'))
            for q_,g in((1,52),(2,82),(3,62)) if gr else((1,74),(2,92),(3,55)):p[f'finger{f_}-{q_}.{L}']=_giro(np.cross(w_,n_),g)
        c_=J(f'finger3-1.{L}','head')+n_*(.62 if gr else .45)+d_*.15
        for q_,g in((2,38),(3,46)):
            h_=J(f'finger1-{q_}.{L}','head');p[f'finger1-{q_}.{L}']=_giro(np.cross(n(J(f'finger1-{q_}.{L}','tail')-h_),n(c_-h_)),g)
    if pega and os.path.exists('mao_f.json'): # pegada da faca feita pelo usuário no editor
        import json
        for n_a,m_ in json.load(open('mao_f.json'))['R'].items():p[n_a]=np.array(m_)
    return p
PEITO=[10.,9.,6.]
def postura(p):
    """costas retas: abre o peito no alto da coluna, ombros para trás, e o pescoço devolve o olhar para a frente"""
    a,b,c=PEITO;v=lambda x:tuple(p.get(x,(0,0,0)))
    q=v('spine02');p['spine02']=(q[0]-a,q[1],q[2]);q=v('spine01');p['spine01']=(q[0]-b,q[1],q[2]);q=v('spine04');p['spine04']=(q[0]+c,q[1],q[2])
    q=v('neck01');p['neck01']=(q[0]+(a+b-c)*.35,q[1],q[2]);q=v('head');p['head']=(q[0]+(a+b-c)*.6,q[1],q[2])
    for L,s in(('L',1),('R',-1)):q=v('clavicle.'+L);p['clavicle.'+L]=(q[0],q[1]+s*9,q[2])
def bracos(p,pega=True,**q):
    """braços por direção no mundo: q[lado]=(braço, abre, antebraço, abre do antebraço). Palma sempre virada para o corpo."""
    from hum import mats,molde,rig,palma
    V=molde(P_['heroi']['corpo']);o,b,j,_=rig();n=lambda v:v/np.linalg.norm(v)
    def base_(u,h):h=n(h-u*(u@h));return np.stack([u,h,np.cross(u,h)],1)
    J=lambda x,e:V[j[b[x][e]]].mean(0)
    for L,(a,ab,f,fb) in q.items():
        s=1 if L=='L' else -1
        for x in('upperarm01','upperarm02','lowerarm01','lowerarm02','wrist'):p.pop(x+'.'+L,None)
        M=mats(V,p);Rp=M[o.index(b['upperarm01.'+L]['parent'])][:3,:3];z=np.array([0,0,1.])
        u0=n(J('lowerarm01.'+L,'head')-J('upperarm01.'+L,'head'));f0=n(J('wrist.'+L,'head')-J('lowerarm01.'+L,'head'))
        u=_dir(a,ab,s);v=_dir(f,fb,s);h=np.array([-1.,0,0])if np.linalg.norm(np.cross(u,v))<.2 else n(np.cross(u,v))
        W1=base_(u,h)@base_(u0,np.cross(u0,z)).T
        F1=base_(v,h)@base_(f0,np.cross(f0,z)).T
        F2=base_(v,np.array([-s*1.,0,0]))@base_(f0,palma(V,L)[2]).T
        D=F1.T@F2;t=math.acos(max(-1,min(1,(np.trace(D)-1)/2)));ex=np.array([D[2,1]-D[1,2],D[0,2]-D[2,0],D[1,0]-D[0,1]])/(2*math.sin(t)+1e-9)
        K=np.array([[0,-ex[2],ex[1]],[ex[2],0,-ex[0]],[-ex[1],ex[0],0]]);r=lambda g:np.eye(3)+math.sin(g)*K+(1-math.cos(g))*K@K
        p['upperarm01.'+L]=Rp.T@W1;p['lowerarm01.'+L]=W1.T@F1@r(t*.35);p['lowerarm02.'+L]=r(t*.65)
        if L=='R' and pega: # punho cede para baixo e o cabo fica atravessado na palma
            k_,d_,n_=palma(V,L);p['wrist.R']=_giro(np.cross(d_,-k_),34)
    maos(p,pega);return p
def heroi(a,i):
    # tronco, braços e machado acompanham o passo; as pernas vêm do trava.py
    if a=='idle':
        t=i/8;b=S(t);d=S(t-.12);p=corpo_(-7,9,6,8,3+d,-7+d*1.2,-7,-14-b*1.5,esp=.4+b*.7,cab=2.4-b*.9,tw=1.2*S(t/2+.1)*0+d*.8,ded=45);p['clavicle.L']=(0,0,-2+b*1.4);p['clavicle.R']=(0,0,2-b*1.4);p['_arma']='punho';postura(p);bracos(p,L=(5-d,13+b*.5,17+b,3),R=(3-d,14+b*.5,24+d,4));return p
    if a=='walk':
        import trava;t=i/24;l,r=trava.pernas(P_['heroi']['corpo'],'walk',t);w=S(t-.035);q=Cc(2*(t-.27))
        p=corpo_(l[0],l[1],r[0],r[1],-2+21*w,-7-9*w,-13+9*w,-15-6*w,esp=1.2+.6*q,cab=1-.8*q,fL=l[2],fR=r[2],tw=11*w,ded=45);p.update({'clavicle.L':(0,0,-2),'clavicle.R':(0,0,2),'_arma':'punho'});postura(p);bracos(p,L=(1-23*w,13,19-30*w,2),R=(2+13*w,14,22+19*w,4));return p
    if a=='run':
        import corrida;t=i/24;co_=P_['heroi']['corpo'];l,r,H_q=corrida.corre(co_).par(t);w=S(t-.03);q=Cc(2*(t-.29))
        p=corpo_(l[0],l[1],r[0],r[1],0,0,-60,-60,esp=3.2+.6*q,cab=-7-1.2*q,fL=l[2],fR=r[2],tw=13*w,ded=70);p['spine05']=(11+1.5*q,0,0) # corpo todo para a frente, costas retas
        p.update({'clavicle.L':(0,0,-2),'clavicle.R':(0,0,2)});p['_chao']=corrida.quadril(co_)-H_q;e=-w
        # cotovelos dobrados: a mão sobe na frente do peito e passa do quadril atrás
        postura(p);aL=-9+35*e;aR=-9-31*e;bracos(p,L=(aL,15,aL+94+9*e,-15),R=(aR,17,aR+74-6*e,-8));p['_arma']='punho';return p
    if a=='atk':
        # braço D, braço E, tronco, giro, joelho da frente, cotovelo D, cotovelo E, coxa de trás: 6 tempos do golpe
        K_=np.array([(-58,-60,1,-10,10,-40,-40,14),(-104,-106,-3,-18,20,-62,-62,17),(-124,-126,-7,-22,22,-66,-66,18),(-104,-106,6,4,24,-24,-24,20),(-52,-54,19,16,38,-8,-8,24),(-36,-38,14,10,26,-18,-18,20),(-12,-6,4,2,12,-18,-12,9)],float)
        u=i/2;n=int(u);f=u-n;v=K_[n]*(1-f)+K_[min(n+1,6)]*f
        if i==5:v=K_[2]*.6+K_[3]*.4;v[5]=v[6]=-74;v[4]=24
        if i==7:v=K_[3]*.35+K_[4]*.65
        bR,bL,e,tw,k,cR,cL,h=v;return corpo_(-22-k*.42,k+8,h,14,bL,bR,cL,cR,esp=e,cab=-e*.75,tw=tw,abL=-19,abR=-13,ded=70)
    if a=='anda': # pernas da caminhada com o tronco de quem mira reto; o jogo junta com o tronco de cada inclinação
        import trava;l,rr=trava.pernas(P_['heroi']['corpo'],'walk',i/24);return corpo_(l[0],l[1],rr[0],rr[1],-78,-79,-5,-3,esp=3,cab=0,fL=l[2],fR=rr[2],tw=0,abL=-19,abR=-13,ded=80)
    if a in('mira','tiro'):
        el=60-5*i;k=a=='tiro';b=-(79+el)-(5 if k else 0);return corpo_(-17,16,13,12,b+1,b,-5-k*5,-3-k*6,esp=3-el*.12-k*4,cab=-el*.35+k*3,tw=0,abL=-19,abR=-13,ded=80,abre=3)
    if a=='saca':return corpo_(-12,14,10,12,-34,-46,-40,-44,esp=4,cab=2,abL=-10,abR=-8,ded=80)
    if a=='rec':return corpo_(-15,16,11,12,*[(-30,-58,-74,-52),(6,-60,-64,-50),(-38,-58,-66,-52),(-52,-62,-54,-46)][i],esp=[4,5,4,3][i],cab=[14,18,16,8][i],abL=[-16,4,-18,-18][i],abR=-12,ded=80)
    if a=='jump':return corpo_(*[(-52,70,-14,58,-30,-50,-30,-40),(-26,26,8,26,-46,-62,-20,-30)][i],esp=[8,3][i],fL=12,fR=22)
    if a in('hurt','die'):
        # dano: o golpe torce o tronco, a cabeça chicoteia, o pé de trás segura e ele se recompõe
        # morte: tranco, mão no pescoço, joelhos cedem, senta nos calcanhares e tomba de frente
        # coxaE joelhoE coxaD joelhoD bracoE bracoD antE antD tronco cabeca giro | corpo todo | peE peD abreE abreD rosto roll machado
        H_={0:(-14,16,12,20,-22,-16,-34,-26,-3,-14,8,0,-2,-32,2,8,0,-4,-56),1:(-22,18,20,20,-52,-34,-58,-34,-9,-15,20,-3,2,-40,-14,20,-8,-10,-96),2:(-24,24,24,26,-60,-30,-72,-38,-7,-4,17,-2,0,-42,-14,20,-6,-6,-94),
            3:(-22,30,20,32,-48,-20,-70,-32,4,10,8,0,-8,-46,-8,14,0,2,-76),4:(-16,24,14,24,-26,-12,-44,-24,8,7,3,0,-8,-36,2,10,0,2,-58),5:(-10,14,9,14,-6,-9,-18,-18,5,3,1,0,-4,-22,6,8,0,0,-60)}
        D_={0:H_[1],1:H_[2],3:(-14,36,14,44,-58,-8,-104,-18,5,12,8,0,-22,-52,-18,10,0,4,-62),5:(-42,84,-12,78,-60,-4,-108,-14,13,18,5,0,-26,-20,-18,12,0,4,-66),7:(-10,96,4,90,-54,-6,-104,-16,9,20,2,4,20,24,-18,12,0,2,-68),
            9:(-42,124,-34,120,-34,-10,-84,-10,17,28,-3,6,24,26,-12,14,0,-4,-66),10:(-40,120,-32,117,-16,-12,-50,-8,20,32,-5,10,26,28,2,16,4,-7,-64),12:(-32,92,-26,88,-26,-40,-24,-16,14,16,-8,46,34,36,14,20,14,-6,-50),13:(-32,62,-27,54,-54,-74,-24,-26,6,-6,-9,70,42,44,26,28,30,-4,-30),
            14:(-2,24,0,18,-86,-112,-50,-34,-2,-16,-8,85,48,50,40,34,46,-3,-14),15:(-6,16,-5,12,-96,-128,-58,-30,-3,-6,-7,87,52,54,46,38,56,-3,-6),16:(-7,8,-6,5,-98,-132,-60,-28,-1,-3,-7,88,54,56,48,40,60,-3,-4)}
        K_=H_ if a=='hurt' else D_;T_=sorted(K_);v=[float(np.interp(i,T_,[K_[q][c] for q in T_])) for c in range(19)]
        p=corpo_(*v[:8],esp=v[8],cab=v[9],tw=v[10],root=(v[11],0,0),fL=v[12],fR=v[13],abL=v[14],abR=v[15],yaw=v[16],roll=v[17],ded=45);p['_arma']=vara(v[18]);return p
_quem=['morto']
def morto(a,i):
    if a=='idle':t=i/8;b=S(t);d=S(t-.18);return corpo_(-12,18,8,20,-6+d*4,-20-d*3,-8,-14-d*3,esp=10+b*1.6,cab=-6+d*3.5,roll=14+b*3,ded=8,yaw=8+d*4,tw=3*b)
    if a=='walk':
        # cai em cima da perna ruim, o tronco vai junto e a cabeça chega atrasada
        import trava;t=i/24;l,r=trava.pernas(P_[_quem[0]]['corpo'],'manca',t);w=S(t+.12);c=S(t-.38);cg=S(t-.47)
        return corpo_(l[0],l[1],r[0],r[1],-34+9*w,-58-8*w,-8-5*S(t-.05),-12-6*S(t-.1),esp=12+4.5*c,cab=-11-3*cg,roll=13-8*cg,fL=l[2],fR=r[2],tw=13*w,ded=8,abL=4+3*c,abR=2-3*c,yaw=4*cg)
    if a=='atk':
        # recolhe devagar, bote rápido, fica agarrado e volta
        K_=np.array([(-56,-66,6,-9,-10,24,-18,-24),(-88,-98,-3,-17,-6,22,-30,-34),(-98,-106,-7,-23,-8,24,-36,-40),(-84,-86,20,-31,-34,24,-6,-8),(-66,-68,21,-24,-30,28,-16,-18),(-46,-62,13,-12,-16,22,-10,-14)],float)
        u=i/2;n=int(u);f=u-n;v=K_[n]*(1-f)+K_[min(n+1,5)]*f
        if i==5:v=K_[2]*.3+K_[3]*.7
        bL,bR,e,cb,h,k,cL,cR=v;return corpo_(h,k,16,16,bL,bR,cL,cR,esp=e,cab=cb,roll=8,ded=12 if i<5 else 34,abL=0,abR=0)
    if a=='hurt':return corpo_(-14,20,14,24,-20,10,-20,-10,esp=-8,cab=-26,roll=-16,tw=-24,ded=8,abR=30)
    if a=='die':
        # tranco, joelho cede, senta, costas batem, cabeça chicoteia por último e as pernas ainda quicam
        # tempo: coxaE joelhoE coxaD joelhoD bracoE bracoD antE antD tronco cabeca giro | corpo todo | peE peD abreE abreD rosto
        K_={0:(-16,24,12,30,-34,-6,-16,-14,-10,-22,-22,0,-8,-42,0,16,0),2:(-24,56,2,64,-62,-44,-34,-40,-7,14,-14,-7,-30,-40,4,22,0),4:(-44,98,-22,104,-84,-66,-30,-36,2,24,-6,-26,-12,-6,8,20,4),6:(-60,98,-40,92,-96,-78,-22,-26,8,26,0,-50,-2,4,12,18,8),
         8:(-58,78,-36,62,-108,-92,-26,-22,5,22,4,-72,2,6,24,26,14),9:(-54,66,-34,52,-84,-70,-30,-26,-2,-6,3,-86,4,10,34,38,20),10:(-46,56,-24,36,-30,-14,-22,-20,3,8,1,-86,2,6,42,48,26),11:(-24,34,-10,18,2,16,-12,-12,0,-3,0,-88,0,2,45,52,29),12:(-10,16,-2,4,8,26,-10,-10,2,0,0,-88,0,0,44,52,30)}
        T_=sorted(K_);v=np.array([np.interp(i,T_,[K_[q][c] for q in T_]) for c in range(17)]);return corpo_(*v[:8],esp=v[8],cab=v[9],tw=v[10],root=(v[11],0,0),fL=v[12],fR=v[13],abL=v[14],abR=v[15],yaw=v[16],ded=8,roll=-10*max(0,1-i/3))
_heroi=heroi
def _poe(p,L,W,alvo,fora=.55):
    """leva o punho até um ponto do mundo com a mão girada em W: acha o cotovelo e gira braço, antebraço e punho"""
    from hum import mats,molde,rig,palma
    V=molde(P_['heroi']['corpo']);o,b,j,_=rig();n=lambda v:v/np.linalg.norm(v);J=lambda x:V[j[b[x+'.'+L]['head']]].mean(0);s=1 if L=='L' else -1
    def B(u,h):h=n(h-u*(u@h));return np.stack([u,h,np.cross(u,h)],1)
    for x in('upperarm01','upperarm02','lowerarm01','lowerarm02','wrist'):p.pop(x+'.'+L,None)
    M=mats(V,p);pai=M[o.index(b['upperarm01.'+L]['parent'])];Rp=pai[:3,:3];O=Rp@J('upperarm01')+pai[:3,3];a,c=np.linalg.norm(J('lowerarm01')-J('upperarm01')),np.linalg.norm(J('wrist')-J('lowerarm01'))
    d=alvo-O;D=np.linalg.norm(d);D2=min(D,(a+c)*.985);d=d/D;q=(a*a-c*c+D2*D2)/(2*D2);e=np.array([s*fora,-1.,-.15]);e=n(e-d*(d@e));E=d*q+e*math.sqrt(max(0,a*a-q*q));u=n(E);v=n(d*D2-E);h=n(np.cross(u,v))
    u0=n(J('lowerarm01')-J('upperarm01'));f0=n(J('wrist')-J('lowerarm01'));z=np.array([0,0,1.]);n0=palma(V,L)[2]
    W1=B(u,h)@B(u0,np.cross(u0,z)).T;F1=B(v,h)@B(f0,np.cross(f0,z)).T;F2=B(v,W@n0)@B(f0,n0).T;X=F1.T@F2;t=math.degrees(math.acos(max(-1,min(1,(np.trace(X)-1)/2))));ex=np.array([X[2,1]-X[1,2],X[0,2]-X[2,0],X[1,0]-X[0,1]])
    if np.linalg.norm(ex)<1e-6:ex=f0;t=0
    p['upperarm01.'+L]=Rp.T@W1;p['lowerarm01.'+L]=W1.T@F1@_giro(ex,t*.35);p['lowerarm02.'+L]=_giro(ex,t*.65);M=mats(V,p);p['wrist.'+L]=M[o.index(b['wrist.'+L]['parent'])][:3,:3].T@W;return D-D2
def _arma_nas_maos(p,el,frente,sobe=0.,lado=0.,duas=True):
    """el=ângulo do cano; frente/sobe/lado=onde fica o cabo a partir do meio dos ombros, em dm"""
    from hum import mats,molde,rig,palma,empunha
    V=molde(P_['heroi']['corpo']);o,b,j,_=rig();J=lambda x:V[j[b[x]['head']]].mean(0);M=mats(V,p);w=lambda x:(lambda m:m[:3,:3]@J(x)+m[:3,3])(M[o.index(b[x]['parent'])]);C=(w('upperarm01.L')+w('upperarm01.R'))/2
    e=math.radians(el);F=np.array([0,math.sin(e),math.cos(e)]);U=np.array([0,math.cos(e),-math.sin(e)]);S_=np.array([1.,0,0]);G=C+F*frente+np.array([lado,sobe,0]);g,f_,u_,n_=empunha(V)
    import json;E_=np.stack([F,U,S_],1);qd,qe=json.load(open('mao_d.json')),json.load(open('mao_e.json'))
    WR=E_@np.stack([f_,u_,n_],1).T;fal=_poe(p,'R',WR,G-WR@(g-J('wrist.R')),.8);maos(p,True)
    for n_a,m_ in qd['R'].items():p[n_a]=np.array(m_)
    if duas:
        WL=E_@np.array(qe['A']);fal=max(fal,_poe(p,'L',WL,G+E_@np.array(qe['t'])-WL@(np.array(qe['C0'])-J('wrist.L')),1.0))
        for n_a,m_ in qe['R'].items():p[n_a]=np.array(m_)
    return fal
def arma_nas_maos(p,el,frente,sobe=0.,lado=0.,duas=True):
    """traz a arma para perto até os dois braços alcançarem de verdade a pegada feita no editor"""
    for _ in range(12):
        f=_arma_nas_maos(p,el,frente,sobe,lado,duas)
        if f<.003:return f
        frente-=f*1.05+.01
    print('NAO ALCANCOU',el,frente,f);return f
def aponta_(a,i):
    el={'mira':60-5*i,'tiro':60-5*i,'anda':0}[a];k=a=='tiro'
    if a=='anda':
        import trava;l,r=trava.pernas(P_['heroi']['corpo'],'walk',i/24);L=(l[0],l[1],r[0],r[1]);X=dict(fL=l[2],fR=r[2])
    else:L=(-17,16,13,12);X=dict(abre=3)
    p=corpo_(*L,0,0,0,0,esp=2.5-el*.09-k*1.5,cab=0,tw=0,**X);p['clavicle.L']=(0,0,-2);p['clavicle.R']=(0,0,2);postura(p)
    p['clavicle.L']=(0,-7,-2);p['clavicle.R']=(0,7,2);arma_nas_maos(p,el+(11 if k else 0),5.9-(.5 if k else 0),.40+(.15 if k else 0),-.12)
    from hum import mats,molde,rig # olhar acompanha a mira sem quebrar o pescoço
    V=molde(P_['heroi']['corpo']);o,b,_,_=rig();p['neck01']=p['head']=(0,0,0);M=mats(V,p);W=M[o.index(b['head']['parent'])][:3,:3];c=-math.degrees(math.atan2(-W[2,1],W[1,1]))*-1;at=math.degrees(math.atan2(W[2,1],W[1,1]));qr=-el*.5-at;p['neck01']=(qr*.4,0,0);p['head']=(qr*.6,0,0);return p
def saca_(i):
    """saque da folha do usuário: mão na cintura, tira, aponta da cintura, junta a esquerda no peito, empurra"""
    el,fr,so,la,duas,esp,E=[(-84,4.3,.1,-1.75,0,5,(8,12,74,-26)),(-66,4.0,.35,-1.8,0,5,(20,12,88,-30)),(-8,1.9,-2.7,-1.5,0,4,(30,12,96,-34)),(2,3.3,-1.0,-.5,1,3.4,None),(0,4.9,.15,-.2,1,2.8,None)][i]
    p=corpo_(-14,15,11,12,0,0,0,0,esp=esp,cab=0,tw=0,abre=2);p['clavicle.L']=(0,0,-2);p['clavicle.R']=(0,0,2);postura(p)
    if not duas:bracos(p,L=E,R=(0,10,40,0))
    arma_nas_maos(p,el,fr,so,la,bool(duas));return p
def recarga(i):
    """recarga: a direita segura a arma perto do peito, a esquerda desce ao cinto, volta com o pente e bate por baixo"""
    from hum import mats,molde,rig
    w=(.12,.6,1,1,.6,.22,0,0)[i];el=(12,20,22,22,22,20,27,6)[i];fr=(5.0,4.3,4.1,4.1,4.1,4.1,4.2,5.2)[i];so=(-.1,-.5,-.6,-.6,-.6,-.6,-.4,.2)[i]
    p=corpo_(-16,16,12,12,0,0,0,0,esp=3,cab=0,tw=0,abre=2);p['clavicle.L']=(0,-5,-2);p['clavicle.R']=(0,5,2);postura(p);arma_nas_maos(p,el,fr,so,-.3,True)
    if w:
        V=molde(P_['heroi']['corpo']);o,b,j,_=rig();M=mats(V,p);J=lambda q,L:(lambda m:m[:3,:3]@V[j[b[q+'.'+L]['head']]].mean(0)+m[:3,3])(M[o.index(b[q+'.'+L]['parent'])])
        g=J('wrist','L');W=M[o.index('wrist.L')][:3,:3];cinto=(J('upperarm01','L')+J('upperarm01','R'))/2+np.array([1.75,-4.5,1.35]);alvo=g*(1-w)+cinto*w+np.array([0,-.25*math.sin(math.pi*w),.5*math.sin(math.pi*w)]);_poe(p,'L',_giro(np.array([1.,0,0]),62*w)@W,alvo,1.)
    for k,q in(('neck01',3),('head',5)):p[k]=(q+5*w,0,0)
    return p
def estocada(i):
    """golpe de faca em 18 quadros: sai do repouso, carrega o quadril para trás, estoca com o passo, segura e volta ao repouso"""
    from corrida import curva
    # tempo, coxa E, joelho E, coxa D, joelho D, tronco, giro, D(braço,abre,ante,abre), E(idem), punho, inclinação do corpo
    K=[[0,-9,11,8,9,2,-2, 5,14,38,0, 12,13,50,-8, 62,1],[2,-12,20,14,20,1,-14, -22,17,58,-2, 34,12,96,-22, 66,3],[4,-13,24,18,26,0,-22, -48,18,62,-2, 44,12,108,-26, 66,4],[5.4,-20,24,20,22,0,-18, -40,17,62,-2, 40,13,104,-25, 66,6],
       [7,-38,34,27,12,3,12, 36,9,62,-5, 0,17,74,-12, 66,12],[8,-41,39,29,12,4,19, 52,6,62,-5, -16,18,60,-8, 66,14],[9.4,-38,37,27,14,3,14, 46,7,62,-5, -8,17,60,-8, 66,12],[10.6,-20,22,16,12,2,3, 20,13,48,-2, 6,14,34,-3, 63,5],[12,-8,10,7,8,1,-1, 5,14,28,3, 6,13,20,2, 60,0]]
    t=i*2/3;v=[float(curva([(k[0],k[c]) for k in K],t)) for c in range(1,len(K[0]))];p=corpo_(v[0],max(2,v[1]),v[2],max(2,v[3]),0,0,0,0,esp=v[4],cab=-v[15]*.7,tw=v[5]);p['spine05']=(v[15],0,0);p['clavicle.L']=(0,0,-2);p['clavicle.R']=(0,0,2);postura(p)
    bracos(p,R=tuple(v[6:10]),L=tuple(v[10:14]))
    from hum import molde,palma
    k_,d_,n_=palma(molde(P_['heroi']['corpo']),'R');p['wrist.R']=_giro(np.cross(d_,-k_),v[14]-26);p['_arma']='punho';return p
def heroi(a,i):
    if a in('mira','tiro','anda'):return aponta_(a,i)
    if a=='saca':return saca_(i)
    if a=='rec':return recarga(i)
    if a=='atk':return estocada(i)
    p=_heroi(a,i)
    if a=='die':
        if i<=2:maos(p,True);p['_arma']='punho'
        return p
    if a in('idle','walk','run'):return p
    if a=='atk':return estocada(i)
    # mesmas costas retas nos outros movimentos, sem mexer para onde os braços apontam
    from hum import molde,mats,rig,palma
    V=molde(P_['heroi']['corpo']);o,b,j,_=rig();ix={L:o.index(b['upperarm01.'+L]['parent']) for L in'LR'};M=mats(V,p);velho={L:M[ix[L]][:3,:3] for L in'LR'};postura(p);M=mats(V,p)
    for L in'LR':
        r=p.get('upperarm01.'+L,np.eye(3));r=r if isinstance(r,np.ndarray) else R(r);p['upperarm01.'+L]=M[ix[L]][:3,:3].T@velho[L]@r
    if a in('atk','jump','hurt'):k_,d_,n_=palma(V,'R');p['wrist.R']=_giro(np.cross(d_,-k_),40);maos(p,True);p['_arma']='punho'
    return p
Q=dict(heroi=[('idle',8),('walk',24),('run',24),('atk',18),('jump',2),('hurt',6),('die',17),('solto',1),('mira',24),('tiro',24),('anda',24),('saca',5),('rec',8)],morto=[('idle',8),('walk',24),('atk',10),('hurt',1),('die',13)]);Q['morta']=Q['morto']
base_={k:dict(v) for k,v in GENTE.items()}
roupa.tex('female_casualsuit01','tex/morta.png',(.42,.36,.34),(.17,.19,.23),seed=7)
def detetive():
    d=macho(.5,-.2,'young');y=[k for k in d if k.endswith('caucasian-male-young')][0];d[y]=.62;d[y.replace('young','old')]=.38
    d.update({'head/head-fat-decr':.45,'head/head-oval':.3,'head/head-rectangular':.3,'head/head-scale-vert-incr':.3,'head/head-scale-horiz-decr':.25,
     'forehead/forehead-temple-decr':.55,'forehead/forehead-trans-backward':.6,'head/head-diamond':.25,'chin/chin-cleft-incr':.35,'eyebrows/eyebrows-trans-down':.45,'eyebrows/eyebrows-trans-forward':.2,'eyebrows/eyebrows-angle-down':.15,
     'chin/chin-prominent-incr':.3,'chin/chin-height-incr':.35,'chin/chin-triangle':.2,'chin/chin-bones-incr':.3,'chin/chin-jaw-drop-incr':.2,
     'nose/nose-scale-vert-incr':.2,'nose/nose-greek-incr':.9,'_raiz':.055,'nose/nose-scale-depth-decr':.15,'nose/nose-width1-incr':.45,'nose/nose-width2-incr':.25,'nose/nose-width3-incr':.4,'nose/nose-point-width-incr':.75,'nose/nose-volume-incr':.2,'nose/nose-hump-incr':.15,'nose/nose-point-up':.3,'nose/nose-flaring-incr':.35,'nose/nose-septumangle-decr':.2,
     'mouth/mouth-scale-horiz-incr':.35,'mouth/mouth-lowerlip-volume-incr':.3,'mouth/mouth-lowerlip-height-incr':.05,'mouth/mouth-upperlip-volume-incr':.45,'mouth/mouth-upperlip-height-incr':.2,'mouth/mouth-cupidsbow-incr':.5,'mouth/mouth-angles-down':.25,'mouth/mouth-lowerlip-middle-up':.6,'mouth/mouth-lowerlip-ext-up':.5,'mouth/mouth-upperlip-middle-down':.45,'mouth/mouth-upperlip-ext-down':.4,'mouth/mouth-laugh-lines-in':.7,'mouth/mouth-trans-down':.15})
    for l in 'lr':d.update({f'cheek/{l}-cheek-bones-incr':.65,f'cheek/{l}-cheek-volume-decr':.6,f'cheek/{l}-cheek-inner-decr':.45,f'cheek/{l}-cheek-trans-up':.2,**{f'eyes/{l}-eye-height{k}-decr':.4 for k in(1,2,3)},f'eyes/{l}-eye-push1-in':.35,f'eyes/{l}-eye-eyefold-down':.75,f'eyes/{l}-eye-bag-incr':.7,f'eyes/{l}-eye-bag-out':.4,f'eyes/{l}-eye-corner1-down':.3,f'eyes/{l}-eye-scale-decr':.15})
    return dict(corpo=d,pele='middleage_lightskinned_male_diffuse',rala=1,barba=.8,corb=(.07,.058,.05),bigode=(.13,.105,.085),gris=1.,pecas=comum(10,'short04')+R1('male_casualsuit05')+S1('shoes03'),tex={},cor=dict(cabelo=(.5,1,1.75,(1,.7,.48)),pele=(.49,1.12,1.02,(1.05,.87,.77))),sujo={},olhos='grey')
P_=dict(heroi={**detetive(),'liso':1,'arma':(0,-.55,.84)},
 morto={**base_['morto'],'corpo':macho(.1,-.6,'old'),'pecas':comum(5,'short02')+R1('male_casualsuit04')+S1('shoes03'),'cor':dict(pele=(.55,.42,.72,(1,.95,.8)),cabelo=(.5,.4,.16),sapato=(.5,.5,.5))},
 morta={**base_['mulher'],'corpo':femea('old',.8),'pele':'old_lightskinned_female_diffuse','pecas':comum(3,'bob01')+R1('female_casualsuit01')+S1('shoes01'),'tex':{'roupa':'tex/morta.png'},'cor':dict(pele=(.55,.4,.74,(1,.95,.82)),cabelo=(.5,.6,.5),sapato=(.5,.6,.2)),'sujo':dict(roupa=sang,pele=(.12,.016,.014))})
W_,H_=124,104
def quadro(n,a,i,spp=36,arq=None):
    if a=='solto': # machado sozinho, deitado, no meio do quadro
        from ren import machado
        limpa();machado((np.array([0,10.95,-3.]),np.eye(4)),0,.1,math.radians(66),0,0,(0,0,1));luzes(5,.36);cam(W_,H_,0,H_/2/42-6/42,W_/42,5,spp,elev=4);bpy.context.scene.render.threads_mode='FIXED';bpy.context.scene.render.threads=1;rende(arq or f'an/{n}_{a}_{i}.png');return
    limpa();_quem[0]=n;o=dict(P_[n]);o['pose']=(heroi if n=='heroi' else morto)(a,i);
    _a=o['pose'].pop('_arma',None)
    if _a:o['arma']=_a
    _c=o['pose'].pop('_chao',None)
    if _c is not None:o['chao']=_c
    if a=='die' and n=='heroi' and i>2:o.pop('arma') # largou o machado
    if a in('mira','tiro','saca','rec','anda'):o.pop('arma');o['costas']=1;o['pistola']={'mira':60-5*i,'tiro':60-5*i+16,'anda':0,'saca':-38,'rec':20}[a]
    if a=='saca' and i==0:o.pop('pistola') # a mão ainda está entrando no paletó
    dx=.42 if a=='die' and n!='heroi' and i>3 else 0
    por(o,dx,0,66);luzes(5,.36);cam(W_,H_,0,H_/2/42-6/42,W_/42,5,spp,elev=4);bpy.context.scene.render.threads_mode='FIXED';bpy.context.scene.render.threads=1;rende(arq or f'an/{n}_{a}_{i}.png')
if __name__=='__main__':
    k,m=int(sys.argv[1]),int(sys.argv[2]);L=[(n,a,i) for n in Q for a,c in Q[n] for i in range(c)]
    if len(sys.argv)>3:L=[(n,a,i) for n,a,i in L if f'{n}_{a}_{i}' in sys.argv[3].split(',')]
    for q in L[k::m]:quadro(*q)
