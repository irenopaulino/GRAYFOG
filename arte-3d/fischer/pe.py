# deslocamento do pé apoiado entre quadros, visto de lado, contra o que o corpo anda no chão (pontos do mundo)
import cv2,numpy as np
for n,a,c in[('heroi','walk',61.39),('heroi','anda',61.39),('heroi','run',104),('morto','walk',44.51),('morta','walk',39.53)]:
    M=[]
    for k in range(12):
        s=cv2.imread(f'g3/an/{n}_{a}_{k}_4.png',-1);s=cv2.resize(s,(496,576),interpolation=cv2.INTER_AREA);m=s[:,:,3]>128;M.append(m)
    ch=max(np.where(m.any(1))[0].max() for m in M);D=[]
    for k in range(12):
        A,B=[M[q%12][ch-14:ch+1].astype(np.float32) for q in(k,k+1)]
        if A.sum()<250 or B.sum()<250:continue
        d=max(range(0,60),key=lambda d:(A[:,d:]*B[:,:496-d]).sum());ov=(A[:,d:]*B[:,:496-d]).sum()/min(A.sum(),B.sum())
        if ov>.6:D.append(d/4)
    print(n,a,'corpo anda',round(c/12,2),'por quadro; pé recua',np.round(np.median(D),2) if D else None,'casos',D)
