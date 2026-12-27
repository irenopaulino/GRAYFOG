import sys;AR=sys.argv[1:];sys.argv=['x']
from anim import *;import anim
import pickle
MV,MD=pickle.load(open('../../dados1/nasc/r15/movs.pkl','rb'))
def pega(a,i):
    if a in MD and a!='atk':
        x=MV[MD[a][0]+i%MD[a][1]];p,c=x if isinstance(x,tuple) else (x,None);p=dict(p);p['_arma']='punho';p['_chao']=c;return p
    return heroi(a,i)
def noite():
    mundo((.42,.58,.68),.55)
    luz('SUN',(46,0,48),3.6,(.80,.92,1.),.08)      # ceu do lago, da frente e da direita
    luz('SUN',(62,0,160),7.0,(.62,.85,.95),.05)    # contorno frio por tras
    luz('SUN',(82,0,-75),1.0,(1.,.66,.36),.05)     # farol, baixo, da esquerda
def alta(a,i,g,arq,res=6,spp=40,el=4,larg=None):
    limpa();anim._quem[0]='heroi';o=dict(P_['heroi']);o['pose']=pega(a,i);_a=o['pose'].pop('_arma',None)
    if _a:o['arma']=_a
    _c=o['pose'].pop('_chao',None)
    if _c is not None:o['chao']=_c
    if a=='die' and i>2:o.pop('arma')
    if a in('mira','tiro','anda','saca','rec'):o.pop('arma',None);o['costas']=1;o['pistola']=0
    if os.environ.get('NOITE') and a in('idle','walk'):o.pop('arma',None)
    por(o,0,0,g);(noite() if os.environ.get('NOITE') else luzes(5,.36));cam(124,104,0,(52-6)/42,124/42,res,spp,elev=el);s=bpy.context.scene;s.render.threads_mode='FIXED';s.render.threads=1;s.cycles.use_denoising=False;rende(arq)
if __name__=='__main__':
  for q in AR:
      a,i,g=q.split(',');alta(a,int(i),float(g),f"an/{'noite' if os.environ.get('NOITE') else 'alta'}_{a}_{i}.png")
