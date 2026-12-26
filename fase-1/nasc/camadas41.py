# de cada pintura: cor clara, cor escura e o degrade entre elas (limiar de 0 a 1 em 12 passos)
import numpy as np,sys,io,contextlib
from PIL import Image
N=12;TH=[(i+.5)/N for i in range(N)];yy_,xx_=np.mgrid[0:318,0:705]
def fecha(L,nome):
    L=np.stack(L).astype(np.int16);lu=L.sum(3);a=L[0];b=L[-1]     # limiar baixo ... alto
    if lu[0].sum()>lu[-1].sum():pass
    da=np.abs(L-a[None]).sum(3);db=np.abs(L-b[None]).sum(3);f=(da<db).mean(0);f=np.where((a==b).all(2),0,f)   # quanto da cor "a"
    Image.fromarray(a.astype(np.uint8)).save(f'cam41/{nome}_a.png',optimize=True);Image.fromarray(b.astype(np.uint8)).save(f'cam41/{nome}_b.png',optimize=True)
    Image.fromarray((f*N).round().astype(np.uint8)*20).save(f'cam41/{nome}_f.png',optimize=True)
    er=(np.where((da<=db),da,db)>0).mean();return nome,round(float(er)*100,1)
def comodo(Q):
    s=open('comodo41b.py').read();G={'__name__':'x'};exec(compile(s,'c','exec'),G);O={'s':[],'l':[],'a':[]}
    for t in TH:
        G['B4']=np.full((318,705),t)
        S=G['monta'](Q)[0];L_=G['monta'](Q,0,1)[0];k=S.sum(2)>L_.sum(2);L_[k]=S[k];O['s'].append(S);O['l'].append(L_);O['a'].append(G['monta'](Q,1)[0])
    return[fecha(v,f'{Q}_{k}') for k,v in O.items()]
def sala(j):
    s=open('sala41b.py').read();s=s[:s.index("if __name__=='__main__'")];G={'__name__':'x'};exec(compile(s,'s','exec'),G);O=[]
    for t in TH:
        G['B4']=np.full((318,705),t)
        if j<3:G['LANT']=0;O.append(G['monta']((0.,.16,.34)[j])[0])
        else:
            G['LANT']=0;S=G['monta'](0.)[0];G['LANT']=1;L_=G['monta'](0.)[0];k=S.sum(2)>L_.sum(2);L_[k]=S[k];O.append(L_)
    return[fecha(O,'sala_'+'012l'[j])]
if __name__=='__main__':
    import os;from concurrent.futures import ProcessPoolExecutor;os.makedirs('cam41',exist_ok=True)
    with ProcessPoolExecutor(4) as ex:
        R=[ex.submit(comodo,q) for q in('corredor','quarto','cozinha','porao','escritorio')]+[ex.submit(sala,3)]+[ex.submit(sala,j) for j in range(3)]
        for r in R:print(r.result())
