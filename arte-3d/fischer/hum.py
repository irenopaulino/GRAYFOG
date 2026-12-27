import math
import numpy as np,json,os,glob,functools
D='deb/x/usr/share/makehuman/data/';G='mh/makehuman/data/'
@functools.lru_cache(None)
def base():
    V=[];T=[];F=[];FT=[];g='';
    for l in open(G+'3dobjs/base.obj'):
        p=l.split()
        if not p:continue
        if p[0]=='v':V.append([float(x) for x in p[1:4]])
        elif p[0]=='vt':T.append([float(x) for x in p[1:3]])
        elif p[0]=='g':g=p[1]
        elif p[0]=='f' and g=='body':
            q=[x.split('/') for x in p[1:]];F.append([int(x[0])-1 for x in q]);FT.append([int(x[1])-1 for x in q])
    return np.array(V),np.array(T),np.array(F),np.array(FT)
@functools.lru_cache(None)
def target(n):
    z=_Z();a='targets/'+n;d=z[a+'.vector'].astype(float);d=d*(1e-3 if z[a+'.vector'].dtype.kind=='i' else 1);return z[a+'.index'].astype(int),d
@functools.lru_cache(None)
def _Z():
    return np.load(D+'targets.npz')
def molde(ts):
    V=base()[0].copy()
    for n,w in ts.items():
        if n=='_raiz':continue
        i,d=target(n);V[i]+=d*w
    if ts.get('_raiz'):
        _o,b_,j_,_t=rig();e=V[j_[b_['eye.L']['head']]].mean(0);q=np.exp(-(np.abs(V[:,0])/.19)**2.6)*np.exp(-((V[:,1]-e[1]+.08)/np.where(V[:,1]>e[1]-.08,.2,.4))**2)*(V[:,2]>e[2]);V[:,2]+=ts['_raiz']*q
    return V
@functools.lru_cache(None)
def rig():
    s=json.load(open(G+'rigs/default.mhskel'));w=json.load(open(G+'rigs/default_weights.mhw'))['weights'];b=s['bones'];o=[]
    def add(n):
        if n in o:return
        if b[n]['parent']:add(b[n]['parent'])
        o.append(n)
    for n in b:add(n)
    W=np.zeros((len(base()[0]),len(o)),np.float32)
    for k,v in w.items():
        for i,x in v:W[int(i),o.index(k)]=x
    s0=W.sum(1,keepdims=True);W=np.where(s0>0,W/np.maximum(s0,1e-6),0);W[s0[:,0]==0,o.index('root')]=1
    return o,b,s['joints'],W
def R(r):
    if isinstance(r,np.ndarray):return r
    x,y,z=np.radians(r);cx,sx,cy,sy,cz,sz=np.cos(x),np.sin(x),np.cos(y),np.sin(y),np.cos(z),np.sin(z)
    return np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])
def mats(V,pose):
    o,b,j,W=rig();M={}
    for n in o:
        h=V[j[b[n]['head']]].mean(0);A=np.eye(4);r=R(pose.get(n,(0,0,0)));A[:3,:3]=r;A[:3,3]=h-r@h
        M[n]=(M[b[n]['parent']]@A) if b[n]['parent'] else A
    return np.stack([M[n] for n in o])
def skin(V,W,M):
    A=np.einsum('vb,bij->vij',W,M);return np.einsum('vij,vj->vi',A[:,:3,:3],V)+A[:,:3,3]
def mhclo(path):
    sc={};I=[];Wt=[];O=[];dele=set();m=None
    for l in open(path):
        p=l.split()
        if not p or p[0][0]=='#':continue
        if p[0] in('x_scale','y_scale','z_scale'):sc[p[0][0]]=(int(p[1]),int(p[2]),float(p[3]));continue
        if p[0]=='verts':m='v';continue
        if p[0]=='delete_verts':m='d';continue
        if m=='v' and p[0].lstrip('-').isdigit():
            if len(p)==1:I.append([int(p[0])]*3);Wt.append([1,0,0]);O.append([0,0,0])
            elif len(p)>=9:I.append([int(x) for x in p[:3]]);Wt.append([float(x) for x in p[3:6]]);O.append([float(x) for x in p[6:9]])
            continue
        if m=='d':
            i=0
            while i<len(p):
                if i+2<len(p) and p[i+1]=='-':dele|=set(range(int(p[i]),int(p[i+2])+1));i+=3
                else:
                    dele.add(int(p[i]));i+=1
    return sc,np.array(I),np.array(Wt),np.array(O),dele
