import cv2,numpy as np
REF=cv2.imread('../ref.jpg')
def lab(a):return cv2.cvtColor(np.asarray(a,np.float32)/255,cv2.COLOR_BGR2LAB)
def unlab(L):return (cv2.cvtColor(L.astype(np.float32),cv2.COLOR_LAB2BGR)*255).round().clip(0,255).astype(np.uint8)
def fig_px():
    Q=[]
    for n in('perfil','jaqueta','fundo','zumbi','caido'):
        import json;F=json.load(open('../figs.json'))[n];m=np.load(f'../fm_{n}.npy')[:,:,3]>0;Q.append(lab(REF[F['y']:F['y']+F['h'],F['x']:F['x']+F['w']])[m])
    return np.concatenate(Q)
FP=fig_px()
def pix(src,res,cont=.62,K=22,borda=.66,alvo=(6,19,48),seed=1):
    """src: render RGBA; res: amostras por ponto nativo. Curva de claro/escuro e contorno medidos nas figuras da referência"""
    a=src[:,:,3:].astype(np.float32)/255;c=src[:,:,:3].astype(np.float32)*a;h,w=src.shape[0]//res,src.shape[1]//res
    A=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA);C=cv2.resize(c,(w,h),interpolation=cv2.INTER_AREA)/np.maximum(A,1e-3)[...,None];m=A>.42
    L=lab(C.clip(0,255));bl=cv2.GaussianBlur(np.where(m,L[:,:,0],L[:,:,0][m].mean()),(0,0),1.1);L[:,:,0]+=cont*(L[:,:,0]-bl)
    v=L[:,:,0][m];p=np.percentile(v,[8,50,92]);L[:,:,0]=np.interp(L[:,:,0],[0,p[0],p[1],p[2],100],[2,alvo[0],alvo[1],alvo[2],88]);L[:,:,1:]*=1.25
    sh=np.clip((26-L[:,:,0])/26,0,1);L[:,:,1]+=sh*3.2;L[:,:,2]+=sh*1.2
    cv2.setRNGSeed(seed);_,lb,P=cv2.kmeans(L[m].astype(np.float32),K,None,(3,60,.1),4,cv2.KMEANS_PP_CENTERS);o=np.zeros_like(L);o[m]=P[lb[:,0]]
    e=m&~(cv2.erode(np.pad(m,1).astype(np.uint8),np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8))[1:-1,1:-1]>0);rng=np.random.default_rng(seed);n=cv2.resize(rng.random((h//4+1,w//4+1)).astype(np.float32),(w,h),interpolation=cv2.INTER_NEAREST)
    k=e&((n<borda)|(o[:,:,0]<24));o[k]=o[k]*np.array([.28,.5,.4])+np.array([2,0,0])
    return unlab(o),m.astype(np.uint8)
