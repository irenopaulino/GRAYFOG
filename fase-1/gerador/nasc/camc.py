"""casa -> escala do jogo: peca dona de cada ponto e luz de cada fonte"""
import OpenEXR,numpy as np,cv2,json,sys
from PIL import Image
W,H=705,318;FINO={'cortina','cabide','caixilho','ferro','escada','livros'}
le=lambda p:{k.split('.',1)[-1]:v.pixels for q in OpenEXR.File(p).parts for k,v in q.channels.items()}
def faz(Q):
    A=le(f'../mod/r/c_{Q}_base.exr');G=['']+json.load(open(f'../mod/r/c_{Q}.json'));I=np.round(A['Object Index.X']).astype(int);h,w=I.shape;cel=((np.arange(h)*H//h)[:,None]*W+(np.arange(w)*W//w)).ravel();key=cel*8192+I.ravel();u,c=np.unique(key,return_counts=True);pc,ob=u//8192,u%8192
    cc=c*np.array([0]+[1.7 if g in FINO else 1. for g in G[1:]])[ob];o=np.lexsort((cc,pc));ult=np.r_[pc[o][1:]!=pc[o][:-1],True];D=ob[o[ult]].reshape(H,W);N=np.array(G)[D].astype('U12');O=dict(D=D,nomes=N)
    AL=A['Diffuse Color'][...,:3].reshape(-1,3);n=len(G);k=np.bincount(I.ravel(),minlength=n)+1e-6;O['AL']=np.stack([np.bincount(I.ravel(),AL[:,i],minlength=n)/k for i in range(3)],1)[D]
    for l in('ceu','lamp'):
        B=le(f'../mod/r/c_{Q}_{l}.exr');J=np.round(B['Object Index.X']).astype(int);h,w=J.shape;cy=np.arange(h)*H//h;cx=np.arange(w)*W//w;ig=J==D[cy][:,cx];P=np.zeros((H,W));np.add.at(P,(cy[:,None],cx[None]),ig*1.)
        for nm in('Direct','Indirect'):
            L=np.minimum(B['Diffuse '+nm][...,:3],30).mean(2);S=np.zeros((H,W));np.add.at(S,(cy[:,None],cx[None]),L*ig);va=P<.5;S=S/np.maximum(P,1)
            for _ in range(4):
                if not va.any():break
                q=cv2.blur(np.where(va,0,S).astype(np.float32),(3,3));m_=cv2.blur((~va).astype(np.float32),(3,3));m=va&(m_>0);S[m]=q[m]/m_[m];va&=~m
            O[f'{l}_{nm[0]}']=S.astype(np.float32)
    np.savez(f'r15/c_{Q}.npz',**O);return Q
if __name__=='__main__':
    T=Image.new('RGB',(1410,318*5))
    for i,Q in enumerate(('corredor','quarto','cozinha','porao','escritorio')):
        faz(Q);Z=np.load(f'r15/c_{Q}.npz');D=Z['D'];r=np.random.default_rng(1).integers(60,255,(9000,3));T.paste(Image.fromarray(r[D].astype(np.uint8)),(0,i*318));L=Z['ceu_D']+Z['ceu_I'];M=Z['lamp_D']+Z['lamp_I'];I=np.stack([M/np.percentile(M,97),L/np.percentile(L,97)*.6,L/np.percentile(L,97)],2);T.paste(Image.fromarray((np.clip(I,0,1)**.45*255).astype(np.uint8)),(705,i*318));print(Q,sorted(set(Z['nomes'].ravel())))
    T.save('r15/pt.png')
