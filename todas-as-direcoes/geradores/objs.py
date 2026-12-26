import sys,os;sys.path.insert(0,os.getcwd());NO_=sys.argv[1:];sys.argv=['x']
from mapa_cena import *
import mapa_cena
# mesma câmera do boneco: 35 graus. Guarda onde fica o pé (0,0,0) na imagem
def fim35(nome,w,h,ay,spp=24):
    e=math.radians(20);cam(w,h,0,(ay-h/2)/42/math.cos(e),w/42,3,spp,elev=20);s=bpy.context.scene;s.render.threads_mode='FIXED';s.render.threads=1;rende(f'g3/ob/{nome}.png')
def capta(f,troca):
    def novo(nome,w,h,*a):
        if nome in troca:fim35(nome,*troca[nome])
    mapa_cena.fim=novo;mapa_cena.camada;f()
def tronco():
    zera();T=bpy.data.objects.new('t',None);bpy.context.collection.objects.link(T);T.rotation_euler[2]=math.radians(-24);md=madeira('b',(.03,.02,.015),(.17,.11,.07),esc=(1.2,8,8));cl_=madeira('c',(.22,.13,.07),(.50,.34,.20),esc=(9,9,9))
    cilindro(T,(0,0,.24),.24,2.2,md,(0,90,0))
    for s in(-1,1):cilindro(T,(s*1.1,0,.24),.225,.02,cl_,(0,90,0));cilindro(T,(s*1.112,0,.24),.13,.01,madeira('c2',(.15,.09,.05),(.36,.23,.13)),(0,90,0))
    cilindro(T,(-.45,0,.60),.055,.42,md,(0,-18,0));cilindro(T,(.35,-.24,.42),.05,.38,md,(48,14,0));luz_mapa(1.15);fim35('tronco',120,96,60)
def pinho(k):
    zera();p=pinheiro([12.6,10.4,8.2][k],[2.9,3.3,2.7][k],[3,17,29][k],1,[.10,.05,.02][k],[.42,.46,.44][k]);arvore(list(p),0);luz_mapa();fim35(f'pinho{k}',*[(250,580,535),(270,500,455),(230,410,370)][k],14)
def moita(k):
    zera();g=R(40+k);cap=tomado('capim',CAP)
    if k<3:
        f=mato(-.45,.45,-.35,.35,900,.34,60+k,dentro=lambda X,Y,g:(X/.42)**2+(Y/.3)**2<g.uniform(.2,1,len(X)));malha('t',*f[:2],cap,f[2])
    if k==3:[folhagem(samambaia,i,g.uniform(-.2,.2),g.uniform(-.15,.15),0,.75,g.uniform(0,6),SAM) for i in range(3)]
    if k==4:[folhagem(arbusto,i,g.uniform(-.25,.25),g.uniform(-.2,.2),0,.8,g.uniform(0,6),ARB) for i in range(3)]
    if k==5:[folhagem(arbusto,i,g.uniform(-.6,.6),g.uniform(-.4,.4),0,1.1,g.uniform(0,6),ARB) for i in range(4)]
    luz_mapa(1.1);fim35(f'moita{k}',*((120,96,66) if k==5 else (72,64,44)))
for n in NO_:
    if n=='objs':capta(objs,{'barril':(48,60,44),'caixa':(76,70,48),'poste':(110,390,365)})
    elif n[:5]=='pinho':pinho(int(n[5]))
    elif n[:5]=='moita':moita(int(n[5]))
    else:globals()[n]()
