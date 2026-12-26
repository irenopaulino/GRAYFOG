"""uso do preto: so na fresta onde uma peca faz sombra funda na outra e na sola. o resto do traco vira o tom escuro do proprio pano"""
import numpy as np,cv2
PANO=[3,5,6,10,11,12]
def v(a,dy,dx,f=0):
    b=np.pad(a,1,constant_values=f);return b[1+dy:b.shape[0]-1+dy,1+dx:b.shape[1]-1+dx]
V8=[(0,1),(0,-1),(1,0),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1)]
LZ=[[((.55,.55,.62),.95)],[((.3,.7,.6),.45),((.95,-.1,.25),1.15)],[((.3,.7,.6),.45),((-.95,-.1,.25),1.15)]]
LM=None
def preto(f,lim=-.27,limpa=True):
    global LM
    if LM is None:
        import acaba15;LM=np.array(acaba15.LIM)
    M,tom,S,des=[np.array(a) for a in f[:4]];ch=M>0;pn=np.isin(M,PANO);t0=pn&(tom==0)
    fora=~(v(ch,0,1)&v(ch,0,-1)&v(ch,1,0)&v(ch,-1,0))
    sola=t0&(M%6==0)&~v(ch,1,0)&(M!=10)
    w=pn.astype(np.float32);d_=np.where(pn&~t0,des,0).astype(np.float32);n=cv2.blur((pn&~t0).astype(np.float32),(5,5))+1e-4;viz=cv2.blur(d_,(5,5))/n      # quanto de sombra ja tem em volta
    fr=t0&~fora&(viz<lim)
    q,l,st,_=cv2.connectedComponentsWithStats(fr.astype(np.uint8),connectivity=8)
    for i in range(1,q):
        if st[i,4]<3:fr[l==i]=False
    fica=fr|sola;sai=t0&~fica
    tom[sai]=9;des[sai&~fora]=np.minimum(des,viz)[sai&~fora]-.26;des[sai&fora]=np.minimum(des,viz)[sai&fora]-.10
    # ponto solto: um ponto que fica em tom diferente de todos os vizinhos da mesma peca vira a media deles
    if limpa:
        for _ in range(2):
            for lz in LZ:
                F=.30+des
                for d,fo in lz:d=np.array(d,float);d=d/np.linalg.norm(d);F=F+np.clip(S@d,0,1)*fo
                nv=(F[...,None]>LM[M]).sum(2);nv[tom!=9]=9
                viz4=[(v(M,*d)==M)&(v(tom,*d,0)==9) for d in V8];n_=sum(viz4);ig=sum(q&(v(nv,*d)==nv) for q,d in zip(viz4,V8))
                so=pn&(tom==9)&(n_>=4)&(ig<=1)
                des[so]=(sum(q*v(des,*d) for q,d in zip(viz4,V8))/np.maximum(n_,1))[so];md=np.stack([sum(q*v(S[...,c],*d) for q,d in zip(viz4,V8))/np.maximum(n_,1) for c in range(3)],-1);S[so]=md[so]
    return (M,tom.astype(f[1].dtype),S,des.astype(f[3].dtype),*f[4:])