def peca(path,V):
    sc,I,Wt,O,dele=mhclo(path);z=np.load(path[:-6]+'.npz');s=np.array([abs(V[sc[a][0]][k]-V[sc[a][1]][k])/sc[a][2] if a in sc else 1 for k,a in enumerate('xyz')])
    P=(V[I]*Wt[...,None]).sum(1)+O*s;W=(rig()[3][I]*np.clip(Wt,0,None)[...,None]).sum(1);W/=np.maximum(W.sum(1,keepdims=True),1e-6)
    return P,W,z['fvert'].astype(int),z['texco'],z['fuvs'].astype(int),dele
def coturno(P,W,f,uv,V,calca):
    """coturno tático baixo: sola reta inteiriça, bico quadrado e cheio, cano justo no tornozelo"""
    ob,bb,jj,_=rig();ym=P[:,1].min()-.16;NV=[];NW=[];NF=[];NU=[];b=0;I_=lambda x,xs,ys:np.interp(x,xs,ys)
    def poe(R,cor,pe,fecha=True):
        """R: anéis (n,m,3)"""
        nonlocal b
        n,m=R.shape[:2];A=R.reshape(-1,3);F=[[b+i*m+j,b+i*m+(j+1)%m,b+(i+1)*m+(j+1)%m,b+(i+1)*m+j] for i in range(n-1) for j in range(m)]
        if fecha:
            A=np.concatenate([A,R[0].mean(0)[None],R[-1].mean(0)[None]]);c0,c1=b+n*m,b+n*m+1
            for j in range(0,m,2):F+=[[c0,b+(j+2)%m,b+j+1,b+j],[c1,b+(n-1)*m+j,b+(n-1)*m+j+1,b+(n-1)*m+(j+2)%m]]
        w=np.zeros((len(A),W.shape[1]),W.dtype);u=np.clip((A[:,1]-ym-1.05)/.45,0,1);w[:,ob.index('foot.'+pe)]=1-u;w[:,ob.index('lowerleg02.'+pe)]=u
        NV.append(A);NW.append(w);NF.append(np.array(F));NU.append(np.full((len(F),4,2),0.)+[.25 if cor==0 else .75,.5]);b+=len(A)
    for sg,l in((1,'L'),(-1,'R')):
        p=P[P[:,0]*sg>0];z0=p[:,2].min()-.06;L=3.1;n_=(p[:,2]-p[:,2].min())/np.ptp(p[:,2]);xc=np.median(p[n_<.2][:,0]);xb=np.median(p[(n_>.6)&(n_<.8)][:,0]);cx=lambda n:xc+(xb-xc)*n/.7;k=V[jj[bb['foot.'+l]['head']]].mean(0);kn=V[jj[bb['lowerleg01.'+l]['head']]].mean(0);m=20;a=np.arange(m)/m*2*np.pi
        larg=lambda n:I_(n,[0,.05,.25,.45,.7,.88,.96,1],[.36,.46,.49,.5,.6,.6,.54,.42])
        se=lambda c,e:np.sign(c)*np.abs(c)**e
        # sola: laje reta, contorno do pé
        ns=np.array([0,.02,.06,.15,.3,.45,.6,.75,.88,.95,.985,1]);R=[]
        for n in ns:
            w=larg(n)+.035;e=.05*np.clip((n-.8)/.2,0,1)**2;R.append(np.stack([cx(n)+se(np.cos(a),.35)*w,ym+.17+e+se(np.sin(a),.35)*.17,np.full(m,z0+n*L)],1))
        poe(np.array(R),1,l)
        # cabedal: gáspea inclinada e biqueira cheia
        ns=np.array([.02,.06,.15,.28,.4,.5,.6,.7,.8,.88,.94,.975,.99]);tp=[1.1,1.3,1.4,1.45,1.42,1.26,1.06,.92,.88,.87,.83,.74,.58];R=[]
        for n,t in zip(ns,tp):
            w=larg(n)*(1 if n>.5 else .97);y0=.26;R.append(np.stack([cx(n)+se(np.cos(a),.5)*w,ym+y0+(np.sin(a)*.5+.5)**(.8)*(t-y0),np.full(m,z0+n*L)],1))
        poe(np.array(R),0,l)
        # cadarço: tiras claras atravessando o peito do pé
        for n,t in((.44,1.38),(.5,1.27),(.56,1.15)):
            w=larg(n)*.62;R=[np.stack([cx(n)+np.cos(a)*w,ym+t-.03+np.sin(a)*.05,np.full(m,z0+n*L+d)],1) for d in(-.035,.035)];poe(np.array(R),1,l)
        # cano justo
        R=[]
        for y,rx,rz in((.7,.5,.66),(1.0,.52,.68),(1.3,.54,.68),(1.55,.57,.7),(1.74,.62,.74),(1.84,.6,.72),(1.86,.5,.62)):
            q=(ym+y-k[1])/(kn[1]-k[1]);c=k+(kn-k)*q;R.append(np.stack([c[0]+np.cos(a)*rx,np.full(m,ym+y),c[2]-.02+np.sin(a)*rz],1))
        poe(np.array(R),0,l)
    return np.concatenate(NV),np.concatenate(NW),np.concatenate(NF),np.concatenate(NU)
