import sys,os;sys.path.insert(0,os.getcwd());ARGS=sys.argv[1:];sys.argv=['x']
from anim import *
import anim,cv2
EL=20;W2,H2,AY2=124,144,94
G9=[22.5*k for k in range(9)];G5=[45*k for k in range(5)];G33=[5.625*k for k in range(33)]
F=dict(heroi=[('idle',[0,2,4,6],G9),('walk',list(range(0,24,2)),G9),('run',list(range(0,24,2)),G9),('atk',[0,4,7,10,12,14,16],G9),('mira',[12],G33),('tiro',[12],G33),('anda',list(range(0,24,2)),G9),('rec',[1,3,5,7],G9),('saca',[1,3],G9),('hurt',[1,3],G9),('die',[1,3,5,7,9,11,13,14,16],G5)])
F['morto']=[('idle',[0,4],G9),('walk',list(range(0,24,2)),G9),('atk',[1,3,5,6,8],G9),('hurt',[0],G9),('die',[0,2,4,6,8,9,10,12],G5)];F['morta']=F['morto']
def baixo(p):
    s=cv2.imread(p,-1);return np.where((s[:,:,3]>128).sum(1)>3)[0].max()*104/s.shape[0]
def um(n,a,i,g,arq):
    limpa();anim._quem[0]=n;o=dict(P_[n]);o['pose']=(heroi if n=='heroi' else morto)(a,i);_a=o['pose'].pop('_arma',None)
    if _a:o['arma']=_a
    _c=o['pose'].pop('_chao',None)
    if _c is not None:o['chao']=_c
    if a=='die' and n=='heroi' and i>2:o.pop('arma')
    if a in('mira','tiro','anda','rec','saca'):o.pop('arma',None);o['costas']=1;o['pistola']={'rec':20,'saca':-38,'tiro':16}.get(a,0)
    por(o,0,0,g)
    if a=='die' and i<(14 if n=='heroi' else 9):
        d=max(0,baixo(f'an/{n}_die_0.png')-baixo(f'an/{n}_die_{i}.png'))/42
        for ob in bpy.context.scene.objects:
            if ob.type=='MESH':ob.location.z-=d
    luzes(5,.36);cam(W2,H2,0,(AY2-H2/2)/42/math.cos(math.radians(EL)),W2/42,2.5 if 0 else 3,12,elev=EL);s=bpy.context.scene;s.render.threads_mode='FIXED';s.render.threads=1;rende(arq)
if __name__=='__main__':
    L=[(n,a,k,i,j,g) for n in F for a,q,G in F[n] for k,i in enumerate(q) for j,g in enumerate(G)]
    L=[t for t in L if not os.path.exists(f'g3/an/{t[0]}_{t[1]}_{t[2]}_{t[4]}.png')] if not ARGS[2:] else [t for t in L if f'{t[0]}_{t[1]}_{t[2]}_{t[4]}' in ARGS[2].split(',')]
    L.sort(key=lambda t:hash((t[2],t[4],t[1]))%97 if 0 else (t[2]*7+t[4])%13)
    print(len(L),flush=True)
    for n,a,k,i,j,g in L[int(ARGS[0])::int(ARGS[1])]:
        p=f'g3/an/{n}_{a}_{k}_{j}.png'
        if not os.path.exists(p) or ARGS[2:]:um(n,a,i,g,p)
