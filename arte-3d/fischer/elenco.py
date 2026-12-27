from ren import *;import roupa,ren
C='macrodetails/'
def macho(m=.6,peso=0,idade='young',alt=0):
    d={C+f'caucasian-male-{idade}':1,C+f'universal-male-{idade}-maxmuscle-averageweight':m}
    if peso>0:d[C+f'universal-male-{idade}-averagemuscle-maxweight']=peso
    if peso<0:d[C+f'universal-male-{idade}-averagemuscle-minweight']=-peso
    return d
def femea(idade='young',mg=0):return {C+f'caucasian-female-{idade}':1,**({C+f'universal-female-{idade}-averagemuscle-minweight':mg} if mg else {})}
def dedos(k=20):
    p={}
    for f in(2,3,4,5):
        for s in(1,2,3):p[f'finger{f}-{s}.L']=(0,0,-k-f);p[f'finger{f}-{s}.R']=(0,0,k+f)
    for s in(2,3):p[f'finger1-{s}.L']=(-8,0,-12);p[f'finger1-{s}.R']=(-8,0,12)
    return p
def pose(bl=(0,0,-38),br=(0,0,38),al=(16,0,-4),ar=(12,0,4),pl=(-3,0,-3),pr=(3,0,3),kl=4,kr=4,cab=(6,0,0),esp=(2,0,0),ded=20,**k):
    p=dedos(ded);p.update({'upperarm01.L':bl,'upperarm01.R':br,'lowerarm01.L':al,'lowerarm01.R':ar,'upperleg01.L':pl,'upperleg01.R':pr,'lowerleg01.L':(kl,0,0),'lowerleg01.R':(kr,0,0),'foot.L':(-kl-pl[0],0,-pl[2]),'foot.R':(-kr-pr[0],0,-pr[2]),'head':cab,'neck01':(cab[0]*.5,cab[1]*.4,0)})
    for n in('spine04','spine03','spine02'):p[n]=esp
    p.update(k);return p
comum=lambda s,h:[('olho','eyes/low-poly/low-poly'),('sobrancelha','eyebrows/eyebrow%03d/eyebrow%03d'%(s,s))]+([('cabelo','hair/%s/%s'%(h,h))] if h else [])
R1=lambda n:[('roupa',f'clothes/{n}/{n}')];S1=lambda n:[('sapato',f'clothes/{n}/{n}')]
roupa.mul('male_casualsuit05','tex/caco.png',(1.5,1.12,.8));roupa.tex('female_casualsuit01','tex/mulher.png',(.30,.33,.30),(.30,.36,.42));roupa.mul('male_casualsuit01','tex/velho.png',(1.25,.62,.5),1.05,(.62,.6,.5));roupa.tex('male_casualsuit04','tex/morto.png',(.36,.31,.24),(.16,.15,.17));roupa.mul('male_casualsuit03','tex/xadrez.png',(1.6,.8,.7))
lama=(.035,.026,.02);sang=(.06,.012,.01)
GENTE=dict(
 caco=dict(corpo=macho(.8),pose=pose(cab=(10,-10,0),pl=(-6,0,-1),pr=(5,0,5)),pele='middleage_lightskinned_male_diffuse',barba=.85,pecas=comum(1,'short02')+R1('male_casualsuit05')+S1('shoes03'),tex={'roupa':'tex/caco.png'},cor=dict(cabelo=(.5,.8,.12),pele=(.49,1.05,1.12,(1.05,.88,.84))),sujo=dict(roupa=lama)),
 mulher=dict(corpo=femea(mg=.3),pose=pose(cab=(4,14,0),pl=(-10,0,-2),pr=(9,0,3),kr=8,al=(-6,0,0)),pele='young_lightskinned_female_diffuse2',pecas=comum(3,'ponytail01')+R1('female_casualsuit01')+S1('shoes01'),tex={'roupa':'tex/mulher.png'},cor=dict(pele=(.49,1,1,(1.05,.88,.84)),cabelo=(.5,1,.55),sapato=(.5,.8,.4,(1,.85,.7))),sujo=dict(roupa=lama)),
 velho=dict(corpo=macho(.3,.35,'old'),pose=pose(bl=(0,0,-31),br=(0,0,31),esp=(5,0,0),**{'clavicle.L':(0,0,-9),'clavicle.R':(0,0,9)},cab=(2,0,0),pl=(-2,0,1),pr=(2,0,-1),kl=8,kr=8),pele='old_lightskinned_male_diffuse',barba=.55,corb=(.42,.4,.37),pecas=comum(5,None)+R1('male_casualsuit01')+S1('shoes01')+[('chapeu','clothes/fedora01/fedora')],tex={'roupa':'tex/velho.png'},cor=dict(pele=(.49,1.05,1.05,(1.05,.88,.84)),cabelo=(.5,.1,1.7),chapeu=(.5,1.6,.55,(1,.75,.5)),sapato=(.5,.6,.13,(1,.85,.7))),sujo=dict(roupa=lama)),
 morto=dict(corpo=macho(.1,-.75,'old'),pose=pose(bl=(-64,0,-44),br=(-30,0,42),al=(-4,0,0),ar=(10,0,0),esp=(13,0,0),cab=(-14,-34,14),pl=(-16,0,0),pr=(16,0,2),kl=14,kr=20,ded=9),pele='old_lightskinned_male_diffuse2',pecas=comum(5,'long01')+R1('male_casualsuit04')+S1('shoes03'),tex={'roupa':'tex/morto.png'},cor=dict(pele=(.53,.5,.8,(1,.9,.72)),cabelo=(.52,.75,2.6,(1,.9,.55)),sapato=(.5,.5,.5)),sujo=dict(roupa=sang,pele=(.12,.016,.014))),
)
def luzes(k=5,amb=.3):mundo((.36,.55,.62),amb);luz('SUN',(46,0,46),k,(1,.88,.72),.03);luz('SUN',(60,0,-130),1.4,(.6,.85,.95),.1)