LONGE={}
def palma(V,L):
    """eixos da mão em repouso: nós dos dedos, direção da mão, frente da palma"""
    o,b,j,_=rig();J=lambda x:V[j[b[x+'.'+L]['head']]].mean(0);u=lambda v:v/np.linalg.norm(v);d=u(J('finger3-1')-J('wrist'));k=J('finger2-1')-J('finger5-1');k=u(k-d*(k@d));n=np.cross(k,d)*(1 if L=='R' else -1);return k,d,n
def empunha(V):
    """onde a pistola fica na mão direita em repouso; resolvido em resolve.py com a arma sólida"""
    q=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mao_d.json')));B=np.array(q['B']);return np.array(q['G']),B[:,0],B[:,1],B[:,2]
_LISO={}
def perfil(Q,t,n=46):
    """contorno das costas visto de lado: o ponto mais para trás em cada altura"""
    ys=np.linspace(Q[t,1].min()+.05,Q[t,1].max(),n);z=np.array([Q[t&(np.abs(Q[:,1]-y)<.2),2].min() if (t&(np.abs(Q[:,1]-y)<.2)).any() else np.nan for y in ys]);k=~np.isnan(z);return ys[k],z[k]
def pedacos(n,f):
    p=np.arange(n);f=np.asarray(f)
    while True:
        q=p.copy();m=q[f].min(1)
        for c in range(f.shape[1]):np.minimum.at(q,f[:,c],m)
        q=q[q]
        if (q==p).all():return p
        p=q
