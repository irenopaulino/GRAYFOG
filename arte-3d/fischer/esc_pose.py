import sys;AR=sys.argv[1:];sys.argv=['x']
from anim import *;import anim,arma9,escopeta,ren,cv2
from anim import _arma_nas_maos,_poe,_giro
from alta import noite
def pose_esc(el,frente=2.95,sobe=-.62,lado=-.95,maoE=2.6,cinto=0.):
    p=corpo_(-17,16,13,12,0,0,0,0,esp=3.5-el*.08,cab=0,tw=-16,abre=3);p['clavicle.L']=(0,-9,-2);p['clavicle.R']=(0,3,4);postura(p)
    from hum import mats,molde,rig,palma,empunha
    V=molde(P_['heroi']['corpo']);o,b,j,_=rig();J=lambda x:V[j[b[x]['head']]].mean(0);qe=json.load(open('mao_e.json'));qd=json.load(open('mao_d.json'))
    M=mats(V,p);w=lambda x:(lambda m:m[:3,:3]@J(x)+m[:3,3])(M[o.index(b[x]['parent'])]);C=(w('upperarm01.L')+w('upperarm01.R'))/2;e=math.radians(el);F=np.array([0,math.sin(e),math.cos(e)]);U=np.array([0,math.cos(e),-math.sin(e)]);G=C+F*frente+U*sobe+np.array([lado,0,0]);E_=np.stack([F,U,np.array([1.,0,0])],1);g,f_,u_,n_=empunha(V)
    WR=E_@np.stack([f_,u_,n_],1).T@np.eye(3);WR=_giro(np.array([1.,0,0]),0)@WR;a=_poe(p,'R',WR,G-WR@(g-J('wrist.R')),.9)
    for k,m in qd['R'].items():p[k]=np.array(m)
    # esquerda por baixo da bomba, palma para cima
    d0,k0=palma(V,'L')[1],palma(V,'L')[0];n0=palma(V,'L')[2];S_=np.array([1.,0,0]);nw=(U*.8-S_*.6);nw/=np.linalg.norm(nw);dw=F*.55-S_*.5+U*0;dw=dw-nw*(dw@nw);dw/=np.linalg.norm(dw);A=np.stack([np.cross(dw,nw),dw,nw],1)@np.stack([np.cross(d0,n0),d0,n0],1).T
    c0=J('finger3-1.L')*.6+J('wrist.L')*.4;alvo=G+F*maoE+U*.24+S_*.02-nw*.28;alvo=alvo*(1-cinto)+(C+np.array([1.5,-4.4,1.6]))*cinto;b_=_poe(p,'L',A,alvo-A@(c0-J('wrist.L')),1.1)
    Jt=lambda x,e:V[j[b[x][e]]].mean(0);nn=lambda v:v/np.linalg.norm(v)
    for q in(2,3,4,5):
        ax=nn(np.cross(nn(Jt(f'finger{q}-1.L','tail')-Jt(f'finger{q}-1.L','head')),n0))
        for s,t in((1,38),(2,52),(3,30)):p[f'finger{q}-{s}.L']=_giro(ax,t)
    print('falta braco',round(a,2),round(b_,2));M=mats(V,p);W=M[o.index(b['head']['parent'])][:3,:3];at=math.degrees(math.atan2(W[2,1],W[1,1]));qr=-el*.6-at+6;p['neck01']=(qr*.4,0,0);p['head']=(qr*.6,0,8);return p