def alisa(P,W,V,o,f):
    """costas da jaqueta em linha reta da barra até a altura das escápulas; só mexe no pano de trás"""
    k=len(P)
    if k not in _LISO:
        import anim
        nm=rig()[0];br=[i for i,n in enumerate(nm) if any(t in n for t in('arm','wrist','finger','metacarpal'))];wb=1-np.clip(W[:,br].sum(1)*2,0,1)
        Q=skin(P,W,mats(V,anim.heroi('idle',0)));Q0=Q.copy();c=pedacos(k,f);cs=[(i,(c==i).sum(),Q[c==i,1].min(),Q[c==i,1].max()) for i in np.unique(c)];hq=V[rig()[2][rig()[1]['upperleg01.L']['head']]].mean(0)[1]
        jaq=np.isin(c,[i for i,n,a,b in cs if a>hq-1.6 and b>hq+2]);print('pedaços',[(int(i),int(n),round(float(a-hq),1),round(float(b-hq),1)) for i,n,a,b in cs if n>40]);wb=wb*jaq;t=wb>.6
        s=lambda v:v*v*(3-2*v);y,z=perfil(Q,t);u=(y-y[0])/(y[-1]-y[0]);z0=z[0];z1=np.interp(.74,u,z);prof=lambda y_:np.interp(y_,y,z);w=s(1-np.clip((Q0[:,2]-prof(Q0[:,1]))/1.25,0,1))*wb
        U=(Q0[:,1]-y[0])/(y[-1]-y[0]);alvo=lambda q:z0+(z1-z0)*np.clip(q/.74,0,1);LOG=[np.round(z-alvo(u),2)[u<.8][::3].tolist()]
        for _ in range(6):
            y,z=perfil(Q,t);u=(y-y[0])/(y[-1]-y[0]);D=(alvo(u)-z)*(1-s(np.clip((u-.70)/.12,0,1)));D=np.convolve(np.pad(D,2,'edge'),[.1,.2,.4,.2,.1],'valid');Q[:,2]+=np.interp(Q[:,1],y,D)*w*.8
        y,z=perfil(Q,t);u=(y-y[0])/(y[-1]-y[0]);LOG.append(np.round(z-alvo(u),2)[u<.8][::3].tolist());print('costas antes/depois (dm)',*LOG,sep='\n');_LISO[k]=Q[:,2]-Q0[:,2];print('frente mexeu:',float(np.abs(_LISO[k])[Q0[:,2]>np.median(Q0[t,2])+.6].max()))
    P=P.copy();P[:,2]+=_LISO[k];return P
def pessoa(o):
    """devolve lista de malhas (nome,V,F,UV por canto,pasta/arquivo de textura)"""
    V=molde(o['corpo']);M=mats(V,o['pose']);_,T,F,FT=base();dele=set();out=[]
    for tipo,p in o['pecas']:
        P,W,f,t,ft,dd=peca(D+p+'.mhclo',V)
        if tipo in('roupa','sapato','chapeu'):dele|=dd
        U=t[ft]
        if tipo=='roupa' and o.get('bota'):
            _o,b_,j_,_=rig()
            for l,sg in(('L',1),('R',-1)):
                k=V[j_[b_['foot.'+l]['head']]].mean(0);q=(P[:,0]*sg>0)&(P[:,1]<k[1]+.85);P[q,1]=np.maximum(P[q,1],k[1]+.62)
        if tipo=='sapato' and o.get('bota'):P,W,f,U=coturno(P,W,f,U,V,peca(D+[c for a_,c in o['pecas'] if a_=='roupa'][0]+'.mhclo',V)[0])
        if tipo=='cabelo' and o.get('corta'):
            jj=rig()[2];y0=V[jj[rig()[1]['neck01']['tail']]].mean(0)[1]+.35;k=P[:,1]<y0;P=P.copy();P[k,1]=y0-(y0-P[k,1])*o['corta'];lb=V[jj[rig()[1]['oris05']['head']]].mean(0);zc=V[jj[rig()[1]['neck01']['tail']]].mean(0)[2];zo=lb[2]-1.15;sm=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1));d=sm(lb[1]+1.55,lb[1]+.75,P[:,1]);fr=np.maximum(0,P[:,2]-zo);P[:,2]-=fr*d*.93;P[:,0]*=1-.1*sm(lb[1]+1.9,lb[1]+.9,P[:,1]);tz=zc-.95-.12*np.sin(P[:,0]*9);q=sm(y0+1.1,y0-.1,P[:,1]);P[:,2]+=np.maximum(0,tz-P[:,2])*q*.85
        if tipo in('roupa','sapato'):
            hy=V[rig()[2][rig()[1]['upperleg01.L']['head']]].mean(0)[1];LONGE[p]=np.clip((P[:,0]-.03)/.12,0,1)*np.clip((hy-.35-P[:,1])/.8,0,1)
        if tipo=='roupa' and o.get('liso'):P=alisa(P,W,V,o,f)
        out.append((tipo,p,skin(P,W,M),f,U))
    if o.get('bigode'):
        ob,bb,jj,_=rig();lb=V[jj[bb['oris05']['head']]].mean(0);q=V[(np.abs(V[:,0])<.6)&(np.abs(V[:,1]-lb[1])<.5)&(V[:,2]>lb[2]-.6)];xs=np.linspace(-.38,.38,15);A=[]
        r=np.random.default_rng(7);sup=lambda x,y:(lambda d:np.sort(q[d<max(.08,np.sort(d)[4]+.001)][:,2])[-3:].mean())(np.hypot(q[:,0]-x,q[:,1]-y));gx=np.linspace(-.5,.5,41);gy=np.linspace(-.42,.2,26);Z=np.array([[sup(a,lb[1]+b) for b in gy] for a in gx]);import cv2;Z=cv2.GaussianBlur(Z.astype(np.float32),(0,0),1.2);S_=lambda x,y:Z[int(np.clip((x+.5)*40,0,40)),int(np.clip((y+.42)/.62*25,0,25))]
        Vb=[];Fb=[]
        for _ in range(1900):
            x=r.uniform(-.29,.29);sg=np.sign(x);u=abs(x)/.3;y=.125-.045*u-r.uniform(0,.095);L=r.uniform(.105,.17)*(1-.06*u);dx=sg*(.15+.6*u)+r.normal(0,.1);dy=-1.;n_=np.hypot(dx,dy);dx/=n_;dy/=n_;w=r.uniform(.006,.011);b=len(Vb)
            for k,al in((0,.010),(.5,.040),(1,.020)):
                X=x+dx*L*k;Y=y+dy*L*k;zz=S_(X,Y)+al+r.uniform(0,.012);e=w*(1-.75*k);Vb+=[[X-e*dy*-1,lb[1]+Y,zz],[X+e*dy*-1,lb[1]+Y,zz]]
            Fb+=[[b,b+1,b+3,b+2],[b+2,b+3,b+5,b+4]]
        H=M[ob.index('head')];out.append(('bigode','x',np.array(Vb)@H[:3,:3].T+H[:3,3],np.array(Fb),None))
    if o.get('costas'):
        ob,bb,jj,_=rig();out.append(('costas','x',(V[jj[bb['spine02']['tail']]].mean(0)+M[ob.index('spine02')][:3,:3]@np.array([-.9,-2.6,-1.2]),M[ob.index('spine02')]),None,None))
    if o.get('pistola') is not None: # a arma sai do eixo da mão: o cabo passa dentro do punho fechado
        ob,bb,jj,_=rig();g,f_,u_,n_=empunha(V);Mw=M[ob.index('wrist.R')];A=Mw[:3,:3];out.append(('pistola','x',(A@g+Mw[:3,3],A@f_,A@u_,A@n_),None,None))
    if o.get('arma'):
        ob,bb,jj,_=rig();g=V[jj[bb['finger3-1.R']['tail']]].mean(0)+np.array([.1,-.25,.1]);
        if o['arma']=='punho': # cabo atravessa a mão fechada
            q_=json.load(open('mao_f.json'));B_=np.array(q_['B']);out.append(('arma','x',(np.array(q_['G']),M[ob.index('wrist.R')],B_[:,2],B_[:,0]),None,None))
        else:out.append(('arma','x',(g,M[ob.index('wrist.R')]),None,None))
    if o.get('bigode') or o.get('rala'):
        n_=V[rig()[2][rig()[1]['neck01']['head']]].mean(0);dele-=set(np.where((np.abs(V[:,0])<.42)&(V[:,1]>n_[1]-1.3)&(V[:,1]<n_[1]+.9)&(V[:,2]>n_[2]))[0].tolist())
    k=~np.isin(F,list(dele)).any(1);out.insert(0,('pele',o['pele'],skin(V,rig()[3],M),F[k],T[FT[k]]));return out
